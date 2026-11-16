# Gameshow Lab

**Working experiments toward the AI that represents you.**

This is Gameshow's **private development laboratory**, not the public Gameshow product. It holds prototypes, research-informed interaction design, data schemas, test fixtures, integration notes, and architectural decisions for participant-controlled AI Representatives (AI Reps).

Gameshow is a playful app and game-based competition to build the AI that represents you. The Lab explores how that becomes possible while preserving authorship, consent, provenance, and portability.

## Current demonstrations

### Casting Call: conversational authorship

- **Working:** ElevenLabs voice conversations, with custom Qwen3.5-9B inference on on-demand Runpod GPUs and a hosted ElevenLabs model as fallback.
- **Working:** A signed ElevenLabs post-call webhook reaches the Supabase Edge Function and passes signature verification.
- **Working in development:** One explicitly authorized fictional conversation was manually imported into Backstage with all 15 original turns verified. A successfully delivered webhook alone does **not** authorize persistence.
- **Research-informed:** The live Casting Call prompt now supports open check-ins, practical help, optional reflective conversation, and unapproved spoken five-part Dote drafts. It does not force every encounter into a lesson or a record.
- **Not yet built:** End-to-end automatic pre-consented Dote capture, review, approval, and participant-controlled persistence.

See [conversation-first agent instructions](agents/casting-call-conversation-first-v2-2026-11-16.md), [post-call handoff](docs/postcall-handoff.md), and the [previous prompt baseline](agents/casting-call-pre-conversational-design-baseline-2026-11-16.md).

### Backstage: sources, permissions, and review

- **Working:** Private Supabase development tables for original conversations, individual turns, source-linked notes, and incomplete, **unapproved** Dote drafts.
- **Working:** Separate private demo tables hold Melu's seven complete, fictional canonical Dotes with Do, Observe, Tell, Explore, Show, source provenance, visibility, and Rep-use permissions.
- **Not yet built:** A participant-facing approval UI, real participant identity and deletion controls, or automatic permission-aware retrieval and memory governance.

See [Backstage handoff](docs/postcall-handoff.md), [Melu demo schema](supabase/schema/demo_persona_dotes_v01.sql), and the relevant files under `supabase/`.

### Melu: private fictional AI Rep

- **Working:** A separate authenticated ElevenLabs agent answers naturally from a **static, permission-filtered** snapshot of six permitted Melu Dotes.
- **Verified in automated tests:** Source-grounded narrative synthesis and refusal to use Dote 4, which is marked `Rep may use: No`.
- **Not yet built:** Live Supabase-backed retrieval, automatic invalidation when permissions change, or a real person's enduring and revocable AI Rep.

See [Melu AI Rep demo and test record](docs/melu-ai-rep-demo.md).

### Arena

The game-based challenge environment is part of the Gameshow product vision. It is **not yet implemented** in this laboratory.

## Architecture at a glance

```text
Casting Call voice
    ElevenLabs ASR/TTS + conversation orchestration
        |-- Custom open-weight Qwen3.5-9B on rented Runpod GPU (when running)
        \-- ElevenLabs-hosted backup LLM

After-call transport (working)
    ElevenLabs signed webhook
        -> Supabase Edge Function (HMAC verification + consent gate)
        -> Backstage, only when explicitly authorized

Backstage (development)
    Original transcript + turns -> unapproved notes and draft Dotes
    Separate fictional completed-Dote collection + per-Dote permissions

Melu Rep (private demonstration)
    Six allowed Dotes -> static ElevenLabs knowledge snapshot -> voice response

Planned, not connected end-to-end
    Authorized automatic ingest -> participant review / approval
        -> purpose-scoped live retrieval -> AI Rep -> correction / withdrawal
```

The two n8n demo workflows for Dote drafting and bounded Rep tasks are **saved but inactive**. They have been tested with synthetic input; they do not yet process all live Casting Call sessions. n8n is kept out of the low-latency voice loop.

## Repository guide

- `agents/` — versioned live prompts, conversational design, and rollback baselines
- `docs/` — integration notes, test findings, architectural decisions, and research links
- `supabase/` — database and privacy boundaries for Backstage and fictional demos
- `prompts/` and `schemas/` — five-part Dote extraction specifications and structured outputs
- `fixtures/` — synthetic examples and test material
- `n8n/` and `runpod/` — orchestration and replaceable GPU operations, without credentials

See [ADR 0002: replaceable on-demand GPU compute](docs/decisions/0002-replaceable-on-demand-gpu-compute.md), [Runpod operations](runpod/README.md), and [Changelog](CHANGELOG.md).

## Boundaries

**Private, development-only.** Use only fictional or deliberately authorized, non-sensitive adult test material. No youth outreach or real participant onboarding is authorized by these demos. Do not put credentials, raw participant transcripts, model weights, or backups into GitHub.

A conversation is **not** an approved Dote. An unapproved draft is **not** permission for an AI Rep to use it. A Dote's visibility setting and its Rep-use permission are **separate**. A knowledge snapshot is not live or automatically revocable. Do not claim controls have been implemented until they have been verified.

**License:** Not selected for this repository. The separate canonical Dotes framework and fictional sample corpus have their own attribution and license. Keep this repository private until its licensing and release scope are reviewed.
