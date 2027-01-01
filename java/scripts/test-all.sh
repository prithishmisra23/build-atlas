#!/usr/bin/env sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
BUILD="$ROOT/.build"
rm -rf "$BUILD"
mkdir -p "$BUILD"
for project in rate-limiter retry-policy circuit-breaker; do
  OUT="$BUILD/$project"
  mkdir -p "$OUT"
  find "$ROOT/$project" -name '*.java' -print > "$BUILD/$project.sources"
  javac --release 21 -d "$OUT" @"$BUILD/$project.sources"
done
java -cp "$BUILD/rate-limiter" atlas.ratelimiter.RateLimiterTest
java -cp "$BUILD/retry-policy" atlas.retrypolicy.RetryPolicyTest
java -cp "$BUILD/circuit-breaker" atlas.circuitbreaker.CircuitBreakerTest
