# Reto (escenas y misiones), Alba, Freno, Chequeo y respuestas multiples
from playwright.sync_api import sync_playwright
import os,json
F=os.environ.get('FOTOS');mal=0;ERR=[]
def ok(n,c):
    global mal
    if not c: mal+=1
    print('ok ' if c else 'FALLO',n)
import subprocess,time,atexit
srv=subprocess.Popen(['python3','-m','http.server','8136','-d','.'],stdout=-3,stderr=-3);atexit.register(srv.kill);time.sleep(1)
with sync_playwright() as p:
    g=p.chromium.launch().new_context(viewport={'width':396,'height':804},locale='es-ES',timezone_id='Europe/Rome',service_workers='block').new_page();g.add_init_script("localStorage['dia.cats']='[0,1,2,3]'");g.add_init_script("setInterval(()=>{const q=document.querySelector('footer [data-opr]');q&&q.click()},15)");g.set_default_timeout(3000)
    g.on('pageerror',lambda e:ERR.append(str(e)[:300]));g.on('console',lambda m:m.type=='error' and 'Error' in m.text and ERR.append(m.text[:300]))
    U='http://localhost:8136/index.html';g.goto(U);t=lambda:g.inner_text('main');c=g.click;n=0
    def f(x): F and g.screenshot(path=f'{F}/R{x}.png')
    def co(x): c(f'[data-co^="{x}"]')
    def cv(*l):
        for x in l: c(f'[data-cv="{x}"]')
        c('[data-cm]')
    def tx(x): g.fill('#ch',x);c('[data-ct]')
    ult=lambda:json.loads(g.evaluate("localStorage['dia.calmas']"))['l'][-1]
    f('inicio')
    # escena fuerte de criticas
    c('[data-ex=reto]');f('rprev');c('footer [data-como=nuevo]');f('rcual');co('Críticas');co('Bien');f('rmodo');co('Aquí');f('rgrado');co('Fuerte');ok('escena',"Has tenido un día largo" in t());f('escena');c('footer .go');co('Mucho');cv('Gritar','Sacar lo que hizo ella la otra vez');f('sdos');co('Sigo');cv('Presión en el pecho','Calor en la cara');ok('sin hacer dos cosas','sacar lo que hizo ella la otra vez, gritar' in t().lower());f('squedo');ok('reloj 2 min','1:5' in t() or '2:0' in t());co('Me he quedado');co('Bastante');f('sdigo');c('.ejm >> nth=0');c('[data-ct]');ok('responde','Veinte minutos' in t());f('sresp');c('footer .go');co('Un poco');c('.ejm >> nth=0');c('.ejm >> nth=1');v=g.input_value('#ch');ok('suma ejemplos','\n' in v);c('.ejm >> nth=1');ok('quita ejemplo','\n' not in g.input_value('#ch'));f('slee');c('[data-ct]')
    ok('busca la idea','frase tuya por debajo' in t());c('main [data-co] >> nth=0');c('main [data-co] >> nth=0');co('Bastante');f('rsigue');ok('no sube de fuerte','Subir' not in t());co('Llevarlo fuera');ok('mision','misión' in t());f('mision');c('main [data-co] >> nth=0');c('.ejm >> nth=0');c('[data-ct]');c('main [data-cv] >> nth=0');c('[data-cm]');co('Mañana');co('Todavía no');ok('guardado a medias','A medias' in t())
    c('[data-ex=reto]');c('[data-como=seguir]');co('Ya lo he hecho');tx('Me lo dijo y no salté');co('Mucho mejor');tx('Que puedo');co('Bajar');co('Mejor');c('footer .go');x=ult();ok('historial',x['rGr']=='Fuerte' and x['rEsc'].startswith('Escena') and '_l' not in x)
    c('[data-ex=reto]');c('footer [data-como=nuevo]');co('Regular');co('Aquí');ok('hoy sin fuerte','de los que evitas' not in t().lower() and 'Media' in t() and g.locator('main [data-co]').count()==2);co('Media');c('footer .go');co('Al límite');ok('al limite baja','Parar a tiempo' in t());co('Una más suave');ok('escena suave','cocinando' in t());c('[data-close]')
    c('nav [data-v=reg]');f('hist');ok('tarjeta entreno','Fuerte: 1' in t())
    # alba y compromiso
    c('nav [data-v=home]');c('[data-ex=alba]');f('aprev');c('footer [data-como=nuevo]');f('alba');cv('Cansado','Tranquilo');f('aang');c('main [data-co] >> nth=0');f('agra');c('.ejm >> nth=0');c('[data-ct]');cv('Tuve suerte, y la vi','Me atreví');ok('cuidar lo agradecido','¿Cómo lo cuidas hoy?' in t());f('acuida');co('Prefiero otro');co('Pedir ayuda');co('Antes de cenar');f('abien');cv('Aprender algo','Entrenar');f('afr');c('main [data-cv] >> nth=0');c('main [data-cv] >> nth=1');c('[data-cm]');f('afin');co('Mejor');c('footer .go');ok('compromiso en inicio','Pedir ayuda con una cosa' in t());f('acasa')
    c('[data-ex=diario]');c('footer [data-como=nuevo]');c('[data-rt=corto]')
    for q in ['dorm','ener','tens']: c(f'[data-g={q}] >> nth=1')
    c('[data-next]');c('[data-next]');c('[data-e=Calma] >> nth=0');c('[data-fz=Calma][data-niv=Bastante]');c('[data-next]');ok('diario pregunta compromiso','te comprometiste' in t());f('dcump');c('[data-next]');ok('no avanza','te comprometiste' in t());c('main button:has-text("A medias")');c('[data-next]');ok('avanza','te comprometiste' not in t());c('.top .ic')
    # alba: cada tema tiene sus gestos, y cambian si el dia pesa
    ges=set()
    for asi in ['Contento','Triste']:
        for k in range(10):
            g.goto(U);c('[data-ex=alba]');c('footer [data-como=nuevo]');cv(asi);c(f'main [data-co] >> nth={k}');c('.ejm >> nth=0');c('[data-ct]');cv('Tuve suerte, y la vi');ges.add(t());
            if k==0: co(g.get_attribute('main [data-co] >> nth=0','data-co'));co('Esta mañana');cv('Aprender algo');c('main [data-cv] >> nth=0');c('[data-cm]');ok('final '+asi,'undefined' not in t() and 'Esta mañana:' in t());f('afin'+asi)
            c('[data-close]')
    ok('gestos distintos',len(ges)==20)
    # alba personal: usa el diario, lo que ha pesado y lo cumplido
    def alba(js):
        g.goto(U);g.evaluate("localStorage.clear()");g.evaluate(js);g.goto(U);c('[data-ex=alba]');c('footer [data-como=nuevo]')
    H="const n=Date.now(),d=x=>{const f=new Date(n-x*864e5-18e6);return f.toISOString().slice(0,10)};"
    alba("()=>{"+H+"localStorage['dia.calmas']=JSON.stringify({upd:1,l:[{t:n-2*864e5,modo:'proc',v:2,siento:['Celos','Me siento rechazado']},{t:n-3*864e5,modo:'proc',v:2,siento:['Celos']},{t:n-864e5,modo:'alba',v:2,wAng:'Mi cuerpo',comp:'Preguntar una vez, y claro',wCu:'Cenando',fin:'Mejor'}]});localStorage['dia.ajustes']=JSON.stringify({upd:1,av:[],gente:[],dich:{[n-864e5]:'Cumplido'}});localStorage['dia.noches']=JSON.stringify({[d(1)]:{n:7,e:['Calma'],o:{bien2:['Escuché']},a:{bien:'Le dije a Ana que la quería'},upd:n-864e5}})}")
    ok('recuerda lo cumplido','La última vez cumpliste: preguntar una vez' in t());f('per1');cv('Contento');ok('tema segun lo que pesa','Esta semana te ha pesado la distancia' in t() and g.get_attribute('main [data-co] >> nth=0','data-co')=='Mi pareja');f('per2');c('main [data-co] >> nth=0');ok('usa mi diario','Le dije a Ana que la quería' in t());f('per3');c('.ejm >> nth=0');c('[data-ct]');cv('Me atreví');co('Prefiero otro');ok('marca lo que cumplo','Ya lo has cumplido 1 vez' in t());f('per4');c('main [data-co] >> nth=0');ok('mi hora primero',g.get_attribute('main [data-co] >> nth=0','data-co')=='Cenando');co('Cenando');cv('Entrenar');ok('idea segun lo mio','Si no sé qué piensa, pregunto' in t());f('per5');c('main [data-cv] >> nth=0');c('[data-cm]');f('per6');ok('tres lineas','Puede ir bien: entrenar' in t() and 'undefined' not in t())
    alba("()=>{"+H+"localStorage['dia.calmas']=JSON.stringify({upd:1,l:[{t:n-864e5,modo:'alba',v:2,wAng:'Mi casa',comp:'Cenar sin móvil',wCu:'Cenando',fin:'Mejor'}]})}");cv('Normal');c('main [data-co] >> nth=0');c('.ejm >> nth=0');c('[data-ct]');cv('Me atreví');co('Prefiero otro');ok('retomar pendiente','Se quedó a medias' in t())
    # freno: cambia segun el impulso
    vistos=set()
    for im in ['Escribir','Contestar','Irme','Mirar','Decir','Comprar','Quedarme']:
        g.goto(U);g.wait_for_timeout(60);c('[data-ex=fre]');c('footer [data-como=nuevo]');
        if im=='Escribir': f('freno')
        co(im);co('Bastante');vistos.add(t());c('main [data-cv] >> nth=0');c('main [data-cv] >> nth=1');c('[data-cm]');vistos.add(t());c('main [data-cv] >> nth=0');c('[data-cm]')
        if im=='Escribir': f('fola')
        co('He aguantado');co('Un poco');vistos.add(t());c('main [data-cv] >> nth=0');c('[data-cm]');vistos.add(t());c('main [data-co] >> nth=0');co('Mejor');c('footer .go')
    ok('freno distinto en cada impulso',len(vistos)==28);ok('guarda plan',ult()['prac'].startswith('Si '))
    # balanza: ejemplos que se suman
    g.wait_for_timeout(60);c('[data-ex=eco]');c('footer [data-como=nuevo]');co('Siempre');c('.ejm >> nth=0');c('.ejm >> nth=1');ok('frase extrema, una',g.input_value('#ch').count('\n')==0);c('[data-ct]');c('.ejm >> nth=0');c('.ejm >> nth=2');f('bal');ok('balanza varias',g.input_value('#ch').count('\n')==1);c('[data-close]')
    # paces: entender y luego reparar
    g.goto(U);g.wait_for_timeout(60);c('[data-ex=tes]');f('paces');c('footer [data-como=nuevo]');co('Entender');co('Mi pareja');n=0
    while 'Qué paso cambias' not in t() and n<14:
        n+=1
        if g.query_selector('#ch'): c('.ejm >> nth=0');c('[data-ct]')
        elif g.query_selector('main [data-cv]'): c('main [data-cv] >> nth=0');c('[data-cm]')
        elif g.query_selector('main [data-co]'): c('main [data-co] >> nth=0')
        else: c('footer .go')
    c('main [data-cv] >> nth=0');c('[data-cm]');ok('pregunta si reparar','por reparar' in t());f('prep');co('Sí');ok('va a la disculpa','Qué hiciste' in t());c('[data-close]')
    # chequeo
    def chq(niv,emo,ten,falta,pasa,des='Desde hoy'):
        g.goto(U);c('[data-ex=pulso]');c('footer [data-como=nuevo]') if g.query_selector('footer [data-como=nuevo]') else 0;co(niv)
        if niv=='Muy mal': c('main [data-co="No"]')
        [g.evaluate("()=>document.querySelectorAll('.gre').forEach(x=>x.open=true)")];cv(*emo);co(ten);cv(*falta);cv(*pasa);co(des)
        if des[0]=='M': ok('recomienda ayuda','médico o un psicólogo' in t());f('chlargo');co('Lo haré')
        return g.inner_text('main h2')
    P=lambda *l:l
    ok('eco','Eco' in chq('Mal',P('Celos','Inseguridad'),'Poca',P('Nada'),P('Siento que me rechazan o se alejan')));f('chveo')
    ok('calma primero','Calma' in chq('Mal',P('Rabia'),'Mucha',P('Nada'),P('Una discusión que me da vueltas')) and 'Paces' in t())
    ok('freno','Freno' in chq('Mal',P('Rabia'),'Mucha',P('Nada'),P('Tengo ganas de hacer algo de lo que me arrepentiré')))
    ok('llegada','Calma al llegar' in chq('Regular',P('Cansancio'),'Poca',P('Comer','Dormir'),P('Vengo cargado del trabajo')))
    ok('nudo','Nudo' in chq('Regular',P('Tristeza'),'Poca',P('Nada'),P('No lo sé')))
    ok('amigo','Amigo' in chq('Muy mal',P('Culpa'),'Poca',P('Nada'),P('Me estoy machacando'),'Más'));c('main [data-co^=Empezar]');ok('abre el elegido','Amigo' in t())
    g.goto(U);c('[data-ex=pulso]');c('footer [data-como=nuevo]') if g.query_selector('footer [data-como=nuevo]') else 0;co('Muy mal');co('Sí, o no');ok('a salvo','112' in t())
    # bien: varias a la vez, y la siguiente espera en Inicio
    g.goto(U);c('[data-ex=pulso]');c('footer [data-como=nuevo]');co('Tranquilo');cv('Calma');g.query_selector('main [data-co^=Prefiero]') and co('Prefiero');f('bien');cv('Practicar cómo quiero reaccionar','Enfrentarme a un miedo','Relajarme un rato');ok('abre la primera','Reto' not in t() and '¿' in t());ok('sin salir arriba',not g.query_selector('.top [data-close]') and 'salvo' not in g.inner_text('footer'));f('salir');c('[data-close]');ok('siguiente en inicio','También querías hacer' in t() and 'Reto' in t());f('cola');c('[data-colax]');ok('luego la otra','Relajo' in t() or 'Bajo la tensión' in t());c('[data-colai]');ok('abre calma','¿' in t());c('[data-close]');ok('cola vacia','También querías' not in t())
    # estando bien, propone segun la hora
    for hora,esp in [(8,'Alba'),(12,'Alba'),(18,'Reto'),(22,'Diario')]:
        q=g.context.browser.new_context(viewport={'width':396,'height':804},locale='es-ES',timezone_id='Europe/Rome',service_workers='block').new_page();q.add_init_script("localStorage['dia.cats']='[0,1,2,3]'");q.add_init_script("setInterval(()=>{const q=document.querySelector('footer [data-opr]');q&&q.click()},15)");q.set_default_timeout(3000);q.on('pageerror',lambda e:ERR.append(str(e)[:200]))
        q.clock.install(time=f'2026-12-23T{hora:02d}:30:00+01:00');q.goto(U);q.click('[data-ex=pulso]');q.click('footer [data-como=nuevo]');q.click('[data-co=Normal]');q.click('[data-cv=Neutral]');q.click('[data-cm]');ok(f'a las {hora} {esp}','Te propongo '+esp in q.inner_text('main'));F and hora==8 and q.screenshot(path=f'{F}/Rtoca.png');q.click('main [data-co^=Empezar]');ok('se abre '+esp,{'Alba':'¿Cómo empiezas hoy?','Reto':'¿A qué te quieres enfrentar?','Diario':'¿Cuánto tengo hoy?'}[esp] in q.inner_text('main'));q.close()
    # todo tipo de respuestas
    g.goto(U);c('[data-ex=pulso]');c('footer [data-como=nuevo]') if g.query_selector('footer [data-como=nuevo]') else 0;f('nivel');co('Ni bien');f('emos');ok('buenas, neutras y malas',all(x in t() for x in ['Bien','Ni bien ni mal','Energía y cuerpo','Enfado','Miedo','Tristeza']));ok('muchas emociones',g.locator('[data-cv]').count()>80);print('   emociones',g.locator('[data-cv]').count());cv('Neutral','Aburrimiento');g.query_selector('main [data-co^=Prefiero]') and (co('Prefiero'));ok('neutro va a opciones','¿Te apetece algo?' in t());c('.top .ic');g.query_selector('main [data-co^=Prefiero]') and c('.top .ic');ok('recuerda',g.locator('[data-cv][aria-pressed=true]').count()==2);c('details:has-text("Enfado") summary');cv('Rabia');ok('si hay algo malo, sigue','tensión' in t());c('[data-close]')
    c('nav [data-ex=sos]');ok('emergencia mantiene ayuda','No estoy a salvo' in g.inner_text('footer'));f('sos')
    print('fallos',mal,'errores',ERR)
