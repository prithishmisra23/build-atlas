# Failure lab

Use a disposable local database only.

1. Start the server with a limit of 2 and a 30-second window.
2. Send three requests with the same key and record the status codes.
3. Send requests with a second key and verify its quota is independent.
4. Stop the process and restart it using the same database; observe that prior events remain.
5. Copy the database and deliberately interrupt a test process during load. Check SQLite integrity on the disposable copy.

## Questions
- What happens when the database is locked?
- How does the system behave if the host clock moves backwards?
- Why is trusting an arbitrary client-supplied key unsafe?
- What changes when multiple application instances need one shared quota?
