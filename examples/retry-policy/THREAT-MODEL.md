# Threat model

Retries can amplify outages and duplicate side effects. Use only with idempotent operations or idempotency keys. Bound attempts, delays and total request deadlines. Do not retry authentication failures or arbitrary application errors. Add jitter and concurrency limits in real clients.