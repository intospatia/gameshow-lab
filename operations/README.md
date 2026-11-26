# Restore the Gameshow Lab

Use this checklist with a fresh private checkout. The workspace owner holds the detailed **Gameshow Operator Handbook** and **Gameshow Operator Materials** separately. Those materials cover private provider configuration, agent reconstruction and porting decisions. Record destination-specific bindings in the operator's private recovery record.

## Choose a recovery route

| Goal | Start here | Pass condition |
| --- | --- | --- |
| Rebuild the fictional database | From the repo root run `sh operations/check-postgres.sh` with Python 3 and Docker. | A new PostgreSQL database and a second database restored from its fictional dump both pass the existing access and audience assertions. [Verified run](https://github.com/intospatia/gameshow-lab/actions/runs/45883760141/job/140129247101) |
| Recover historical records | Follow the backup route in the [Backstage recovery kit](../recovery/README.md). Start with an authorized original backup and a separate empty target. | Original data and ordered turns match the source inventory. Storage objects, permissions and subsequent deletions are accounted for. |
| Restore workflow definitions | Run `sh n8n/check-clean-import.sh` and follow the [n8n guide](../n8n/README.md). | The three graphs survive import and re-export. A separate fictional integration rehearsal checks model calls and database writes. |
| Rebuild or replace compute | Start with the [tested template and verification procedure](../runpod/templates/v1/README.md). Inventory the durable runtime, model files and dependencies. | Authenticated JSON and streaming work from the destination. Record the actual model and whether a retained volume or a fresh build was used. |
| Recreate the fictional Reps | Check the [source and audience rules](../demos/ai-reps/permissions.md) and obtain the private voice supplement from the custodian. | Every destination document contains only the approved subset for its audience. Human review confirms an excluded source stays excluded in actual answers. |
| Move the public website | Use the separate web project's source, assets, data backup and mail/domain administration. | A preview serves the site and Lab routes, one synthetic submission is saved, both expected test messages arrive, and the domain and TLS are verified. |

## Operator sequence

1. Write down the intended outcome, destination, allowed data, last known-good revision, recovery point and downtime target. Confirm the owner and alternate can independently access the source, destination, encrypted backups and credential manager.
2. Preserve the old release, approved data and routing before changing any live service. Record dates, formats, checksums and an independent way to recover each private artifact. Test on separate targets with outbound delivery disabled.
3. Rebuild or restore the data tier first. Reconcile the original and normalized turns before running any extractor. After a partial write, inspect the rows for that conversation and version before retrying.
4. Restore compute and voice bindings. Verify the primary model path and the fallback separately. Apply the destination's authentication and retention policy before opening the rehearsal.
5. Restore the receiver and the manual workers. Test one fictional call without storage permission, then one with explicit permission. Check originals, turns, candidate notes and review state. Confirm replay leaves stable counts.
6. Preview the web service separately. Verify binary assets, the signup database, mail sender, controlled test inboxes, DNS and TLS. A successful form response by itself does not prove message delivery.
7. Record the observed result and reviewer for each component. Change one route at a time. Keep the old destination available until the new one is accepted. On rollback, pause the new writer, preserve its unique records, switch routing back, reconcile the delta and recheck one fictional transaction.

The November 26 PostgreSQL rehearsal used synthetic data and completed independently of the original cloud project. The historical conversation backup, an empty GPU volume, a live provider-to-provider handoff and a public website cutover need their own acceptance evidence. The dated Backstage archive remains a snapshot of its original verification state.
