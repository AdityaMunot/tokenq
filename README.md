# tokenq

`tokenq` is a token-aware task queue for LLM work.

It helps users queue tasks, split large prompts into manageable work units, and route that work through local, premium, or hybrid LLM pipelines.

## Why

LLM work often gets interrupted by token limits, rate limits, large context windows, and unclear model routing.

`tokenq` treats AI work like a queue:

- stack tasks, issues, questions, research requests, and coding work
- break large work into smaller token-sized chunks
- run fully local, fully premium, or hybrid model pipelines
- use local models for bulk work when useful
- use premium models where judgment, verification, or final execution matters
- keep outputs and intermediate context organized

## Modes

### Local

Run tasks through local models such as Qwen, Llama, or Mistral through Ollama.

Good for drafts, summaries, classification, context compression, and background processing.

### Premium

Run tasks through premium or cloud models such as Claude Code, ChatGPT, OpenAI, Anthropic, or other supported providers.

Good for complex reasoning, implementation, verification, debugging, and final analysis.

### Hybrid

Use local and premium models together.

Example:

```text
Qwen local -> gather context and summarize
Claude Code -> verify, reason deeply, and apply final changes
```

Another example:

```text
web/search tool -> gather data
local LLM -> filter and summarize
premium LLM -> analyze and produce final answer
```

## Product Principle

Local models do volume.

Premium models do judgment.

`tokenq` makes the handoff manageable.

## Early CLI Shape

```bash
tokenq add "Review this repo and find risks"
tokenq add "Research auth options for a .NET API" --mode hybrid
tokenq list
tokenq run --mode local
tokenq run --mode premium
tokenq run --mode hybrid
tokenq status
```

## Status

- Stage: planning
- Repository: public
- Push policy: keep changes local until explicitly approved
