# First successful Casting Call voice prototype | 15 November 2026

- ElevenLabs agent: `agent_6201m7f1823sebktc574vjt7vh17`.
- First successful conversation: `conv_0001m7f2b091e42bbd1yhk7vvrfj`, 333 seconds, 29 messages.
- Custom LLM: Qwen3.5 9B via Runpod, with model serving through Ollama and a bearer-protected OpenAI-compatible gateway.
- Voice: Eric, voice ID `cjVigY5qzO86Huf0OWal`; TTS `eleven_v4_turbo`; expressive mode enabled in v1.
- Runpod RTX 4090 Pod `bycnvvuy1j0qr5`, stopped after testing, with model files retained on independent 20GB network volume `rm9hutpbm3`.
- n8n synthetic workflows `02WvafGnqsoLXSVF` and `zLqkkfScBj5rxTVe` are separate, manual/inactive; not part of the live voice loop.
- The first call revealed exaggerated praise, excessive interviewing, and a mistaken claim that inability to save prevents drafting a Dote.

The open-weight Qwen language model does **not** make the full stack open source: ElevenLabs is a proprietary voice service. Do not place credentials or transcripts in Git.

## Next steps
Develop a revised natural conversational prompt, improve voice delivery, and connect completed conversations to editable, source-grounded, unapproved Backstage drafts.
