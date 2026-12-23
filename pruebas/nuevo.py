# Lo de la 287: Arranque, conversaciones pendientes, semana, Claude (simulado) y Todos desplegable
from playwright.sync_api import sync_playwright
import subprocess,time,json
seed=open('pruebas/azar.py').read().split('SEED="""')[1].split('"""')[0]
srv=subprocess.Popen(['python3','-m','http.server','8131','-d','.'],stdout=-3,stderr=-3);time.sleep(1)
mal=0;ERR=[];LL=[]
def ok(n,c):
    global mal
    if not c: mal+=1
    print('ok ' if c else 'FALLO',n)
RESP={'v':None}
def ruta(r):
    if r.request.method=='OPTIONS': return r.fulfill(status=200,headers={'access-control-allow-origin':'*','access-control-allow-headers':'*'})
    H={'access-control-allow-origin':'*'}
    u=r.request.url
    if 'functions/v1/claude' in u:
        b=json.loads(r.request.post_data);LL.append(b)
        if b.get('ping'): return r.fulfill(status=200,json={'ok':True},headers=H)
        v=RESP['v']
        if v==500: return r.fulfill(status=500,json={'error':{'message':'fallo'}},headers=H)
        return r.fulfill(status=200,json={'content':[{'type':'text','text':v}]},headers=H)
    if '/auth/' in u: return r.fulfill(status=200,json={'access_token':'t','refresh_token':'r','expires_in':3600,'user':{'id':'u'}},headers=H)
    return r.fulfill(status=200,json=[],headers=H)
