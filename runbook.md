# checkout-api 5xx runbook

1. Confirm 5xx rate on checkout-api in us-east-1.
2. Check payment callback latency vs `PAYMENT_TIMEOUT_SECONDS` in `payment_client.py`.
3. SAFE_AUTOMATION: read logs and this runbook.
4. APPROVAL_REQUIRED: raise timeout, add retries, or restart production.
