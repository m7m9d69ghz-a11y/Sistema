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
const MODELS = ["claude-haiku-5-5", "claude-sonnet-5-5", "claude-opus-5-5"];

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
  if (b.ping) return j({ ok: true });
  const body = {
    model: MODELS.includes(b.model) ? b.model : MODELS[0],
    max_tokens: Math.min(+b.max_tokens || 1500, 3000),
    system: String(b.system || "").slice(0, 60000),
    messages: Array.isArray(b.messages) ? b.messages.slice(-30) : [],
  };
  const r = await fetch("https://api.anthropic.com/v1/messages", {
    method: "POST",
    headers: { "content-type": "application/json", "x-api-key": key, "anthropic-version": "2023-06-01" },
    body: JSON.stringify(body),
  });
  const out = await r.text();
  return new Response(out, { status: r.status, headers: { ...cors, "content-type": "application/json" } });
});
