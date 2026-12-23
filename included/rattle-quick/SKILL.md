---
name: rattle-quick
description: "Short start for writing and proving Rattle programs (.rt files with proofs/ in AnTT): file layout, contract and invariant syntax, reading open goals, the build command. Read this before the rattle skill."
---

# Rattle, the short version

Read this first for any Rattle task. Open the full `rattle` skill, its `references/` files or the `antt` skill only when an error or goal is not covered here, and then search them by heading; do not read them whole.

## Before any work

Rattle needs a checkout of its repository, a built compiler at `rattle/build/rattle` in it, `bazel` and gcc, on x86-64 Linux. If one is missing, stop and tell the user; never start the compiler build yourself. Give every `bazel` call a timeout of two minutes or more (30 minutes for the first build in a fresh checkout).

A proof that builds is machine-checked against the contracts as written. Say "machine-checked", and name any goal left open. Never get a pass by weakening a contract, adding a `requires`, or using `proved = False`, `unproved` or `axioms`.

## The four files of a crate

`BUILD.bazel`

```
load("@rattle//bazel:rules.bzl", "rattle_library")

rattle_library(name = "gauge", deps = ["@rattle//library/std"])
```

`src/lib.rt`: Rust-like code with the contract. In a clause, bound variables are written `(j : ℕ) →`, equality is `≡`, inequality is `≢`, `result` is the return value, and a slice's contents are `items.now`.

```rattle
#![targets("x86_64-linux")]

ghost { from native.List use get_elem? as item_at };

#[total]
pub fn all_below(items: &[u32], limit: u32) -> bool
    ensures yes { result ≡ true → (j : ℕ) → (v : ℕ) → item_at items.now j ≡ Some v → v < limit }
{
    let mut i = 0;
    while i < items.len() {
        if items[i] >= limit {
            return false;
        }
        i += 1;
    }
    true
}
```

`proofs/Invariants.antt`: one record per function, with an invariant and a decreasing measure for each loop. `loop-i` is the loop whose counter is `i`; `now.NAME` is a variable's value at the loop head.

```antt
from RattleGenerated.Prelude use ThisTarget
mod invariants ⦃this_target : ThisTarget⦄ where

from Rattle.gauge.crate.given use all_below-given

IMPORTS

abbrev pub all_below {𝓁} : all_below-given {𝓁, _}
all_below = record {
  loop-i = λ now. (j : ℕ) → j < now.i → (v : ℕ) → get_elem? now.items.now j ≡ Some v → v < now.limit;
  loop-i-measure = λ now. length now.items - now.i;
}
```

`proofs/Lib.antt`: the default tactic, then one answer for each goal the tactic leaves.

```antt
from RattleGenerated.Prelude use ThisTarget
mod proofs ⦃this_target : ThisTarget⦄ where

from Rattle.core.specs.Lemmas.Auto use auto
from Rattle.gauge.crate.needs use all_below-returns-clause-yes-goal

IMPORTS

pub ruleset default_tactic = (auto, append-nil, append_assoc)

pub all_below-returns-clause-yes {𝓁} : all_below-returns-clause-yes-goal {𝓁}
all_below-returns-clause-yes known _ j v found = grind (elements, known.loop-i.invariant j)
```

Where `IMPORTS` stands above, paste this block unchanged in both files:

```antt
from Prim.Native.Nat use suc, zero
from RattleGenerated.Prelude use
    Bool, Err, List, None, Ok, Option, Result, Some, [], bit_and, bit_or, bit_xor, cond, drop, eqb, false,
    inl, inr, leb, length, ltb, max, min, not, pos, refl, take, true, ℕ, ℤ, ⊤, ◌%◌, ◌&&◌, ◌*◌, ◌*ℤ◌, ◌++◌,
    ◌+◌, ◌+ℤ◌, ◌-◌, ◌-ℤ◌, ◌/◌, ◌<◌, ◌<ℤ◌, ◌>◌, ◌^◌, ◌||◌, ◌↔◌, ◌∷◌, ◌≡◌, ◌≢◌, ◌≤◌, ◌≤ℤ◌, ◌≥◌, ◌⊎◌
from Rattle.core.specs.Lemmas.Unsafe.Elements use
    at_back, at_bound, at_front, at_set, at_set_other, at_set_same, at_take, drop_next, has_some,
    swap_permutes, take_next
from native.List use
    elements, get_elem?, get_elem?-eq-get_or, get_elem?-eq-none, get_or, lengths, replicate, set
from std.List use Perm, append-nil, append_assoc, map, reverse
use std.List.Perm
from std.Path use ap, subst, sym, ◌∙◌
```

## The order of work

1. Write `src/lib.rt` with its contract, and `proofs/Lib.antt` with only the header, the imports and the `default_tactic` line.
2. Give every loop its invariant and measure in `proofs/Invariants.antt`. The invariant says what holds for the part already visited (`j < now.i`).
3. Run `bazel run //:NAME.dev` after each edit. It names each open goal, the facts the goal may use, and the text to paste. Copy names from that output; never guess one. For long output filter with `grep -E '^error|^    goal'`.
4. With no `proofs/Lib.antt`, every goal is reported as "goals that proofs/ doesn't answer". The `default_tactic` line closes most of them. What is usually left is the contract clause at the loop's exit.
5. Answer a goal that is left by name, as in the example: the arguments follow the clause's binders in order (`known`, the result equation, then each bound variable and fact), and facts are `known.STEP.FIELD` as printed, such as `known.loop-i.invariant`. Hand `grind` the invariant applied to the index it is needed at, plus `elements` for facts about items of a list.
6. If a goal is not true from the printed facts, strengthen the invariant; do not weaken the contract.
7. Done means `bazel build //:NAME` exits with 0. The `.dev` run gives no verdict.

Expect many runs, one goal at a time. If a claim cannot be proved, say which goal is open and why.

## Things that trip a first attempt

- A clause has no `∀ v, …` form: every bound variable is a binder and an arrow, `(v : ℕ) → …`.
- To speak about the value at an index, bind it: `(v : ℕ) → item_at items.now j ≡ Some v → v < limit`. An `Option` result is matched the same way: `(i : ℕ) → result ≡ Some i → …`, and `result ≡ None → …`.
- A goal is named after the function and the clause: clause `yes` of `all_below` gives `all_below-returns-clause-yes-goal`, imported from `Rattle.CRATE.crate.needs`; the invariant record's type is `FN-given` from `Rattle.CRATE.crate.given`.
- A clause checked at an early `return` usually closes by itself; the one at the loop's exit needs the invariant, because the loop test is all that is known there (`len ≤ i`).
