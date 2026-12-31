# Blueprint and reference implementation review rubric

Use this rubric for new projects and substantial changes. A reviewer should leave evidence, not only a score.

| Dimension | 0 — Missing | 1 — Partial | 2 — Strong |
|---|---|---|---|
| Problem and users | No clear user/problem | User or success measure unclear | Specific user, constraints and measurable outcome |
| Product scope | Unbounded or vague | Core flow exists, edge cases absent | Clear requirements, non-goals and acceptance criteria |
| Architecture | No system model | Components shown without trade-offs | Data flow, boundaries, data model and trade-offs documented |
| Implementation | Not reproducible | Runs with undocumented steps | Clean setup, deterministic commands and sensible structure |
| Verification | No tests | Happy-path tests only | Edge cases, failure cases and repeatable evaluation |
| Security | No threat model | Risks listed without controls | Trust boundaries, mitigations and residual risks explicit |
| Pedagogy | Copy-paste instructions | Some rationale | Explains decisions, alternatives and failure diagnosis |

## Acceptance guidance

- A new blueprint must score at least 9/14, with no zero in problem, architecture, verification or security.
- A runnable reference must score at least 11/14, include passing automated tests, and document known limitations.
- Do not mark a project `verified` solely because CI is green. Human review and reproducible setup evidence are also required.
- Reject placeholder content, copied material without attribution, exposed credentials and claims unsupported by tests.

## Reviewer checklist

- [ ] Scope and learning outcomes are clear.
- [ ] Commands work from a clean checkout.
- [ ] Tests cover invalid input and important failure paths.
- [ ] Security notes match the actual implementation.
- [ ] Dependencies and licences are documented.
- [ ] README status does not overstate verification.
- [ ] The change is focused and maintainable.
