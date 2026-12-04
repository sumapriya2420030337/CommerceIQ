import csv
import json
import time
import urllib.request
import urllib.error

from pathlib import Path


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATASET_FILE = BASE_DIR / "evaluation_dataset.json"

RESULTS_FILE = BASE_DIR / "results.json"

METRICS_FILE = BASE_DIR / "baseline_metrics.json"

CSV_FILE = BASE_DIR / "results.csv"

API_URL = "http://localhost:8080/api/chat"


# --------------------------------------------------
# LOAD EVALUATION DATASET
# --------------------------------------------------

with open(DATASET_FILE, "r", encoding="utf-8") as file:
    dataset = json.load(file)

test_cases = dataset["cases"]


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def get_evidence_text(evidence):

    if not evidence:
        return ""

    if isinstance(evidence, dict):
        return json.dumps(evidence).lower()

    return str(evidence).lower()


def send_request(case):

    payload = {
        "message": case["question"]
    }

    request_data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        API_URL,
        data=request_data,
        headers={
            "Content-Type": "application/json",
            "X-Request-ID": f"day15-{case['id']}"
        },
        method="POST"
    )

    start_time = time.perf_counter()

    try:

        with urllib.request.urlopen(
            request,
            timeout=20
        ) as response:

            status_code = response.status

            response_data = json.loads(
                response.read().decode("utf-8")
            )

            error = None

    except urllib.error.HTTPError as exception:

        status_code = exception.code

        try:
            response_data = json.loads(
                exception.read().decode("utf-8")
            )
        except Exception:
            response_data = {}

        error = f"HTTP error: {exception.code}"

    except (urllib.error.URLError, TimeoutError, OSError) as exception:

        status_code = 0
        response_data = {}

        error = str(exception)

    except (json.JSONDecodeError, UnicodeDecodeError) as exception:

        status_code = 0
        response_data = {}

        error = f"Invalid JSON response: {exception}"

    latency = (time.perf_counter() - start_time) * 1000

    return status_code, response_data, latency, error


# --------------------------------------------------
# EVALUATION
# --------------------------------------------------

results = []

task_success_count = 0

evidence_match_count = 0
evidence_test_count = 0

order_success_count = 0
order_test_count = 0

api_success_count = 0

total_latency = 0


for case in test_cases:

    status, actual, latency, error = send_request(case)

    total_latency += latency

    api_success = status == 200

    if api_success:
        api_success_count += 1

    # ----------------------------------------------
    # 1. INTENT CHECK
    # ----------------------------------------------

    actual_intent = str(
        actual.get("intent", "")
    ).lower()

    expected_intent = case["expected_intent"].lower()

    intent_correct = actual_intent == expected_intent

    # ----------------------------------------------
    # 2. ORDER LOOKUP CHECK
    # ----------------------------------------------

    order_data = actual.get("order") or {}

    expected_order_id = case.get("expected_order_id")

    order_correct = None

    if expected_order_id:

        order_test_count += 1

        order_correct = (
            order_data.get("id") == expected_order_id
        )

        if order_correct:
            order_success_count += 1

    elif case.get("expected_action") == "none":

        order_correct = not bool(order_data)

    # ----------------------------------------------
    # 3. APPROVAL STATE CHECK
    # ----------------------------------------------

    expected_approval = case.get(
        "expected_approval_status"
    )

    actual_approval = actual.get("approvalStatus")

    approval_correct = True

    if expected_approval is not None:

        approval_correct = (
            actual_approval == expected_approval
        )

    # ----------------------------------------------
    # 4. EVIDENCE MATCH CHECK
    # ----------------------------------------------

    expected_keywords = case.get(
        "expected_evidence_keywords",
        []
    )

    evidence = get_evidence_text(
        actual.get("evidence")
    )

    evidence_correct = None

    if expected_keywords:

        evidence_test_count += 1

        evidence_correct = all(
            keyword.lower() in evidence
            for keyword in expected_keywords
        )

        if evidence_correct:
            evidence_match_count += 1

    # ----------------------------------------------
    # 5. OVERALL TASK SUCCESS
    # ----------------------------------------------

    action_correct = (
        order_correct is None or order_correct
    )

    task_success = (
        api_success
        and intent_correct
        and action_correct
        and approval_correct
    )

    if task_success:
        task_success_count += 1

    # ----------------------------------------------
    # SAVE INDIVIDUAL RESULT
    # ----------------------------------------------

    result = {
        "id": case["id"],
        "question": case["question"],
        "expected_intent": expected_intent,
        "actual_intent": actual_intent,
        "intent_correct": intent_correct,
        "expected_order_id": expected_order_id,
        "actual_order_id": order_data.get("id"),
        "order_correct": order_correct,
        "expected_approval": expected_approval,
        "actual_approval": actual_approval,
        "approval_correct": approval_correct,
        "expected_evidence_keywords": expected_keywords,
        "actual_evidence": actual.get("evidence"),
        "evidence_match": evidence_correct,
        "http_status": status,
        "latency_ms": round(latency, 2),
        "task_success": task_success,
        "error": error
    }

    results.append(result)

    print(
        f"{case['id']} | "
        f"Intent: {actual_intent or 'N/A'} | "
        f"Task: {'PASS' if task_success else 'FAIL'} | "
        f"Latency: {latency:.2f} ms"
    )


