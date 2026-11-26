# Architecture and boundaries

## Working voice path
Microphone -> ElevenLabs speech recognition + Casting Agent prompt -> authenticated Runpod gateway -> Ollama + Qwen3.5 9B -> ElevenLabs speech.

n8n is **not** in the low-latency live voice loop. The prompt is currently configured in ElevenLabs; GitHub stores a canonical reference copy.

## Working database
Supabase project `gameshow-backstage-dev` holds `backstage_conversations`, `backstage_turns`, `backstage_notes`, and `backstage_dote_drafts`. Tables are private, RLS-enabled, and have no client-access policies. A fictional three-turn test demonstrates nullable incomplete Dote fields.

## Planned post-conversation path
ElevenLabs post-call webhook -> independently verified signature and replay protection -> n8n ingest -> original transcript and turns in Supabase -> optional Qwen extraction when GPU available -> candidate notes and incomplete unapproved drafts -> administrator review.

This post-call workflow is **not deployed**. No email handoff, participant accounts, approval UI, persistence to AI Rep, or youth access is enabled.

## Replaceable inference hardware

Casting Call deliberately separates model weights and gateway source on Runpod's **network volume** from the rented GPU Pod running Ollama. The Pod can be discarded while the volume survives. On 2026-11-16, an unavailable original Pod was replaced on the same datacenter's RTX 4090 pool, the existing volume was remounted, and authenticated public inference succeeded. ElevenLabs was repointed to the new Pod ID. This is verified same-datacenter Pod portability, not yet a test of a different GPU architecture. The Pod-specific proxy URL and n8n credential synchronization remain operational steps. See [ADR 0002](decisions/0002-replaceable-on-demand-gpu-compute.md).

## Data states
Transcript = unaltered source; note = interpreted candidate; draft = incomplete and unapproved; approved Dote = future separately authorized record. These are not interchangeable.
