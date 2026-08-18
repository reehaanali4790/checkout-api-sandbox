# checkout-api (sandbox)

Demo service used by the Hermes + OpenHands AI-SRE loop.

The payment client uses a 1.5s timeout and no retries. When the payment
gateway in us-east-1 is slow, checkout returns 5xx.

OpenHands should diagnose from this repo only. Do not mutate production.
