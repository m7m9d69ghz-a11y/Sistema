// Kairós · captura desde Siri / Atajos
// Despliega como función "capture" con "Verify JWT" en OFF.
// El Atajo hace: POST https://TU-PROYECTO.supabase.co/functions/v1/capture
// con JSON {"t":"tu token","text":"lo que dictas"}. Llega a tu Inbox.
import { createClient } from "npm:@supabase/supabase-js@2";

const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
const cors = { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "content-type", "Access-Control-Allow-Methods": "POST, OPTIONS" };

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors });
  let b: any = {};
  try { b = await req.json(); } catch { /* vacío */ }
  const url = new URL(req.url);
  const t = String(b.t || url.searchParams.get("t") || "");
  const text = String(b.text || url.searchParams.get("text") || "").trim().slice(0, 500);
  if (!text) return new Response("Nada que guardar", { status: 400, headers: cors });
  const { data: tk } = await db.from("tokens").select("user_id").eq("token", t).maybeSingle();
  if (!tk) return new Response("Token no válido", { status: 401, headers: cors });
  const now = Date.now(), id = "s" + now.toString(36) + Math.random().toString(36).slice(2, 7);
  const node = { id, parent: null, orden: now, text, body: "", tipo: null, perfil: null, fecha: null, hora: null, fin: null, estado: "pendiente", proyecto: null, refs: [], creado: now, upd: now, dia: new Date().toISOString().slice(0, 10), via: "siri" };
  const { error } = await db.from("nodes").insert({ user_id: tk.user_id, id, data: node, upd: now, deleted: false });
  if (error) return new Response("Error: " + error.message, { status: 500, headers: cors });
  return new Response("Guardado en tu Inbox: " + text, { headers: cors });
});
