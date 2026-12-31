# Build Atlas

**A verified, open-source library of things worth building.**

Build Atlas turns software projects into reproducible engineering blueprints. Each blueprint explains the problem, product requirements, architecture, implementation path, tests, failure exercises, extension challenges, and shipping checklist.

> Learn by rebuilding real systems. Verify what you build. Improve it beyond the reference.

## Why Build Atlas?

The internet has plenty of project lists, tutorials, starter kits, and architecture diagrams. Build Atlas connects them into one reviewable unit: a **Build Blueprint**.

A blueprint is not complete because its prose looks good. It must include machine-readable metadata, reproducible setup instructions, acceptance criteria, and a verification path.

## What every blueprint contains

| Section | Purpose |
|---|---|
| problem.md | User, problem, constraints, success metric |
| product-spec.md | Scope, user stories, acceptance criteria |
| architecture.md | Components, data flow, trade-offs, diagram |
| implementation.md | Milestones and implementation sequence |
| verification.md | Tests, expected outputs, manual checks |
| failure-lab.md | Safe failure injection and debugging exercises |
| extensions.md | Progressive challenges beyond the baseline |
| ship-checklist.md | Security, operations, deployment readiness |
| blueprint.yaml | Machine-readable metadata and requirements |

## Start here

1. Choose a blueprint from blueprints/.
2. Read problem.md and product-spec.md before opening code.
3. Draw the architecture yourself.
4. Implement milestones in order.
5. Run verification steps.
6. Complete a failure-lab exercise.
7. Add one extension that solves a real limitation.
8. Document what you changed and why.

## Starter blueprints

| Blueprint | Main concepts | Difficulty |
|---|---|---|
| URL Shortener | HTTP, relational modelling, caching, redirects | Beginner |
| Background Job Queue | Workers, retries, idempotency, observability | Intermediate |
| Document Q&A / RAG | Ingestion, chunking, retrieval, evaluation | Intermediate |

These are educational reference specifications, not claims of production readiness.

## Quality bar

- **Runnable:** setup commands and prerequisites are explicit.
- **Verifiable:** acceptance criteria map to tests or observable checks.
- **Honest:** limitations, costs, and security considerations are documented.
- **Original:** cite upstream projects and respect their licences.
- **Maintainable:** small scope, clear ownership, reviewable changes.

## Roadmap

See ROADMAP.md for the progression from a curated catalogue to executable, continuously verified blueprints.

## Contribute

See CONTRIBUTING.md. Good first contributions include fixing an unclear step, adding a missing test, documenting a trade-off, translating a blueprint, or proposing a new project with a narrow scope.

## Licence

MIT for original repository content. Third-party code, assets, datasets, and trademarks remain under their respective licences. See LICENSE.


## Atlas CLI

The repository includes a small Python CLI for creating and inspecting blueprint scaffolds. It requires Python 3.10+ and has no runtime dependencies.

Run from the repository root:

```bash
python -m atlas.cli list blueprints
python -m atlas.cli validate blueprints
python -m atlas.cli init my-new-project
python -m unittest discover -s tests -v
```

The validator checks required files and basic metadata shape. It is a structural check, not proof that an implementation works.

## Runnable reference implementation

The first executable example is [examples/url-shortener](examples/url-shortener/). It uses Python's standard library and SQLite.

```bash
cd examples/url-shortener
python app.py
python -m unittest -v
```

This example is educational and explicitly not production-ready. Read its security notes before exposing it to a network.

## Standards and quality

- [Build Blueprint Standard](docs/BLUEPRINT_STANDARD.md)
- [Quality Bar](docs/QUALITY_BAR.md)
- [Security Policy](SECURITY.md)
- [Contributing](CONTRIBUTING.md)


## Learning tracks

Use [TRACKS.md](TRACKS.md) to follow product engineering, backend/distributed systems, applied AI, or systems foundations. Start with [FIRST_ISSUES.md](FIRST_ISSUES.md) if you want to contribute.

## Verification levels

Read [docs/VERIFICATION_LEVELS.md](docs/VERIFICATION_LEVELS.md) before interpreting a badge or status. Structural checks, passing tests, reproducible setup, and maintainer review are different levels of evidence.
