# El Diario aprovecha los ejercicios del día
from playwright.sync_api import sync_playwright
import subprocess,time,os
srv=subprocess.Popen(['python3','-m','http.server','8133','-d','.'],stdout=-3,stderr=-3);time.sleep(1)
F=os.environ.get('FOTOS');mal=0;ERR=[]
def ok(n,c):
    global mal
    if not c: mal+=1
    print('ok ' if c else 'FALLO',n)
try:
 with sync_playwright() as p:
    g=p.chromium.launch().new_context(viewport={'width':390,'height':760},service_workers='block',locale='es-ES',timezone_id='Europe/Rome').new_page();g.add_init_script("localStorage['dia.cats']='[0,1,2,3]'");g.add_init_script("setInterval(()=>{const q=document.querySelector('footer [data-opr]');q&&q.click()},15)");g.set_default_timeout(3000)
    g.on('pageerror',lambda e:ERR.append(str(e)));g.on('console',lambda m:m.type=='error' and ERR.append(m.text[:300]))
    U='http://localhost:8133/index.html';t=lambda:g.inner_text('main');c=g.click
    def foto(n):
        if F: g.screenshot(path=f'{F}/D{n}.png')
    def num():
        for q in ['dorm','ener','tens']: g.click(f'[data-g={q}] >> nth=1')
        c('[data-next]');c('[data-next]')
    def emo(x):
        c(f'[data-e="{x}"] >> nth=0');c(f'[data-fz="{x}"][data-niv=Bastante]');c('[data-next]')
    def empieza(r,con):
        g.goto(U);g.evaluate("""con=>{localStorage.clear();const n=Date.now(),l=con?[{t:n-3e5,modo:'proc',v:2,paso:'Me hablaron mal <en> el "turno"',tema:'El trabajo',siento:['Agobio','Rabia'],fin:'Mejor'},{t:n-2e5,modo:'pulso',v:2,nivel:'Regular',siento:['Calma']},{t:n-3*864e5,modo:'eco',v:2,paso:'ANTIGUO',siento:['Celos']}]:[];localStorage.setItem('dia.calmas',JSON.stringify({upd:1,l}))}""",con);g.reload()
        c('[data-ex=diario]');c('[data-como=nuevo]');x=t();c(f'[data-rt={r}]');return x
    def titulos(n=14):
        r=[]
        for _ in range(n):
            if not g.query_selector('main h2'): break
            r.append(g.inner_text('main h2'))
            if 'practicar mañana' in r[-1]: break
            for q in ['[data-g=guar]','[data-g=cedi][data-x^=Hoy]','[data-g=ella1]','[data-g=ella2]','[data-g=bien2]']:
                if g.query_selector(q): c(q+' >> nth=0')
            c('[data-next]')
            if g.query_selector('main h2') and g.inner_text('main h2')==r[-1]: r.append('PARADO '+g.inner_text('.falta'));break
        return r
    x=empieza('medio',False);ok('sin ejercicios, nada nuevo','Hoy ya has hecho' not in x);num();ok('emociones normales','ya marcaste' not in t());emo('Agobio');ok('pregunta el tipo','Qué día ha sido' in t())
    x=empieza('medio',True);ok('resumen','Hoy ya has hecho' in x and 'Nudo' in x and 'Acabé mejor' in x and 'Eco' not in x);g.click('.top .ic');foto('rato');c('[data-rt=medio]')
    num();ok('emociones de hoy',"ya marcaste" in t());ok('sin marcar',not g.query_selector('[data-e][aria-pressed=true]'));ok('sin repetir',g.locator('[data-e=Agobio]').count()==1);foto('emo');emo('Agobio')
    ok('pregunta si cerrado','¿Cómo lo dejas?' in t() and '<en>' in t() and 'ANTIGUO' not in t());c('[data-next]');ok('no avanza sin marcar','¿Cómo lo dejas?' in t());c('[data-x="Está cerrado"]');foto('cerr');c('[data-next]')
    r=titulos();print(r);ok('se salta lo trabajado',not any('Qué pasó' in y or 'día ha sido' in y or 'cosa pequeña' in y for y in r) and 'PARADO' not in ''.join(r));ok('ideas del tema','El trabajo' in t() and 'El dinero' not in t());g.click('[data-g=plan] >> nth=0');c('[data-next]')
    c('nav [data-v=home]') if g.query_selector('nav [data-v=home]') else g.goto(U);c('nav [data-v=reg]');g.click('.row >> nth=0');foto('ver');ok('queda en historial','Está cerrado' in t() and 'undefined' not in t());g.click('[data-corr] >> nth=0');ok('corregir abre',bool(g.query_selector('main h2')))
    empieza('medio',True);num();emo('Rabia');c('[data-x="Queda algo"]');c('[data-next]');c('[data-t=hard]');c('[data-next]') if 'día ha sido' in t() else 0
    ok('tema ya puesto',g.get_attribute('[data-g=tema][data-x="El trabajo"]','aria-pressed')=='true');c('[data-ej=paso] >> nth=0');foto('paso');ok('texto reutilizado','<en> el "turno"' in g.input_value('#paso'))
    empieza('largo',True);
    if 'respiraciones' in t(): c('[data-next]')
    num();emo('Agobio');c('[data-x="Está cerrado"]');c('[data-next]');r=titulos();print(r);ok('largo termina','practicar mañana' in r[-1])
    empieza('corto',True);num();emo('Agobio');ok('corto sin paso extra','guardado algo' in t())
    print('fallos',mal,'errores []' if not ERR else ERR)
finally: srv.kill()
