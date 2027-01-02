# Problem

A client sends a request to create an order. The server commits the order, but the response is lost. The client cannot distinguish “the server did nothing” from “the server succeeded and the response disappeared”, so it retries. Without an idempotency contract, the retry may create a duplicate order or charge.

## Users

Backend engineers building payment, checkout, booking, order and webhook APIs.

## Constraints

The reference uses SQLite and the Python standard library. It must make key ownership, replay behaviour and failure boundaries explicit.

## Success metric

A repeated request with the same key and request fingerprint returns the original response without re-running the operation.
