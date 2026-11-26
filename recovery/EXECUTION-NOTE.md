# Executive note · Reconstructing Gameshow Backstage

**Decision for the next operator.** If the goal is to reproduce the November 2026 fictional development baseline, start with this ZIP. You can run the first check on a laptop without a service account. To establish that Backstage itself can be rebuilt, complete the local PostgreSQL run as well. If the goal is to recover what was actually in the paused database, start with a separately obtained, authorized backup and use the backup procedure in README.md.

**Evidence today.** The extracted kit passed the offline file, seed, record and permission checks below. A PostgreSQL reconstruction and a historical backup restore are still unverified. No cloud subscription, GPU, live voice agent, webhook or workflow is needed to execute the source reconstruction.

## Who does the work

One operator comfortable with a terminal and local PostgreSQL can carry out the rebuild. The person responsible for Backstage chooses the recovery goal and the data the operator may use. For a replication exercise, ask a colleague who did not assemble the kit to repeat the run from the ZIP. Record where they needed help. This tests whether the instructions can travel with the materials.

## What to run and what counts as success

| Step | What the operator does | Evidence to retain |
| --- | --- | --- |
| 1. Verify the archive | Extract privately. From the kit root, run python3 scripts/validate.py with Python 3.8 or later. | Successful exit. All packaged checksums and 46 source blob IDs match. Two runs produce byte-identical seed SQL. All 63 reconstructed Dotes match the canonical records on the fields checked. |
| 2. Reconstruct the database | On an empty local UTF-8 PostgreSQL 13+ database, use psql and the README’s “Rebuild from source” commands. Apply both schemas, load the seed, then run scripts/check-source-rebuild.sql. | Successful exit and final DO result. Seven tables, three personas, 63 simulated sessions and 63 completed Dotes. Each of the four conversation-related tables has zero rows. The SQL check passes for row-level security and ordinary client grants. |
| 3. Confirm who can use what | Compare the validator’s eligible record positions with the table in README.md. Apply Rep-use permission and visibility together. | Melu: 6 of 7 for the private group, with #4 excluded. Jessi: 19 of 21 Rep Yes, 14 Public and Rep Yes. Cyrus: 25 of 35 Rep Yes, 20 Public and Rep Yes. Exact positions must match, even when totals agree. |
| 4. Hand off the result | Record date, operator, kit ZIP digest, Python and PostgreSQL versions, elapsed time, commands completed, exit results, and any intervention. Keep the record free of credentials and transcript text. | Report each result separately as passed, failed, or untested. On a mismatch, preserve the original ZIP, record the first failing step and diagnose it before accepting the rebuild. |

**If historical records are the goal.** Use an isolated destination and the README’s “Recover historical data from a future backup” procedure. Keep the backup separate from this kit and omit the fictional seed. For the documented authorized call, verify the same provider conversation, 15 ordered turns, seven participant and eight agent, and zero speaker or text mismatches against its original transcript. If the original is unavailable, report that gap. The synthetic fixture cannot establish recovery of that call. Storage objects, credentials and hosted settings require their own authorized sources.

## A concrete ten-person replication exercise

If ten people take part, one workable design is five pairs. Each pair starts with the same ZIP and its own empty local database. One person runs the procedure and one checks the evidence. Count pairs that complete the rebuild unaided **out of five**, people who can explain why Melu #4 is excluded **out of ten**, elapsed time per pair, and steps requiring the founder or original developer. A proposed target is five independent rebuilds, ten correct explanations and zero founder interventions. These are future exercise targets. A single operator can use the kit today.

This exercise measures whether people can reproduce the present Backstage baseline with the supplied technology. Distributed custody of encrypted shards, recovery through a circle of trust, and transfer of a live Rep’s authority would each require a separate implementation and test.
