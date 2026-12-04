
import asyncio
import json
import logging

from typing import Literal

from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel, ValidationError, Field


# ---------------------------------------
# APPLICATION SETUP
# ---------------------------------------

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger("commerceiq")

app = FastAPI(
    title="CommerceIQ AI Service",
    version="1.0.0"
)


# ---------------------------------------
# 1. MOCK ORDER DATABASE
# ---------------------------------------

orders = {

    "A1042": {
        "product": "Wireless Mouse",
        "status": "Delivered"
    },

    "A1043": {
        "product": "Keyboard",
        "status": "Processing"
    }
}


# ---------------------------------------
# 2. CUSTOM EXCEPTIONS
# ---------------------------------------

class ServiceUnavailableError(Exception):
    pass


class OrderNotFoundError(Exception):
    pass


# ---------------------------------------
# 3. MOCK EXTERNAL ORDER SERVICE
# ---------------------------------------

async def fetch_order(order_id: str):

    if order_id == "A5000":

        raise TimeoutError("Order API timed out")

    if order_id == "A9000":

        raise ConnectionError("Database unavailable")

    return orders.get(order_id)


# ---------------------------------------
# 4. RETRY MECHANISM
# ---------------------------------------

async def get_order_with_retry(order_id: str):

    max_attempts = 3

    for attempt in range(1, max_attempts + 1):

        try:

            result = await fetch_order(order_id)

            return result

        except (TimeoutError, ConnectionError) as error:

            logger.warning(
                "Attempt %s failed: %s",
                attempt,
                error
            )

            if attempt == max_attempts:

                raise ServiceUnavailableError(
                    "Order service unavailable after 3 attempts"
                )

            delay = 0.05 * (2 ** (attempt - 1))

            await asyncio.sleep(delay)


# ---------------------------------------
# 5. ORDER LOOKUP API
# ---------------------------------------

@app.get("/orders/{order_id}")
async def get_order(

    order_id: str,

    request_id: str | None = Header(
        default=None,
        alias="X-Request-ID"
    )

):

    if request_id:

        logger.info(
            "Request %s: Looking up order %s",
            request_id,
            order_id
        )

    try:

        result = await get_order_with_retry(order_id)

        if result is None:

            raise OrderNotFoundError(
                "Order does not exist"
            )

        return {

            "success": True,

            "order_id": order_id,

            "data": result

        }

    except ServiceUnavailableError as error:

        raise HTTPException(
            status_code=503,
            detail=str(error)
        )

    except OrderNotFoundError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )


# ---------------------------------------
# 6. LLM RESPONSE MODEL
# ---------------------------------------

class LLMOutput(BaseModel):

    intent: Literal[
        "order_status",
        "refund",
        "unknown"
    ]

    confidence: float = Field(
        ge=0,
        le=1
    )


# ---------------------------------------
# 7. LLM VALIDATION REQUEST MODEL
# ---------------------------------------

class LLMValidationRequest(BaseModel):

    model_output: str


# ---------------------------------------
# 8. VALIDATE LLM RESPONSE
# ---------------------------------------

@app.post("/llm/validate")
def validate_llm_response(

    request: LLMValidationRequest

):

    try:

        data = json.loads(request.model_output)

        validated = LLMOutput.model_validate(data)

        return {

            "success": True,

            "validated_output": validated.model_dump()

        }

    except json.JSONDecodeError:

        raise HTTPException(
            status_code=502,
            detail="LLM returned malformed JSON"
        )

    except ValidationError:

        raise HTTPException(
            status_code=502,
            detail="LLM response does not match expected schema"
        )


# ---------------------------------------
# 9. IDEMPOTENCY STORAGE
# ---------------------------------------

notification_store = {}

notification_execution_count = 0


# ---------------------------------------
# 10. NOTIFICATION REQUEST MODEL
# ---------------------------------------

class NotificationRequest(BaseModel):

    customer_id: str

    message: str


# ---------------------------------------
# 11. IDEMPOTENT TOOL EXECUTION
# ---------------------------------------

@app.post("/tools/notify")
def send_notification(

    request: NotificationRequest,

    idempotency_key: str = Header(
        alias="Idempotency-Key"
    )

):

    global notification_execution_count

    if not idempotency_key.strip():

        raise HTTPException(
            status_code=400,
            detail="Idempotency key cannot be empty"
        )

    if idempotency_key in notification_store:

        return {

            **notification_store[idempotency_key],

            "duplicate": True

        }

    notification_execution_count += 1

    result = {

        "success": True,

        "message": "Notification sent successfully",

        "customer_id": request.customer_id

    }

    notification_store[idempotency_key] = result

    return {

        **result,

        "duplicate": False

    }


# ---------------------------------------
# DAY 14 - 12. AI QUERY REQUEST MODEL
# ---------------------------------------

class AIQueryRequest(BaseModel):

    message: str = Field(min_length=1)


# ---------------------------------------
# DAY 14 - 13. AI QUERY ENDPOINT
# ---------------------------------------

@app.post("/ai/query")
def ai_query(

    request: AIQueryRequest,

    request_id: str | None = Header(
        default=None,
        alias="X-Request-ID"
    )

):

    message = request.message.strip().lower()

    if not message:

        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    logger.info(
        "Request %s: Processing AI query",
        request_id or "not-provided"
    )


    # CASE 1: RETURN REQUEST

    if "return" in message:

        return {

            "intent": "return",

            "answer": (
                "I found the relevant return policy. "
                "Your request can be reviewed for eligibility."
            ),

            "evidence": {

                "source": "Return Policy",

                "section": "Section 2",

                "text": (
                    "Eligible products can be returned "
                    "within 7 days of delivery, subject "
                    "to the applicable return conditions."
                )

            }

        }


    # CASE 2: REFUND REQUEST

    elif "refund" in message or "money back" in message:

        return {

            "intent": "refund",

            "answer": (
                "I found the refund policy. "
                "Please review the applicable conditions."
            ),

            "evidence": {

                "source": "Refund Policy",

                "section": "Section 3",

                "text": (
                    "Refund requests are subject to "
                    "order verification and approval."
                )

            }

        }


    # CASE 3: ORDER STATUS REQUEST

    elif (
        "order" in message
        or "track" in message
        or "shipment" in message
        or "delivery" in message
    ):

        return {

            "intent": "order_status",

            "answer": (
                "I can help you track your order."
            ),

            "evidence": None

        }


    # CASE 4: UNKNOWN REQUEST

    else:

        return {

            "intent": "unknown",

            "answer": (
                "I can help with order tracking, "
                "returns and refunds."
            ),

            "evidence": None

        }


# ---------------------------------------
# 14. HEALTH CHECK
# ---------------------------------------

@app.get("/health")
def health_check():

    return {

        "status": "healthy",

        "application": "CommerceIQ"

    }


# ---------------------------------------
# 15. RUN APPLICATION
# ---------------------------------------

if __name__ == "__main__":

    import uvicorn

    uvicorn.run(

        app,

        host="127.0.0.1",

        port=8000

    )
