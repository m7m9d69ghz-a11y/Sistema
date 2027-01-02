# Ejercicios cortos: cada uno de principio a fin, varias veces, con el reloj acelerado
from playwright.sync_api import sync_playwright
import subprocess,time,atexit,json,random,sys
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
mal=0;ERR=[]
def ok(n,c):
    global mal
    if not c: mal+=1;print('FALLO',n)
srv=subprocess.Popen(['python3','-m','http.server','8139','-d','.'],stdout=-3,stderr=-3);atexit.register(srv.kill);time.sleep(1)
M=['alba','diario','calma','fre','proc','eco','ami','esp','lleg','lim','tes','foco','plan','arr','reto','prac','ref','voz','norte','giro','solt'];FOTO=set()
with sync_playwright() as p:
    g=p.chromium.launch().new_context(viewport={'width':390,'height':800}).new_page();g.set_default_timeout(4000);g.on('pageerror',lambda e:ERR.append(str(e)))
    g.add_init_script("(()=>{const r=Date.now.bind(Date),z=r();window.VEL=1;let b=r(),a=b;Date.now=()=>{const n=r();a+=(n-b)*window.VEL;b=n;return Math.floor(a)}})()")
    U='http://localhost:8139/index.html';t=lambda:g.inner_text('main')
    g.goto(U)
    def foto(n):
        if n not in FOTO: FOTO.add(n);g.wait_for_timeout(500);g.screenshot(path=f'/tmp/c_{n}.png')
    def hace(m,vuelta):
        pasos=0
        while not g.query_selector('.hecho'):
            pasos+=1;x=t()
            if pasos>70: ok(m+' sin salida',False);return
            for b in ['undefined','NaN','[object','null']: ok(f'{m}: {b}',b not in g.inner_text('#app'))
            ok(m+' ancho',g.evaluate("()=>{const m=document.querySelector('main');return m.scrollWidth<=m.clientWidth}"))
            if g.query_selector('[data-rj]'): foto('ayuda');g.click('[data-rj]')
            elif g.query_selector('[data-rt3]:not(.vu)'): g.click('[data-rt3]:not(.vu)')
            elif g.query_selector('[data-rv3]'): foto('tres');g.click('[data-rv3]')
            elif g.query_selector('[data-rs]'): foto('sort');g.click(f'[data-rs="{random.randint(0,1)}"]');foto('sort2')
            elif g.query_selector('[data-rg]:not([disabled])'): foto('cual');q=g.locator('[data-rg]');q.nth(random.randrange(3)).click();foto('cual2')
            elif g.query_selector('[data-rmk]'):
                if vuelta==2: g.click('[data-rmt]')
                else: q=g.locator('[data-rm]');q.nth(random.randrange(q.count())).click()
                foto('varias');foto('var_'+m);g.click('[data-rmk]')
            elif g.query_selector('[data-resc]'): g.fill('#esci','70');foto('escala');g.click('[data-resc]')
            elif g.query_selector('[data-rk]'): g.click('[data-rk]')
            elif g.query_selector('[data-rh]'):
                foto('hold');b=g.query_selector('[data-rh]').bounding_box();g.mouse.move(b['x']+99,b['y']+99);g.evaluate("window.VEL=8");n0=x
                for _ in range(9):
                    if not g.query_selector('[data-rh]'): break
                    g.mouse.down();g.wait_for_timeout(950);g.mouse.up();g.wait_for_timeout(650)
                g.evaluate("window.VEL=1");ok(m+' respiración acaba',not g.query_selector('[data-rh]') or g.inner_text('main')!=n0)
            elif g.query_selector('[data-ro]'):
                g.click('[data-rj2]');ok('ayuda a un toque','Cómo se juega' in t());g.wait_for_timeout(300);g.click('[data-rj]')
                g.click('[data-ro="1"]');g.evaluate("window.VEL=15");g.wait_for_timeout(1500);g.click('[data-ro="-1"]');g.evaluate("window.VEL=1");foto('wave');g.evaluate("window.VEL=30");g.wait_for_selector('[data-ro]',state='detached');g.evaluate("window.VEL=1")
            elif g.query_selector('[data-rn]'):
                for _ in range(2):
                    for _ in range(4): g.click('.bola')
                    g.click('footer [data-rn]')
                foto('count');g.click('footer [data-rn]');g.evaluate("window.VEL=60");g.wait_for_selector('[data-rn]',state='detached');g.evaluate("window.VEL=1")
            elif g.query_selector('[data-rf]'): foto('find');g.click('[data-rf]')
            elif g.query_selector('[data-rc]'):
                for r in range(g.locator('.rapc').count()):
                    q=g.locator('.rapc').nth(r).locator('button');q.nth(random.randrange(q.count())).click()
                foto('frase');g.click('[data-rc]')
            elif g.query_selector('[data-rd]'): g.click('[data-rd]');foto('dado');g.click('footer [data-rp]')
            elif g.query_selector('[data-rz]'): foto('haz');q=g.locator('[data-rz]');q.nth(random.randrange(q.count())).click()
            elif g.query_selector('[data-rq]'):
                foto('timer')
                if vuelta: g.click('[data-rq]')
                else: g.evaluate("window.VEL=200");g.wait_for_function("x=>document.querySelector('main').innerText!==x&&!document.querySelector('[data-rq]')",arg=x,timeout=8000);g.evaluate("window.VEL=1")
            else:
                foto('tap_'+m)
                if vuelta==1 and pasos==2: g.click('[data-ra]');g.click('main [data-rp] >> nth=0') if g.query_selector('main [data-rp]') else None;continue
                q=g.locator('main [data-rp]');q.nth(random.randrange(q.count())).click()
        foto('fin_'+m)
    g.click('main [data-v=olis]')
    for x in range(20): g.click('[data-obo][aria-pressed=false] >> nth=0')
    g.click('[data-olg]');g.click('.top .ic')
    for v in range(3):
        for m in M:
            g.click(f'main [data-ex={m}]');ok(m+' entra directo',bool(g.query_selector('.rap')));hace(m,v)
            n=len(json.loads(g.evaluate("localStorage['dia.ajustes']"))['ex']);ok(m+' se guarda una vez',n==v*len(M)+M.index(m)+1);g.click('[data-rx]');ok(m+' vuelve a Inicio',bool(g.query_selector('.hola')))
    # las seis formas de Espejo, con su medida
    vis=set()
    for v in range(7):
        g.click('main [data-ex=esp]');g.click('[data-rp="8"]');vis.add(g.inner_text('main h2'));hace('esp',2);ok('mide antes y después',g.inner_text('.esm b >> nth=0')=='8' and 'antes' in t());g.wait_for_timeout(500);g.screenshot(path=f'/tmp/e{v}.png');g.click('[data-rx]')
    ok('siete formas distintas',len(vis)==7);g.click('nav [data-v=reg]');ok('gráfica y pruebas','lo que hago me define' in t() and 'también es verdad de mí' in t());g.wait_for_timeout(300);g.screenshot(path='/tmp/e_h.png');g.click('nav [data-v=home]')
    # versión larga, atrás, emergencia e historial
    g.click('main [data-ex=lim]');g.click('[data-ra]');ok('atrás sale',bool(g.query_selector('.hola')))
    g.click('main [data-ex=lim]');g.click('[data-v=sos]');ok('emergencia','Emergencia' in t());g.click('[data-atras]');print('tras emergencia:',g.inner_text('#app')[:50].replace('\n',' '))
    g.goto(U);g.click('main [data-ex=esp]');hace('esp',1);g.click('[data-rl]');ok('versión larga','Cuánto dura' in t());g.click('.top .ic');ok('de la larga a Inicio',bool(g.query_selector('.hola')))
    # un reto aceptado se retoma al volver a abrir la app
    g.click('main [data-ex=reto]');q=g.inner_text('.carta b');g.click('footer [data-rp]');g.click('[data-rm] >> nth=0');g.click('[data-rmk]');g.wait_for_timeout(300);g.goto(U);g.click('main [data-ex=reto]');ok('retoma el reto',g.query_selector('.carta b') and g.inner_text('.carta b')==q)
    g.goto(U);g.click('nav [data-v=reg]');ok('en Historial','Mis últimos ejercicios cortos' in t());g.click('main [data-v=dgn]');g.click('[data-dgv]');ok('en el diagnóstico','EJERCICIOS CORTOS' in t())
print('fallos',mal,'errores',ERR[:4])
