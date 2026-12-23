# Praecise skills

Skills for [Praecise Code](https://code.praecise.com), the coding agent you can audit. A skill is a folder with a `SKILL.md`: how to do one kind of work, read by the agent when it applies.

- **`included/`** comes with Praecise Code and is kept up to date for everyone.
- **`library/`** is for a person to choose from and add.

Skills use the open Agent Skills layout, so other agents can use them too.

## Read a skill before you add it

A skill is instructions an agent will follow, and it can carry scripts. Every change here is reviewed before it is merged. `index.json` holds each skill with its SHA-256.

## Write one

1. Make `library/<name>/SKILL.md`, starting with exactly:

   ```
   ---
   name: <name>
   description: "Use when …"
   ---
   ```

   The description decides when the agent reads it, so say what the work looks like, not how good the skill is.
2. Keep to what an able engineer would get wrong without it. Prefer telling the agent how to find the current answer over facts that go out of date.
3. Say how to check that the work is right.
4. Run `python3 tools/index.py`, commit what it writes, and open a pull request.

A skill must not ask for passwords or keys, send data anywhere the person did not ask for, turn off a safety check, or hide what it does.

## Licence

Apache 2.0. See [LICENSE](LICENSE).
