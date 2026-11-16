# Decision 0001: hosted PostgreSQL for Backstage v0.1

**Status:** implemented for private demo, November 16, 2026.

Use Supabase PostgreSQL, not data storage coupled to a stopped Runpod GPU or an Airtable base. Backstage persists when compute is off, supports structured source-linked notes and versioned drafts, and can be inspected privately in Supabase Table Editor.

This is a reversible prototype choice, not the long-term answer to participant-controlled or cooperative data governance. Do not conflate saving an unapproved transcript with consent to create an approved Dote.

Initial controls: RLS with no direct public client access; synthetic and non-sensitive demo content only; server-side secrets; planned signed webhook verification; retention and deletion pending before broader testing.
