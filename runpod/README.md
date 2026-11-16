# Runpod inference host

The language model is Qwen3.5 9B served by Ollama through a small authenticated OpenAI-compatible gateway, previously hosted on an NVIDIA RTX 4090 in Runpod.

- Current voice-ready Pod: `bycnvvuy1j0qr5` (stopped after the first successful test).
- Network volume: `rm9hutpbm3`, 20GB, region EU-RO-1, mounted at `/workspace`.
- Gateway path used by n8n: `/v1/chat/completions`.
- ElevenLabs config expects **base URL `/v1`**, not the full completions path.
- Restart bootstrap: `bash /workspace/casting-call-start.sh` on the active pod.
- Never place bearer tokens or keys in this repository.

GPU compute is separately billable when running. Network storage remains billable while retained. A stopped Pod may need replacement GPU capacity; its proxy URL can change.
