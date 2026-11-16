// Gameshow Casting Call: signed ElevenLabs post-call transcript intake.
// v0.1: fail closed; demo-only; original source first; NO automatic approval.
const AGENT_ID = "agent_6201m7f1823sebktc574vjt7vh17";
const encode = new TextEncoder();

function reply(code: number, body: Record<string, unknown>): Response {
  return new Response(JSON.stringify(body), { status: code,
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });
}
function timeSeconds(value: unknown): string | null {
  if (typeof value !== "number" || !Number.isFinite(value)) return null;
  const d = new Date(value * 1000);
  return Number.isFinite(d.getTime()) ? d.toISOString() : null;
}
async function verified(raw: string, signature: string, secret: string): Promise<boolean> {
  const tokens = Object.fromEntries(signature.split(",").map(x => {
    const p = x.trim().split("=");
    return [p[0], p.slice(1).join("=")];
  }));
  const stamp = tokens.t || "";
  const digest = (tokens.v0 || "").toLowerCase();
  if (!/^\d{10,13}$/.test(stamp) || !/^[0-9a-f]{64}$/.test(digest)) return false;
  const t = Number(stamp);
  const timestampSeconds = t > 1000000000000 ? Math.floor(t / 1000) : t;
  // Allow provider retries for up to 60 minutes; duplicate events are ignored.
  if (Math.abs(Date.now() / 1000 - timestampSeconds) > 3600) return false;
  const key = await crypto.subtle.importKey("raw", encode.encode(secret),
    { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const signed = await crypto.subtle.sign("HMAC", key, encode.encode(stamp + "." + raw));
  const expected = [...new Uint8Array(signed)].map(x => x.toString(16).padStart(2, "0")).join("");
  let mismatch = 0;
  for (let i = 0; i < expected.length; i++) mismatch |= expected.charCodeAt(i) ^ digest.charCodeAt(i);
  return mismatch === 0;
}
function dbHeaders(): Record<string, string> | null {
  let secretKey = "";
  try {
    const keys = Deno.env.get("SUPABASE_SECRET_KEYS");
    if (keys) secretKey = JSON.parse(keys).default || "";
  } catch { /* fallback to legacy key */ }
  if (!secretKey) secretKey = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") || "";
  if (!secretKey) return null;
  const headers: Record<string, string> = {
    "apikey": secretKey, "content-type": "application/json",
    "prefer": "resolution=ignore-duplicates,return=representation"
  };
  if (!secretKey.startsWith("sb_secret_")) headers.authorization = "Bearer " + secretKey;
  return headers;
}
async function dbRequest(path: string, options: RequestInit): Promise<unknown> {
  const url = Deno.env.get("SUPABASE_URL");
  if (!url) throw new Error("SUPABASE_URL not set");
  const res = await fetch(url + "/rest/v1/" + path, options);
  if (!res.ok) throw new Error("Database returned HTTP " + res.status);
  return await res.json();
}
Deno.serve(async (request: Request) => {
  if (request.method !== "POST") return reply(405, { error: "method_not_allowed" });
  const secret = Deno.env.get("ELEVENLABS_WEBHOOK_SECRET");
  if (!secret) return reply(503, { error: "webhook_not_configured" });
  if (Number(request.headers.get("content-length") || "0") > 512000)
    return reply(413, { error: "payload_too_large" });
  const raw = await request.text();
  if (encode.encode(raw).byteLength > 512000) return reply(413, { error: "payload_too_large" });
  if (!await verified(raw, request.headers.get("elevenlabs-signature") || "", secret))
    return reply(401, { error: "invalid_signature" });
  let event: Record<string, unknown>;
  try { event = JSON.parse(raw); }
  catch { return reply(400, { error: "invalid_json" }); }
  if (event.type !== "post_call_transcription") return reply(200, { ok: true, outcome: "ignored_event_type" });
  const data = event.data as Record<string, unknown> | undefined;
  if (!data || data.agent_id !== AGENT_ID) return reply(200, { ok: true, outcome: "ignored_agent" });
  const id = typeof data.conversation_id === "string" ? data.conversation_id : "";
  if (!/^conv_[a-z0-9]+$/i.test(id)) return reply(400, { error: "invalid_conversation_id" });
  if (data.status !== "done" || !Array.isArray(data.transcript))
    return reply(200, { ok: true, outcome: "ignored_incomplete_conversation" });
  const meta = (data.metadata && typeof data.metadata === "object")
    ? data.metadata as Record<string, unknown> : {};
  const start = (data.conversation_initiation_client_data && typeof data.conversation_initiation_client_data === "object")
    ? data.conversation_initiation_client_data as Record<string, unknown> : {};
  const sources = [meta.dynamic_variables, start.dynamic_variables, data.dynamic_variables];
  const explicitDemo = sources.some(v => v && typeof v === "object" &&
    ((v as Record<string, unknown>).backstage_demo === "true" ||
    (v as Record<string, unknown>).backstage_demo === true));
  const allowlist = new Set((Deno.env.get("BACKSTAGE_DEMO_CONVERSATION_IDS") || "")
    .split(",").map(x => x.trim()).filter(Boolean));
  const enabled = Deno.env.get("BACKSTAGE_DEMO_INGEST_ENABLED") === "true";
  if (!enabled || (!explicitDemo && !allowlist.has(id)))
    return reply(200, { ok: true, outcome: "ignored_not_opted_in" });
  const headers = dbHeaders();
  if (!headers) return reply(503, { error: "database_key_unavailable" });
  const cleanTranscript = (data.transcript as unknown[]).filter(v => v && typeof v === "object")
    .map(v => {
      const x = v as Record<string, unknown>;
      return { role: typeof x.role === "string" ? x.role : "other",
        message: typeof x.message === "string" ? x.message : "",
        time_in_call_secs: typeof x.time_in_call_secs === "number" ? x.time_in_call_secs : null };
    });
  const startTime = typeof meta.start_time_unix_secs === "number" ? meta.start_time_unix_secs : null;
  const duration = typeof meta.call_duration_secs === "number" ? meta.call_duration_secs : null;
  const startedAt = timeSeconds(startTime);
  const endedAt = startTime !== null && duration !== null ? timeSeconds(startTime + duration) : null;
  const row = {
    provider: "elevenlabs", provider_conversation_id: id,
    demo_only: true, demo_label: "Signed demo conversation",
    consent_context: "explicit_demo_opt_in",
    started_at: startedAt, ended_at: endedAt,
    agent_version: typeof data.version_id === "string" ? data.version_id : null,
    model_id: "qwen3.5:9b",
    source_metadata: {
      agent_id: AGENT_ID, event_timestamp: event.event_timestamp || null,
      webhook_type: "post_call_transcription",
      status: data.status
    },
    original_transcript: cleanTranscript,
    processing_status: "queued"
  };
  let savedId: string;
  let inserted = false;
  try {
    const rows = await dbRequest("backstage_conversations?on_conflict=provider_conversation_id&select=id", {
      method: "POST", headers, body: JSON.stringify([row])
    }) as Array<{ id: string }>;
    if (rows.length) { savedId = rows[0].id; inserted = true; }
    else {
      const found = await dbRequest("backstage_conversations?provider_conversation_id=eq." +
        encodeURIComponent(id) + "&select=id", {
          method: "GET", headers: { ...headers, "prefer": "return=representation" }
        }) as Array<{ id: string }>;
      if (!found.length) throw new Error("Could not locate existing conversation");
      savedId = found[0].id;
    }
    if (inserted) {
      const turns = cleanTranscript.map((x, index) => ({
        conversation_id: savedId,
        turn_index: index,
        speaker: x.role === "user" ? "participant" :
          ["agent","tool","system"].includes(x.role) ? x.role : "other",
        original_text: x.message,
        time_offset_ms: x.time_in_call_secs === null ? null :
          Math.max(0, Math.round(x.time_in_call_secs * 1000)),
        source_metadata: { provider_role: x.role }
      }));
      if (turns.length) await dbRequest("backstage_turns?on_conflict=conversation_id,turn_index", {
        method: "POST", headers, body: JSON.stringify(turns)
      });
    }
  } catch (e) {
    // Never emit transcript or sensitive provider response in logs.
    console.error("Backstage persistence failed", e instanceof Error ? e.message : "unknown");
    return reply(503, { error: "persistence_failed" });
  }
  // Downstream n8n enrichment is deliberately not yet activated; GPU may be stopped.
  return reply(200, { ok: true, outcome: inserted ? "queued" : "duplicate", conversation_id: id });
});