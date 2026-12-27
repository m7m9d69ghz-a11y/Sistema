# Lo que cuento con mis palabras viaja al ejercicio, a todos
import puerta
import largo
from playwright.sync_api import sync_playwright
import os,json,subprocess,time
F=os.environ.get('FOTOS');mal=0;ERR=[];Q=[];EJ={'v':'prac'}
srv=subprocess.Popen(['python3','-m','http.server','8143','-d','.'],stdout=-3,stderr=-3);time.sleep(1)
def ok(n,c):
    global mal
    if not c: mal+=1
    print('ok ' if c else 'FALLO',n)
def api(r):
    H={'access-control-allow-origin':'*','access-control-allow-headers':'*'}
    if r.request.method=='OPTIONS': return r.fulfill(status=200,headers=H)
    q=json.loads(r.request.post_data)['messages'][0]['content'];Q.append(q)
    if '"entiendo"' in q: o={'entiendo':'Tiene sentido que te canse.','debajo':'Tu casa es donde descansas.','pensar':'Puedo quererlos y necesitar un rato','hacer':['Pedir una hora','Salir a andar'],'decir':'Necesito una hora al día','ej':EJ['v'],'porque':'Porque sí.','pregunta':'','tema':'Mi pareja','resumen':'Vienen los padres de mi novia y quiero estar solo'}
    elif 'Formato obligatorio' in q: o={'ideas':['Si llegan sus padres y me agobio, digo que salgo a andar media hora','Si me siento mal por querer estar solo, me digo que necesitar un rato no es rechazarlos','Mal formado sin nada']}
    elif '"ideas"' in q: o={'ideas':['Avisarle a ella antes de que lleguen','Reservarme una hora mientras están']}
    else: o={}
    r.fulfill(status=200,json={'content':[{'type':'text','text':json.dumps(o)}]},headers=H)
CUE='Vienen los padres de mi novia unos días a casa y me apetece estar solo. Me siento mal por ello.'
try:
 with sync_playwright() as p:
    g=p.chromium.launch().new_context(viewport={'width':396,'height':804},locale='es-ES',timezone_id='Europe/Rome',service_workers='block').new_page();g.set_default_timeout(4000);g.context.route('https://api.anthropic.com/**',api)
    g.on('pageerror',lambda e:ERR.append(str(e)[:300]))
    U='http://localhost:8143/index.html';t=lambda:g.inner_text('main');w=lambda n=1300:g.wait_for_timeout(n)
    def f(x): F and g.screenshot(path=f'{F}/C{x}.png',full_page=False)
    for m in ['prac','lim','proc','eco','ami','tes','arr','fre','reto']:
        EJ['v']=m;Q.clear();g.goto(U);g.evaluate("()=>{localStorage.clear();localStorage['sys.ck']=JSON.stringify('sk-ant-api03-'+'x'.repeat(40));localStorage['dia.ajustes']=JSON.stringify({av:[],ia:1})}");g.goto(U)
        g.click('main .tar[data-ex=pulso]');g.click('footer [data-ex=cue]');g.fill('#cue',CUE);g.click('[data-cue]');w(500);g.click(f'main [data-ex={m}]');w(900);f(m)
        x=t();q=Q[-1] if len(Q)>1 else ''
        ok(m+': recuerda lo contado','Vienen los padres de mi novia y quiero estar solo' in x)
        ok(m+': no vuelve a preguntar con quién ni qué pasó','¿Con qué tiene que ver' not in x and '¿Qué ha pasado?' not in x)
        if g.query_selector('#iaz'): ok(m+': opciones de su situación, arriba','Sobre lo que has contado' in x and 'padres de mi novia' in q and x.index('Sobre lo que has contado')<max(x.find('Otras opciones'),x.find('Ejemplos')))
        else: print('    ',m,'empieza con elección cerrada:',x.replace('\n',' / ')[:200])
        if m=='prac':
            ok('prac: con forma de plan','Si llegan sus padres' in x and 'Mal formado' not in x);g.click('main [data-co^="Si llegan sus padres"]');w(900);f('prac2');ok('prac: sigue con lo suyo','Avisarle a ella' in t());g.click('main [data-co="En casa, al llegar"]');ok('prac: la escena es la contada','Vienen los padres de mi novia' in t());w(900);f('prac3')
        if m=='lim':
            g.click('main [data-co^="Decir que no"]');w(900);f('lim2');ok('lim: ya sabe con quién','¿Con quién lo necesitas?' not in t())
        if m=='proc':
            g.click('main [data-cv]');g.click('[data-cm]');w(900);f('proc2')
        if m in('eco','tes','ami'):
            for i in range(3):
                b=g.query_selector('main [data-ej]')
                if b: b.click();g.click('[data-ct]')
                elif g.query_selector('main [data-cv]'): g.click('main [data-cv]');g.click('[data-cm]')
                else: g.query_selector('main [data-co],footer [data-co]').click()
                w(850);f(m+str(i));ok(f'{m}: paso {i+2} sin repetir la pregunta','¿Qué ha pasado?' not in t() and '¿Qué pasó?' not in t() and '¿De quién viene?' not in t() and '¿Con quién fue?' not in t())
    # el mismo día, desde Inicio
    g.goto(U);g.click('main .tar[data-ex=lim]');ok('Inicio: ofrece empezar con lo contado','Empezar con lo que he contado antes' in g.inner_text('footer'));g.click('footer [data-cuel]');ok('Inicio: lo lleva','Partimos de lo que has contado' in t())
    # Chequeo por preguntas: también viaja
    g.goto(U);g.click('main .tar[data-ex=pulso]');g.click('footer [data-como=nuevo]');g.click('main [data-co^="Regular"]');g.click('main [data-cv="Culpa"]');g.click('[data-cm]');g.click('main [data-co="Poca"]');g.click('main [data-cv^="Me estoy machacando"]');g.click('[data-cm]');g.click('main [data-co="Desde hoy"]');g.click('main [data-co^="Empezar"]');w(1100);f('cheq');x=t();print('    ',x.replace('\n',' / ')[:300]);ok('Chequeo: viaja','Según tu chequeo' in x and 'Culpa' in Q[-1])
    # sin haber contado nada no lo dice
    g.goto(U);g.evaluate("()=>{localStorage['dia.cue']='null'}");g.goto(U);g.click('main .tar[data-ex=ami]');g.click('footer [data-como=nuevo]');w(1100);ok('sin contar nada, no lo dice','has contado' not in t() and 'Preparando' not in t())
    r=json.loads(g.evaluate("localStorage['dia.calmas']"))['l'];ok('no se duplica en el historial',not any('cue' in x and x['modo']!='cue' for x in r))
finally: srv.kill()
print('errores',ERR,'fallos',mal)
