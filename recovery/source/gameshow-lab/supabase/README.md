# Supabase Backstage v0.1

Project: `gameshow-backstage-dev`.
Applied Supabase migration: `20261116191302_create_backstage_v01`.
The matching SQL is under `supabase/migrations/20261116191302_create_backstage_v01.sql`.

Tables: `backstage_conversations`, `backstage_turns`, `backstage_notes`, `backstage_dote_drafts`.

The migration has already been applied through the Supabase connection. **Do not reapply it by SQL Editor or GitHub CI** without checking Supabase's migration history and deployment settings. The four tables are RLS-enabled and deny direct client access. Their no-policy security advisory is intentional at this stage. Use Supabase Table Editor for private administrative review, then build a proper authenticated Backstage UI later.
