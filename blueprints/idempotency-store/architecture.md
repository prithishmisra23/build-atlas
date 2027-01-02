# Architecture

    API request
       |
       v
    Canonical request fingerprint
       |
       v
    SQLite BEGIN IMMEDIATE ----> existing key?
       |                            |
       | new                        +--> hash mismatch: conflict
       v                            +--> completed: replay response
    processing claim                +--> active lease: in progress
       |
       v
    Execute business operation
       |
       v
    Persist JSON response under owner token

## Consistency boundary

SQLite atomically serializes key claims and response updates. The business callback executes outside the transaction. Therefore the component prevents concurrent duplicate callbacks while a lease is active, but cannot guarantee exactly-once external effects across a process crash between the side effect and response persistence.

## Trade-offs

Short transactions avoid holding SQLite write locks during business work. Leases allow recovery but require an operationally appropriate duration. A production system may need lease renewal, retention cleanup, metrics and a transactional outbox.
