# Build Atlas

<p align="center">
  <strong>Don't just follow tutorials. Rebuild the systems behind real software.</strong>
</p>

<p align="center">
  <a href="https://github.com/prithishmisra23/build-atlas/actions/workflows/validate.yml"><img src="https://github.com/prithishmisra23/build-atlas/actions/workflows/validate.yml/badge.svg" alt="Validation workflow"></a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/contributions-welcome-brightgreen" alt="Contributions welcome">
</p>

**Build Atlas is an open-source, verification-first catalogue of software projects.** Each project is broken into a practical engineering blueprint: what to build, why it matters, how the system fits together, how to test it, how it fails, and what to improve next.

It is designed for developers who want to move beyond copy-paste projects and understand how real systems are engineered.

> **One project. One blueprint. A clear path from idea to a working, tested implementation.**

## Why this is different

Most project lists stop at an idea. Tutorials often hide the engineering decisions. Build Atlas makes those decisions explicit.

- **Product thinking:** users, constraints, scope, user stories and acceptance criteria.
- **System design:** components, data models, data flow and trade-offs.
- **Build sequence:** milestones that can be implemented incrementally.
- **Verification:** tests and observable acceptance checks.
- **Failure engineering:** safe exercises for debugging and resilience.
- **Next-level challenges:** extensions that turn a basic clone into a stronger system.

## Explore the blueprints

| Project | What you'll learn | Level | Status |
|---|---|---:|---|
| [URL Shortener](blueprints/url-shortener/) | HTTP, SQL, redirects, input validation | Beginner | Runnable reference |
| [Background Job Queue](blueprints/job-queue/) | Workers, retries, idempotency, delivery semantics | Intermediate | Blueprint |
| [Document Q&A / RAG](blueprints/document-qa/) | Ingestion, chunking, retrieval, evaluation | Intermediate | Blueprint |

The URL shortener includes a runnable Python + SQLite implementation, tests, Docker setup, architecture notes and a threat model. The other projects currently provide structured build specifications; they are not represented as completed implementations.

## Try it in 60 seconds

You need Python 3.10+.

```bash
git clone https://github.com/prithishmisra23/build-atlas.git
cd build-atlas

# Browse the catalogue
python -m atlas.cli list blueprints

# Check blueprint structure
python -m atlas.cli validate blueprints

# Run the URL shortener example
cd examples/url-shortener
python app.py
```

In another terminal:

```bash
curl -X POST http://127.0.0.1:8000/api/links \
  -H "Content-Type: application/json" \
  -d '{"url":"https://example.com"}'
```

Run the tests:

```bash
python -m unittest discover -s tests -v
```

The example is for local learning. Do not expose it publicly without adding authentication, rate limiting, abuse controls, TLS, monitoring and operational safeguards. See its [security notes](examples/url-shortener/SECURITY-NOTES.md).

## How a Build Atlas project works

Every blueprint follows the same structure:

| File | What it answers |
|---|---|
| `blueprint.yaml` | What is this project, and what does it require? |
| `problem.md` | Who has the problem, and why does it matter? |
| `product-spec.md` | What exactly should be built? |
| `architecture.md` | How should the system work? |
| `implementation.md` | What order should you build it in? |
| `verification.md` | How do you know it works? |
| `failure-lab.md` | What breaks, and how do you debug it? |
| `extensions.md` | How can you take it further? |
| `ship-checklist.md` | What must be checked before shipping? |

## Build your own blueprint

Use the template in `templates/blueprint-template/` and follow the [Blueprint Standard](docs/BLUEPRINT_STANDARD.md).

```bash
python -m atlas.cli init my-project
```

## Learning tracks

Choose a direction in [TRACKS.md](TRACKS.md):

- Product and full-stack engineering
- Backend and distributed systems
- Applied AI and retrieval systems
- Computer science and systems foundations

## Contribute

Build Atlas should grow through useful, reviewed contributions—not filler project counts.

Good first contributions:
- Add a missing test or edge case.
- Improve an architecture explanation.
- Add a new blueprint with verifiable acceptance criteria.
- Implement a reference project.
- Document a real failure mode and how to reproduce it.

Read [CONTRIBUTING.md](CONTRIBUTING.md) and browse [FIRST_ISSUES.md](FIRST_ISSUES.md).

If this helps you build better software, **star the repository** so other developers can discover it. If you build something from a blueprint, open an issue or pull request and share what you learned.

## Quality and security

- [Quality bar](docs/QUALITY_BAR.md)
- [Verification levels](docs/VERIFICATION_LEVELS.md)
- [Security model](docs/SECURITY_MODEL.md)
- [Security reporting policy](SECURITY.md)

A documented blueprint is not automatically a verified implementation. Build Atlas distinguishes structural validation, passing tests, reproducible setup and maintainer review. Check the stated verification level before relying on a project.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for planned work. The direction is a larger catalogue of executable, continuously verified engineering projects.

## Licence

Original repository content is licensed under the [MIT License](LICENSE). Third-party code, assets, datasets and trademarks remain under their respective licences.
