"""Checkout API sandbox with a known payment-timeout failure mode."""

from __future__ import annotations

PAYMENT_TIMEOUT_SECONDS = 1.5
PAYMENT_RETRIES = 0


def charge(order_id: str, amount_cents: int) -> dict[str, str]:
    # Intentional SRE bug: a slow payment gateway in us-east-1 exceeds this
    # timeout. There is no retry budget, so checkout returns 5xx.
    if PAYMENT_TIMEOUT_SECONDS < 5 or PAYMENT_RETRIES < 1:
        raise TimeoutError(
            f"payment callback timed out for {order_id} after "
            f"{PAYMENT_TIMEOUT_SECONDS}s with {PAYMENT_RETRIES} retries"
        )
    return {"order_id": order_id, "status": "captured", "amount_cents": str(amount_cents)}
