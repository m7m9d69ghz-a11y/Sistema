# Básicos plegados en Inicio
from playwright.sync_api import sync_playwright
import os
F=os.environ.get('FOTOS');mal=0;ERR=[]
def ok(n,c):
    global mal
    if not c: mal+=1
    print('ok ' if c else 'FALLO',n)
import subprocess,time,atexit
srv=subprocess.Popen(['python3','-m','http.server','8137','-d','.'],stdout=-3,stderr=-3);atexit.register(srv.kill);time.sleep(1)
with sync_playwright() as p:
    for tema in ['light','dark']:
        g=p.chromium.launch().new_context(viewport={'width':390,'height':760},color_scheme=tema).new_page();g.add_init_script("localStorage['dia.cats']='[0,1,2,3]'");g.add_init_script("setInterval(()=>{const q=document.querySelector('footer [data-opr]');q&&q.click()},15)");g.set_default_timeout(3000)
        g.on('pageerror',lambda e:ERR.append(str(e)));g.on('console',lambda m:m.type=='error' and 'Error' in m.text and ERR.append(m.text[:300]))
        g.goto('http://localhost:8137/index.html');t=lambda:g.inner_text('main')
        f=lambda n:F and g.screenshot(path=f'{F}/B{tema}{n}.png')
        ok('plegado','0 de 6' in t() and not g.query_selector('#basi'));g.evaluate("document.querySelector('.portb').scrollIntoView()");f(1)
        g.click('[data-bab]');ok('abierto',g.locator('#basi [data-ba]').count()==6);g.click('#basi [data-ba=comer]');g.click('#basi [data-ba=ducha]');f(2)
        ok('cuenta','2 de 6' in t() and g.locator('.punt .si').count()==2);b=g.query_selector('#basi').bounding_box();ok('se ve entero',b['y']+b['height']<=716)
        g.click('[data-ba=ducha]');ok('se desmarca','1 de 6' in t());g.click('[data-ex=calma]');g.click('.top .ic');ok('al volver sigue abierto',bool(g.query_selector('#basi')))
        for q in g.query_selector_all('#basi [aria-pressed=false]'): g.click('#basi [aria-pressed=false] >> nth=0')
        f(3);ok('los seis','Los seis' in t() and 'undefined' not in t());[g.click('#basi [aria-pressed=true] >> nth=0') for _ in range(5)]
        g.click('[data-bab]');ok('se pliega',not g.query_selector('#basi'));g.wait_for_timeout(600);g.reload();ok('se guarda','1 de 6' in t())
print('fallos',mal,'errores',ERR)
