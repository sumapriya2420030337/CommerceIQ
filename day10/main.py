
import json
import logging
import re
import uuid

from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel, Field


# ==================================================
# 1. APPLICATION SETUP
# ==================================================

app = FastAPI(title="CommerceIQ Safe Refund API")


# ==================================================
# 2. STRUCTURED LOGGING
# ==================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s"
)

logger = logging.getLogger("commerceiq.day10")


def log_event(event: str, **details):
    """
    Generate structured JSON logs.

    Avoid logging customer personal information,
    passwords, API keys or authentication tokens.
    """

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "service": "commerceiq-day10",
        "event": event,
        **details
    }

    logger.info(
        json.dumps(
            record,
            ensure_ascii=False,
            separators=(",", ":")
        )
    )


# ==================================================
# 3. MOCK ORDER DATABASE
# ==================================================

orders = {
    "A1042": {
        "product": "Wireless Mouse",
        "status": "Delivered",
        "days_since_delivery": 3,
        "amount": 1200,
        "refunded": False
    },

    "A1043": {
        "product": "Keyboard",
        "status": "Shipped",
        "days_since_delivery": 0,
        "amount": 2500,
        "refunded": False
    },

    "A1044": {
        "product": "Monitor",
        "status": "Delivered",
        "days_since_delivery": 10,
        "amount": 12000,
        "refunded": False
    },

    "A1045": {
        "product": "Headphones",
        "status": "Delivered",
        "days_since_delivery": 2,
        "amount": 3000,
        "refunded": True
    }
}


# ==================================================
# 4. APPLICATION STATE
# ==================================================

proposals = {}

audit_logs = []


# ==================================================
# 5. INPUT VALIDATION
# ==================================================

def validate_order_id(order_id: str):

    if not isinstance(order_id, str):
        return False

    return bool(
        re.fullmatch(r"A\d{4}", order_id)
    )


# ==================================================
# 6. REFUND ELIGIBILITY
# ==================================================

def check_refund_eligibility(order_id: str):

    if not validate_order_id(order_id):

        return {
            "eligible": False,
            "reason": "Invalid order ID"
        }

    order = orders.get(order_id)

    if not order:

        return {
            "eligible": False,
            "reason": "Order not found"
        }

    if order["refunded"]:

        return {
            "eligible": False,
            "reason": "Order already refunded"
        }

    if order["status"] != "Delivered":

        return {
            "eligible": False,
            "reason": "Order has not been delivered"
        }

    if order["days_since_delivery"] > 7:

        return {
            "eligible": False,
            "reason": "Return window of 7 days has expired"
        }

    return {
        "eligible": True,
        "reason": "Order is eligible for refund"
    }


# ==================================================
# 7. REFUND PROPOSAL CREATION
# ==================================================

