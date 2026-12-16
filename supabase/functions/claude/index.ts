// Kairós · Claude seguro
// Despliega como función "claude" con "Verify JWT" ACTIVADO (solo tu cuenta puede usarla).
// Guarda tu clave en Edge Functions → Secrets con el nombre ANTHROPIC_API_KEY.
// Opcional: secreto ALLOWED_EMAILS = tu email (separados por comas) para que nadie más la use.
import { createClient } from "npm:@supabase/supabase-js@2";

const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, apikey, content-type, x-client-info",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
// Pensada para no tener que tocarla: acepta cualquier modelo de Claude que pida la app
// y pasa las opciones nuevas de la API (herramientas, streaming, pensamiento…).
// Ajustes opcionales en Secrets: CLAUDE_MODEL (modelo por defecto), MAX_TOKENS (tope por respuesta, 8000 por defecto).
const VERSION = 2;
const OK_MODEL = /^claude-[a-z0-9.-]{3,60}$/;

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors });
  const j = (o: unknown, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { ...cors, "content-type": "application/json" } });
  const key = Deno.env.get("ANTHROPIC_API_KEY");
  if (!key) return j({ error: { message: "Falta la clave ANTHROPIC_API_KEY en los secretos de Supabase" } }, 500);
  const auth = req.headers.get("authorization") || "";
  const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_ANON_KEY")!, { global: { headers: { Authorization: auth } } });
  const { data: u } = await sb.auth.getUser();
  if (!u?.user) return j({ error: { message: "Inicia sesión en Kairós" } }, 401);
  const allow = (Deno.env.get("ALLOWED_EMAILS") || "").split(",").map((s) => s.trim().toLowerCase()).filter(Boolean);
  if (allow.length && !allow.includes((u.user.email || "").toLowerCase())) return j({ error: { message: "Esta cuenta no puede usar Claude" } }, 403);
  let b: any = {};
  try { b = await req.json(); } catch { return j({ error: { message: "Petición no válida" } }, 400); }
  if (b.ping) return j({ ok: true, v: VERSION });
  const cap = +(Deno.env.get("MAX_TOKENS") || 8000);
  const def = Deno.env.get("CLAUDE_MODEL") || "claude-haiku-5-5";
  const body: any = {
    model: OK_MODEL.test(String(b.model || "")) ? b.model : def,
    max_tokens: Math.min(+b.max_tokens || 1500, cap),
    messages: Array.isArray(b.messages) ? b.messages.slice(-60) : [],
  };
  if (typeof b.system === "string") body.system = b.system.slice(0, 100000);
  else if (Array.isArray(b.system)) body.system = b.system;
  for (const k of ["tools", "tool_choice", "temperature", "stop_sequences", "thinking", "stream"]) if (b[k] !== undefined) body[k] = b[k];
  const h: Record<string, string> = { "content-type": "application/json", "x-api-key": key, "anthropic-version": "2023-06-01" };
  if (typeof b.beta === "string" && /^[a-z0-9,._-]{1,300}$/i.test(b.beta)) h["anthropic-beta"] = b.beta;
  const r = await fetch("https://api.anthropic.com/v1/messages", { method: "POST", headers: h, body: JSON.stringify(body) });
  return new Response(r.body, { status: r.status, headers: { ...cors, "content-type": r.headers.get("content-type") || "application/json" } });
});
