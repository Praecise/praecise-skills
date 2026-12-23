---
name: praecise-engine
description: "Use when serving or running models with Praecise Engine, or working in its Rust code: a Cargo.toml depends on praecise-runtime, praecise-hardware, praecise-host, praecise-remote or another praecise- crate, or the person asks to run, serve or tune a model with Praecise Engine."
---

# Praecise Engine

A serving engine for language models and other model families, in Rust. It drives several backends through one trait, under one memory budget. It serves models; agents are built with Praecise Harness, and neither needs the other.

## Before changing anything

- Read the project's `Cargo.toml` for which `praecise-` crates and features are on. `praecise-runtime` has no backend by default, so a program that finds no backend usually has no feature turned on.
- Run `praecise-hw` to see the accelerators of this machine and what the build can use. Do not assume a GPU.
- Pages, as Markdown: https://engine.praecise.com/llms.txt. Read `selecting-a-backend` before naming a backend and `any-vendors-silicon` before claiming a device works.

## Which crate

| Crate | For |
|---|---|
| `praecise-runtime` | the inference API every backend sits behind |
| `praecise-hardware` | what accelerators a machine has, and `praecise-hw` |
| `praecise-host` | several engines as supervised, confined processes; `praecise-job` |
| `praecise-remote` | an inference service on another machine; opt-in |
| `praecise-onnx` | speech, detection and other ONNX families |
| `praecise-diffusion` | image, video, audio and 3D generation |
| `praecise-perception` | objects tracked through a video; `praecise-track` |

Depend on the one crate you need.

## Rules

- **Memory first.** Weights, context and working space all come out of one budget. Work out the size before loading, and give an explicit budget where the command takes one (`--budget-gib`).
- **Ask what a backend can do.** The runtime reports it for each backend. Do not write a fallback that quietly runs on something slower: say what is missing.
- **Measure speed, don't predict it.** Reading one stream's answer is limited by memory bandwidth, so a larger draft or batch may change nothing. Compare before and after on the same machine and prompt, and report both numbers.
- **Model files** come from the source the project names. Check the licence before adding a model or a draft model.
- Tests marked ignored need hardware or model files. An ignored test is not a pass; say which ones did not run.

## Finish

Build with the features the program ships with, run the tests that can run here, and load one model if one is present. Report the machine, the backend and the numbers you measured.