try:
 with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':760},service_workers='block',locale='es-ES',timezone_id='Europe/Rome');g=cx.new_page();g.add_init_script("localStorage['dia.cats']='[0,1,2,3]'");g.add_init_script("setInterval(()=>{const q=document.querySelector('footer [data-opr]');q&&q.click()},15)");g.set_default_timeout(3000)
    g.on('pageerror',lambda e:ERR.append(str(e)));g.on('console',lambda m:m.type=='error' and 'Error' in m.text and ERR.append(m.text[:300]))
    cx.route('**/x.supabase.co/**',ruta)
    g.goto('http://localhost:8131/index.html');g.evaluate(seed)
    g.evaluate("""()=>{const c=JSON.parse(localStorage['dia.calmas']);const n=Date.now();c.l.push({t:n-864e5,modo:'proc',v:2,paso:'x',siento:['Agobio'],hacer:'Decirlo',cuando:'Esta noche',frase:'Necesito que me avises antes',fin:'Mejor'});const w=new Date(n-18e6);w.setHours(12,0,0,0);w.setDate(w.getDate()-w.getDay());c.l.push({t:+w,modo:'proc',v:2,paso:'SECRETO',siento:['Agobio'],seguro:'Sí, o no estoy seguro',extremo:'Quiero dejar de sentir'});localStorage['dia.calmas']=JSON.stringify(c)}""")
    g.reload();c=g.click;t=lambda:g.inner_text('main');n=0
    def s(x): g.wait_for_timeout(350);g.screenshot(path=f'pruebas/N{x}.png')
    s('inicio');g.wait_for_timeout(5);s('todos');ok('todas a la vista',g.locator('.cat .tar').count()==15);c('[data-cat="1"]');ok('se pliega',g.locator('.cat .tar').count()==9 and 'Calma, Freno' in t());c('[data-cat="1"]')
    ok('pendiente en inicio','Necesito que me avises antes' in t())
    g.wait_for_timeout(5);c('[data-ex=arr]');c('[data-como=nuevo]');c('[data-co^="Tengo mil"]');g.fill('#ch','recoger la casa, contestar a Ana\nplan del negocio');c('[data-ct]');s('una');ok('tres cosas',g.locator('[data-co]').count()>=4);c('[data-co="Plan del negocio"]');ok('sigue a freno','frena' in t());g.click('[data-close]')
    ok('sigue abierta',g.locator('.cat .tar').count()==15)
    c('[data-ex=arr]');c('footer [data-como=nuevo]');c('[data-co^="No tengo ganas"]');s('cuerpo');c('[data-cv=Ducharme]');c('[data-cm]');c('[data-co="Ya está"]');s('sigo');c('[data-co^="Por hoy"]');ok('final cuerpo','undefined' not in t());print(t()[:160].replace('\n',' / '));g.click('[data-close]') if g.query_selector('[data-close]') else None
    # semana
    g.goto(g.url);c('nav [data-v=reg]');c('[data-v=sem]');s('sem');ok('semana dura','muy duros' in t());ok('sin boton Claude si va mal',not g.query_selector('[data-iasem]'));c('[data-mia1] >> nth=0');ok('guardada','Guardada en Ensayo' in t());c('[data-semok]');ok('vuelve a historial','Historial' in t())
    # diario pregunta pendiente
    c('nav [data-v=home]');c('[data-ex=diario]');c('[data-como=nuevo]');c('[data-rt=corto]');vio=False
    for _ in range(16):
        if '¿Lo has dicho?' in t(): vio=True;break
        g.evaluate("""()=>{const h=document.querySelector('main h2').innerText;[...document.querySelectorAll('main [aria-pressed]')].slice(0,40);const G={};document.querySelectorAll('main [data-x],main [data-e],main [data-m],main [data-mas],main [data-fz],main [data-m2],main [data-m3]').forEach(x=>{const k=Object.keys(x.dataset)[0]+(x.dataset.g||x.dataset.x||'');G[k]=G[k]||x});}""")
        for q in ['[data-e]','[data-fm]','[data-fz]','[data-x]','[data-m]']:
            for e in g.query_selector_all('main '+q)[:40 if q=='[data-x]' and '¿Cu' in t() else 2]:
                try:e.click(timeout=400)
                except Exception:pass
        q=g.query_selector('main button:has-text("Tranquilo")')
        if q and 'Qué día ha sido' in t(): q.click()
        for a in g.query_selector_all('main textarea'):
            if a.is_visible(): a.fill('algo pequeño')
        c('[data-next]')
    print(t()[:300], g.inner_text('.falta')) if not vio else s('pend');ok('diario pregunta',vio);c('[data-next]');ok('no avanza vacio','¿Lo has dicho?' in t());c('main button:has-text("Sí, y fue bien")');c('[data-next]');ok('avanza','¿Lo has dicho?' not in t())
    # Claude
    g.evaluate("()=>{localStorage['sys.sbcfg']=JSON.stringify({url:'https://x.supabase.co',key:'k'});localStorage['sys.sb']=JSON.stringify({access_token:'t',refresh_token:'r',expires_at:Date.now()/1000+9e5,exp:Date.now()+9e8,user:{id:'u'}})}")
    g.goto('http://localhost:8131/index.html');c('[data-v=aj]');c('[data-iaon]');g.wait_for_timeout(500);g.evaluate("document.querySelector('[data-iaon]').scrollIntoView({block:'center'})");s('aj');ok('activado',g.get_attribute('[data-iaon]','aria-checked')=='true');c('[data-atras]')
    g.wait_for_timeout(5)
    c('[data-ex=eco]');c('footer [data-como=nuevo]');c('[data-co^="Que me"]');RESP['v']='Aquí: {"ideas":["Llegó tarde y <b>no</b> avisó","Otra idea","Me quiero morir","Una más"]}';c('[data-iap]');g.wait_for_timeout(600);s('ia');x=t();ok('ideas','<b>no</b>' in x and 'Otra idea' in x);ok('filtra riesgo','morir' not in x);c('.ejm >> nth=1');ok('rellena',g.input_value('#ch')=='Otra idea')
    RESP['v']=500;c('[data-iap]');g.wait_for_timeout(500);ok('error suave','Ahora no puede' in t())
    RESP['v']='{"ayuda":true}';c('[data-iap]');g.wait_for_timeout(500);ok('lleva a ayuda','No me quedo solo' in t());k=len(LL)
    c('[data-vuelvo]');g.goto('http://localhost:8131/index.html');c('[data-ex=sos]');ok('emergencia sin Claude',not g.query_selector('[data-iap]'))
    # semana con Claude, sin dias duros
    g.evaluate("()=>{const c=JSON.parse(localStorage['dia.calmas']);const a=JSON.parse(localStorage['dia.ajustes']||'{}');a.iaNo=1;localStorage['dia.ajustes']=JSON.stringify(a);c.l=c.l.filter(x=>!x.seguro);localStorage['dia.calmas']=JSON.stringify(c);const N=JSON.parse(localStorage['dia.noches']);Object.values(N).forEach(x=>x.n=5);localStorage['dia.noches']=JSON.stringify(N)}");g.goto('http://localhost:8131/index.html');c('nav [data-v=reg]');c('[data-v=sem]');RESP['v']=json.dumps({'resumen':'Parece que el trabajo pesa.','frases':['Si llego cansado, aviso antes de hablar','mal formato'],'retos':[]});c('[data-iasem]');g.wait_for_timeout(700);s('semia');ok('semana Claude','Parece que el trabajo pesa' in t() and 'mal formato' not in t());ok('no manda lo duro','SECRETO' not in json.dumps(LL));c('[data-mia1^="Si llego"]');c('[data-semok]');c('nav [data-v=home]')
    print([ (m.get('model'),m.get('max_tokens')) for m in LL])
    print('fallos',mal,'errores',ERR)
finally: srv.kill()
