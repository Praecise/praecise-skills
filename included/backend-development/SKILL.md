---
name: backend-development
description: "Use when building or changing a server, API, worker, queue, webhook, scheduled job or integration in any language: designing endpoints, handling failure, sign-in and permissions, background work, logging, or preparing a service for production."
---

# Back-end development

## Before writing

Read how the service starts, one endpoint from request to storage, and its tests. Match its layers, error type and naming. Look for an existing helper before writing one.

## The contract

- Decide the request, the response and **every failure** before the code. One error shape for the whole service: a stable code for programs, a sentence for people.
- Use status codes for what they mean: 400 malformed, 401 not signed in, 403 not allowed, 404 not there (or not theirs), 409 conflicts with what exists, 422 understood but refused, 429 too many, 5xx ours.
- Lists have a limit from the first day, and pages by cursor. Dates are UTC in ISO 8601. Money is a whole number of the smallest unit with its currency.
- Add fields; do not change or remove one that someone reads.

## Expect failure

- Every call out has a timeout. Retry only what is safe to repeat, with growing, random waits and an end. A retry inside a retry multiplies.
- Anything that creates, charges or sends takes an idempotency key, kept with the result.
- Never hold a database transaction open across a network call. To change data **and** tell another system, write the message in the same transaction and send it from there.
- Queues deliver more than once and out of order. A job can stop half way: make each step safe to run again, and give failed jobs a place where someone will see them.
- Limit what one caller can take: body size, rate, concurrency, time.

## Permissions and secrets

Check access to the **record**, not only the role, and close to the data. Refuse by default. Verify a webhook's signature on the raw body, and its time, before reading it. Secrets come from the environment or a secret store and never reach a log, an error, a URL or a repository. Never build SQL, shell or paths by joining strings.

## Running it

- Logs are structured, carry a request id, and hold no personal data or secrets. Count requests, errors and duration.
- One endpoint says the process is alive; another says it can serve.
- On stop: refuse new work, finish what is running, then exit.
- Settings are read once at start, and a missing one stops the start with its name.

## Finish

Test the refusals as well as the success: wrong owner, malformed, repeated, slow dependency. Run it and call it for real once. Say what happens if it is deployed halfway through: old and new versions run together.
