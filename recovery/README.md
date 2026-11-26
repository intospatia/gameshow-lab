# Backstage recovery kit

Start with the [executive note](EXECUTION-NOTE.md) for responsibilities, acceptance criteria and the optional ten-person replication exercise.

Use this kit offline to verify the source files and reconstruct the fictional development corpus. For historical records, follow the backup route below. The preserved runbooks describe past operations. Their deployment, workflow activation and GPU launch steps are outside this recovery procedure.

## Verify the kit

Extract the ZIP privately, open a terminal in Backstage_Recovery_Kit, and run with Python 3.8 or later. The validator uses the standard library and needs no database, network connection or credentials.

    python3 scripts/validate.py

The validator checks SHA-256 and Git blob IDs, generates the SQL twice, replays its INSERT statements in an in-memory SQLite harness, compares all 63 reconstructed records with the canonical JSON and checks exact eligible positions. It prints counts and positions only. For an independent checksum check use sha256sum -c SHA256SUMS on Linux or shasum -a 256 -c SHA256SUMS on macOS.

| Persona | Total | Rep Yes | Eligible positions in November 16 demonstration |
| --- | ---: | ---: | --- |
| Melu | 7 | 6 | 6 My group: 1, 2, 3, 5, 6, 7. Dote 4 excluded. |
| Jessi | 21 | 19 | 14 Public: 1, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 16, 17, 18. |
| Cyrus | 35 | 25 | 20 Public: 1, 2, 4, 5, 6, 7, 9, 10, 11, 12, 14, 15, 18, 19, 21, 23, 25, 29, 30, 35. |

The offline validation passed during packaging. No PostgreSQL server or client was available. PostgreSQL DDL, triggers, grants and row-level security were not executed, and no backup restore was tested. A separate PostgreSQL check is supplied for a future local rebuild.

## Rebuild from source

Use a disposable, local UTF-8 PostgreSQL 13+ instance, psql and an empty local database named backstage_reconstruction. The preserved SQL expects the Supabase roles anon and authenticated. For plain PostgreSQL, have the local administrator create each missing role once as NOLOGIN. A local Supabase stack already provides them.

    CREATE ROLE anon NOLOGIN;
    CREATE ROLE authenticated NOLOGIN;

Run in a Unix shell from the kit root, using your local Unix socket directory. Choose an unused private seed output path. Stop at the first error.

    umask 077
    python3 scripts/seed.py > ../backstage-fictional-seed.sql
    export PGHOST=/var/run/postgresql PGDATABASE=backstage_reconstruction
    psql -X -v ON_ERROR_STOP=1 -1 \
      -f source/gameshow-lab/supabase/migrations/20261116191302_create_backstage_v01.sql \
      -f source/gameshow-lab/supabase/schema/demo_persona_dotes_v01.sql
    psql -X -v ON_ERROR_STOP=1 -f ../backstage-fictional-seed.sql
    psql -X -v ON_ERROR_STOP=1 -f scripts/check-source-rebuild.sql

The schema files share a transaction. The seed uses another transaction and fails on duplicate keys. For another rebuild, start in another empty database. A successful final check prints DO. It checks all seven tables for RLS, absence of policies and ordinary client read/write grants, the four empty transcript-related tables, the simulated sessions and the exact permission-filtered positions. Use the synthetic conversation fixture only as a separately labeled test.

## Recover historical data from a future backup

1. The November 25 notice specifies 90 days. Use that shorter window until the dashboard confirms the actual pause timestamp and deadline. The public guide describes one year. This archive does not verify the account deadline. After one-click restoration expires, Project Overview may still offer downloads; deletion permanently removes them.
2. When available and authorized, retain the database backup and separately download any Storage objects. Keep them private, outside this kit. Record project, backup time, byte size and SHA-256. Work on a copy. Isolate the restore target from outbound integrations.
3. Use a fresh destination compatible with the source PostgreSQL/Supabase version, extensions and managed roles. Restore the backup first. A full backup can include schema, grants, triggers and existing rows. Do not run the fictional seed or the two schema files over it.
4. Identify format from file contents. If gzip-compressed, decompress a copy. For a plain SQL dashboard backup use the first example below. For a PostgreSQL archive inspect its contents with pg_restore --list, then use the second example. Both examples target a separate local database named backstage_backup_restore. Consult the matching platform guide for managed schemas or role/version errors. If a restore fails partway, inspect the error and retry into another empty destination.

       psql -X -v ON_ERROR_STOP=1 -h /var/run/postgresql -d backstage_backup_restore -f original.backup
       pg_restore --exit-on-error -h /var/run/postgresql -d backstage_backup_restore original.backup

5. Reconcile the restored schema, constraints, row counts, policies and grants against the archived schema and backup metadata. Compare demo fields and permissions with the pinned corpus, accounting for legitimate edits after the snapshot. The source-only SQL check expects empty conversation tables and is inappropriate on an original backup.
6. For the historical import, locate the provider conversation identified in the final entry of source/gameshow-lab/docs/postcall-handoff.md. Check the original transcript and the ordered normalized rows for the same conversation: 15 turns, seven participant and eight agent. Compare every normalized speaker and message with its original entry, mapping provider user to participant. The historical test recorded zero mismatches. If the row is absent, record the gap. An independently retained, authorized original is required to recover it.
7. Restore Storage files separately if present and reconcile them with bucket metadata. Reconstruct platform settings and credential bindings separately if later authorized. Leave functions, webhooks, workflows and GPU templates inactive during verification.

Supabase reference pages consulted November 25, 2026:
- https://supabase.com/docs/guides/platform/free-project-pausing
- https://supabase.com/kb/troubleshooting/restore-project-after-90-days-pause

See RECOVERY-MANIFEST.md for provenance and the limits of recovery.

The [AI Rep portability addendum](AI_Rep_Portability.md) records proposed requirements for future Gameshow implementations.
