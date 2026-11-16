# Changelog

## 2026-11-16 | Replaceable rented GPU and persistent model store

- Demonstrated that GPU Pod host scarcity does not destroy the model, boot scripts, or gateway source: remounted unchanged `rm9hutpbm3` onto new RTX 4090 Pod `7u2zt8q4tsuge9` at $0.89/hour.
- Verified model cache, authenticated health, prewarm, and external Qwen3.5-9B inference through the replacement Pod.
- Repointed ElevenLabs custom LLM base URL and rotated its gateway secret without recording token values in Git.
- Recorded architecture decision as an explicit *feature*: persistent open-weight models / data, on-demand interchangeable computing capacity. Caveat: model portability between different GPU families is not yet tested; volume remains tied to EU-RO-1.
- Signed webhook delivery and n8n draft-extraction workflow remain untested on this replacement Pod; All three n8n workflows repointed to the new Pod URL; shared n8n bearer credential still needs secret rotation.

## 2026-11-16 | Backstage v0.1 foundation

- Connected Supabase project `gameshow-backstage-dev` and private GitHub repository `intospatia/gameshow-casting-call`.
- Applied migration `20261116191302_create_backstage_v01`: four RLS-enabled and client-inaccessible Backstage tables.
- Verified access restrictions and seeded one fictional, three-turn conversation with an incomplete unapproved Dote.
- Preserved working Casting Agent v1 prompt and proposed extraction prompt.
- No real participant transcripts imported; no signed post-call ingestion or review UI deployed.
