# El entrenamiento del día: escrito, a medida (respuestas simuladas), fallos, riesgo, retomar, atrás, historial y diagnóstico
from playwright.sync_api import sync_playwright
import subprocess,time,atexit,json
mal=0;ERR=[];Q=[];M={'v':200,'ay':0,'malo':0,'lento':0}
def ok(n,c):
    global mal
    if not c: mal+=1;print('FALLO',n)
srv=subprocess.Popen(['python3','-m','http.server','8161','-d','.'],stdout=-3,stderr=-3);atexit.register(srv.kill);time.sleep(1)
def api(r):
    H={'access-control-allow-origin':'*','access-control-allow-headers':'*'}
    if r.request.method=='OPTIONS': return r.fulfill(status=200,headers=H)
    b=json.loads(r.request.post_data);q=b['messages'][0]['content'];Q.append(q)
    if M['lento']: return
    if M['v']!=200: return r.fulfill(status=M['v'],json={'error':{'message':'Overloaded'}},headers=H)
    L=lambda n,x:[f'MEDIDA {x}{i} <b>' for i in range(n)]
    o={'ayuda':True} if M['ay'] else {'leo':'solo esto'} if M['malo'] else {'mirar':L(4,'m'),'frase':'MEDIDA frase','escena':L(6,'e'),'rel':'MEDIDA rel','gesto':'MEDIDA gesto','pasos':L(3,'p'),'pausas':L(3,'u'),'cierre':'MEDIDA cierre'} if 'segunda mitad' in q else {'leo':'MEDIDA leo','valorar':L(5,'v'),'pregunta':'MEDIDA pregunta','opciones':L(4,'o'),'cuerpo':L(3,'c')}
    r.fulfill(status=200,json={'content':[{'type':'text','text':json.dumps(o)}]},headers=H)
