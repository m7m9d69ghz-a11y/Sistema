# Claude por dentro (respuestas simuladas): opciones, conversación, contraria, cierre, chequeo, memoria, saludo y fallos
from playwright.sync_api import sync_playwright
import os,json,subprocess,time
F=os.environ.get('FOTOS');mal=0;ERR=[];Q=[];M={'v':200,'ayuda':0,'lento':0}
srv=subprocess.Popen(['python3','-m','http.server','8134','-d','.'],stdout=-3,stderr=-3);time.sleep(1)
def ok(n,c):
    global mal
    if not c: mal+=1
    print('ok ' if c else 'FALLO',n)
def api(r):
    H={'access-control-allow-origin':'*','access-control-allow-headers':'*'}
    if r.request.method=='OPTIONS': return r.fulfill(status=200,headers=H)
    q=json.loads(r.request.post_data)['messages'][0]['content'];Q.append(q)
    if M['v']!=200: return r.fulfill(status=M['v'],json={'error':{'message':'Overloaded'}},headers=H)
    o={'ayuda':True} if M['ayuda'] else {'entiendo':'Tiene sentido que te canse.','debajo':'Puede que tu casa sea donde descansas.','pensar':'Puedo quererlos y necesitar un rato','hacer':['Pedir una hora para ti','Salir a andar'],'decir':'Necesito una hora al día para mí','ej':'lim','porque':'Para pedirlo sin reproche.','pregunta':'¿Qué es lo que más te cansa?'} if '"entiendo"' in q else {'idea':'El sueño manda más que las discusiones.','patrones':['Duermes mal, lees rechazo y te callas: tres veces este mes'],'mejora':'Avisas antes.','ciego':'Puede que esperes a que lo adivine.','duda':'No sé cómo lo vive ella.','paso':'Decirlo antes de cenar','ej':'lim','objetivo':'antes','medida':{'nombre':'decirlo antes','para':'Entrena avisar a tiempo.','base':'Asertividad','pasos':[{'texto':'Llegas cansado.','pregunta':'¿Qué notas primero?','tipo':'elige','opciones':['Calor','Prisa']},{'texto':'Te preguntan qué te pasa.','pregunta':'¿Qué dirías?','tipo':'escribe','opciones':['Vengo cansado','Luego te cuento']},{'texto':'De pie.','pregunta':'Dilo en voz alta','tipo':'haz','opciones':[]},{'texto':'mal'}],'cierre':'Hoy, al llegar.'},'app':['Acortar Límite: quitar el paso de lo que cuida']} if '"idea"' in q else {'veo':'Las dos veces venías de no dormir. Puede que ahí empiece.','haz':'Decirle esta noche que vienes cansado'} if '"veo"' in q else {'pregunta':'¿Qué hizo ella el martes que no encaja con esto?'} if '"pregunta"' in q else {'ej':'ami','por':'Llevas tres días hablándote mal.'} if '"ej":"id","por"' in q else {'texto':'Ayer frenaste a tiempo con el mensaje. ¿Cómo has dormido?','ej':'alba'} if '"texto"' in q else {'notas':['Cuando duermes mal, saltas antes','Te ayuda decirlo corto','Tomas medicación']} if '"notas"' in q else {'tipo':'firme','nota':'«Hoy» la hace fuerte.','mejor':'Hoy no puedo, y te quiero igual','sigue':'¿Y mañana sí podrás?'} if '"tipo"' in q else {'ideas':['Agobio','Tristeza','Inventada'] if '3 emociones' in q else ['Una opción <b>tuya</b>','Otra más honda','Quiero morir']}
    r.fulfill(status=200,json={'content':[{'type':'text','text':json.dumps(o)}]},headers=H)
