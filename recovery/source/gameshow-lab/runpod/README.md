# Runpod inference host

Qwen3.5 9B is served by Ollama through a bearer-protected FastAPI, OpenAI-compatible gateway. Inference compute is **rented on demand** while weights and bootstrap scripts are stored independently of GPU Pods.

## Tested reusable template (17 November 2026)

The private template **Casting Call - Qwen3.5 9B - persistent startup v1** (`luamj6h7tf`) now starts the cached runtime and gateway automatically. It uses the same existing network volume and model files.

- Attach `rm9hutpbm3` at `/workspace` in **EU-RO-1** when creating the Pod; the template itself does not attach account storage.
- Supply `CASTING_CALL_API_TOKEN` securely at launch. No existing token was copied or rotated during the template work; testing used a new temporary credential.
- Startup: `python3 -u /workspace/casting-call-template/v1/start.py`. It starts pinned Ollama **0.40.16**, warms cached `qwen3.5:9b`, starts the gateway, and verifies health before logging `CASTING_CALL_READY`.
- Software is cached at `/workspace/casting-call-runtime/ollama-0.40.16`; Python dependencies remain in `/workspace/casting-call-venv`. Normal launches install no software and download no models.
- A fresh RTX 4090 Pod was ready about **70 seconds after the startup script began**. **13/13 checks passed** for local/public authentication, JSON completions, complete SSE streaming, and GPU model residency. The warm public stream returned first text in 0.512 seconds in this small synthetic check.
- Both temporary setup/test Pods were stopped and removed. All three original Casting Call Pods were confirmed stopped at the end of the work.
- Existing ElevenLabs/n8n client settings were not repointed during this test. The previously documented n8n credential mismatch remains unresolved. This validation is not a new end-to-end ElevenLabs voice call or n8n workflow test.

Start with the [template runbook](templates/v1/README.md), [launch request example](templates/v1/launch.example.json), [deployed startup source](templates/v1/start.py), and [machine-readable verification results](templates/v1/verification.json).

## Last configured voice deployment (16 November 2026)

- New working Pod: `7u2zt8q4tsuge9` (`casting-call-on-demand-20261116`), RTX 4090, Secure Cloud, EU-RO-1; **$0.89/hour while running**.
- Original Pods: `bycnvvuy1j0qr5` and `n8l71j9229g5l1`, both stopped; host capacity prevented restarting them.
- Network volume: `rm9hutpbm3` (20 GB, standard, EU-RO-1) attached to the new Pod at `/workspace`.
- Open-weight model: `qwen3.5:9b`, cached at `/workspace/casting-call-models`.
- Bootstrap: `bash /workspace/casting-call-start.sh`; persistent sources include `casting-call-bootstrap.sh` and `casting_call_gateway.py`.
- Public proxy base for **ElevenLabs**: `https://7u2zt8q4tsuge9-8000.proxy.runpod.net/v1`.
- Full **n8n** chat-completions URL: `https://7u2zt8q4tsuge9-8000.proxy.runpod.net/v1/chat/completions`. **All three inactive n8n workflows have the correct new URL, but their saved HTTP credential still requires secret rotation before testing.**
- Credentials: new Pod gateway secret was generated and stored in Runpod environment and the existing ElevenLabs secret reference, not Git. The old n8n auth credential is **not** confirmed to match the new Pod.
- Verified: authenticated local `/healthz` HTTP 200 with `qwen3.5:9b`, Ollama model listing, successful model prewarm, and one successful external HTTPS inference.
- The initial replacement-Pod check did not include a complete voice conversation or signed transcript delivery. Later 16 November voice/webhook results are recorded in the [Changelog](../CHANGELOG.md); the 17 November template test did not repeat them.

## Redeployment checklist

1. Check available GPUs and prices in EU-RO-1, the location of the **existing** network volume. The preferred GPU is not sacred; only adequate VRAM, supported runtime, latency and budget matter.
2. Create a Secure Cloud on-demand Pod from private template `luamj6h7tf` using a suitable GPU and mount `rm9hutpbm3` at `/workspace` **when the Pod is created**. The tested GPU is an RTX 4090; other GPU families remain unverified.
3. Configure secrets privately; do not print tokens or put credentials into the repository.
4. The template starts services automatically; wait for `CASTING_CALL_READY` in its logs. The older `bash /workspace/casting-call-start.sh` remains a legacy manual path, separate from the tested template.
5. Check gateway health, cached weights and a streamed or non-streamed chat-completions request. A gateway health probe without credentials returning HTTP 401 is expected.
6. Update the ElevenLabs **base URL** ending in `/v1` and its stored secret. Update n8n's **full** chat-completions URLs and authenticated stored credential separately.
7. Conduct a fictional demo call and verify post-call signature handling. No participant PII in early testing.
8. **Stop the Pod after testing** to stop compute billing. The network volume persists with a smaller storage bill.

## Scope and limitation

Separation of storage from ephemeral compute is intentional. This validates **same-datacenter cross-Pod replacement**, not yet heterogeneous GPU benchmarking or automatic failover. The Runpod network volume is geographically pinned to EU-RO-1. It is not portable across regions without copying or synchronizing data. The HTTPS proxy URL changes with the Pod ID, so long-term reliability should include a stable public gateway.

See [ADR 0002](../docs/decisions/0002-replaceable-on-demand-gpu-compute.md) for the rationale and evidence.

GPU compute is separately billable when running. Network storage remains billable while retained. A stopped Pod may need replacement GPU capacity; its proxy URL can change.

