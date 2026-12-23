# Clave de Claude en el móvil (respuestas simuladas) y diagnóstico para copiar
from playwright.sync_api import sync_playwright
import subprocess,time,json
seed=open('pruebas/azar.py').read().split('SEED="""')[1].split('"""')[0]
srv=subprocess.Popen(['python3','-m','http.server','8133','-d','.'],stdout=-3,stderr=-3);time.sleep(1)
mal=0;ERR=[];LL=[];M={'v':200}
K='sk-ant-api03-'+'x'*40+'Zz9Q'
def ok(n,c):
    global mal
    if not c: mal+=1
    print('ok ' if c else 'FALLO',n)
def api(r):
    H={'access-control-allow-origin':'*','access-control-allow-headers':'*'}
    if r.request.method=='OPTIONS': return r.fulfill(status=200,headers=H)
    LL.append((r.request.headers,json.loads(r.request.post_data)))
    if M['v']==401: return r.fulfill(status=401,json={'error':{'message':'invalid x-api-key'}},headers=H)
    if M['v']==400: return r.fulfill(status=400,json={'error':{'message':'Your credit balance is too low to access the Anthropic API.'}},headers=H)
    return r.fulfill(status=200,json={'content':[{'type':'text','text':'{"ideas":["Una idea clara","Otra más"]}'}]},headers=H)
