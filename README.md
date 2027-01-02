# Build Atlas

<p align="center">
  <strong>Don't just follow tutorials. Rebuild the systems behind real software.</strong>
</p>

<p align="center">
  <a href="https://github.com/prithishmisra23/build-atlas/actions/workflows/validate.yml"><img src="https://github.com/prithishmisra23/build-atlas/actions/workflows/validate.yml/badge.svg" alt="Validation workflow"></a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Java-17%2B-orange" alt="Java 17+">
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
| [Sliding-Window Rate Limiter](blueprints/rate-limiter/) | Algorithms, atomic writes, HTTP 429, concurrency | Intermediate | Python + Java |
| [Background Job Queue](blueprints/job-queue/) | Workers, retries, idempotency, delivery semantics | Intermediate | Runnable Python reference |
| [Document Q&A](blueprints/document-qa/) | Ingestion, chunking, lexical retrieval, citations, abstention, evaluation | Intermediate | Runnable Python reference |
| [TTL + LRU Cache](blueprints/ttl-cache/) | Expiration, eviction and thread safety | Beginner | Python + Java |
| [Circuit Breaker](blueprints/circuit-breaker/) | Resilience state machine and recovery probe | Intermediate | Python + Java |
| [Webhook Verifier](blueprints/webhook-verifier/) | HMAC, constant-time comparison and timestamp checks | Intermediate | Runnable Python reference |
| [JSONL Log Analyzer](blueprints/log-analyzer/) | Structured logs and latency summaries | Beginner | Runnable Python reference |
| [Retry Policy](blueprints/retry-policy/) | Bounded exponential backoff and retry predicates | Beginner | Runnable Python reference |
| [Configuration Loader](blueprints/config-loader/) | Defaults, environment precedence and validation | Beginner | Runnable Python reference |
| [Idempotency Key Store](blueprints/idempotency-store/) | Duplicate request prevention, leases, replay and concurrency | Intermediate | Runnable Python reference |

Build Atlas currently contains **11 runnable Python reference projects and 3 Java reference ports**. The Java ports cover the rate limiter, TTL + LRU cache and circuit breaker. They use only the JDK and include deterministic executable tests. The Document Q&A implementation is deliberately dependency-free and extractive: it demonstrates retrieval and grounding without claiming to be a generative LLM product.

Every blueprint includes a practical engineering specification and verification guidance. Runnable implementations include local tests and documented limitations. Browse the [generated catalogue](catalogue/README.md) for difficulty, estimated effort and topics, and the [runnable examples index](examples/README.md) for commands.

## Try it in 60 seconds

You need Python 3.10+ for the catalogue and Python references.

```sh
git clone https://github.com/prithishmisra23/build-atlas.git
cd build-atlas
python -m atlas.cli list blueprints
python -m atlas.cli validate blueprints
```

Run the URL shortener:

```sh
cd examples/url-shortener
python app.py
```

Run the idempotency-key store (useful for payment, checkout and order APIs):

```sh
cd examples/idempotency-store
python -m unittest -v
```

Run Document Q&A:

```sh
cd examples/document-qa
python app.py ask "What should a system do when evidence is missing?"
python app.py evaluate
python -m unittest -v
```

Run a Java reference (Java 17+):

```sh
cd examples-java/rate-limiter
javac -d out src/main/java/RateLimiter.java src/test/java/RateLimiterTest.java
java -cp out RateLimiterTest
```

Each example has its own README and threat-model or limitations notes. These are learning references. Do not expose them publicly without adding appropriate authentication, abuse controls, TLS, monitoring and operational safeguards.

## How a Build Atlas project works

Every blueprint follows the same structure:

| File | What it answers |
|---|---|
| blueprint.yaml | What is this project, and what does it require? |
| problem.md | Who has the problem, and why does it matter? |
| product-spec.md | What exactly should be built? |
| architecture.md | How should the system work? |
| implementation.md | What order should you build it in? |
| verification.md | How do you know it works? |
| failure-lab.md | What breaks, and how do you debug it? |
| extensions.md | How can you take it further? |
| ship-checklist.md | What must be checked before shipping? |

## Build your own blueprint

Use the template in templates/blueprint-template/ and follow the [Blueprint Standard](docs/BLUEPRINT_STANDARD.md).

```sh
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
- Implement a reference project in another language.
- Document a real failure mode and how to reproduce it.

Read [CONTRIBUTING.md](CONTRIBUTING.md) and browse [FIRST_ISSUES.md](FIRST_ISSUES.md).

If this helps you build better software, **star the repository** so other developers can discover it. If you build something from a blueprint, open an issue or pull request and share what you learned.

## Quality and security

- [Quality bar](docs/QUALITY_BAR.md)
- [Verification levels](docs/VERIFICATION_LEVELS.md)
- [Security model](docs/SECURITY_MODEL.md)
- [Security reporting policy](SECURITY.md)
- [Blueprint review rubric](docs/REVIEW_RUBRIC.md)
- [Contributor checklist](docs/CONTRIBUTOR_CHECKLIST.md)
- [Project self-assessment](docs/SELF_ASSESSMENT.md)

A documented blueprint is not automatically a verified implementation. Build Atlas distinguishes structural validation, passing tests, reproducible setup and maintainer review. Check the stated verification level before relying on a project.

## Documentation website

A searchable, dependency-free project catalogue is available in [docs-site/](docs-site/). Preview it locally with `python -m http.server 8080 --directory docs-site`. To publish it, set the repository's Pages source to **GitHub Actions** once, then manually run the Deploy Build Atlas docs workflow; see the [deployment guide](docs-site/DEPLOYMENT.md).

## Benchmarks and integration tests

Cross-connection HTTP/SQLite and multi-worker queue integration tests run in CI. Reproducible microbenchmark harnesses report throughput and p50/p95/p99 latency; see [benchmarks/](benchmarks/README.md). Treat results as machine-specific diagnostics, not production capacity claims.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for planned work.

## Licence

Original repository content is licensed under the [MIT License](LICENSE). Third-party code, assets, datasets and trademarks remain under their respective licences.
