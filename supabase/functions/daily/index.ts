// Kairós · automatizaciones en el servidor (con la app cerrada)
// Despliega como función "daily" con "Verify JWT" en OFF.
// Programa en Cron cada hora: "0 * * * *" (POST a la función daily).
// Hace lo mismo que la app al abrirse: apunta los pagos/cobros fijos del día
// y aparta la cuota mensual de tus ahorros. Usa los mismos identificadores
// que la app, así que nunca se duplica aunque los dos lo hagan.
import { createClient } from "npm:@supabase/supabase-js@2";

const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
const pad = (n: number) => String(n).padStart(2, "0");
const ymd = (d: Date) => d.getUTCFullYear() + "-" + pad(d.getUTCMonth() + 1) + "-" + pad(d.getUTCDate());
const toD = (s: string) => new Date(s + "T12:00:00Z");
const dayIn = (y: number, m: number, d: number) => { const last = new Date(Date.UTC(y, m + 1, 0)).getUTCDate(); return ymd(new Date(Date.UTC(y, m, Math.min(d, last), 12))); };
const fxNext = (f: any, s: string) => { const fr = f.frec || "mensual"; const d = toD(s); if (fr === "semanal") { d.setUTCDate(d.getUTCDate() + 7); return ymd(d); } const k = fr === "trimestral" ? 3 : fr === "anual" ? 12 : 1; return dayIn(d.getUTCFullYear(), d.getUTCMonth() + k, f.diaPago || d.getUTCDate()); };
const plain = (s: string) => String(s || "").replace(/@\{[\w-]+\}/g, "");
const localDay = (tz: string) => new Intl.DateTimeFormat("en-CA", { timeZone: tz, year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date());

Deno.serve(async () => {
  const { data: toks } = await db.from("tokens").select("user_id,tz");
  const { data: subs } = await db.from("push_subs").select("user_id,tz");
  const { data: us } = await db.from("nodes").select("user_id").eq("id", "cfg-app");
  const users: Record<string, string> = {};
  for (const r of us || []) users[r.user_id] = "Europe/Rome";
  for (const r of [...(toks || []), ...(subs || [])]) users[r.user_id] = r.tz || "Europe/Rome";
  let made = 0;
  for (const [uid, tz] of Object.entries(users)) {
    const t = localDay(tz), M = t.slice(0, 7), now = Date.now();
    const { data: rows } = await db.from("nodes").select("id,data").eq("user_id", uid).eq("deleted", false);
    const N = new Map<string, any>((rows || []).map((r: any) => [r.id, r.data]));
    const up: any[] = [];
    const put = (n: any) => { n.upd = now; N.set(n.id, n); up.push({ user_id: uid, id: n.id, data: n, upd: now, deleted: false }); };
    for (const f0 of [...N.values()]) {
      if (!f0 || f0.tipo !== "fijo" || f0.estado === "archivo" || !f0.proximo) continue;
      const f = { ...f0 }; let ch = false, g = 0;
      while (f.proximo && f.proximo <= t && g++ < 60) {
        if (f.limite && f.proximo > f.limite) { f.proximo = null; f.estado = "archivo"; ch = true; break; }
        const id = "fx" + f.id + "-" + f.proximo;
        if ((!f.autoDesde || f.proximo >= f.autoDesde) && !N.has(id) && ![...N.values()].some((x: any) => x && x.tipo === "gasto" && x.fijo === f.id && x.fecha === f.proximo && x.estado !== "archivo")) {
          put({ id, parent: null, orden: now, text: plain(f.text), body: "", tipo: "gasto", mov: f.mov === "ingreso" ? "ingreso" : "gasto", importe: f.importe || 0, cat: f.cat || null, fecha: f.proximo, hora: null, fin: null, estado: "pendiente", perfil: f.perfil || null, sinArea: !f.perfil, fijo: f.id, proyecto: null, refs: [], creado: now, dia: t });
          made++;
        }
        f.proximo = fxNext(f, f.proximo); ch = true;
      }
      if (ch) put(f);
    }
    for (const m0 of [...N.values()]) {
      if (!m0 || m0.tipo !== "meta" || m0.estado === "archivo" || m0.estado === "hecho") continue;
      const c = +m0.cuota || 0; if (!c || !m0.cuotaMes || m0.cuotaMes >= M) continue;
      const m = { ...m0 }; let k = m.cuotaMes, g = 0;
      while (k < M && g++ < 120) {
        const d = new Date(Date.UTC(+k.slice(0, 4), +k.slice(5, 7), 1, 12)); k = d.getUTCFullYear() + "-" + pad(d.getUTCMonth() + 1);
        let v = (m.ahorrado || 0) + c; if (m.objetivo) v = Math.min(v, m.objetivo);
        const add = Math.round((v - (m.ahorrado || 0)) * 100) / 100; m.ahorrado = Math.round(v * 100) / 100;
        const id = "ah" + m.id + "-" + k;
        if (add > 0 && !N.has(id)) { put({ id, parent: null, orden: now, text: "Ahorro: " + plain(m.text), body: "", tipo: "traspaso", dir: "a", meta: m.id, importe: add, fecha: k + "-01", estado: "hecho", sinArea: true, refs: [], creado: now, dia: t }); made++; }
      }
      m.cuotaMes = M; put(m);
    }
    if (up.length) await db.from("nodes").upsert(up, { onConflict: "user_id,id" });
  }
  return new Response(JSON.stringify({ made }), { headers: { "Content-Type": "application/json" } });
});
