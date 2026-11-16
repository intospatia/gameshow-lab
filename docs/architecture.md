# Architecture and boundaries

## Working voice path
Microphone -> ElevenLabs speech recognition + Casting Agent prompt -> authenticated Runpod gateway -> Ollama + Qwen3.5 9B -> ElevenLabs speech.

n8n is **not** in the low-latency live voice loop. The prompt is currently configured in ElevenLabs; GitHub stores a canonical reference copy.

## Working database
Supabase project `gameshow-backstage-dev` holds `backstage_conversations`, `backstage_turns`, `backstage_notes`, and `backstage_dote_drafts`. Tables are private, RLS-enabled, and have no client-access policies. A fictional three-turn test demonstrates nullable incomplete Dote fields.

## Planned post-conversation path
ElevenLabs post-call webhook -> independently verified signature and replay protection -> n8n ingest -> original transcript and turns in Supabase -> optional Qwen extraction when GPU available -> candidate notes and incomplete unapproved drafts -> administrator review.

This post-call workflow is **not deployed**. No email handoff, participant accounts, approval UI, persistence to AI Rep, or youth access is enabled.

## Data states
Transcript = unaltered source; note = interpreted candidate; draft = incomplete and unapproved; approved Dote = future separately authorized record. These are not interchangeable.
