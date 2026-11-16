# ADR 0002: Durable storage, replaceable on-demand GPU compute

**Date:** 2026-11-16  
**Status:** Accepted and demonstrated for same-datacenter Pod replacement  
**Scope:** Casting Call open-weight model serving; not a production SLA

## Decision

Keep model weights, boot scripts, gateway source and recoverable infrastructure files on a **separate Runpod network volume**, not on the lifecycle-dependent container disk of a particular GPU Pod. Rent GPU compute **on demand**, attach the existing volume to whichever compatible available host we choose, and stop compute when we are finished. Store canonical prompts and infrastructure procedures in GitHub; keep Backstage transcript and draft records separately in Supabase.

This is **a feature of Gameshow's architecture**, not a workaround to hide. We should be able to change the machine that runs our open-weight model without losing the model, authored behavior, or participant-controlled material.

> **The model and a person's work outlive the machine serving them. The GPU is rented capacity, not the system of record.**

This is not a guarantee of instant failover. A machine without available capacity cannot restart; a fresh one may still be available. Our explicit operational practice is to find available compute and reattach persistent storage.

## Verified demonstration: 16 November 2026

1. Original on-demand RTX 4090 Pod `bycnvvuy1j0qr5` could not restart: its host was out of GPUs. A second stopped Pod `n8l71j9229g5l1` could not restart for the same reason.
2. Created a **different Pod** `7u2zt8q4tsuge9` on Secure Cloud RTX 4090, EU-RO-1, at **$0.89 per running hour**, attaching the **same existing** standard 20 GB network volume `rm9hutpbm3` at `/workspace`.
3. Verified existing `/workspace/casting-call-models` (about 6.2 GB), `casting-call-start.sh`, `casting-call-bootstrap.sh`, and `casting_call_gateway.py` were present after attaching the volume. Did **not** copy those files from the old Pod.
4. Started Ollama and the FastAPI gateway using the persisted bootstrap. Verified authenticated `/healthz` returned HTTP 200, reporting model `qwen3.5:9b`. Ollama listed the cached model and completed prewarming.
5. Verified inference through the **new Pod's public HTTPS URL**, which returned the requested short answer, **"Casting Call is ready."**
6. Repointed the ElevenLabs Casting Call custom-LLM base URL to `https://7u2zt8q4tsuge9-8000.proxy.runpod.net/v1` and rotated the existing ElevenLabs secret to match the **new Pod's** gateway token. No secret values are committed to Git.
7. **Not yet demonstrated:** GPU-type change from RTX 4090 to a different accelerator; a complete ElevenLabs voice conversation on the new Pod; n8n extraction against the new Pod. Those are separate tests and must not be claimed as done.

## What persists and what changes

| Layer | Durable across Pod replacement? | Location / implication |
|---|---|---|
| Model weight files | **Yes** | Runpod network volume `rm9hutpbm3`, EU-RO-1 |
| Serving / bootstrap source | **Yes** | Same network volume; version-control these files in GitHub next |
| Canonical prompts, schemas, decisions | **Yes** | Private GitHub repository |
| Backstage conversation and draft database | **Yes** | Separate Supabase project |
| GPU/CPU host and container filesystem | **No** | Disposable; regenerate runtime on new Pod |
| In-memory model preload / processes | **No** | Restart Ollama/gateway and prewarm |
| Runpod Pod ID / HTTPS proxy hostname | **No** | New Pod requires endpoint updates unless a stable routing layer is added |
| Gateway bearer token | **Not automatically** | Rotated as a deployment secret; **never** committed |
| Guaranteed model throughput / latency | **No** | Benchmark each GPU, especially with live voice |

## Advantages

- **Avoid paying for idle GPU time.** Stop compute after demos; persistent storage continues at the smaller separate rate.
- **Recover from a capacity-constrained host.** A stopped machine is not a permanent anchor.
- **Keep agency and portability.** Our inference is based on a downloadable Apache-2.0 open-weight Qwen model, not a closed hosted language-model API. ElevenLabs remains a proprietary speech service.
- **Separate domains of responsibility.** Voice UI, model serving, workflow orchestration, and Backstage records do not have to share an infrastructure provider.
- **Make upgrades incremental.** The model can be benchmarked on alternative GPU families without rewriting the Dote representation or participant records.

## Honest limits and design work ahead

- **Datacenter constraint:** the current network volume is tied to **EU-RO-1**, and can only be mounted by GPU Pods compatible with that location. Cross-region switching needs an additional copy/sync strategy or object storage, not just a different Pod ID.
- **Availability remains real:** new Pod capacity is also limited; this architecture enables recovery options but does not reserve capacity or promise zero downtime.
- **Cloud proxy is Pod-specific:** ElevenLabs and n8n currently point at Pod-derived URLs. A later stable gateway / router could preserve a constant URL and hide host changes.
- **Secrets require careful rotation:** all three inactive n8n HTTP URLs are now updated to the new Pod. Their shared **n8n vault credential still contains the previous Pod's bearer token**, so its secret must be rotated before any extraction test.
- **Ephemeral runtime:** network volume alone does not recreate active processes or Python package state, so the bootstrap is an explicit testable step.
- **Storage is not sovereign ownership:** the current volume is still a vendor-managed service; future data/compute cooperatives or distributed storage would need separate design and evaluation.
- **This test reused an RTX 4090 on a new host:** true heterogeneous GPU portability is a next milestone, not yet verified.

## Operating rule

1. Check the capacity and rate of GPUs available in the volume's datacenter.
2. Deploy a compatible **Secure Cloud on-demand** Pod and attach the pre-existing `/workspace` network volume at creation; do not create a second model-store volume.
3. Configure a fresh strong secret in the Pod environment via protected channels. Never put secrets in command history, logs, screenshots or the repo.
4. Run `bash /workspace/casting-call-start.sh`, check authenticated health and model inference.
5. Repoint ElevenLabs' **base URL ending in `/v1`**; n8n HTTP Request nodes use the full `/v1/chat/completions` URL, with a matching n8n vault credential.
6. Test an intentionally fictional live conversation and its signed post-call delivery only with demo opt-in.
7. Stop the Pod promptly when not testing. Keep the model volume, GitHub specs, and Supabase records.

**Principle for future iterations:** The person and their authored Dotes should not be disposable because a GPU, cloud host, or vendor becomes unavailable.
