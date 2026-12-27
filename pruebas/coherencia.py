# python3 pruebas/coherencia.py 60 [ia]
# Recorre todos los ejercicios eligiendo siempre lo menos visto y vigila que todo tenga sentido
import puerta
import largo
from playwright.sync_api import sync_playwright
import subprocess,time,json,sys,re,os,shutil
D='/tmp/coh';shutil.rmtree(D,ignore_errors=True);os.mkdir(D)
h=open('index.html').read();a="  const CH = {\n";assert h.count(a)==1
open(D+'/index.html','w').write(h.replace(a,"  window.__c = () => ({ CH, T, S, val, P, C, draw, set, abre, llevaCue, sabido });\n"+a))
srv=subprocess.Popen(['python3','-m','http.server','8142','-d',D],stdout=-3,stderr=-3);time.sleep(1)
RONDAS=int(sys.argv[1]) if len(sys.argv)>1 else 260
JS="""async ([R,IA])=>{const $=q=>document.querySelector(q),$$=q=>[...document.querySelectorAll(q)],V={},mal={},G={},sleep=()=>new Promise(r=>setTimeout(r,0));let sem=7;const rnd=()=>(sem=(sem*16807)%2147483647)/2147483647;
const M=['proc','eco','lim','ami','esp','tes','arr','prac','fre','calma','lleg','alba','foco','plan','med','reto','sos'];const apunta=(k,t)=>{mal[k]=mal[k]||t};
for(const m of M)for(let n=0;n<R;n++){
 if(n%9===0)await sleep();if(n%3===0){const {C,P}=window.__c();C.l.forEach(x=>x.t-=108e6);if(P.alb0!==1){if(m==="plan"&&n%6===0)P.org=undefined;P.med={n:'Prueba',w:'x',b:'y',c:'Cierre',f:Date.now(),p:[{t:'a',q:'b',o:['c','d'],e:0,h:0},{t:'a',q:'b',o:['c','d'],e:1,h:0},{t:'a',q:'b',o:[],e:0,h:1}]}}}
 if($('footer [data-opr]'))$('footer [data-opr]').click();while($('.top .ic'))$('.top .ic').click();if($('nav [data-v=home]'))$('nav [data-v=home]').click();
 if(!$('nav [data-v=home]')){if($('[data-vuelvo]'))$('[data-vuelvo]').click();if($('[data-close]'))$('[data-close]').click();if($('footer [data-opr]'))$('footer [data-opr]').click();while($('.top .ic'))$('.top .ic').click()}
 (m==='sos'?$('nav [data-ex=sos]'):$(`main .tar[data-ex=${m}]`)).click();
 const g=$(`main .opt[data-ex=${m}]`);if(g)g.click();const e=$('footer [data-como=nuevo]');if(e)e.click();
 const gui=[];let i=0;const ult=[];
 while(i++<70){const {CH,T,S,val}=window.__c();if(S.v!=='sos'||!T){if(S.v==='ayuda'){gui.push('→ AYUDA')}break}
  const s=T.s,c=CH[s],t=$('main').innerText,k=T.modo+'.'+s;if(/undefined|null|NaN|\\[object/.test(t))apunta(k,'texto roto: '+t.slice(0,120));
  const q=$('main h2').innerText,uno=$('main').innerText.includes('Puedes marcar varias');
  if(uno&&/\\b(elige una|escoge una|una sola|la primera|el primer|la que más|lo que más|¿cuál es)\\b/i.test(q))apunta(k,'pide una y deja varias: '+t.split('Puedes marcar varias')[0].slice(-230));
  if($('main').scrollWidth>$('main').clientWidth)apunta(k,'se sale de ancho');
  if(!$('main [data-co],main [data-cv],#ch,footer [data-co],#cvx')){apunta(k,'sin salida: '+t.slice(0,80));break}
  {const b=$$('button,input,textarea').filter(x=>!x.closest('nav')&&x.offsetParent).map(x=>(x.innerText||x.placeholder||x.getAttribute('aria-label')||'').trim()).filter(Boolean),d=b.find((x,j)=>b.indexOf(x)!==j);if(d)apunta(k,'repetido en pantalla: '+d);const id=$$('[id]').map(x=>x.id),e=id.find((x,j)=>id.indexOf(x)!==j);if(e)apunta(k,'id repetido: '+e)}
  if(IA&&$('[data-iap]')&&!(T.ia||{})[s]){T.ia={...(T.ia||{}),[s]:[1,2].map(q=>'Una idea '+q+' de '+s+' '+Math.floor(rnd()*1e9))};window.__c().draw();continue}
  ult.push(s);const v=V[k]=V[k]||{};let r;
  if($('#ch')){const l=$$('main [data-ej]');if(!l.length&&!$('#ch').value)apunta(k,'sin ejemplos');const x=l.length?l.reduce((a,b)=>(v[a.dataset.tx]||0)<=(v[b.dataset.tx]||0)?a:b):null;if(x){v[x.dataset.tx]=(v[x.dataset.tx]||0)+1;x.click();if(!c.solo&&!c.pre)for(let j=0;j<2;j++)if(rnd()<.5)l[Math.floor(rnd()*l.length)].click()}if(!$('#ch').value.trim())$('#ch').value='algo';r=$('#ch').value;$('[data-ct]').click()}
  else if($('main [data-cv]')){const l=$$('main [data-cv]');l.forEach(x=>v[x.dataset.cv]=v[x.dataset.cv]||0);const x=[...l].sort((a,b)=>v[a.dataset.cv]-v[b.dataset.cv]||rnd()-.5)[0];x.click();v[x.dataset.cv]++;if(rnd()<.35)l[Math.floor(rnd()*l.length)].click();const p=$$('main [data-cv][aria-pressed=true]').map(x=>x.dataset.cv);
   if(!p.length)x.click();const p2=$$('main [data-cv][aria-pressed=true]').map(x=>x.dataset.cv);if(c.uno&&p2.length>1)apunta(k,'marca varias y es una');const no=p2.filter(x=>/^(Nada\\b|Ningun|No lo sé$|No lo sé todavía|No lo tengo|A ningún|Todavía no me|Casi nada|No, no es)/.test(x));if(no.length&&p2.length>1)apunta(k,'«'+no[0]+'» junto a otra: '+p2.join(' + '));r=p2.join(' + ');$('[data-cm]').click()}
  else{const l=$$('main [data-co],footer [data-co]');l.forEach(x=>v[x.dataset.co]=v[x.dataset.co]||0);const x=[...l].sort((a,b)=>v[a.dataset.co]-v[b.dataset.co]||rnd()-.5)[0];v[x.dataset.co]++;r=x.dataset.co;x.click()}
  gui.push(k+' | '+t.replace(/\\n+/g,' / ').slice(0,260)+' ==> '+r);
  const t2=window.__c().T;if(t2&&t2.s===s&&!/xUno|oUno|aDiez/.test(s)&&$('.falta')&&$('.falta').innerText)apunta(k,'no avanza: '+$('.falta').innerText)}
 if(i>=69&&new Set(ult.slice(-40)).size>14)apunta(m,'más de 70 pasos: '+ult.slice(-12).join(' '));
 if(n<4||n%40===0)(G[m]=G[m]||[]).push(gui)}
const {CH}=window.__c();const vis=new Set(Object.keys(V).map(k=>k.split('.')[1]));const nv=[];for(const k in V)for(const o in V[k])if(!V[k][o])nv.push(k+': '+o);
return {pantallas:vis.size,total:Object.keys(CH).length,sin:Object.keys(CH).filter(k=>!vis.has(k)),nv,mal,G}}"""
try:
 with sync_playwright() as p:
    g=p.chromium.launch().new_context(viewport={'width':390,'height':760},locale='es-ES',timezone_id='Europe/Rome').new_page();g.set_default_timeout(400000);E=[]
    g.on('pageerror',lambda e:E.append(str(e)[:200]));g.on('console',lambda m:m.type=='error' and E.append(m.text[:300]))
    IA='ia' in sys.argv
    g.context.route('https://api.anthropic.com/**',lambda r:r.fulfill(status=500,json={},headers={'access-control-allow-origin':'*','access-control-allow-headers':'*'}))
    g.goto('http://localhost:8142/index.html')
    if IA: g.evaluate("()=>{localStorage['sys.ck']=JSON.stringify('sk-ant-api03-'+'x'.repeat(40));localStorage['dia.ajustes']=JSON.stringify({av:[],ia:1})}");g.goto('http://localhost:8142/index.html')
    r=g.evaluate(JS,[RONDAS,IA]);E=[x for x in E if '500' not in x and '404' not in x]
finally: srv.kill()
json.dump(r['G'],open('/tmp/guiones.json','w'),ensure_ascii=False,indent=0)
print('pantallas vistas',r['pantallas'],'de',r['total'],'| sin ver:',', '.join(r['sin']))
print('respuestas sin probar',len(r['nv']),r['nv'][:12])
for k,v in r['mal'].items(): print('FALLO',k,'→',v)
print('errores',sorted(set(E))[:5]);print('fallos',len(r['mal'])+len(set(E)))
