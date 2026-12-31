# Threat model

A breaker limits repeated calls to an unhealthy dependency but does not secure the dependency or bound a single call's duration. Always pair it with timeouts. Avoid sharing one breaker across unrelated destinations. State is process-local and resets on restart.