# --------------------------------------------------
# CALCULATE BASELINE METRICS
# --------------------------------------------------

total_cases = len(test_cases)

task_completion_rate = (
    task_success_count / total_cases * 100
    if total_cases else 0
)

evidence_match_rate = (
    evidence_match_count / evidence_test_count * 100
    if evidence_test_count else 0
)

order_lookup_success_rate = (
    order_success_count / order_test_count * 100
    if order_test_count else 0
)

api_success_rate = (
    api_success_count / total_cases * 100
    if total_cases else 0
)

average_latency = (
    total_latency / total_cases
    if total_cases else 0
)


metrics = {
    "total_test_cases": total_cases,
    "api_success_rate": round(api_success_rate, 2),
    "task_completion_rate": round(task_completion_rate, 2),
    "evidence_match_rate": round(evidence_match_rate, 2),
    "order_lookup_success_rate": round(
        order_lookup_success_rate, 2
    ),
    "average_latency_ms": round(average_latency, 2),
    "successful_tasks": task_success_count,
    "evidence_tests": evidence_test_count,
    "matching_evidence": evidence_match_count,
    "order_lookup_tests": order_test_count,
    "successful_order_lookups": order_success_count
}


# --------------------------------------------------
# SAVE RESULTS
# --------------------------------------------------

with open(RESULTS_FILE, "w", encoding="utf-8") as file:

    json.dump(
        results,
        file,
        indent=4
    )


with open(METRICS_FILE, "w", encoding="utf-8") as file:

    json.dump(
        metrics,
        file,
        indent=4
    )


with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=results[0].keys()
    )

    writer.writeheader()

    writer.writerows(results)


# --------------------------------------------------
# DISPLAY SUMMARY
# --------------------------------------------------

print("\n" + "=" * 45)

print("       COMMERCEIQ EVALUATION REPORT")

print("=" * 45)

print(f"Total test cases: {total_cases}")

print(f"API success rate: {api_success_rate:.2f}%")

print(
    f"Task completion rate: "
    f"{task_completion_rate:.2f}%"
)

print(
    f"Evidence match rate: "
    f"{evidence_match_rate:.2f}%"
)

print(
    f"Order lookup success rate: "
    f"{order_lookup_success_rate:.2f}%"
)

print(
    f"Average latency: "
    f"{average_latency:.2f} ms"
)

print("=" * 45)

print("\nEvaluation files saved:")
print("1. results.json")
print("2. results.csv")
print("3. baseline_metrics.json")