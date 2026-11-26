# Next milestone: Conversation to emerging Dote

Acceptance checks:

1. Authenticated, signed post-call webhook rejects tampered/stale/replayed requests.
2. Idempotent ingest avoids duplicate conversations.
3. Exact original transcript and individual turns are saved before AI extraction.
4. If GPU is stopped, ingest succeeds and extraction waits safely.
5. AI notes cite original turns, distinguish process notes from Dote material, and can be edited.
6. Missing Dote fields remain null, not invented.
7. Draft stays unapproved; nothing is shared with an AI Rep.
8. No email is sent.
9. Human review can inspect and edit stored notes.
10. Tests use only fictional and deliberately non-sensitive material.

The database schema and one fictional fixture are complete. The [post-call handoff](postcall-handoff.md) records verified signed webhook delivery and a separate authorized fictional import. The [n8n recovery guide](../n8n/README.md) preserves the manual extraction worker and its test criteria. End-to-end extraction into Backstage and the participant review UI remain open.