SB=[]
try:
 with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':760},service_workers='block',locale='es-ES',timezone_id='Europe/Rome',permissions=['clipboard-read','clipboard-write']);g=cx.new_page();g.add_init_script("localStorage['dia.cats']='[0,1,2,3]'");g.set_default_timeout(3000)
    g.on('pageerror',lambda e:ERR.append(str(e)));cx.route('https://api.anthropic.com/**',api)
    cx.route('**/x.supabase.co/**',lambda r:(SB.append((r.request.url,r.request.post_data or '')),r.fulfill(status=200,json=[],headers={'access-control-allow-origin':'*','access-control-allow-headers':'*'})))
    U='http://localhost:8133/index.html';g.goto(U);g.evaluate(seed);g.reload();c=g.click;t=lambda:g.inner_text('main');w=lambda:g.wait_for_timeout(400)
    def s(x,q=None):
        if q: g.evaluate("q=>document.querySelector(q).scrollIntoView({block:'center'})",q)
        g.wait_for_timeout(300);g.screenshot(path=f'pruebas/K{x}.png')
    c('[data-v=aj]');s('ajustes','#ck');c('[data-iaon]');w();ok('interruptor pide clave','Pega aquí debajo' in t())
    g.fill('#ck','hola');c('[data-iak]');ok('rechaza lo que no es clave','No parece' in t() and not LL)
    M['v']=401;g.fill('#ck',K);c('[data-iak]');w();ok('clave mala no se guarda','no es válida' in t() and not g.evaluate("localStorage['sys.ck']"))
    M['v']=400;c('[data-iak]');w();ok('sin saldo','no tiene saldo' in t())
    M['v']=200;g.reload();c('[data-v=aj]');c('[data-iaon]') ;w();ok('activa al recuperar saldo',g.get_attribute('[data-iaon]','aria-checked')=='true');c('[data-iaq]');ok('quitar',not g.evaluate("localStorage['sys.ck']") and g.get_attribute('[data-iaon]','aria-checked')=='false')
    g.fill('#ck',' '+K+' ');c('[data-iak]');w();s('activa','[data-iaq]');ok('activa','acaba en zz9q' in t().lower() and K not in g.content() and g.get_attribute('[data-iaon]','aria-checked')=='true')
    h=LL[-1][0];ok('cabeceras',h.get('x-api-key')==K and h.get('anthropic-dangerous-direct-browser-access')=='true' and h.get('anthropic-version'))
    # la clave no viaja a la nube
    g.evaluate("()=>{localStorage['sys.sbcfg']=JSON.stringify({url:'https://x.supabase.co',key:'k'});localStorage['sys.sb']=JSON.stringify({access_token:'t',refresh_token:'r',exp:Date.now()+9e8,expires_at:Date.now()/1000+9e5,user:{id:'u'}})}")
    g.goto(U)
    g.wait_for_timeout(5) if not g.query_selector('[data-ex=eco]') else 0
    c('[data-ex=eco]')
    if g.query_selector('footer [data-como=nuevo]'): c('footer [data-como=nuevo]')
    c('[data-co^="Que me"]');c('[data-iap]');w();ok('ideas','Una idea clara' in t());ok('pide a la API directa',LL[-1][1]['model'].startswith('claude-haiku'))
    c('[data-otra]') if g.query_selector('[data-otra]') else 0
    if g.query_selector('#ch'): g.fill('#ch','Llegó tarde y no avisó');c('[data-ct]')
    c('[data-close]');g.wait_for_timeout(4000)
    ok('clave fuera de los datos',K not in g.evaluate("Object.entries(localStorage).filter(x=>x[0]!=='sys.ck').map(x=>x[1]).join()"));ok('clave fuera de la nube',bool(SB) and not any('sk-ant' in x[1] or 'sk-ant' in x[0] for x in SB))
    # diagnóstico
    g.evaluate("""()=>{const c=JSON.parse(localStorage['dia.calmas']),n=Date.now();c.l.push({t:n-1e6,modo:'fre',v:2,fQue:'Mandar un mensaje en caliente',fN1:'8',fN2:'3',fOla:'Sí',fin:'Mejor'},{t:n-9e5,modo:'sos',v:2,paso:'ALGODELICADO',siento:['Agobio']},{t:n-8e5,modo:'proc',v:2,paso:'quiero morir de verdad',fin:'Igual'},{t:n-7e5,modo:'reto',v:2,rTema:'Que me rechacen',rGr:'Media',sN1:'7',sN3:'4',fin:'Mejor'});localStorage['dia.calmas']=JSON.stringify(c)}""")
    g.goto(U);g.evaluate("0");(g.wait_for_timeout(5) if not g.query_selector('[data-v=buz]') else 0);c('[data-v=buz]');g.fill('#buz','me cuesta salir de casa');c('[data-bza]');c('[data-dgv]');s('diag','[data-dgc]');ok('avisa de lo que no incluye','no se incluyen' in t())
    c('[data-dgc]');w();x=g.evaluate("navigator.clipboard.readText()");open('/tmp/diag.txt','w').write(x);ok('copiado','Copiado' in t())
    for q in ['QUÉ ME DISPARA','IMPULSOS','Mandar un mensaje en caliente','MIEDOS','Que me rechacen','QUÉ EJERCICIO ME AYUDA','CÓMO USO LA APP','Eco: empezado 1, terminado 0. Salgo en: «¿','me cuesta salir de casa','DETALLE']: ok(q,q in x)
    for q in ['ALGODELICADO','quiero morir','undefined','NaN','[object','sk-ant']: ok('sin '+q,q not in x)
    ok('nota marcada como pasada','Ya pasado' in t());c('[data-dgs]');c('[data-dgc]');w();y=g.evaluate("navigator.clipboard.readText()");ok('sin detalle','DETALLE' not in y and len(y)<len(x))
    g.goto(U);c('nav [data-v=reg]');s('hist');c('main [data-v=buz]');ok('desde Historial','Mi diagnóstico' in t())
    # aviso cada dos semanas
    g.evaluate("()=>{const a=JSON.parse(localStorage['dia.ajustes']);a.usoP=Date.now()-15*864e5;a.usoN=0;localStorage['dia.ajustes']=JSON.stringify(a);const u=JSON.parse(localStorage['dia.uso']);u.m.eco.ini=9;localStorage['dia.uso']=JSON.stringify(u)}")
    g.goto(U);s('inicio');ok('propone mejorar','¿Mejoramos la app?' in t());c('[data-usox]');ok('ahora no','¿Mejoramos la app?' not in t())
    g.evaluate("localStorage.clear()");g.goto(U);(g.wait_for_timeout(5) if not g.query_selector('[data-v=buz]') else 0);c('[data-v=buz]');c('[data-dgv]');ok('vacío sin fallos','undefined' not in t() and 'NaN' not in t())
    print('errores',ERR);mal+=len(ERR)
finally: srv.kill()
print('fallos',mal)
