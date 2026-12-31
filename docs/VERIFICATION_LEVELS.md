# Verification Levels

Build Atlas uses explicit levels so readers can distinguish documentation completeness from tested software.

| Level | Meaning | Evidence |
|---|---|---|
| L0 — Draft | Idea is being shaped | Problem and intended outcome |
| L1 — Specified | Blueprint documents the build | Required blueprint documents and metadata |
| L2 — Structurally checked | Required files and metadata shape pass checks | Validator output |
| L3 — Implementation tested | Reference implementation passes declared tests | CI run and test commands |
| L4 — Reproducible | Clean setup and verification work from documented steps | CI or reproducibility log |
| L5 — Maintainer reviewed | Technical and educational review completed | Review record and known limitations |

A blueprint must not display a higher level than its evidence supports. L2 is not proof of implementation correctness. L3 is not a security certification or production-readiness guarantee.
