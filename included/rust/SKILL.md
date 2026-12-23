---
name: rust
description: "Use when writing, changing, building, testing or debugging Rust code: a Cargo.toml or .rs file is involved, cargo is run, or a compiler, borrow-checker, clippy or test failure needs fixing."
---

# Rust

## Before changing code

- Read `Cargo.toml` (and the workspace root's, if there is one) first: edition, features, lints, and which crates exist. Use the dependencies already there before adding one.
- Find how the project checks itself: a `justfile`, `Makefile`, CI workflow or `rust-toolchain.toml`. Use its commands and its toolchain; do not switch channel or edition.
- Match the code around your change: its error type, module layout, naming and test style.

## The check loop

Run these in order and fix what each reports before going on. In a workspace, scope to the crate you changed with `-p <crate>`; run the whole workspace once at the end.

1. `cargo check -p <crate> --all-targets` — fastest signal. Fix the first error first; later ones often follow from it.
2. `cargo test -p <crate> <name>` — the tests that cover your change, then the crate's whole suite.
3. `cargo clippy -p <crate> --all-targets -- -D warnings` if the project uses clippy.
4. `cargo fmt` (or `cargo fmt -- --check` to see what would change) only on files you touched.

Give every cargo command a generous timeout: a cold build can take many minutes. Never run two cargo commands on one target directory at once; the second only waits on the lock.

## Reading compiler errors

- Read the whole message, including the `help:` and `note:` lines; the fix is usually stated there. `rustc --explain E0xxx` gives the long form.
- Borrow errors (E0382, E0499, E0502, E0505, E0597): look at which value is moved or borrowed and for how long. Prefer narrowing the borrow's scope, borrowing instead of moving, or restructuring so one owner is clear. Reach for `.clone()` only when a second owned copy is really wanted, and for `Rc`/`Arc` only when ownership is really shared.
- Lifetime errors: first ask whether the function can return an owned value. Add lifetime names only when a reference in the output truly comes from an input.
- Trait errors (E0277): read which bound is missing on which type; add the bound to the generic, derive the trait, or convert the value. Do not paper over it with `as` casts or `unsafe`.
- A type mismatch between `Option`/`Result` layers is fixed with `?`, `map`, `ok_or`, `and_then`, not by unwrapping.

## Writing the code

- Errors: return `Result` and use `?`. No `unwrap()`, `expect()` or `panic!` on a path that input can reach; they are fine in tests and for invariants the code itself guarantees, with a message that says why.
- Follow the project's error style: `thiserror` enums in libraries, `anyhow` with `.context(...)` in binaries, if that is what it uses.
- Take `&str`, `&[T]` and `&Path` in parameters; return owned `String`, `Vec<T>`, `PathBuf`.
- Prefer iterators and `match` over index loops and chains of `if let`. Make a `match` exhaustive instead of adding a `_ =>` arm that hides new variants.
- No `unsafe` unless the task needs it. If it does, keep the block small and state the invariant it relies on in a `// SAFETY:` comment.
- Do not silence a warning with `#[allow(...)]` to get past a check; fix the cause.
- Async: never hold a `std::sync::Mutex` guard across an `.await`, and never block the runtime (file I/O, `std::thread::sleep`, heavy CPU work) on an async task; use the runtime's async I/O or `spawn_blocking`.
- Integer conversions: use `try_from` / `try_into` where a value may not fit; `as` truncates silently.

## Tests

- Unit tests go in a `#[cfg(test)] mod tests` beside the code, or wherever the project already puts them; integration tests in `tests/`.
- Test behaviour through the public function, including the error cases. Name each test for what it shows.
- A failing test is information: read its output and the assertion before changing the test. Change a test only when the behaviour it checks is meant to change.
- `cargo test -- --nocapture` shows printed output; `cargo test <name> -- --exact` runs one test.

## Dependencies

- Add with `cargo add <crate>` (with `--features` as needed) so the manifest and lock file stay consistent. In a workspace that uses `[workspace.dependencies]`, add it there and refer to it with `workspace = true`.
- Check the crate exists and what its current API is before writing code against it; do not write calls from memory of an older version. `cargo doc -p <crate> --no-deps` or the crate's source under `~/.cargo/registry` are the reference.
- If the project builds with `--locked`, commit the updated `Cargo.lock` with the change.

## Finishing

Say which commands you ran and what each reported. If a check could not be run, or still fails, say so with the output; do not report the work as passing.
