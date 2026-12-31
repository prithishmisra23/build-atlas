# Contributing to Build Atlas

Thanks for helping make engineering knowledge more reproducible.

## Before opening a pull request
- Search existing blueprints and issues to avoid duplication.
- Keep the initial scope small enough to verify.
- Cite external references and identify adapted material.
- Check licences for code, diagrams, datasets, and assets.
- Never include secrets, credentials, or private user data.

## Adding a blueprint
1. Copy templates/blueprint-template/ into blueprints/<slug>/.
2. Use lowercase kebab-case for the slug.
3. Complete every required document.
4. Update blueprint.yaml using schema/blueprint.schema.json.
5. Include explicit prerequisites and tested environment versions.
6. Provide commands and expected outcomes for verification.
7. Include safe failure exercises with recovery steps.
8. Run python scripts/validate_blueprints.py.
9. Open a pull request describing what was tested and what remains unverified.

## Review criteria
- Is the problem real and clearly scoped?
- Can a learner identify the minimum viable outcome?
- Are architecture decisions and alternatives explained?
- Are setup and verification instructions reproducible?
- Are failure exercises safe and reversible?
- Are security, privacy, cost, and operational limitations visible?
- Is the content original or properly attributed?

A merged contribution is not an endorsement that a blueprint is production-ready.
