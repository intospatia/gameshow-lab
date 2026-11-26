# n8n workflow inventory

n8n instance: https://intospatia.app.n8n.cloud/

- `02WvafGnqsoLXSVF`: Casting Call 01 | AI Rep from an approved Dote (synthetic). Manual/inactive.
- `zLqkkfScBj5rxTVe`: Casting Call 02 | Dote drafting (synthetic and unapproved). Manual/inactive.

Both call Qwen3.5 9B on the Runpod gateway using a stored n8n credential. No credentials or private tokens are committed.

**Not yet built:** signed ElevenLabs post-call webhook -> n8n -> Supabase transcript ingestion -> queued extraction -> unapproved Dote review.
