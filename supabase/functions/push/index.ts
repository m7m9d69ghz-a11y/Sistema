// Kairós · notificaciones y clave pública
// Despliega como función "push" con "Verify JWT" en OFF.
//  - GET  .../push?key=1      → devuelve la clave pública (la crea la primera vez)
//  - POST .../push  (cada 5 min con Cron) → envía los avisos que tocan
import { createClient } from "npm:@supabase/supabase-js@2";
import webpush from "npm:web-push@3.6.7";

const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
const cors = { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "content-type, authorization, apikey", "Access-Control-Allow-Methods": "GET, POST, OPTIONS" };

async function keys() {
  const { data } = await db.from("app_keys").select("name,value").in("name", ["vapid_pub", "vapid_priv"]);
  const m: Record<string, string> = {};
  for (const r of data || []) m[r.name] = r.value;
  if (m.vapid_pub && m.vapid_priv) return m;
  const k = webpush.generateVAPIDKeys();
  await db.from("app_keys").upsert([{ name: "vapid_pub", value: k.publicKey }, { name: "vapid_priv", value: k.privateKey }]);
  return { vapid_pub: k.publicKey, vapid_priv: k.privateKey };
}
const local = (tz: string) => {
  const p = new Intl.DateTimeFormat("en-CA", { timeZone: tz, year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit", hour12: false }).formatToParts(new Date());
  const g = (t: string) => p.find((x) => x.type === t)!.value;
  return { d: `${g("year")}-${g("month")}-${g("day")}`, m: (+g("hour") % 24) * 60 + +g("minute") };
};
const addD = (d: string, k: number) => { const x = new Date(d + "T12:00:00Z"); x.setUTCDate(x.getUTCDate() + k); return x.toISOString().slice(0, 10); };
const mins = (h: string) => { const [a, b] = h.split(":").map(Number); return a * 60 + b; };
const eur = (v: number) => (Math.round(v * 100) / 100).toLocaleString("es-ES") + " €";
const plain = (s: string) => String(s || "").replace(/@\{[\w-]+\}/g, "");

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors });
  const K = await keys();
  if (new URL(req.url).searchParams.get("key")) return new Response(JSON.stringify({ key: K.vapid_pub }), { headers: { ...cors, "Content-Type": "application/json" } });
  webpush.setVapidDetails("mailto:kairos@example.com", K.vapid_pub, K.vapid_priv);
  const { data: subs } = await db.from("push_subs").select("user_id,endpoint,sub,tz");
  const byU: Record<string, any[]> = {};
  for (const s of subs || []) (byU[s.user_id] = byU[s.user_id] || []).push(s);
  let sent = 0;
  for (const [uid, S] of Object.entries(byU)) {
    const tz = S[0].tz || "Europe/Rome", now = local(tz);
    const { data: rows } = await db.from("nodes").select("data").eq("user_id", uid).eq("deleted", false);
    const N = (rows || []).map((r: any) => r.data).filter((n: any) => n && n.estado !== "archivo");
    const msgs: { k: string; title: string; body: string; url?: string }[] = [];
    // A) 15 minutos antes de turnos, citas, bloques y tareas con hora
    for (const n of N) {
      if (n.fecha !== now.d || !n.hora || n.estado === "hecho") continue;
      if (!["turno", "cita", "bloque", "tarea"].includes(n.tipo)) continue;
      const dm = mins(n.hora) - now.m;
      if (dm >= 10 && dm <= 16) msgs.push({ k: "a:" + n.id + ":" + n.fecha + n.hora, title: n.tipo === "turno" ? "Turno a las " + n.hora : plain(n.text), body: n.tipo === "turno" ? "Empieza en 15 minutos" + (n.fin ? " · hasta las " + n.fin : "") : "A las " + n.hora + (n.lugar ? " · " + n.lugar : ""), url: "./?open=" + encodeURIComponent(n.id) });
    }
    // B) Resumen de la mañana a las 8:00
    if (now.m >= 480 && now.m < 490) {
      const T = N.filter((n: any) => (n.tipo === "tarea" || n.tipo === "cita") && n.fecha && n.fecha <= now.d && ["pendiente", "en curso"].includes(n.estado));
      const tu = N.find((n: any) => n.tipo === "turno" && n.fecha === now.d && n.hora);
      const lim = N.filter((n: any) => n.limite === now.d && n.estado !== "hecho" && ["tarea", "proyecto"].includes(n.tipo));
      const pay = N.filter((n: any) => n.tipo === "fijo" && n.proximo === addD(now.d, 1) && n.mov !== "ingreso");
      const parts = [T.length ? T.length + (T.length === 1 ? " tarea" : " tareas") : "", tu ? "turno " + tu.hora + (tu.fin ? "–" + tu.fin : "") : "", lim.length ? lim.length + " vence" + (lim.length === 1 ? "" : "n") + " hoy" : "", pay.length ? "mañana pagas " + eur(pay.reduce((a: number, f: any) => a + (+f.importe || 0), 0)) : ""].filter(Boolean);
      if (parts.length) msgs.push({ k: "d:" + now.d, title: "Tu día", body: parts.join(" · "), url: "./?v=hoy" });
    }
    for (const m of msgs) {
      const { error } = await db.from("push_log").insert({ user_id: uid, k: m.k });
      if (error) continue; // ya enviado
      for (const s of S) {
        try { await webpush.sendNotification(s.sub, JSON.stringify({ title: m.title, body: m.body, url: m.url || "./?v=hoy" })); sent++; }
        catch (e: any) { if (e && (e.statusCode === 404 || e.statusCode === 410)) await db.from("push_subs").delete().eq("user_id", uid).eq("endpoint", s.endpoint); }
      }
    }
  }
  await db.from("push_log").delete().lt("at", new Date(Date.now() - 3 * 864e5).toISOString());
  return new Response(JSON.stringify({ sent }), { headers: { ...cors, "Content-Type": "application/json" } });
});
