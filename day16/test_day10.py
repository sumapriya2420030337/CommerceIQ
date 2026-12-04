
import sys
import copy
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

# --------------------------------------------------
# IMPORT DAY 10 APPLICATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(PROJECT_ROOT))

import day10.main as application


# --------------------------------------------------
# TEST FIXTURES
# --------------------------------------------------

@pytest.fixture
def app_state(monkeypatch):
    """
    Give every test independent application state.

    This prevents one test from affecting another.
    """

    test_orders = copy.deepcopy(application.orders)

    test_proposals = {}

    test_audit_logs = []

    monkeypatch.setattr(
        application,
        "orders",
        test_orders
    )

    monkeypatch.setattr(
        application,
        "proposals",
        test_proposals
    )

    monkeypatch.setattr(
        application,
        "audit_logs",
        test_audit_logs
    )

    return {
        "orders": test_orders,
        "proposals": test_proposals,
        "audit_logs": test_audit_logs
    }


@pytest.fixture
def client(app_state):
    """
    Creates a FastAPI test client.

    Requests are sent directly to the application.
    No live server is required.
    """

    return TestClient(application.app)


# --------------------------------------------------
# TEST DATA HELPER
# --------------------------------------------------

def add_test_order(
    orders,
    status="Delivered",
    refunded=False,
    days_since_delivery=3
):
    """
    Creates an isolated simulated order for testing.
    """

    for number in range(9000, 10000):

        order_id = f"A{number}"

        if order_id not in orders:

            orders[order_id] = {
                "status": status,
                "refunded": refunded,
                "days_since_delivery": days_since_delivery,
                "amount": 1499.0
            }

            return order_id

    raise RuntimeError("No unused test order ID available")


def get_unused_order_id(orders):

    for number in range(9000, 10000):

        order_id = f"A{number}"

        if order_id not in orders:
            return order_id

    raise RuntimeError("No unused order ID available")


# ==================================================
# 1. UNIT TESTS - ORDER ID VALIDATION
# ==================================================

def test_valid_order_id():

    assert application.validate_order_id("A1042") is True


@pytest.mark.parametrize(
    "order_id",
    [
        "1042",
        "A123",
        "A12345",
        "a1042",
        "A10B2",
        "",
        None,
        1042
    ]
)
def test_invalid_order_id(order_id):

    assert application.validate_order_id(order_id) is False


# ==================================================
# 2. UNIT TESTS - REFUND ELIGIBILITY
# ==================================================

def test_eligible_order(app_state):

    order_id = add_test_order(
        app_state["orders"],
        days_since_delivery=3
    )

    result = application.check_refund_eligibility(order_id)

    assert result["eligible"] is True


def test_order_at_seven_day_boundary_is_eligible(app_state):

    order_id = add_test_order(
        app_state["orders"],
        days_since_delivery=7
    )

    result = application.check_refund_eligibility(order_id)

    assert result["eligible"] is True


def test_order_after_seven_days_is_not_eligible(app_state):

    order_id = add_test_order(
        app_state["orders"],
        days_since_delivery=8
    )

    result = application.check_refund_eligibility(order_id)

    assert result["eligible"] is False

    assert "expired" in result["reason"]


def test_order_not_delivered_is_not_eligible(app_state):

    order_id = add_test_order(
        app_state["orders"],
        status="Processing"
    )

    result = application.check_refund_eligibility(order_id)

    assert result["eligible"] is False

    assert result["reason"] == "Order has not been delivered"


def test_already_refunded_order_is_not_eligible(app_state):

    order_id = add_test_order(
        app_state["orders"],
        refunded=True
    )

    result = application.check_refund_eligibility(order_id)

    assert result["eligible"] is False

    assert result["reason"] == "Order already refunded"


def test_unknown_order_is_not_eligible(app_state):

    order_id = get_unused_order_id(app_state["orders"])

    result = application.check_refund_eligibility(order_id)

    assert result["eligible"] is False

    assert result["reason"] == "Order not found"


# ==================================================
# 3. UNIT TESTS - REFUND PROPOSAL
# ==================================================

def test_create_refund_proposal(app_state):

    order_id = add_test_order(app_state["orders"])

    proposal = application.create_refund_proposal(order_id)

    assert proposal["order_id"] == order_id

    assert proposal["status"] == "PENDING"

    assert proposal["amount"] == 1499.0

    assert proposal["proposal_id"] in app_state["proposals"]


def test_ineligible_order_cannot_create_proposal(app_state):

    order_id = add_test_order(
        app_state["orders"],
        days_since_delivery=10
    )

    with pytest.raises(ValueError):

        application.create_refund_proposal(order_id)


# ==================================================
# 4. UNIT TESTS - APPROVAL AND REJECTION
# ==================================================

def test_approve_pending_proposal(app_state):

    order_id = add_test_order(app_state["orders"])

    proposal = application.create_refund_proposal(order_id)

    result = application.approve_proposal(
        proposal["proposal_id"]
    )

    assert result["status"] == "APPROVED"


def test_reject_pending_proposal(app_state):

    order_id = add_test_order(app_state["orders"])

    proposal = application.create_refund_proposal(order_id)

    result = application.reject_proposal(
        proposal["proposal_id"]
    )

    assert result["status"] == "REJECTED"


