# tokenq

`tokenq` is an early idea for a token-aware task queue for LLM work.

The goal is simple: make it easier to queue up AI tasks, break large requests into smaller pieces, and decide which work should run locally, which work needs a stronger model, and which work should use both.

## Why

Working with LLMs gets messy fast. A task might hit a token limit, need more context than one prompt can hold, or feel too expensive to run through a premium model from start to finish.

`tokenq` treats that work like a queue instead of a one-off prompt.

The rough shape:

- add tasks, questions, research requests, or coding work to a queue
- split large prompts into smaller chunks when needed
- run cheap or repetitive work on a local model
- send harder reasoning, verification, or final output to a stronger model
- keep the intermediate notes and outputs in one place

## Modes

### Local

Run the task through a local model, probably through Ollama.

This should be useful for drafts, summaries, classification, context compression, and other background work where perfect judgment is not required.

### Premium

Run the task through a stronger hosted model or coding agent.

This is the better fit for implementation, debugging, verification, final analysis, or anything where the cost of being wrong is higher.

### Hybrid

Use both.

A local model can do the first pass, gather context, or reduce a pile of text. A stronger model can then make the harder calls.

```text
local model -> summarize the repo
premium model -> inspect the summary, verify the risky parts, and produce the final answer
```

Another possible flow:

```text
search -> collect sources
local model -> filter and compress
premium model -> reason over the result
```

## Working principle

Local models are good for volume.

Premium models are better for judgment.

`tokenq` is meant to make the handoff less manual.

## Possible CLI

The package is set up with a PyPA-style `src/` layout, so it can grow into a normal Python package and eventually be published to PyPI.

```bash
tokenq add "Review this repo and find risks"
tokenq add "Research auth options for a .NET API" --mode hybrid
tokenq list
tokenq run --mode local
tokenq run --mode premium
tokenq run --mode hybrid
tokenq status
```

For local development:

```bash
python -m pip install -e .
tokenq --version
python -m tokenq
```

## Development workflow

Create work branches under your user namespace:

```bash
git switch -c user/aditya/chore/project-bootstrap
```

Use this shape:

```text
user/<username>/<type>/<short-name>
```

## Status

- Stage: planning
- Repository: public

Nothing here is stable yet. The package structure is in place, but the real queue implementation still needs to be built.
