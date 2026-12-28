# python3 pruebas/objetivos.py: objetivos del año en Inicio, cada uno con sus proyectos
from playwright.sync_api import sync_playwright
import subprocess,time,json
s=subprocess.Popen(['python3','-m','http.server','8198'],stdout=-3,stderr=-3);time.sleep(1);F=0;E=[]
def ok(n,b):
    global F
    if not b:F+=1;print('FALLO',n)
L='OBJETIVOS 2030\n\n* Primero, con coma.\n\n* Segundo <b>raro</b>\n\n* Ahorrar 1k-2k\n'+''.join(f'\n* Objetivo de ejemplo número {i}, algo más largo para ocupar dos líneas\n' for i in range(12))
try:
 with sync_playwright() as p:
    g=p.chromium.launch().new_context(viewport={'width':390,'height':800},locale='es-ES',has_touch=True).new_page();g.set_default_timeout(6000);g.on('pageerror',lambda e:E.append(str(e)))
    U='http://localhost:8198/';c=g.click;w=lambda n=300:g.wait_for_timeout(n);t=lambda:g.inner_text('main')
    P=lambda:json.loads(g.evaluate("localStorage['dia.ajustes']"))['obl']
    an=lambda n:ok('ancho '+n,g.evaluate("()=>{const m=document.querySelector('main');return m.scrollWidth<=m.clientWidth}"))
    g.goto(U);w(700);ok('sin Chequeo',not g.query_selector('[data-ex=pulso]'));ok('arriba',g.evaluate("()=>document.querySelector('.obl').getBoundingClientRect().top<document.querySelector('.cat .tar').getBoundingClientRect().top"))
    # Inicio solo enseña títulos, y el botón de información explica cada ejercicio
    ok('solo títulos',g.locator('.cat small,.obl small').count()==0);g.screenshot(path='/tmp/q0.png');c('[data-v=qes]');w();an('qué es');ok('todos explicados',g.locator('.qes').count()==20 and 'undefined' not in t());g.screenshot(path='/tmp/q1.png');g.evaluate("document.querySelector('main').scrollTop=9999");g.screenshot(path='/tmp/q2.png')
    c('.qes[data-ex=esp]');w();ok('abre Espejo','Espejo' in t());c('.top .ic');w();ok('vuelve a la guía',g.locator('.qes').count()==20);c('.qes[data-v=sos]');w();print('sos:',t()[:80]);g.goto(U);w(500)
    c('main [data-v=olis]');an('opciones');w();g.screenshot(path='/tmp/op0.png');c('[data-obo="Ahorrar"]');c('[data-obo^="Hacer nuevos"]');c('[data-obo^="Viajar"]');c('[data-obo^="Viajar"]');v=g.input_value('#obl');ok('opciones a la lista',v.startswith('Objetivos 20') and v.count('* ')==2 and 'Viajar' not in v);ok('marcadas',g.locator('[data-obo][aria-pressed=true]').count()==2);ok('cuenta','2 en tu lista' in g.inner_text('footer'));g.locator('[data-obo=Ahorrar]').scroll_into_view_if_needed();g.screenshot(path='/tmp/op1.png')
    c('.top .ic');c('main [data-v=olis]');ok('siguen marcadas',g.locator('[data-obo][aria-pressed=true]').count()==2)
    for x in range(g.locator('[data-obo][aria-pressed=false]').count()): c('[data-obo][aria-pressed=false] >> nth=0')
    c('[data-olg]');w();ok('todas',g.locator('.obf').count()==20);w()
    vis=set()
    for i in range(20):
        c(f'.obf >> nth={i}');a=tuple(x.inner_text() for x in g.query_selector_all('[data-obi]'));ok(f'ideas {i}',len(a)>=6 and a not in vis);vis.add(a);print(g.input_value('#obt')[:34],'|',a[0]);an(f'ideas {i}');c('.top .ic')
    c('.obf >> nth=14');w();g.screenshot(path='/tmp/id0.png');c('[data-obi][data-k=r] >> nth=0');c('[data-oba=p]');c('[data-obi][data-k=p] >> nth=0');c('[data-obi][data-k=p] >> nth=0');y=P()['l'][14];ok('idea guardada',len(y['r'])==1 and len(y['p'])==2 and all(z['t'] for z in y['p']));ok('ya no se ofrece',y['r'][0]['t'] not in [x.inner_text() for x in g.query_selector_all('[data-obi]')]);w();g.screenshot(path='/tmp/id1.png')
    c('.top .ic');c('.obf >> nth=14');ok('con algo escrito, plegadas',g.locator('[data-obi]').count()==0);w();g.screenshot(path='/tmp/id2.png');c('[data-obs=r]');ok('se abren',g.locator('[data-obi]').count()==3);c('.top .ic');g.screenshot(path='/tmp/op2.png');g.evaluate("localStorage.clear()");g.goto(U);w(500)
    c('main [data-v=olis]');g.fill('#obl',L);c('.top .ic');c('main [data-v=olis]');ok('guarda el borrador','Segundo' in g.input_value('#obl'))
    c('[data-olg]');w();ok('título',g.inner_text('main h2').startswith('Objetivos 2030'));ok('quince',g.locator('.obf').count()==15);ok('sin html',g.locator('.obf b b').count()==0);an('lista')
    c('.obf >> nth=2');ok('entra','Resultados clave' in t() and g.locator('.obk').count()==0);g.screenshot(path='/tmp/ob4.png');c('[data-oba=p]');c('[data-oba=p]');ok('una en blanco como mucho',g.locator('.obk').count()==1);ok('escribe directo',g.evaluate("document.activeElement.dataset.k")=='p');c('.top .ic');c('.obf >> nth=2');ok('la vacía se va',g.locator('.obk').count()==0)
    c('[data-oba=p]');g.keyboard.type('Abrir una cuenta de ahorro');c('[data-oba=p]');g.fill('[data-obp][data-k=p] >> nth=1','* Uno\n* Dos con un nombre bastante largo para ver si ocupa dos líneas enteras');
    c('[data-oba=r]');g.keyboard.type('Tener 5.000 € el 31 de diciembre');c('[data-oba=r]');g.keyboard.type('Tres meses de gastos guardados');ok('resultados',[y['t'][:4] for y in P()['l'][2]['r']]==['Tene','Tres']);c('[data-obx][data-k=r] >> nth=1');c('[data-obx][data-k=r] >> nth=1');ok('borra solo el resultado',len(P()['l'][2]['r'])==1 and len(P()['l'][2]['p'])==3);ok('añade tres',g.locator('[data-obp][data-k=p]').count()==3);an('proyectos');w();g.screenshot(path='/tmp/ob2.png')
    g.fill('[data-obp][data-k=p] >> nth=0','Cuenta nueva');g.fill('#obt','Ahorrar 3k');c('.top .ic');w();ok('cambia',"Ahorrar 3k" in t() and '3 proyectos' in t() and '1 resultado' in t());g.screenshot(path='/tmp/ob1.png')
    g.evaluate("()=>{const a=JSON.parse(localStorage['dia.ajustes']);a.obl.l.forEach(x=>{if(!x.r.length)delete x.r});localStorage['dia.ajustes']=JSON.stringify(a)}");g.goto(U);w(600);ok('en Inicio, solo la tarjeta',g.locator('.obf').count()==0 and g.locator('.obl i svg').count()==2);g.screenshot(path='/tmp/ob0.png');c('[data-v=objs]');w();g.screenshot(path='/tmp/ob3.png');c('.obf >> nth=2');ok('resultado guardado',g.input_value('[data-obp][data-k=r]').startswith('Tener'));ok('se queda guardado',g.input_value('[data-obp][data-k=p] >> nth=0')=='Cuenta nueva')
    c('[data-obx][data-k=p] >> nth=1');ok('pide confirmar',g.locator('[data-obp][data-k=p]').count()==3);c('[data-obx][data-k=p] >> nth=1');ok('borra',[x['t'][:3] for x in P()['l'][2]['p']]==['Cue','Dos'])
    g.fill('#obt','');c('.top .ic');ok('no pierde el nombre',P()['l'][2]['t']=='Ahorrar 3k')
    # la lista: renombrar y ordenar conserva los proyectos; quitar uno con proyectos avisa
    c('main [data-v=olis]');v=g.input_value('#obl').split('\n');g.fill('#obl','\n'.join([v[0],v[3].replace('3k','4k')]+[v[1],v[2]]+v[4:]));c('[data-olg]');w();ok('renombrar conserva',[y['t'] for y in P()['l'] if y['p'] and len(y['r'])==1]==['Ahorrar 4k'])
    c('main [data-v=olis]')
    v=g.input_value('#obl').split('\n');k=[i for i,y in enumerate(P()['l']) if y['p']][0]+1;g.fill('#obl','\n'.join([v[0]]+[v[k]]+[y for i,y in enumerate(v[1:],1) if i!=k]));c('[data-olg]');w();ok('ordenar conserva',len(P()['l'][0]['p'])==2)
    c('main [data-v=olis]');v=g.input_value('#obl').split('\n');g.fill('#obl','\n'.join([v[0]]+v[2:]));c('[data-olg]');ok('avisa antes','Se borrarán con él' in g.inner_text('footer') and len(P()['l'])==15);c('[data-olg]');w();ok('lo quita',len(P()['l'])==14)
    c('.obf >> nth=0');c('[data-obd]');ok('objetivo: confirma',len(P()['l'])==14);c('[data-obd]');w();ok('objetivo borrado',len(P()['l'])==13 and g.locator('.obf').count()==13);c('.top .ic');w();ok('atrás lleva a Inicio',g.locator('.cat').count()>0)
    # un aviso antiguo de Chequeo desaparece y los demás se quedan
    g.evaluate("()=>{const a=JSON.parse(localStorage['dia.ajustes']);a.av=[{m:'pulso',h:'16:00',d:[1],on:1},{m:'diario',h:'22:00',d:[1],on:1}];localStorage['dia.ajustes']=JSON.stringify(a)}");g.goto(U);w(500);ok('aviso fuera',[a['m'] for a in json.loads(g.evaluate("localStorage['dia.ajustes']"))['av']]==['diario']);ok('objetivos intactos',len(P()['l'])==13)
    # sin objetivos, vuelve a Inicio
    c('[data-v=objs]');c('main [data-v=olis]');g.fill('#obl','');c('[data-olg]');c('[data-olg]');w();ok('vacía vuelve a Inicio',g.locator('.cat').count()>0 and 'del año' in g.inner_text('.obl'))
finally:s.kill()
print('fallos',F,'errores',E)
