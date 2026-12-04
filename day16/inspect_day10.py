
import sys
import inspect
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

import day10.main as application

print("\n========== DAY 10 FUNCTION DETAILS ==========\n")

function_names = [
    "validate_order_id",
    "check_refund_eligibility",
    "create_refund_proposal",
    "approve_proposal",
    "reject_proposal",
    "execute_refund",
    "propose_refund",
    "approve_refund",
    "reject_refund",
    "execute_refund_api",
    "get_audit_logs"
]

for name in function_names:

    function = getattr(application, name, None)

    if function is None:
        continue

    print(f"\n{'=' * 60}")
    print(f"FUNCTION: {name}")
    print("=" * 60)

    print("Signature:")
    print(inspect.signature(function))

    print("\nSource code:")

    try:
        print(inspect.getsource(function))
    except (OSError, TypeError) as error:
        print(f"Source unavailable: {error}")


# Inspect the Pydantic request model

print("\n========== REQUEST MODEL ==========\n")

model = getattr(application, "RefundRequest", None)

if model is not None:

    for field_name, field in model.model_fields.items():

        print(
            f"{field_name}: "
            f"type={field.annotation}, "
            f"required={field.is_required()}, "
            f"default={field.default}"
        )

print("\n========== INSPECTION COMPLETE ==========\n")
