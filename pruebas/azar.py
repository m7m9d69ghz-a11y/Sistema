import largo
from playwright.sync_api import sync_playwright
from PIL import Image
import json,subprocess,time,random,sys
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
srv=subprocess.Popen(['python3','-m','http.server','8124','-d','.'],stdout=-3,stderr=-3);time.sleep(1)
U='http://localhost:8124/index.html'
SEED="""()=>{const N={},l=[];const T=['Mi pareja','El trabajo','El dinero'],P=['No me valoran','Tengo que poder con todo','Se va a enfadar'],R=['Me lo guardé','Contesté mal','Lo dije en calma'];
for(let i=1;i<40;i++){if(i%7==5)continue;const d=new Date(Date.now()-5*36e5-i*864e5),k=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
N[k]={upd:Date.now()-i*864e5,n:Math.max(1,Math.min(9,Math.round(7-i*.07+2*Math.sin(i*1.3)))),e:[['Agobio','Calma'],['Me siento dolido'],['Cansancio','Cariño']][i%3],m:'Agobio',r:{antes:7,luego:4,tantes:1,tluego:1},tipo:i%2?'hard':'calm',a:{},o:{tema:[T[i%3]],pens2:[P[i%3]],reac:i%2?[R[i%3]]:[],cedi:[i%3?'Hoy no cedí':'Cedí para no discutir'],ayer1:[i%2?'Lo hice':'Se me olvidó'],plan:['Si me piden algo más, digo "déjame mirarlo y te digo"']}};
if(i%4==0)l.push({t:Date.now()-i*864e5,modo:i%8?'proc':'prac',v:2,paso:'algo',tema:'El trabajo',siento:['Agobio'],fin:i%8?'Mejor':undefined,p:'x'})}
{const B={};for(const k in N){const n=N[k].n;B[k]={dormir:n>5?1:0,comer:n>3?1:0,mover:n>7?1:0,ducha:n>4?1:0,listo:n%2,paron:n>6?1:0};N[k].o.dorm=[n>5?'Bien':'Mal'];N[k].o.guar=[n>5?'No, lo he dicho':'Sí, algo pequeño']}localStorage.setItem('dia.base',JSON.stringify({upd:1,d:B}))}localStorage.setItem('dia.noches',JSON.stringify(N));localStorage.setItem('dia.calmas',JSON.stringify({upd:1,l}))}"""
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':390,'height':760},service_workers='block',locale='es-ES',timezone_id='Europe/Rome'); g=c.new_page(); g.set_default_timeout(3000); er=[]
    g.on('pageerror',lambda e:er.append(str(e)))
    g.goto(U)
    # recorrido al azar de todos los pasos
    res=g.evaluate("""async()=>{const $=q=>document.querySelector(q),$$=q=>[...document.querySelectorAll(q)],r=l=>l[Math.floor(Math.random()*l.length)];const vis={},len=[],mal=[],ancho=[];
     for(let n=0;n<500;n++){const m=r(['proc','sos','ens']);const s=$(m==='ens'?'[data-ens]':`[data-v=${m}]`);if(!s){mal.push('sin inicio '+$('#app').innerText.slice(0,80));break}s.click();let i=0;
      while(i++<90){const q=$('main h2');if(!q||$('.hola'))break;const t=$('#app').innerText;if(/undefined|null|NaN|\\[object/.test(t))mal.push(t.slice(0,300));vis[q.innerText]=(vis[q.innerText]||0)+1;const M=$('main');if(M.scrollWidth>M.clientWidth)ancho.push(q.innerText);
       if($('[data-vuelvo]')){$('[data-vuelvo]').click();continue}
       const a=$$('[data-cv]');if(a.length){a.forEach(x=>Math.random()<.3&&x.click());$('[data-cm]').click();continue}
       if($('#ch')){const e=$$('[data-ej]');if(e.length)r(e).click();if(/undefined/.test($('#ch').value))mal.push($('#ch').value);if(Math.random()<.02)window.F=(window.F||[]).concat($('#ch').value);if(!$('#ch').value&&$('[data-cs]')&&Math.random()<.5)$('[data-cs]').click();else $('[data-ct]').click();continue}
       if(Math.random()<.04&&$('[data-ca]')){$('[data-ca]').click();continue}
       const o=$$('[data-co]');if(!o.length){mal.push('SIN SALIDA '+t);break}r(o).click()}
      len.push(i);if(i>88){mal.push('largo '+m);$('[data-close]')?.click()}}
     return {pasos:Object.keys(vis).length,media:len.reduce((a,b)=>a+b,0)/len.length,max:Math.max(...len),mal:[...new Set(mal)].slice(0,8),ancho:[...new Set(ancho)],F:window.F}}""")
    print(json.dumps(res,ensure_ascii=False,indent=0)[:5000])
    # diario al azar
    g.evaluate(SEED); 
    vis=set(); im=[]
    for n in range(14):
        g.reload(); g.click('[data-start]'); k=0
        while k<40 and not g.query_selector('[data-reset]'):
            k+=1; h=g.inner_text('h2'); t=g.inner_text('#app')
            if 'undefined' in t or 'NaN' in t: print('MAL',h,t[:300])
            for _ in range(random.randint(1,4)):
                q=[x for x in g.query_selector_all('main [data-x],main [data-e],main [data-m],main [data-mas],main [data-m2],main [data-m3],main [data-masid]') if x.is_visible()]
                if q: random.choice(q).click()
            if g.query_selector('#r-antes'): g.fill('#r-antes',str(random.choice([2,5,9]))) 
            e=g.query_selector('main details summary')
            if e and random.random()<.5: e.click(); random.choice(g.query_selector_all('.ejm')).click() if g.query_selector('.ejm') else None
            if g.evaluate("(()=>{const m=document.querySelector('main');return m.scrollWidth>m.clientWidth})()"): print('ANCHO',h)
            if h not in vis: vis.add(h); f=f'pruebas/z{len(im)}.png'; g.evaluate("document.querySelector('main').scrollTop=0"); g.screenshot(path=f); im.append(f)
            if g.query_selector('[data-t]'): random.choice(g.query_selector_all('[data-t]')).click()
            else: g.click('[data-next]')
            hh=g.query_selector('.hint')
            if g.query_selector('h2') and g.inner_text('h2')==h and 'mañana' in h:
                g.click('main [data-g=plan] >> nth=0'); 
                if g.query_selector('#plansi'): g.fill('#plansi','')
        if n==0: g.screenshot(path='pruebas/zfin.png'); im.append('pruebas/zfin.png')
    print(len(vis),vis)
    g.reload(); g.screenshot(path='pruebas/zi.png'); im.append('pruebas/zi.png')
    g.click('nav [data-v=reg]'); g.set_viewport_size({'width':390,'height':2600}); g.screenshot(path='pruebas/zh.png'); g.set_viewport_size({'width':390,'height':760})
    g.click('[data-v=inf]'); g.fill('[data-f=d1]','2026-12-10'); g.screenshot(path='pruebas/ze.png'); im.append('pruebas/ze.png')
    with g.expect_download() as dl: g.click('[data-pdf]')
    dl.value.save_as('pruebas/inf2.pdf')
    g.click('.ic'); g.click('[data-v=aj]'); g.screenshot(path='pruebas/za.png'); im.append('pruebas/za.png')
    print('errores',er)
    W=7;H=-(-len(im)//W);O=Image.new('RGB',(400*W,770*H),'red')
    for i,f in enumerate(im):O.paste(Image.open(f),(400*(i%W),770*(i//W)))
    O.save('pruebas/zz.png')
srv.kill()
