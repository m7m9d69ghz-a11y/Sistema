# Mis básicos: tarjeta en Inicio, página propia y rutinas según los objetivos
from playwright.sync_api import sync_playwright
import subprocess,time,atexit,json
mal=0;ERR=[]
def ok(n,c):
    global mal
    if not c: mal+=1;print('FALLO',n)
srv=subprocess.Popen(['python3','-m','http.server','8137','-d','.'],stdout=-3,stderr=-3);atexit.register(srv.kill);time.sleep(1)
with sync_playwright() as p:
    for tema in ['light','dark']:
        g=p.chromium.launch().new_context(viewport={'width':390,'height':800},color_scheme=tema).new_page();g.set_default_timeout(3000);g.on('pageerror',lambda e:ERR.append(str(e)))
        g.goto('http://localhost:8137/index.html');t=lambda:g.inner_text('main');c=g.click
        ok('tarjeta, sin desplegar',g.locator('[data-v=bas]').count()==1 and not g.query_selector('#basi'));ok('sin Quería decir','Quería decir' not in t());g.wait_for_timeout(300);g.screenshot(path=f'/tmp/b0{tema}.png')
        c('[data-v=bas]');ok('los seis',g.locator('#basi [data-ba]').count()==6);ok('sin objetivos no hay rutinas',not g.query_selector('#ruti'))
        c('[data-ba=comer]');c('[data-ba=ducha]');ok('marca',g.locator('#basi [aria-pressed=true]').count()==2);c('[data-ba=ducha]');ok('desmarca',g.locator('#basi [aria-pressed=true]').count()==1)
        c('.top .ic');ok('vuelve a Inicio',bool(g.query_selector('.hola')))
        c('main [data-v=olis]')
        for x in range(20): c('[data-obo][aria-pressed=false] >> nth=0')
        c('[data-olg]');c('.top .ic');c('[data-v=bas]');ok('rutinas y móvil arriba',g.locator('#ruti [data-ba]').count()==10 and g.get_attribute('main [data-ba] >> nth=0','data-ba')=='movil');g.wait_for_timeout(300);g.screenshot(path=f'/tmp/b3{tema}.png');c('[data-ba=idioma]');ok('rutina marcada',g.locator('#ruti [aria-pressed=true]').count()==1);ok('ancho',g.evaluate("()=>{const m=document.querySelector('main');return m.scrollWidth<=m.clientWidth}"))
        g.wait_for_timeout(300);g.screenshot(path=f'/tmp/b1{tema}.png');g.evaluate("document.querySelector('#ruti').scrollIntoView()");g.screenshot(path=f'/tmp/b2{tema}.png')
        g.wait_for_timeout(600);g.reload();c('[data-v=bas]');ok('se guarda',g.locator('[data-ba][aria-pressed=true]').count()==2)
print('fallos',mal,'errores',ERR)
