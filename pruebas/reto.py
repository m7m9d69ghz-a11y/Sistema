# Reto (escenas y misiones), Alba, Freno, Chequeo y respuestas multiples
from playwright.sync_api import sync_playwright
import os,json
F=os.environ.get('FOTOS');mal=0;ERR=[]
def ok(n,c):
    global mal
    if not c: mal+=1
    print('ok ' if c else 'FALLO',n)
with sync_playwright() as p:
    g=p.chromium.launch().new_context(viewport={'width':396,'height':804},locale='es-ES',timezone_id='Europe/Rome').new_page();g.set_default_timeout(3000)
    g.on('pageerror',lambda e:ERR.append(str(e)[:300]));g.on('console',lambda m:m.type=='error' and 'Error' in m.text and ERR.append(m.text[:300]))
    U='file://'+os.path.abspath('index.html');g.goto(U);t=lambda:g.inner_text('main');c=g.click;n=0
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
    c('nav [data-v=home]');c('[data-ex=alba]');f('aprev');c('footer [data-como=nuevo]');f('alba');co('Cansado');f('aang');c('main [data-co] >> nth=0');f('agra');c('.ejm >> nth=0');c('[data-ct]');cv('Tuve suerte, y la vi');c('footer .go');c('main [data-co] >> nth=0');f('acomp');co('Pedir ayuda');co('Antes de cenar');f('afin');co('Mejor');c('footer .go');ok('compromiso en inicio','Pedir ayuda con una cosa' in t());f('acasa')
    c('[data-ex=diario]');c('footer [data-como=nuevo]');c('[data-rt=corto]')
    for q in ['dorm','ener','tens']: c(f'[data-g={q}] >> nth=1')
    c('[data-next]');c('[data-next]');c('[data-e=Calma] >> nth=0');c('[data-fz=Calma][data-niv=Bastante]');c('[data-next]');ok('diario pregunta compromiso','te comprometiste' in t());f('dcump');c('[data-next]');ok('no avanza','te comprometiste' in t());c('main button:has-text("A medias")');c('[data-next]');ok('avanza','te comprometiste' not in t());c('.top .ic')
    # freno: cambia segun el impulso
    vistos=set()
    for im in ['Escribir','Contestar','Irme','Mirar','Decir','Comprar','Quedarme']:
        g.goto(U);g.query_selector('#mas') or c('[data-tod]');c('[data-ex=fre]');c('footer [data-como=nuevo]');
        if im=='Escribir': f('freno')
        co(im);co('Bastante');vistos.add(t());c('main [data-cv] >> nth=0');c('main [data-cv] >> nth=1');c('[data-cm]');vistos.add(t());c('main [data-cv] >> nth=0');c('[data-cm]')
        if im=='Escribir': f('fola')
        co('He aguantado');co('Un poco');vistos.add(t());c('main [data-cv] >> nth=0');c('[data-cm]');vistos.add(t());c('main [data-co] >> nth=0');co('Mejor');c('footer .go')
    ok('freno distinto en cada impulso',len(vistos)==28);ok('guarda plan',ult()['prac'].startswith('Si '))
    # balanza: ejemplos que se suman
    g.query_selector('#mas') or c('[data-tod]');c('[data-ex=bal]');c('footer [data-como=nuevo]');c('.ejm >> nth=0');c('.ejm >> nth=1');ok('frase extrema, una',g.input_value('#ch').count('\n')==0);c('[data-ct]');c('.ejm >> nth=0');c('.ejm >> nth=2');f('bal');ok('balanza varias',g.input_value('#ch').count('\n')==1);c('[data-close]')
    # chequeo
    def chq(niv,emo,ten,falta,pasa,des='Desde hoy'):
        g.goto(U);c('[data-ex=pulso]');c('footer [data-como=nuevo]') if g.query_selector('footer [data-como=nuevo]') else 0;co(niv)
        if niv=='Muy mal': c('main [data-co="No"]')
        cv(*emo);co(ten);cv(*falta);cv(*pasa);co(des)
        if des[0]=='M': ok('recomienda ayuda','médico o un psicólogo' in t());f('chlargo');co('Lo haré')
        return g.inner_text('main h2')
    P=lambda *l:l
    ok('eco','Eco' in chq('Mal',P('Celos','Inseguridad'),'Poca',P('Nada'),P('Siento que me rechazan o se alejan')));f('chveo')
    ok('calma primero','Calma' in chq('Mal',P('Rabia'),'Mucha',P('Nada'),P('Una discusión que me da vueltas')) and 'Testigo' in t())
    ok('freno','Freno' in chq('Mal',P('Rabia'),'Mucha',P('Nada'),P('Tengo ganas de hacer algo de lo que me arrepentiré')))
    ok('llegada','Llegada' in chq('Regular',P('Cansancio'),'Poca',P('Comer','Dormir'),P('Vengo cargado del trabajo')))
    ok('nudo','Nudo' in chq('Regular',P('Tristeza'),'Poca',P('Nada'),P('No lo sé')))
    ok('amigo','Amigo' in chq('Muy mal',P('Culpa'),'Poca',P('Nada'),P('Me estoy machacando'),'Más'));c('main [data-co^=Empezar]');ok('abre el elegido','Amigo' in t())
    g.goto(U);c('[data-ex=pulso]');c('footer [data-como=nuevo]') if g.query_selector('footer [data-como=nuevo]') else 0;co('Muy mal');co('Sí, o no');ok('a salvo','112' in t())
    print('fallos',mal,'errores',ERR)
