# Threat model

The cache is process-local and intended for trusted application values. It has no network interface. Memory use is bounded by maxsize, but callers must still choose appropriate value sizes and TTLs. Do not store secrets or rely on this cache for durable state, distributed coordination, or authorization decisions.