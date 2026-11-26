# Melu | First Act fictional AI Rep

Melu's private AI Rep was the **first** Gameshow Lab voice demonstration. It uses a static snapshot of six `My group` Dotes marked Rep Yes out of seven canonical fictional Dotes stored privately in Supabase. Dote 4 is excluded, and the agent passed simulated tests of refusal and narrative synthesis.

**Important:** Its permitted Dotes are all group-only; the existing agent is authenticated and is for internal private demo use, not public-facing output. The Jessi/Cyrus tests uncovered an audience-leak risk when group content is present in an agent's context, even with prompt guardrails. Do not use Melu's snapshot for public drafts. Build source filtering for the actual target audience before making Melu publicly accessible.

- [Full original Melu development and voice-test notes](../../docs/melu-ai-rep-demo.md)
- [Supabase Melu Dotes and permissions notebook](https://supabase.com/dashboard/project/fpmpjammhmlpqfnkcfwp/explorer/notebook/3299f0e7-d483-4ad6-bc87-b3a15ac7554b)
- ElevenLabs agent `agent_2001m7k7eze1emevh36dcn13jcne` (private).
