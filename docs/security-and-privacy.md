# Security and privacy requirements

- Prototype only, with fictional or deliberately non-sensitive adult demo content.
- Service credentials stay in trusted server-side vaults; never GitHub, browser code, logs, or system prompts.
- Validate ElevenLabs webhook HMAC/signature against the raw request body, timestamp tolerance, and replay conditions before writing transcripts.
- Store original transcript independently from AI-generated notes; preserve turn references.
- RLS is enabled and access to the four Backstage tables is revoked from `anon` and `authenticated`. The missing-policy advisor is expected under this private-by-default policy.
- No participant Dotes are approved, shared, or transferred to an AI Rep.
- Configure and test retention/deletion before handling real participant content. Current database schema does not automatically expire records.
- Review n8n run logs, backups, and provider retention before making privacy promises.
- Do not collect youth or sensitive data during these tests.
