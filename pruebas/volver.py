from playwright.sync_api import sync_playwright
ERR=[]
import subprocess,time,json
seed=open('pruebas/azar.py').read().split('SEED="""')[1].split('"""')[0]
srv=subprocess.Popen(['python3','-m','http.server','8130','-d','.'],stdout=-3,stderr=-3);time.sleep(1)
mal=0
def ok(n,x,y):
    global mal
    if y not in x: mal+=1; print('FALLO',n,'| esperaba',y,'| hay',x[:70].replace('\n',' / '))
try:
 with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_context(viewport={'width':390,'height':700},service_workers='block',locale='es-ES').new_page();g.add_init_script("localStorage['dia.cats']='[0,1,2,3]'");g.add_init_script("setInterval(()=>{const q=document.querySelector('footer [data-opr]');q&&q.click()},15)");g.set_default_timeout(3000);e=[];g.on('pageerror',lambda x:e.append(str(x)));g.on('console',lambda m:m.type=='error' and 'Error' in m.text and ERR.append(m.text[:400]))
    U='http://localhost:8130/index.html';g.goto(U);g.evaluate(seed);g.reload()
    t=lambda:g.inner_text('main');A=lambda:g.click('.top .ic');T=lambda:g.wait_for_timeout(5);c=g.click
    top=lambda:g.evaluate("document.querySelector('main').scrollTop")
    # su caso: Nudo > Eco > atras
    c('[data-ex=proc]');g.evaluate("document.querySelector('main').scrollTop=60");y=top();c('[data-ex=eco]');ok('previa',t(),'Cuándo usarlo');c('[data-como=nuevo]');A();ok('eco>previa',t(),'Cuándo usarlo');A();ok('eco>guia',t(),'¿Qué te pasa ahora?');
    if abs(top()-y)>2: print('FALLO posicion',top(),y)
    A();ok('guia>inicio',t(),'Kairós')
    # todos > cada ejercicio > atras
    for m in ['diario','prac','pulso','eco','ami','fre','alba','lim','tes','reto','arr']:
        T();c(f'main [data-ex={m}]')
        ok(m+' previa',t(),'Cuánto dura');c('[data-como=nuevo]');A();ok(m+'>previa',t(),'Cuánto dura');A();ok(m+'>todos',t(),'Para crecer')
    T();c('main [data-ex=proc]');A();ok('nudo en todos',t(),'Para crecer')
    T();c('main [data-ex=calma]');c('[data-ex=lleg]');A();ok('llegada>calma',t(),'¿Qué te pasa');A();ok('calma>todos',t(),'Para crecer')
    # buzon desde Nudo, con texto a medias
    c('[data-ex=proc]');c('main [data-v=buz]');g.fill('#buz','a medias');A();ok('buzon>guia',t(),'¿Qué te pasa');c('main [data-v=buz]');ok('texto buzon',g.input_value('#buz'),'a medias');A();A()
    # respuestas dentro de un ejercicio
    c('[data-ex=proc]');c('[data-ex=eco]');c('[data-como=nuevo]');c('[data-co^="Que me"]');g.fill('#ch','No me saludó');c('[data-ct]');c('[data-co="Mi pareja"]');c('[data-cv="Que se va a ir"]');c('[data-cv="Que no le importo"]');c('[data-cm]');A();ok('marcada',' '.join(g.locator('[data-cv][aria-pressed=true]').all_inner_texts()),'Que no le importo');ok('marcada',g.inner_text('[data-cv][aria-pressed=true]'),'Que se va a ir');A();A();ok('texto',g.input_value('#ch'),'No me saludó');A();A();A();ok('al principio>guia',t(),'¿Qué te pasa');A()
    # escribir, salir y retomar
    T();c('[data-ex=eco]');c('[data-como=nuevo]');c('[data-co^="Que me"]');g.fill('#ch','uno');c('[data-ct]');c('[data-co="Mi pareja"]');g.fill('#cvx','mi miedo raro');c('[data-cm]');A();ok('otra',g.input_value('#cvx'),'Mi miedo raro');c('[data-close]');ok('salir>inicio',t(),'Kairós');T();c('[data-ex=eco]');ok('elige',g.inner_text('footer'),'a medias');A();ok('elige>todos',t(),'Para crecer')
    # diario
    c('[data-ex=diario]');c('[data-como=nuevo]');c('[data-rt=medio]');A();A();A();ok('diario>inicio',t(),'Kairós')
    c('[data-ex=diario]');
    if g.query_selector('footer [data-como]'): c('[data-como=nuevo]')
    c('[data-rt=corto]');c('.top [data-v=sos]');A();ok('emergencia>diario',t(),'¿Cómo he estado hoy?');c('.top [data-v=sos]');c('[data-v=ayuda]');c('[data-vuelvo]');ok('ayuda>emergencia',t(),'¿Cómo estás?');c('[data-close]');ok('salir>diario',t(),'¿Cómo he estado hoy?');A();A();A()
    # historial
    c('nav [data-v=reg]');g.evaluate("document.querySelector('.row:nth-of-type(6)')&&0;document.querySelector('main').scrollTop=1500");y=top();g.evaluate("document.querySelectorAll('.row')[3].click()");A();ok('dia>historial',t(),'Historial')
    if abs(top()-y)>2: print('FALLO posicion historial',top(),y); mal+=1
    g.evaluate("document.querySelectorAll('.row')[3].click()");c('[data-corr]');c('[data-next]');A();A();ok('corregir>dia',t(),'Diario de las');A();ok('>historial',t(),'Historial')
    c('[data-v=inf]');A();ok('informe',t(),'Historial');c('[data-pr] >> nth=0');A();ok('practicarlo>historial',t(),'Historial')
    c('[data-v=aj]');c('[data-v=av]');A();ok('avisos>ajustes',t(),'Ajustes');A();ok('ajustes>historial',t(),'Historial');c('nav [data-v=home]');c('[data-v=aj]');A();ok('ajustes>inicio',t(),'Kairós')
    # ayuda desde el buzon tras dejar otro ejercicio
    c('[data-v=buz]');g.fill('#buz','a veces quiero morir');c('[data-bza]');c('[data-vuelvo]');ok('ayuda>buzon',t(),'Buzón');A()
    # deslizar
    c('[data-ex=proc]');c('[data-ex=ami]');g.evaluate("""()=>{const m=document.querySelector('main'),f=(n,x)=>{const t=new Touch({identifier:1,target:m,clientX:x,clientY:300});m.dispatchEvent(new TouchEvent(n,{bubbles:true,touches:n==='touchend'?[]:[t],changedTouches:[t]}))};f('touchstart',5);f('touchend',160)}""");ok('deslizar',t(),'¿Qué te pasa')
    print('fallos',mal,'errores',e)
finally: srv.kill()
print('consola',ERR[:3])
