---
name: web-development
description: "Use when building or changing a web application across front end and server: routing, data loading, forms, sign-in, APIs, caching, deployment settings, performance or end-to-end tests, in Next.js, React, Vue, Svelte, Astro, Node or similar."
---

# Web development

## Before writing

- Read `package.json`, the lock file, the framework's config and one finished feature. Use the package manager the lock file belongs to, and the patterns already there.
- Frameworks change faster than memory. Check the **installed** version, then its own docs or the types in `node_modules`, before using an API you have not seen in this project.
- Find how it is run, checked and tested, and run those once before you change anything, so you know what was already broken.

## Where work belongs

- Render on the server what does not need the browser. Send JavaScript only for what the person interacts with.
- Load data next to where it is used, in parallel. A request that waits for another it does not depend on is a defect.
- Put state in the address when a person could want to share it or come back to it. Keep the rest as local as it can be. Do not copy server data into client state.
- The server decides. Checks in the browser help the person; the same checks on the server protect the product.

## Every endpoint and action

1. Who is asking? Check sign-in on the server.
2. May they do this **to this record**? Check it in the query (`where id = ? and owner = ?`), not only the route.
3. Is the input the right shape and size? Parse it with a schema and refuse what is extra.
4. What if it is sent twice? Make it harmless, or take an idempotency key.
5. What may leave? Choose the fields to return; never return the row.

Secrets stay on the server: in most frameworks a public prefix such as `NEXT_PUBLIC_` or `VITE_` puts a value in every visitor's browser. Escape by default and treat raw HTML as an exception to justify. Cookies for sign-in are `HttpOnly`, `Secure` and `SameSite`. A URL a user gives the server to fetch can point inside your network: allow only what you mean to.

## Forms and errors

Works without a page reload and shows it is working. Keeps what was typed when it fails. Says what is wrong beside the field. Cannot be sent twice by pressing twice.

## Fast

Aim, at the 75th percentile on phones: main content in 2.5 s, response to a press within 200 ms, layout shift under 0.1. Measure first, then fix the largest: usually images without sizes, too much JavaScript, fonts, or requests in a row. Say the numbers before and after.

## Finish

Type check, lint, tests and a production build; the dev server hides errors that the build finds. Then use the feature in a browser, signed in and signed out, and read the console and the server's log. Add a test that would have failed before your change.