with sync_playwright() as p:
    x=p.chromium.launch().new_context(viewport={'width':390,'height':760},locale='es-ES',timezone_id='Europe/Rome',service_workers='block');x.route('https://api.anthropic.com/**',api)
    g=x.new_page();g.set_default_timeout(4000);g.on('pageerror',lambda e:ERR.append(str(e)[:300]));g.on('console',lambda m:m.type=='error' and 'Error' in m.text and ERR.append(m.text[:300]))
    U='http://localhost:8161/index.html';c=g.click;t=lambda:g.inner_text('#app');P=lambda:json.loads(g.evaluate("localStorage['dia.ajustes']"));n=[0]
    def ini(ia):
        g.goto(U);g.evaluate("ia=>{localStorage.clear();localStorage['dia.ajustes']=JSON.stringify({av:[],...(ia?{ia:1,con:{t:'Te ayuda decirlo corto',f:Date.now()}}:{})});if(ia)localStorage['sys.ck']=JSON.stringify('sk-ant-api03-'+'x'.repeat(40))}",ia);Q.clear();g.goto(U)
    def anda(hasta='Listo',foto=False,opc=1):
        A=[]
        for i in range(70):
            y=t();A.append(y);ok('sin undefined','undefined' not in y and 'null' not in y);ok('ancho',g.evaluate("document.documentElement.scrollWidth<=innerWidth"))
            if foto: g.wait_for_timeout(120);g.screenshot(path=f'/tmp/k{n[0]:02d}.png');n[0]+=1
            if g.query_selector('[data-ek=fuera]') or hasta in y: return '\n'.join(A)
            if g.query_selector('[data-ek=sal]'): c('[data-ek=sal]')
            elif g.query_selector('[data-ek=ya]'): g.wait_for_timeout(150)
            else:
                if g.query_selector('[data-eo]'): c(f'[data-eo="{opc}"]')
                c('footer [data-ek=sig]')
        ok('sin salida',False);return '\n'.join(A)
    # escrito, sin conexión: los siete días
    ini(0);g.screenshot(path='/tmp/kh.png')
    for d in range(7):
        c(f'[data-ses="{d}"]');ok('respira',bool(g.query_selector('#enc')));y=anda();ok('por qué','Por qué funciona' in y);c('[data-ek=fuera]');ok('a Inicio',bool(g.query_selector('.hola')))
    ok('siete hechos',g.locator('.semd .ya').count()==7 and len(P()['ent'])==7);ok('siete distintos',len({z['f'] for z in P()['ent']})==7 and not Q)
    c('nav [data-v=reg]');ok('historial','Mis últimos entrenamientos del día' in t());c('main [data-v=dgn]');c('[data-dgv]');ok('diagnóstico','ENTRENAMIENTO DEL DÍA' in t().upper())
    g.goto(U);c('[data-v=qes]');ok('explicado','El entrenamiento del día' in t());ok('sin nombres','Claude' not in t())
    # a medida
    ini(1);c('[data-ses="3"]');y=anda(foto=True);ok('a medida',all(k in y for k in ['MEDIDA leo','MEDIDA v0','MEDIDA o1','MEDIDA e5','MEDIDA frase','MEDIDA cierre']));ok('dos llamadas',len(Q)==2);ok('usa lo que sabe','Te ayuda decirlo corto' in Q[0]);ok('usa la respuesta','MEDIDA o1' in Q[1]);ok('escapa','<b>' in y)
    # atrás desde el final no duplica, y cambiar la respuesta rehace lo demás
    c('[data-ek=atras]');c('[data-ek=sig]');ok('no duplica',len(P()['ent'])==1)
    c('[data-ek=fuera]');c('[data-ses="3"]');anda('MEDIDA pregunta');g.fill('#enx','con mis palabras');c('[data-ek=sig]');anda();ok('mis palabras','con mis palabras' in Q[-1]);ok('recuerda el anterior','MEDIDA frase' in Q[-2]);ok('dos guardados',len(P()['ent'])==2)
    # se cierra a medias y se retoma; emergencia y vuelta
    g.goto(U);c('[data-ses="4"]');anda('MEDIDA pregunta');g.goto(U);c('[data-ses="4"]');ok('retoma','MEDIDA pregunta' in t());c('[data-v=sos]');ok('emergencia','Emergencia' in t());c('[data-atras]' if g.query_selector('[data-atras]') else '[data-close]');ok('vuelve','MEDIDA pregunta' in t());anda()
    # el tiempo avanza solo
    c('[data-ek=fuera]');c('[data-ses="5"]');c('[data-ek=sal]');g.wait_for_timeout(200);c('[data-ek=sig]');a=g.inner_text('#enf');g.wait_for_timeout(17500);ok('avanza solo',g.inner_text('#enf')!=a)
    c('[data-ek=pausa]');a=g.inner_text('#enf');g.wait_for_timeout(1500);ok('pausa','Continuar' in t())
    # fallos: sigue con el escrito
    for k in ('v','malo'):
        M.update({'v':200,'malo':0});M[k]=529 if k=='v' else 1;ini(1);c('[data-ses="1"]');y=anda();ok('fallo '+k,'MEDIDA' not in y and 'Hoy entrenas a ver lo que ya está' in y)
    M.update({'v':200,'malo':0});ini(1);M['lento']=3;c('[data-ses="1"]');c('[data-ek=sal]');ok('espera','Un momento más' in t());c('[data-ek=ya]');ok('sigo ya','Hoy entrenas a ver' in t());M['lento']=0
    # relaciones: avanza si lo practiqué, repite una vez si no, y se acumula
    ini(0);DIA="()=>{const a=JSON.parse(localStorage['dia.ajustes']);a.rel.u.t-=864e5;a.ent.forEach(x=>x.t-=864e5);localStorage['dia.ajustes']=JSON.stringify(a)}"
    c('[data-ses="1"]');y=anda();ok('primera','1 de 28' in y and 'dejo lo que tengo en la mano' in y and '¿Cómo fue?' not in y);c('[data-ek=fuera]')
    for k,(o,e) in enumerate([(0,2),(2,2),(2,3),(1,4)]):
        g.evaluate(DIA);g.goto(U);c('[data-ses="2"]');c('[data-ek=sal]');ok('pregunta por lo último','¿Cómo fue?' in t());c(f'[data-eo="{o}"]')
        if k==0: g.wait_for_timeout(300);g.screenshot(path='/tmp/r1.png')
        c('footer [data-ek=sig]');y=anda('de 28');ok(f'va por {e}',f'{e} de 28' in y)
        if k==0: g.wait_for_timeout(300);g.screenshot(path='/tmp/r2.png')
        anda();c('[data-ek=fuera]')
    c('nav [data-v=reg]');ok('se acumula','aprendiendo en mis relaciones' in t() and '2 de 28' in t())
    g.evaluate("()=>{const a=JSON.parse(localStorage['dia.ajustes']);a.rel.n=27;a.rel.u.i=27;a.rel.u.t-=864e5;localStorage['dia.ajustes']=JSON.stringify(a)}");g.goto(U);c('[data-ses="3"]');c('[data-ek=sal]');c('[data-eo="0"]');c('footer [data-ek=sig]');y=anda();ok('vuelve a empezar','1 de 28' in y);c('[data-ek=fuera]')
    # riesgo
    M['ay']=1;ini(1);c('[data-ses="2"]');g.wait_for_timeout(500);ok('ayuda','112' in t());M['ay']=0
    ini(0);c('[data-ses="2"]');anda('¿qué es lo primero');g.fill('#enx','no quiero vivir');c('[data-ek=sig]');ok('ayuda por lo escrito','112' in t() and not P().get('ent'))
print('fallos',mal,'errores',ERR[:4])