def create_refund_proposal(order_id: str):

    result = check_refund_eligibility(order_id)

    if not result["eligible"]:

        log_event(
            "refund_proposal_blocked",
            outcome="denied",
            reason=result["reason"]
        )

        raise ValueError(result["reason"])

    order = orders[order_id]

    proposal_id = str(uuid.uuid4())[:8]

    proposal = {
        "proposal_id": proposal_id,
        "order_id": order_id,
        "amount": order["amount"],
        "status": "PENDING",
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    proposals[proposal_id] = proposal

    log_event(
        "refund_proposal_created",
        proposal_id=proposal_id,
        status="PENDING"
    )

    return proposal


# ==================================================
# 8. HUMAN APPROVAL
# ==================================================

def approve_proposal(proposal_id: str):

    proposal = proposals.get(proposal_id)

    if not proposal:

        log_event(
            "refund_approval_failed",
            reason="proposal_not_found"
        )

        raise ValueError("Proposal not found")

    if proposal["status"] != "PENDING":

        log_event(
            "refund_approval_failed",
            proposal_id=proposal_id,
            reason="proposal_not_pending"
        )

        raise ValueError("Proposal is not pending")

    proposal["status"] = "APPROVED"

    log_event(
        "refund_proposal_approved",
        proposal_id=proposal_id,
        status="APPROVED"
    )

    return proposal


# ==================================================
# 9. HUMAN REJECTION
# ==================================================

def reject_proposal(proposal_id: str):

    proposal = proposals.get(proposal_id)

    if not proposal:

        log_event(
            "refund_rejection_failed",
            reason="proposal_not_found"
        )

        raise ValueError("Proposal not found")

    if proposal["status"] != "PENDING":

        log_event(
            "refund_rejection_failed",
            proposal_id=proposal_id,
            reason="proposal_not_pending"
        )

        raise ValueError("Proposal is not pending")

    proposal["status"] = "REJECTED"

    log_event(
        "refund_proposal_rejected",
        proposal_id=proposal_id,
        status="REJECTED"
    )

    return proposal


# ==================================================
# 10. SAFE REFUND EXECUTION
# ==================================================

def execute_refund(proposal_id: str, role: str):

    # Only admins can execute refunds.
    if role != "admin":

        log_event(
            "refund_execution_denied",
            reason="admin_required"
        )

        raise PermissionError(
            "Only authorized admins can execute refunds"
        )

    proposal = proposals.get(proposal_id)

    if not proposal:

        log_event(
            "refund_execution_denied",
            reason="proposal_not_found"
        )

        raise ValueError("Proposal not found")

    # Approval is mandatory.
    if proposal["status"] != "APPROVED":

        log_event(
            "refund_execution_denied",
            proposal_id=proposal_id,
            reason="approval_required"
        )

        raise ValueError(
            "Refund cannot execute without approval"
        )

    order = orders[proposal["order_id"]]

    if order["refunded"]:

        log_event(
            "refund_execution_denied",
            proposal_id=proposal_id,
            reason="already_refunded"
        )

        raise ValueError("Order already refunded")

    # Simulated refund execution.
    order["refunded"] = True

    proposal["status"] = "EXECUTED"

    # Record the operation in audit logs.
    audit_logs.append({
        "proposal_id": proposal_id,
        "order_id": proposal["order_id"],
        "action": "REFUND_EXECUTED",
        "role": role,
        "timestamp": datetime.now(timezone.utc).isoformat()
    })

    log_event(
        "refund_execution_succeeded",
        proposal_id=proposal_id,
        status="EXECUTED"
    )

    return {
        "success": True,
        "message": "Simulated refund executed successfully",
        "proposal": proposal
    }


# ==================================================
# 11. API REQUEST MODEL
# ==================================================

class RefundRequest(BaseModel):

    order_id: str = Field(
        ...,
        pattern=r"^A\d{4}$"
    )


# ==================================================
# 12. CREATE REFUND PROPOSAL API
# ==================================================

@app.post("/refund-proposals")
def propose_refund(request: RefundRequest):

    try:

        proposal = create_refund_proposal(request.order_id)

        return {
            "success": True,
            "proposal": proposal
        }

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# ==================================================
# 13. APPROVE PROPOSAL API
# ==================================================

@app.post("/refund-proposals/{proposal_id}/approve")
def approve_refund(
    proposal_id: str,
    role: str = Header(
        default="customer",
        alias="X-User-Role"
    )
):

    # Authorization check.
    if role != "admin":

        log_event(
            "refund_approval_access_denied",
            reason="admin_required"
        )

        raise HTTPException(
            status_code=403,
            detail="Only admins can approve refund proposals"
        )

    try:

        result = approve_proposal(proposal_id)

        return {
            "success": True,
            "message": "Proposal approved",
            "proposal": result
        }

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# ==================================================
# 14. REJECT PROPOSAL API
# ==================================================

@app.post("/refund-proposals/{proposal_id}/reject")
def reject_refund(
    proposal_id: str,
    role: str = Header(
        default="customer",
        alias="X-User-Role"
    )
):

    # Authorization check.
    if role != "admin":

        log_event(
            "refund_rejection_access_denied",
            reason="admin_required"
        )

        raise HTTPException(
            status_code=403,
            detail="Only admins can reject refund proposals"
        )

    try:

        result = reject_proposal(proposal_id)

        return {
            "success": True,
            "message": "Proposal rejected",
            "proposal": result
        }

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# ==================================================
# 15. EXECUTE REFUND API
# ==================================================

@app.post("/refund-proposals/{proposal_id}/execute")
def execute_refund_api(
    proposal_id: str,
    role: str = Header(
        default="customer",
        alias="X-User-Role"
    )
):

    try:

        result = execute_refund(
            proposal_id,
            role
        )

        return result

    except PermissionError as error:

        raise HTTPException(
            status_code=403,
            detail=str(error)
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# ==================================================
# 16. VIEW AUDIT LOGS API
# ==================================================

@app.get("/audit-logs")
def get_audit_logs():

    return {
        "total": len(audit_logs),
        "logs": audit_logs
    }


# ==================================================
# 17. RUN APPLICATION
# ==================================================

if __name__ == "__main__":

    import uvicorn

    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8001,
        reload=False
    )
