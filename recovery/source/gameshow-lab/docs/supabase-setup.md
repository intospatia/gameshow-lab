# Supabase setup | verified 16 November 2026

Project: `gameshow-backstage-dev`
Project reference: `fpmpjammhmlpqfnkcfwp`
GitHub: `intospatia/gameshow-casting-call`
Applied migration: `20261116191302_create_backstage_v01`.

Four public-schema tables exist. All have RLS enabled and no `anon`/`authenticated` SELECT permission. A missing-policy lint is expected: public clients intentionally receive no access. The original transcript remains distinct from notes and unapproved drafts.

A fictional board-game conversation is stored with three turns, one note, one version-1 incomplete Dote skeleton.

The migration has ALREADY been applied through the Supabase connection. Avoid applying it again from dashboard SQL, CI, or GitHub integration. Confirm migration history and deployment behavior first.

Next: configure server-only credential in n8n, authenticated signed ElevenLabs post-call webhook, idempotent ingestion, queued Qwen extraction, editorial review, and explicit retention policy.