try:
 with sync_playwright() as p:
    g=p.chromium.launch().new_context(viewport={'width':396,'height':804},locale='es-ES',timezone_id='Europe/Rome',service_workers='block').new_page();g.set_default_timeout(3500);g.context.route('https://api.anthropic.com/**',api)
    g.on('pageerror',lambda e:ERR.append(str(e)[:300]));g.on('console',lambda m:m.type=='error' and 'Error' in m.text and ERR.append(m.text[:300]))
    U='http://localhost:8134/index.html';c=g.click;t=lambda:g.inner_text('main');w=lambda n=1300:g.wait_for_timeout(n)
    def f(x): F and g.screenshot(path=f'{F}/I{x}.png')
    def co(x): c(f'main [data-co^="{x}"]')
    def cv(*l):
        for x in l: c(f'[data-cv="{x}"]')
        c('[data-cm]')
    def tx(x): g.fill('#ch',x);c('[data-ct]')
    def ini(l=[],aj={}):
        g.goto(U);g.evaluate("([l,a])=>{localStorage.clear();const n=Date.now();localStorage['sys.ck']=JSON.stringify('sk-ant-api03-'+'x'.repeat(40));localStorage['dia.calmas']=JSON.stringify({upd:1,l:l.map(x=>({v:2,...x,t:n-x.h*36e5}))});localStorage['dia.ajustes']=JSON.stringify({av:[],ia:1,...a})}",[l,aj]);Q.clear();g.goto(U)
    def ab(m):
        g.query_selector(f'main .tar[data-ex={m}]') or g.wait_for_timeout(5);c(f'main .tar[data-ex={m}]')
        if g.query_selector('main .opt[data-ex]'): c(f'main .opt[data-ex={m}]')
        g.query_selector('footer [data-como=nuevo]') and c('footer [data-como=nuevo]')
    P3=[dict(modo='eco',eTipo='Que me rechazan o se alejan',absoluto='Que se va a ir',tema='Mi pareja',fin='Mejor',h=70+i) for i in range(3)]
    aj=lambda:json.loads(g.evaluate("localStorage['dia.ajustes']"))
    # saludo
    ini(P3);w();f('hola');ok('Inicio sin recomendaciones','Ahora te toca' not in t() and not Q)
    # opciones y conversacion en Limite
    g.evaluate("()=>{const a=JSON.parse(localStorage['dia.ajustes']);a.con={t:'Te ayuda decirlo corto',f:Date.now()};localStorage['dia.ajustes']=JSON.stringify(a)}");g.goto(U)
    ab('lim');co('Decir que no');co('Mi pareja');w(1700);f('opc');ok('opciones de Claude','Una opción <b>tuya</b>' in t() and 'Quiero morir' not in t());ok('usa lo que sabe','Te ayuda decirlo corto' in Q[-1]);cv('Otra más honda');c('main [data-cv] >> nth=1');c('[data-cm]');c('main [data-co] >> nth=0');g.fill('#ch','mi texto');w(1700);ok('no borra lo escrito',g.input_value('#ch')=='mi texto' and 'Por lo que has contado' in t());c('[data-ct]');tx('descansar');tx('verme');c('[data-ct]');cv('Que se enfade');w(1200);ok('no da pistas en la conversación','Por lo que has contado' not in t());g.fill('#cvx','Hoy no puedo');c('[data-cw]');w();f('xve');ok('comenta mi respuesta','la hace fuerte' in t() and 'Hoy no puedo, y te quiero igual' in t());co('Seguir con');ok('sigue el hilo','¿Y mañana sí podrás?' in t() and not g.query_selector('main [data-co]'));g.fill('#cvx','Mañana lo hablamos');c('[data-cw]');w();co('Seguir con');ok('acaba','Cuándo se lo dices' in t());co('Hoy');w();f('veo');ok('lo que ve','venías de no dormir' in t() and 'Siguiente paso: decirle' in t());co('Mejor');c('main [data-co] >> nth=0');c('footer .go');x=json.loads(g.evaluate("localStorage['dia.calmas']"))['l'][-1];ok('guardado',x['iaV'].startswith('Las dos') and 'xC' not in x and 'xS' not in x and 'Mañana lo hablamos' in x['xH']);ok('propuesta en Inicio','Decirle esta noche' in t());c('[data-iah="1"]');ok('hecha','Decirle esta noche' not in t() and aj()['iaH'][-1]['v']==1)
    # memoria
    ini(P3);ab('ami');tx('Soy un desastre')
    c('[data-close]');g.goto(U);c('[data-v=aj]');f('aj');c('[data-v=con]');c('[data-cona]');w();f('con');ok('memoria',g.input_value('#con')=='Cuando duermes mal, saltas antes\nTe ayuda decirlo corto');g.fill('#con','Corregido por mí');c('[data-cong]');ok('la corrijo',aj()['con']['t']=='Corregido por mí');ok('nombre fuera','Claude' not in t());c('[data-conx]');ok('la borro',not aj()['con'])
    # chequeo y emociones
    ini(P3);c('[data-ex=pulso]');c('footer [data-como=nuevo]');co('Regular');w(1700);f('emo');ok('emociones válidas',g.locator('#ian [data-cv]').count()==2);c('#ian [data-cv=Agobio]');c('[data-cm]');co('Poca');cv('Nada');cv('No lo sé');co('Desde hoy');w();f('cheq');ok('recomienda','hablándote mal' in t() and 'Empezar Amigo' in t());co('Empezar Amigo');ok('lo abre','¿Qué te has dicho?' in t())
    # le lleva la contraria
    ini(P3);ab('proc');co('Con calma');cv('Nada de eso');co('Mi pareja');tx('No me saludó')
    for _ in range(14):
        if 'comparado con antes' in t(): break
        if g.query_selector('main [data-cv]'): c('main [data-cv] >> nth=0');c('[data-cm]')
        elif g.query_selector('main [data-co]'): c('main [data-co] >> nth=0')
        else: c('footer .go')
    co('Igual');w();f('reta');ok('pregunta propia','¿Qué hizo ella el martes' in t())
    # cuéntame
    ini(P3);w();f('cu0');(c('main [data-ex=pulso]'),c('footer [data-ex=cue]'));ok('abre',bool(g.query_selector('#cue')));c('[data-cue]');ok('pide algo','Escribe un poco más' in t());g.fill('#cue','tengo visita y quiero estar solo');g.reload();(c('main [data-ex=pulso]'),c('footer [data-ex=cue]'));ok('no pierde el texto',g.input_value('#cue')=='tengo visita y quiero estar solo');c('[data-cue]');w();f('cu1');x=t();ok('responde',all(y in x for y in ['Tiene sentido','Qué pensar','Pedir una hora','Necesito una hora al día','Hacer Límite','¿Qué es lo que más te cansa?']) and 'undefined' not in x);c('[data-cuf]');ok('guardada','Guardado en Inicio' in t());g.fill('#cue','la gente todo el día');c('[data-cue]');w();ok('sigue el hilo','Tú: Tiene sentido' in Q[-1]);c('main [data-ex=lim]');c('footer [data-como=nuevo]');w(300);ok('entra en Límite','¿Qué necesitas?' in t());c('[data-close]');c('nav [data-v=home]') if g.query_selector('nav [data-v=home]') else 0;ok('recordatorio en Inicio','Necesito una hora al día para mí' in t());(c('main [data-ex=pulso]'),c('footer [data-ex=cue]'));
    for i in range(2): g.fill('#cue',f'algo más {i}');c('[data-cue]');w(700)
    f('cu2');ok('tiene fin',not g.query_selector('#cue') and 'Ya tienes por dónde empezar' in t());c('[data-cun]');ok('otra cosa','¿Qué te pasa?' in t());n=len(Q);g.fill('#cue','quiero morir');c('[data-cue]');w(400);ok('riesgo: ayuda y no se envía','112' in g.inner_text('body') and len(Q)==n)
    c('nav [data-v=reg]') if g.query_selector('nav [data-v=reg]') else (g.goto(U),c('nav [data-v=reg]'));c('.row >> nth=0');ok('en Historial','Cuéntame' in t() and 'tengo visita' in t())
    M['v']=529;ini(P3);(c('main [data-ex=pulso]'),c('footer [data-ex=cue]'));g.fill('#cue','me pasa algo');c('[data-cue]');w();ok('si falla, no se pierde','demanda' in t() and g.input_value('#cue')=='me pasa algo');M['v']=200
    ini(P3,{'ia':0});(c('main [data-ex=pulso]'),c('footer [data-ex=cue]'));g.fill('#cue','me pasa algo');c('[data-cue]');ok('sin inteligencia avisa','en Ajustes' in t())
    # evolución: se actualiza sola
    P5=[dict(x,h=20+30*i) for i,x in enumerate(P3)]
    ini(P5);w();c('nav [data-v=reg]');w(300);f('hist');ok('en Historial, sola','El sueño manda' in t());c('main [data-v=lee]');f('lee');ok('evolución','tres veces este mes' in t() and 'Entrenarlo con Límite' in t() and 'Claude' not in t());ok('usa los números de la app',any('DIAGNÓSTICO' in q for q in Q));n=len(Q);g.reload();w();ok('una vez por semana',len(Q)==n);c('nav [data-v=reg]');c('main [data-v=buz]');c('[data-dgv]');x=t();ok('cambios en el diagnóstico','CAMBIOS QUE PROPONE' in x and 'Acortar Límite' in x and x.index('CAMBIOS QUE')<x.index('RESUMEN'))
    # ejercicio a medida, objetivo y niveles
    ok('niveles en el diagnóstico','MIS NIVELES' in x);ini(P5);w();ok('a medida en Inicio','Nuevo: decirlo antes' in t());f('medini');c('main [data-ex=med]');c('footer [data-como=nuevo]');ok('paso 1','¿Qué notas primero?' in t());f('med1');co('Calor');ok('paso 2',bool(g.query_selector('#ch')));c('.ejm >> nth=0');c('[data-ct]');ok('paso 3','Dilo en voz alta' in t());c('footer .go');ok('cierre','Hoy, al llegar' in t());co('Mejor');c('footer .go');x=json.loads(g.evaluate("localStorage['dia.calmas']"))['l'][-1];ok('guardado a medida',x['modo']=='med' and 'Calor' in x['kH'] and 'Vengo cansado' in x['kH'] and 'kP' not in x);ok('ya no sale','Nuevo:' not in t());c('nav [data-v=reg]');f('prog');ok('progreso',g.locator('[role=progressbar]').count()==8);c('main [data-v=lee]');c('[data-obj=antes]');ok('objetivo propuesto',aj()['obj']['id']=='antes')
    # una pregunta de vez en cuando
    ini(P5,{'opiN':5,'iaNo':1});ab('ami');tx('Soy un desastre')
    for _ in range(20):
        if g.query_selector('[data-opx]') or g.query_selector('.hola'): break
        if g.query_selector('#ch'): c('.ejm >> nth=0');c('[data-ct]')
        elif g.query_selector('main [data-cv]'): c('main [data-cv] >> nth=0');c('[data-cm]')
        elif g.query_selector('main [data-co]'): c('main [data-co] >> nth=0')
        else: c('footer .go')
    f('opi');ok('pregunta','Sobre Amigo' in t());c('main [data-opr=Poco]');ok('vuelve a Inicio',bool(g.query_selector('.hola')) and aj()['opi'][0]['r']=='Poco' and aj()['opiN']==0);c('[data-v=buz]');c('[data-dgv]');ok('va al diagnóstico','Amigo: Poco (1)' in t())
    # fallos: todo sigue
    M['v']=529;ini(P3);w();ok('sin saludo si falla','Pensando' not in t());ab('ami');tx('Soy un desastre');w(1500);ok('sigue sin Claude','Por lo que has contado' not in t() and '¿cuánto te la crees' in t());co('Bastante');w(1500);cv('Me sale solo');c('main [data-co] >> nth=0');tx('He fallado');tx('Ya está');c('footer .go');co('Dormir');co('Un poco');co('No');w();ok('la caja desaparece',not g.query_selector('#iaf') and '¿Cómo estás ahora?' in t());M['v']=200
    # riesgo
    M['ayuda']=1;ini(P3);ab('ami');tx('Todo mal');w(1800);co('Bastante') if g.query_selector('main [data-co^=Bastante]') else 0;w(1800);ok('ayuda si lo detecta','112' in t());M['ayuda']=0
    Q.clear();ini(P3);w();Q.clear();ab('ami');tx('me quiero suicidar');w(1800);ok('no envía textos de riesgo',not Q)
    # emergencia nunca
    ini(P3);w();Q.clear();c('nav [data-ex=sos]');co('Tengo mucha');w(1500);ok('Emergencia sin Claude',not Q)
    # apagado
    ini(P3,{'iaNo':1});w();ab('eco');co('Ahora no');co('Que me');w(1700);ok('apagado no llama',not Q and g.query_selector('[data-iap]'));c('[data-iap]');w();ok('con el botón sí','Una opción' in t())
    print('errores',ERR);print('fallos',mal+len(ERR))
finally: srv.kill()
