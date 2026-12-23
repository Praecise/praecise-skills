---
name: database-design
description: "Use when designing or changing how data is stored: tables, keys, constraints, indexes, migrations, slow queries, transactions, multi-tenant separation, or choosing between relational, document, key-value, search and vector storage."
---

# Database design

## Choose

Use the database the project has. For a new one, PostgreSQL is the default: it covers relations, JSON, full-text and, with an extension, vectors. Add another kind only for a need you can state in numbers, because each one is another thing to back up, secure and keep in step.

## Model

- Write the questions the product will ask, and how often, before the tables.
- One fact in one place. Copy it only for a measured reason, and say what keeps the copies equal.
- Let the database hold the rules: `not null`, foreign keys with a chosen `on delete`, `unique` (including per tenant), `check`. A rule only in code is broken by the next program that writes.
- Types that cannot hold nonsense: `timestamptz`, `numeric` or whole minor units for money, a real `uuid`, `jsonb` only for what you never filter by.
- Ids that are shown to people are not guessable and do not count your customers.
- Decide what deletion means: gone, hidden, or kept for a set time. Personal data needs a way to be removed.
- With several tenants, the tenant is in every key and every query. Prefer row-level security beneath the application's own check, and test it as another tenant.

## Index

Index for the queries you wrote down: equality columns first, then the range or the sort. Index foreign keys you join or delete by. Every index slows writes, so remove the unused. Judge with `explain (analyze, buffers)` on realistic amounts of data; a plan on ten rows says nothing.

Common causes of slowness, in order: a query per row, a missing index, a function around the column, a leading wildcard, `offset` deep into a list, a count of everything.

## Change it without stopping

Old and new code run at the same time, so a change takes steps:

1. Add the new column or table, empty and optional.
2. Write both. Fill old rows in small batches.
3. Read the new one. Check that the two agree.
4. Stop writing the old. Remove it in a later release.

Set `lock_timeout` before any change to a table. In PostgreSQL, build indexes `concurrently`, add constraints `not valid` and validate them after. Never edit a migration that has run. Know how to go back before you go forward, and take a backup you have restored at least once.

## Transactions

Keep them short. Read-then-write needs protection: a constraint, `for update`, or a version checked in the `where`. Take locks in one order. Expect a serialization failure and run the whole transaction again.

## Finish

Run the migration on a copy, forwards and back. Try the constraint with a row that should be refused. Give the plan and the time for the main queries. Never run a change, or a delete without its `where` checked by a `select`, on production unless the person asked for exactly that.
