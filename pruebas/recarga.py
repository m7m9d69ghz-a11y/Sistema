# Botón de recargar, con el service worker de verdad y una versión nueva
from playwright.sync_api import sync_playwright
import subprocess,time,shutil,re,os
D='/tmp/sitio';shutil.rmtree(D,ignore_errors=True);os.mkdir(D)
for f in ['index.html','sw.js','manifest.json','icon-180.png','icon-512.png','favicon.svg']: shutil.copy(f,D)
v=re.search(r'content="v(\d+)"',open('index.html').read())[1];n=str(int(v)+1)
srv=subprocess.Popen(['python3','-m','http.server','8141','-d',D],stdout=-3,stderr=-3);time.sleep(1);mal=0
def ok(t,c):
    global mal
    mal+=not c;print('ok ' if c else 'FALLO',t)
try:
 with sync_playwright() as p:
    c=p.chromium.launch().new_context(viewport={'width':390,'height':760},locale='es-ES');g=c.new_page();U='http://localhost:8141/';g.goto(U);g.wait_for_timeout(1500);g.reload();g.wait_for_timeout(500)
    g.evaluate("localStorage['dia.buzb']=JSON.stringify('no me pierdas')")
    g.click('[data-recar]');g.wait_for_timeout(700);ok('ya la última',f'Ya tienes la última, la {v}' in g.inner_text('.hola'));g.screenshot(path='/tmp/f/rec.png')
    for f in ['index.html','sw.js']: s=open(f).read();open(f'{D}/{f}','w').write(s.replace('v'+v,'v'+n).replace('Versión '+v,'Versión '+n))
    g.click('[data-recar]');g.wait_for_timeout(2500);ok('avisa',f'Actualizada. Versión {n}' in g.inner_text('.hola'));ok('entra en la nueva',g.get_attribute('meta[name=sysver]','content')=='v'+n);ok('sin parámetros',g.url==U);ok('no pierde datos',g.evaluate("localStorage['dia.buzb']")=='"no me pierdas"')
    g.click('nav [data-v=reg]');ok('también en Historial',bool(g.query_selector('[data-recar]')))
    srv.kill();time.sleep(.3);g.click('[data-recar]');g.wait_for_timeout(900);t=g.inner_text('.hola');ok('sin conexión no rompe','última' in t or 'No hay conexión' in t);print(t.replace('\n',' / '))
finally: srv.kill()
print('fallos',mal)