def test_cannot_approve_already_approved_proposal(app_state):

    order_id = add_test_order(app_state["orders"])

    proposal = application.create_refund_proposal(order_id)

    proposal_id = proposal["proposal_id"]

    application.approve_proposal(proposal_id)

    with pytest.raises(ValueError):

        application.approve_proposal(proposal_id)


def test_cannot_reject_already_approved_proposal(app_state):

    order_id = add_test_order(app_state["orders"])

    proposal = application.create_refund_proposal(order_id)

    proposal_id = proposal["proposal_id"]

    application.approve_proposal(proposal_id)

    with pytest.raises(ValueError):

        application.reject_proposal(proposal_id)


def test_unknown_proposal_cannot_be_approved():

    with pytest.raises(ValueError):

        application.approve_proposal("UNKNOWN1")


# ==================================================
# 5. UNIT TESTS - SAFE REFUND EXECUTION
# ==================================================

def test_customer_cannot_execute_refund(app_state):

    order_id = add_test_order(app_state["orders"])

    proposal = application.create_refund_proposal(order_id)

    application.approve_proposal(proposal["proposal_id"])

    with pytest.raises(PermissionError):

        application.execute_refund(
            proposal["proposal_id"],
            "customer"
        )

    assert app_state["orders"][order_id]["refunded"] is False


def test_refund_cannot_execute_without_approval(app_state):

    order_id = add_test_order(app_state["orders"])

    proposal = application.create_refund_proposal(order_id)

    with pytest.raises(ValueError):

        application.execute_refund(
            proposal["proposal_id"],
            "admin"
        )

    assert app_state["orders"][order_id]["refunded"] is False


def test_rejected_proposal_cannot_execute(app_state):

    order_id = add_test_order(app_state["orders"])

    proposal = application.create_refund_proposal(order_id)

    proposal_id = proposal["proposal_id"]

    application.reject_proposal(proposal_id)

    with pytest.raises(ValueError):

        application.execute_refund(proposal_id, "admin")

    assert app_state["orders"][order_id]["refunded"] is False


def test_approved_proposal_executes_and_creates_audit_log(app_state):

    order_id = add_test_order(app_state["orders"])

    proposal = application.create_refund_proposal(order_id)

    proposal_id = proposal["proposal_id"]

    application.approve_proposal(proposal_id)

    result = application.execute_refund(
        proposal_id,
        "admin"
    )

    assert result["success"] is True

    assert result["proposal"]["status"] == "EXECUTED"

    assert app_state["orders"][order_id]["refunded"] is True

    assert len(app_state["audit_logs"]) == 1

    assert app_state["audit_logs"][0]["action"] == "REFUND_EXECUTED"


# ==================================================
# 6. INTEGRATION TESTS - FASTAPI ENDPOINTS
# ==================================================

def test_propose_refund_api(client, app_state):

    order_id = add_test_order(app_state["orders"])

    response = client.post(
        "/refund-proposals",
        json={"order_id": order_id}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["success"] is True

    assert data["proposal"]["status"] == "PENDING"


def test_proposal_api_rejects_ineligible_order(client, app_state):

    order_id = add_test_order(
        app_state["orders"],
        days_since_delivery=10
    )

    response = client.post(
        "/refund-proposals",
        json={"order_id": order_id}
    )

    assert response.status_code == 400


def test_proposal_api_rejects_missing_order_id(client):

    response = client.post(
        "/refund-proposals",
        json={}
    )

    assert response.status_code == 422
def test_approve_refund_api(client, app_state):

    order_id = add_test_order(app_state["orders"])

    proposal = application.create_refund_proposal(order_id)

    response = client.post(
        f"/refund-proposals/{proposal['proposal_id']}/approve",
        headers={"X-User-Role": "admin"}
    )

    assert response.status_code == 200

    assert response.json()["proposal"]["status"] == "APPROVED"

def test_reject_refund_api(client, app_state):

    order_id = add_test_order(app_state["orders"])

    proposal = application.create_refund_proposal(order_id)

    response = client.post(
        f"/refund-proposals/{proposal['proposal_id']}/reject",
        headers={"X-User-Role": "admin"}
    )

    assert response.status_code == 200

    assert response.json()["proposal"]["status"] == "REJECTED"


def test_execute_api_denies_customer(client, app_state):

    order_id = add_test_order(app_state["orders"])

    proposal = application.create_refund_proposal(order_id)

    application.approve_proposal(proposal["proposal_id"])

    response = client.post(
        f"/refund-proposals/{proposal['proposal_id']}/execute"
    )

    assert response.status_code == 403


def test_execute_api_allows_admin(client, app_state):

    order_id = add_test_order(app_state["orders"])

    proposal = application.create_refund_proposal(order_id)

    application.approve_proposal(proposal["proposal_id"])

    response = client.post(
        f"/refund-proposals/{proposal['proposal_id']}/execute",
        headers={"X-User-Role": "admin"}
    )

    assert response.status_code == 200

    assert response.json()["success"] is True

    assert response.json()["proposal"]["status"] == "EXECUTED"


def test_audit_logs_api(client, app_state):

    order_id = add_test_order(app_state["orders"])

    proposal = application.create_refund_proposal(order_id)

    application.approve_proposal(proposal["proposal_id"])

    application.execute_refund(
        proposal["proposal_id"],
        "admin"
    )

    response = client.get("/audit-logs")

    assert response.status_code == 200

    assert response.json()["total"] == 1

    assert response.json()["logs"][0]["action"] == "REFUND_EXECUTED"
