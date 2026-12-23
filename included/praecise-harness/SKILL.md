---
name: praecise-harness
description: "Use when building, changing, running or testing an AI agent or agent app with Praecise Harness: the project has @praecise/harness, a praecise.config.ts, or agents/, workflows/, functions/, memory/, tools/, stores/, evals/ folders, or the person asks to build an agent with Praecise."
---

# Praecise Harness

The framework for AI agents. A folder is an app: a file's name is its name, so `agents/support.ts` is the agent `support`, served at `/support`. There is nothing to register.

## Before changing anything

- Read `package.json` for the installed `@praecise/harness` version, then `praecise.config.ts`, then the one folder you will change. Node 22 or newer.
- Follow what the app already does. Do not add a folder, store or tool the task does not need.
- For an option you are not certain of, read its page instead of guessing: https://harness.praecise.com/llms.txt lists every page as Markdown.

## The folder

| Path | Holds |
|---|---|
| `agents/` | one file per agent; only `role` is required |
| `workflows/` | one file per workflow; steps run in order and can wait for a person |
| `functions/` | your own code an agent may call |
| `memory/` | `.md` and `.txt` every agent can answer from |
| `tools/` | MCP services, one file each |
| `skills/` | how to do a kind of work, read when it applies |
| `stores/` | somewhere to keep things |
| `evals/` | what a right answer looks like |
| `guard.ts`, `hooks.ts` | which tool calls are made; what happens after one |

```ts
// agents/support.ts
import { agent } from "@praecise/harness";

export default agent({ role: "Customer support for Acme.", tools: ["refund"] });
```

```ts
// functions/refund.ts
import { fn } from "@praecise/harness";

export default fn({
  description: "Refund an order.",
  input: { id: "the order id" },
  effect: "write",
  run: async ({ id }) => ({ id, refunded: true }),
});
```

Say `effect: "read"` only for a function that changes nothing.

## Commands

- `npx @praecise/harness init my-app`: a new app
- `npx praecise dev`: run it, with a chat page, REST and an MCP endpoint
- `npx praecise list`: what the app contains; run it after a change to see that your file was found
- `npm run typecheck`: `dev` and `run` erase types and do not check them, so a type error shows only here

## Models and keys

Keys go in `.env`, never in code or a commit. Models are described in `praecise.config.ts` under `models`, each with a `url`, a `credential` naming the environment variable, and `fast`, `balanced` and `best`. A declared endpoint is used before Praecise Cloud. Never write a model id you have not seen in the app or in the endpoint's own list.

## Test without a model

```ts
import { scriptedModel } from "@praecise/harness/testing";
const model = scriptedModel([{ tool: { name: "lookup", args: { order: "9" } } }, "It shipped."]);
```

Pass `model.models` as `config.models`, then check the answer and `model.requests`. Use this for the wiring. Use `evals/` for whether answers are right.

## Finish

Run the type check and the tests, start the app once, and ask the agent one real question. Say what you ran and what it answered.
