# La rutina: qué toca según la hora, lo hecho, el aviso único y el plan que pregunta el Diario
from playwright.sync_api import sync_playwright
import subprocess,time,atexit,json
mal=0;ERR=[]
def ok(n,c):
    global mal
    if not c: mal+=1;print('FALLO',n)
srv=subprocess.Popen(['python3','-m','http.server','8141','-d','.'],stdout=-3,stderr=-3);atexit.register(srv.kill);time.sleep(1)
with sync_playwright() as p:
    for h,m in [(9,'alba'),(14,'ref'),(19,'lleg'),(23,'diario'),(2,'diario')]:
        g=p.chromium.launch().new_context(viewport={'width':390,'height':800},timezone_id='Europe/Rome',locale='es-ES').new_page();g.set_default_timeout(3000);g.on('pageerror',lambda e:ERR.append(str(e)))
        g.clock.install(time=f'2027-01-05T{h:02}:00:00+01:00');g.goto('http://localhost:8141/index.html');c=g.click;t=lambda:g.inner_text('main')
        ok(f'{h}: toca {m}',g.eval_on_selector_all('.rato.es','l=>l.map(x=>x.closest("[data-ex]").dataset.ex)')==[m])
        if h!=14: continue
        c('main [data-ex=ref]');ok('explica cómo se juega','Cómo se juega' in t());c('[data-rj]');n=0
        while g.query_selector('[data-rg]'): c('[data-rg] >> nth=0');c('[data-rk]');n+=1
        ok('cuatro situaciones',n==4);c('[data-rm] >> nth=0');c('[data-rmk]');c('[data-rz="1"]');fr=g.inner_text('main h2');ok('sale con un plan',fr.startswith('Si '));ok('sin versión larga',not g.query_selector('[data-rl]'));c('[data-rx]');ok('hecho',g.inner_text('.rato.ya')=='Hecho')
        c('main [data-ex=diario]');ok('el Diario pregunta por el plan',fr in t());c('[data-rp="Me acordé tarde"]');ok('sin reproche','ya es acordarte' in t());c('[data-ra]');c('[data-ra]')
        c('.rutav');c('[data-avr]');a=json.loads(g.evaluate("localStorage['dia.ajustes']"))['av'];ok('un solo aviso',[x['m'] for x in a if x['on']]==['ref'] and len(a)==4);g.screenshot(path='/tmp/r1.png')
    # la semana: siete sesiones, y entre todas pasan los 18 ejercicios
    g=p.chromium.launch().new_context(viewport={'width':390,'height':800},timezone_id='Europe/Rome',locale='es-ES').new_page();g.set_default_timeout(3000);g.on('pageerror',lambda e:ERR.append(str(e)))
    g.add_init_script("(()=>{const r=Date.now.bind(Date);let b=r(),a=b;window.VEL=1;Date.now=()=>{const n=r();a+=(n-b)*window.VEL;b=n;return Math.floor(a)}})()")
    U='http://localhost:8141/index.html';c=g.click;t=lambda:g.inner_text('main');vistos=set();tot=0
    def uno():
        for _ in range(60):
            if g.query_selector('.hecho'): return
            ok('sin undefined','undefined' not in g.inner_text('#app') and 'NaN' not in t())
            if g.query_selector('[data-rj]'): c('[data-rj]')
            elif g.query_selector('[data-rt3]:not(.vu)'): g.click('[data-rt3]:not(.vu)')
            elif g.query_selector('[data-rv3]'): g.click('[data-rv3]')
            elif g.query_selector('[data-rg]:not([disabled])'): c('[data-rg] >> nth=0')
            elif g.query_selector('[data-rs]'): c('[data-rs="0"]')
            elif g.query_selector('[data-rmk]'): c('[data-rm] >> nth=0');c('[data-rmk]')
            elif g.query_selector('[data-resc]'): c('[data-resc]')
            elif g.query_selector('[data-rk]'): c('[data-rk]')
            elif g.query_selector('[data-rq]'): c('[data-rq]')
            elif g.query_selector('[data-ro],[data-rn]'): g.evaluate('window.VEL=60');g.wait_for_selector('[data-ro],[data-rn]',state='detached');g.evaluate('window.VEL=1')
            elif g.query_selector('[data-rf]'): c('[data-rf]')
            elif g.query_selector('[data-rc]'):
                for r in range(g.locator('.rapc').count()): g.locator('.rapc').nth(r).locator('button').first.click()
                c('[data-rc]')
            elif g.query_selector('[data-rz]'): c('[data-rz="1"]')
            elif g.query_selector('[data-rp]'): c('[data-rp] >> nth=0')
        ok('sin salida',False)
    for d in [1,2,3,4,5,6,0]:
        g.goto(U);g.evaluate("()=>{const a=JSON.parse(localStorage['dia.ajustes']||'{}');if(a.ex){a.ex.forEach(x=>x.t-=864e5);localStorage['dia.ajustes']=JSON.stringify(a)}}");g.goto(U)
        c(f'[data-ses="{d}"]')
        N=4 if d in (1,3,5,0) else 5
        for k in range(N):
            uno();vistos.add(g.inner_text('.nom'));tot+=1
            if k<N-1: ok(f'{d}: {k+1} de {N}',f'{k+1} de {N}' in t());c('[data-rs2]')
        ok(f'{d}: completa','completa' in t());
        if d==1: g.wait_for_timeout(500);g.screenshot(path='/tmp/s1.png')
        c('[data-rx]');ok(f'{d}: marcado',g.locator('.semd .ya').count()>=1)
        if d==3: g.wait_for_timeout(300);g.screenshot(path='/tmp/s2.png')
    ok('Espejo a diario',len({x['t']//864e5 for x in json.loads(g.evaluate("localStorage['dia.ajustes']"))['ex'] if x['m']=='esp'})==7)
    ok('los 18 en una semana',len(vistos)==18 and tot==31);print(len(vistos),'ejercicios distintos,',g.locator('.semd .ya').count(),'días hechos')
    # con objetivos, cada sesión empieza por uno distinto y guarda el proyecto elegido
    g.evaluate('localStorage.clear()');g.goto(U);c('main [data-v=olis]')
    for x in range(20): c('[data-obo][aria-pressed=false] >> nth=0')
    c('[data-olg]');vm=set()
    for z in range(3):
        g.goto(U);g.evaluate("()=>{const a=JSON.parse(localStorage['dia.ajustes']||'{}');if(a.ex){a.ex.forEach(x=>x.t-=864e5);localStorage['dia.ajustes']=JSON.stringify(a)}}");g.goto(U)
        c(f'[data-ses="{z+1}"]');ok('empieza por Norte',g.inner_text('.nom')=='Norte')
        if z==0: g.wait_for_timeout(400);g.screenshot(path='/tmp/s3.png')
        uno();vm.add(g.inner_text('main h2'));ok('va por la primera',f'1 de {[5,6,5][z]}' in t())
        if z==0: g.wait_for_timeout(500);g.screenshot(path='/tmp/s4.png')
    ok('nueve objetivos vistos en tres días',len(json.loads(g.evaluate("localStorage['dia.ajustes']"))['norte'])==9);ok('proyectos guardados',sum(len(x['p']) for x in json.loads(g.evaluate("localStorage['dia.ajustes']"))['obl']['l'])==9)
    # atrás dentro de la sesión: paso a paso, y al ejercicio anterior, sin duplicar lo guardado
    J=lambda:json.loads(g.evaluate("localStorage['dia.ajustes']"));n0=len(J()['ex']);p0=sum(len(x['p']) for x in J()['obl']['l'])
    c('[data-rs2]');seg=g.inner_text('.nom');c('[data-ra]');ok('vuelve al ejercicio anterior',g.inner_text('.nom')=='Norte' and bool(g.query_selector('.hecho')));c('[data-ra]');ok('y al paso anterior',bool(g.query_selector('[data-rmk]')));c('[data-rm] >> nth=1');c('[data-rmk]');ok('no duplica',len(J()['ex'])==n0 and sum(len(x['p']) for x in J()['obl']['l'])==p0+1);c('[data-rs2]');ok('sigue la sesión',g.inner_text('.nom')==seg)
    # a medias: se retoma donde estaba
    g.evaluate('localStorage.clear()');g.goto(U);c('[data-ses="4"]');uno();c('[data-rx]');c('[data-ses="4"]');ok('retoma en el segundo',g.inner_text('.nom')=='Freno')
    # el paso contra la vergüenza se pregunta al día siguiente
    g.evaluate('localStorage.clear()');g.goto(U)
    for q in range(2): c('main [data-ex=esp]');uno();fin=g.inner_text('main h2');c('[data-rx]')
    ok('elige un paso',fin=='Pedir algo en una tienda');c('main [data-ex=esp]');ok('el mismo día no pregunta','Tu paso era' not in t())
    g.evaluate("()=>{const a=JSON.parse(localStorage['dia.ajustes']);a.evi.t-=864e5;a.ex.forEach(x=>x.t-=864e5);localStorage['dia.ajustes']=JSON.stringify(a)}");g.goto(U);c('main [data-ex=esp]');ok('al día siguiente sí','Tu paso era: pedir algo en una tienda' in t());c('[data-rp] >> nth=1');ok('salió regular','sigues siendo el mismo' in t());uno();ok('y se cierra',json.loads(g.evaluate("localStorage['dia.ajustes']"))['evi'] is None);g.goto(U)
    g.goto(U);c('main [data-ex=lleg][data-rap]');c('[data-rp] >> nth=0');c('[data-rq]');c('[data-rmt]');c('[data-rmk]');print(g.inner_text('main h2'));c('[data-ra]');ok('conserva lo marcado',g.locator('[data-rm][aria-pressed=true]').count()==4);c('[data-ra]');g.wait_for_timeout(400);ok('el tiempo empieza de nuevo',bool(g.query_selector('[data-rq]')))
print('fallos',mal,'errores',ERR)
