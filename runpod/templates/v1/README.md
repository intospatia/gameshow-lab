# Casting Call: reusable RunPod template

Created and tested 17 November 2026.

## Saved template

- Name: **Casting Call - Qwen3.5 9B - persistent startup v1**
- Template ID: `luamj6h7tf`
- Visibility: private; Pod template, not Serverless.
- Container: `runpod/pytorch:1.0.2-cu1281-torch280-ubuntu2404`
- Entrypoint: `python3 -u /workspace/casting-call-template/v1/start.py`
- Exposed port: `8000/http`; Ollama remains local to the container.

## Launch requirements

1. Select the saved template in RunPod, or use `launch.example.json` as the create-Pod request body.
2. Attach **casting-call-model-storage**, ID `rm9hutpbm3`, at `/workspace`. This existing 20 GB network volume is in **EU-RO-1**. The template does not attach it automatically; the launch request must select it.
3. Select one RTX 4090 in EU-RO-1 with host CUDA 12.8 or later. The test rate was $0.89/hour; check the current quoted rate before a later launch.
4. Supply `CASTING_CALL_API_TOKEN` as a deployment environment variable. For the existing ElevenLabs/n8n clients, use their existing gateway credential. Prefer a RunPod managed-secret reference once that secret is configured. No existing credential was retrieved, copied, rotated, or stored by this task. The template intentionally contains no credential and refuses to start without one of at least 40 characters.
5. Wait for `CASTING_CALL_READY` in container logs. The script starts Ollama, warms the cached model, starts the authenticated gateway, and checks health automatically.
6. A new Pod has a new proxy hostname. Update the ElevenLabs custom LLM base URL to `https://POD_ID-8000.proxy.runpod.net/v1` and relevant n8n chat-completion URLs to `https://POD_ID-8000.proxy.runpod.net/v1/chat/completions`. Keep the matching bearer token in each service's credential settings. Those client settings were not changed during the template test. The existing operations record states that the shared n8n HTTP credential still contains the previous Pod token; this mismatch remains unresolved and must be corrected before an n8n workflow test.
7. Stop the Pod when the session is finished. An idle or failed Pod can still incur compute charges until stopped; this template does not schedule automatic shutdown.

Creating a template is separate from attaching account storage and supplying credentials. This version automates service startup, but does not yet provide a completely unattended launch of the existing voice integration.

## Persistent files

| Path | Purpose |
|---|---|
| `/workspace/casting-call-runtime/ollama-0.40.16/` | Pinned, cached Ollama binary and libraries, approximately 2.4 GiB |
| `/workspace/casting-call-models/` | Existing Qwen3.5 9B model files, approximately 6.2 GiB |
| `/workspace/casting-call-venv/` | Existing Python environment, approximately 314 MiB |
| `/workspace/casting-call-template/v1/start.py` | New foreground service supervisor and automatic warm-up |
| `/workspace/casting-call-template/v1/casting_call_gateway.py` | Snapshot of the existing authenticated JSON/SSE gateway |
| `/workspace/casting-call-logs/POD_ID/` | Per-Pod service logs |

The startup script performs no installation or model download. It exits with a clear error if required persistent files are missing. It shuts down the companion service if either process exits. The gateway retains its existing behavior; this is a launch improvement, not a broader gateway redesign.

## Validation

Fresh test Pod: `4sbc0p8wru38m2`, created from the saved template at 11:20:11 UTC (6:20:11 AM Eastern) on 17 November 2026. Container startup began at 11:20:13; readiness was logged at 11:21:23, approximately 70 seconds after the startup script began.

All 13 checks in `verification.json` passed:

- Missing and incorrect credentials rejected with HTTP 401, both locally and through the public RunPod proxy.
- Authenticated health checks passed through both routes.
- JSON completions returned the requested synthetic marker through both routes.
- SSE responses used `text/event-stream`, returned the marker, and ended with `[DONE]` through both routes.
- Qwen3.5 9B was resident on the GPU (5,862,210,928 bytes reported in VRAM).

The warm public JSON request took 0.329 seconds; the public stream returned its first text in 0.512 seconds and completed in 0.56 seconds. These are small synthetic checks from the Pod through the public proxy, not a voice-latency benchmark or an ElevenLabs end-to-end call.

Python urllib's default user agent initially received a Cloudflare 1010 rejection. Using the descriptive `CastingCall-Template-Check/1.0` user agent reached the gateway; curl also reached it. This was a verification-client issue, and did not require gateway changes.

Tests used a newly generated temporary token. Both temporary Pods were stopped and then removed after validation; their network volume and the saved template remain. Original Casting Call Pods were not deleted. The original Pod could not resume because its host lacked a free GPU, which is why validation used a fresh machine.

## Credential limitation

Automatic approval review rejected retrieving the existing API token from the original Pod and persisting it on the shared network volume, because that credential access and storage were not explicitly authorized. The fresh template test completed using a new temporary credential.

No credential is included in this source snapshot. The remaining integration step is to supply the existing gateway token at launch, or explicitly authorize its secure reuse before automating that part.

## Recovery files

- `template.json`: private template configuration, without credentials.
- `launch.example.json`: launch configuration with the correct volume, data center, and GPU. Fill its empty token field using a secure credential mechanism before deployment.
- `start.py` and `casting_call_gateway.py`: deployed Python source.
- `install-runtime.sh`: recovery recipe for the same pinned Ollama release. Normal launches do not run it.
- `requirements.txt`: direct Python package versions observed in the working persistent environment. Transitive dependencies are not a complete lockfile.
- `verify.py`: synthetic authentication, JSON, SSE, and GPU checks. Run in a test Pod with `CASTING_CALL_API_TOKEN` set.
- `verification.json`: successful fresh-launch test report.
- `SHA256SUMS`: source checksums.

Ollama release source: https://github.com/ollama/ollama/releases/tag/v0.40.16

Downloaded Linux amd64 archive SHA-256: `87bfafb2acbc89b2e6a1be0a9043de6aa75fb450696f86bc426e65fc448f788d`, verified before extraction. Model weights, the runtime binary, Python environment, and credentials are not included in this source snapshot.
