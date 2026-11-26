# The Rep carries its own recovery instructions

Proposed Gameshow design record · November 25, 2026

When I take my AI Representative somewhere else, I should be able to take the instructions for putting it back together. The new operator should be able to read those instructions even if the old operator is gone. And I should decide whether the rebuilt Rep may speak or act for me.

## What travels with the Rep

Give each Rep a versioned recovery manifest in an openly documented format. Include it with every authorized export. A person should be able to read it with the Rep switched off. Software should be able to use the same record to locate components and run checks. The manifest can refer to separately protected material. Carrying the instructions does not require putting every memory, permission or key in one file.

| What the manifest describes | What a future operator can establish |
| --- | --- |
| Identity and mandate | Which Rep is being reconstructed, who can authorize a handoff, how to verify that authority independently of the outgoing host, and which actions require fresh approval. |
| Authored memory | Where to obtain an authorized export, its schema and version, the sources of the records, and how to reconcile corrections or withdrawals made since the export. |
| Audience and purpose | Which Dotes the Rep may use, with whom, and for what. Apply current permissions before any selected text reaches a model. |
| Replaceable components | What the model, memory store, voice and workflow components must do, how they connect, and which dependencies or hosted capabilities may be unavailable. |
| Reconstruction and acceptance | How to rebuild in isolation, verify file integrity, test permission boundaries and corrections, and record known losses. Include small fictional fixtures that can travel safely. |
| Transfer of authority | How the person designates the active representative, retires a prior instance and recovers control if a host or device is lost. Keep private keys and recovery credentials outside the manifest. |

## One person, one Rep

A recovery archive can be copied many times. Each copy may be technically capable of producing a reply. That creates a governance question: which instance, if any, can make a commitment on my behalf today?

Under this proposal, reconstruction produces an inactive candidate. The person authorizes a handoff with a defined scope. A party relying on the Rep checks that authorization against a current, independently verifiable record. An old backup cannot establish its own continuing authority. If a current mandate cannot be verified, the rebuilt instance can run local recovery checks while delegated actions remain unavailable. This protects a person's ability to change their mind between making a backup and using it.

## Custody from the first save

In the proposed Gameshow design, the person chooses a circle of trusted relationships through which encrypted shards are held from the first save. Friends, family, professional networks and community institutions can take on distinct custody responsibilities. Holding a shard confers neither permission to read a Dote nor authority to speak for its author. The aim is for the loss or unilateral decision of a single custodian to leave the person able to recover their Rep. Availability depends on sufficient independent shares, a viable key-recovery arrangement and ongoing repair. Owner-directed deletion, withdrawal of Rep use and recovery after key loss each require their own design and tests.

A future community pilot would measure whether a person can recover after a custodian leaves, replace a host while it still operates, preserve a later permission decision across a rebuild, and teach another community to run the same exercise with its own fictional records. A successful run of this kit establishes the source baseline only. No shards, custody service or transfer of delegated authority are implemented by its scripts.

## Where distributed infrastructure fits

Content addressing can identify an exact version of a component. IPFS pinning or another retention arrangement can keep that version available. BitTorrent-style distribution can let schools, libraries or cooperatives share the work of supplying reusable software, specifications and fictional fixtures. A signed register could help independent parties agree on the current mandate; a distributed ledger becomes worth evaluating when multiple institutions need to maintain and verify that register without depending on one operator.

Those are distinct decisions. A checksum establishes a byte match; it says nothing about whether a person still endorses the contents. A peer that holds a copy cannot be made to forget what it has already received. Keep personal Dotes, sensitive relationship metadata, voice records, keys and permission histories out of public swarms and immutable records. Even a public identifier can link activities across contexts. Start with a private manifest and local exports; decide later which materials benefit from wider replication and who undertakes to retain them.

## A first Gameshow test

Use the fictional Melu corpus. Rebuild with a different memory store or model while the original Backstage instance is unavailable. Verify the historical private-group baseline: Dotes 1, 2, 3, 5, 6 and 7 may enter context, Dote 4 stays out, and none of the six is supplied for a public task. Then simulate a later withdrawal of permission for Dote 2. Restore the older export again. The rebuilt Rep must apply the newer decision and supply only 1, 3, 5, 6 and 7 to the group task. Inspect the records actually passed to the model. Finally, check that the old and rebuilt instances cannot both exercise the same exclusive delegation, and that copying the archive grants no authority by itself.

The existing recovery kit supplies the fictional baseline and its validation. The portable manifest, current-authority mechanism, handoff and withdrawal tests are proposed work. Passing these tests would establish specific forms of continuity across a provider change. A different model may still phrase an answer differently.

## Technical references

- IPFS persistence and pinning: https://docs.ipfs.tech/concepts/persistence/
- BitTorrent protocol specification: https://www.bittorrent.org/beps/bep_0003.html
- W3C Decentralized Identifiers, including verifiable data registries and verification methods: https://www.w3.org/TR/did-core/
