# Gameshow | Casting Call

**The voice-first entry point to the AI that represents you.**

This private repository holds Gameshow's Casting Call prototype and the emerging Backstage experience.

Casting Call is the conversational entrance. Backstage stores original conversations, source-linked working notes, unresolved questions, and incomplete Dote drafts. The participant's AI Representative is a separate permissioned component.

## Verified prototype

- ElevenLabs handles speech and conversational timing.
- Qwen3.5 9B, an Apache 2.0 open-weight language model, runs via Ollama on a rented Runpod GPU.
- n8n has two separate synthetic-test workflows: unapproved Dote drafting and bounded AI Rep tasks.
- Backstage is being added through the `gameshow-backstage-dev` Supabase project.
- No live voice-to-Backstage handoff, participant approval UI, or persistent personal AI Rep is implemented yet.

## A deliberate design feature: portable compute

**The model and participant-authored work outlive the GPU serving them.** Casting Call keeps Qwen's weight files and gateway bootstrap on a separate network volume, canonically records prompts and specs in GitHub, and stores Backstage records in Supabase. We rent GPU Pods on demand and replace a Pod when host capacity is unavailable. On 16 November 2026 we mounted the **same volume onto a new RTX 4090 Pod** and verified model inference without migrating model files. This confirms cross-Pod portability in one datacenter, not yet a change of GPU model or cross-region failover.

See [ADR 0002: replaceable on-demand GPU compute](docs/decisions/0002-replaceable-on-demand-gpu-compute.md) and [Runpod operations](runpod/README.md).

## Melu's private AI Rep demonstration

A separate, authenticated ElevenLabs voice Rep now answers questions about the fictional persona **Melu** using only six Dotes authorized for Rep use in her sample collection. Seven completed fictional Dotes and seven simulated completion records are stored in private Supabase demo tables, separate from unapproved Casting Call drafts. The five source fields matched exactly on all seven imports. Two synthetic tests passed: mural-story source tracing and refusal to disclose an excluded Dote.

The voice agent uses a **static, permission-filtered Supabase snapshot** in ElevenLabs, not yet live or automatically revocable retrieval. It is not a public-facing agent, a real person's voice, or a production approval workflow.

See [Melu's AI Rep demonstration notes](docs/melu-ai-rep-demo.md).

## Dotes

A Dote has **Do, Observe, Tell, Explore, Show**. An emerging Dote can have missing fields. A transcript, AI-generated note, or draft is not an approved Dote.

## Architecture

```text
Live voice:  ElevenLabs <-> Runpod gateway <-> Ollama / Qwen3.5
After call:  ElevenLabs signed webhook -> n8n -> Supabase Backstage
Extraction:  n8n -> Runpod / Qwen -> source-linked candidate notes
Later:       review + explicit approval -> authorized AI Rep
```

The after-call pipeline is planned; it is not yet active. We deliberately keep n8n out of the low-latency voice loop.

## Working locations

- `supabase/migrations/`: database structure and access restrictions
- `prompts/`: canonical prompts and draft extraction instructions
- `schemas/`: JSON schema for emerging Dotes and process notes
- `fixtures/`: fictional data used only for tests
- `docs/`: architecture, build record, privacy and next steps
- `n8n/`, `runpod/`: integration notes, without secrets

## Privacy and development boundaries

Private, development-only. Use fictional or deliberately non-sensitive adult demo material. Keep credentials, raw participant transcripts, model weights and backups out of Git. RLS is enabled on all Backstage tables, with no anonymous or ordinary authenticated client access in v0.1.

**License:** not selected. This repository should remain private until reviewed.
