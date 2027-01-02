# Roadmap

## Foundation
- [x] Define the Build Blueprint format and templates.
- [x] Add structural catalogue validation and a CLI.
- [x] Add contribution, governance and security guidance.
- [x] Add CI for catalogue, CLI and reference-example tests.
- [x] Add automated secret scanning workflow.

## Runnable engineering projects
- [x] Publish eleven full blueprints with runnable references: URL shortener, rate limiter, job queue, Document Q&A, TTL/LRU cache, circuit breaker, webhook verifier, log analyzer, retry policy, configuration loader and idempotency key store.
- [x] Add architecture diagrams to all eleven blueprints.
- [x] Add tests and threat-model notes for all eleven Python runnable references.
- [x] Add Java 17+ reference ports for the sliding-window rate limiter, TTL/LRU cache and circuit breaker.
- [x] Add deterministic Java tests and CI execution for the three Java ports.
- [ ] Add Java ports for the durable job queue and URL shortener.
- [ ] Add a semantic/hybrid retrieval variant with a separately measured evaluation baseline.
- [x] Add integration-level tests across HTTP/SQLite and multi-worker queue boundaries.
- [x] Add reproducible microbenchmark harnesses with workload, runtime, platform and latency percentiles.

## Learning workflow
- [x] Publish product engineering, backend, AI and systems tracks.
- [x] Add prerequisite graph and indicative effort estimates.
- [x] Add self-assessment rubric.
- [ ] Add architecture decision record examples.
- [x] Add reproducible failure labs to all ten blueprints.

## Community quality
- [x] Add blueprint proposal and pull request templates.
- [x] Add a review rubric and contributor checklist.
- [ ] Add translations with review ownership.
- [ ] Publish contribution analytics transparently.

## Tooling
- [x] Add CLI to initialise and validate blueprints.
- [x] Generate JSON and Markdown catalogues from metadata.
- [x] Add CI coverage for all eleven Python runnable references.
- [x] Add CI coverage for three Java reference ports.
- [ ] Publish verification reports from CI.
- [x] Build a searchable static documentation site and GitHub Pages deployment workflow (requires one-time Pages source configuration).
- [ ] Explore sandboxed, opt-in execution of contributed examples.

## Non-goals
- Becoming another generic list of project ideas.
- Ranking contributors by raw commit count.
- Running untrusted code without isolation.
- Claiming that a passing tutorial check proves production readiness.
