# El diagnóstico recoge lo que contesto en los cortos, cómo salgo, qué falta y lo que yo digo
from playwright.sync_api import sync_playwright
import subprocess,time,atexit,json
mal=0;ERR=[]
def ok(n,c):
    global mal
    if not c: mal+=1;print('FALLO',n)
srv=subprocess.Popen(['python3','-m','http.server','8163','-d','.'],stdout=-3,stderr=-3);atexit.register(srv.kill);time.sleep(1)
with sync_playwright() as p:
    g=p.chromium.launch().new_context(viewport={'width':390,'height':760},locale='es-ES',timezone_id='Europe/Rome',service_workers='block').new_page();g.set_default_timeout(4000);g.on('pageerror',lambda e:ERR.append(str(e)[:300]));g.on('console',lambda m:m.type=='error' and 'Error' in m.text and ERR.append(m.text[:300]))
    U='http://localhost:8163/index.html';c=g.click;t=lambda:g.inner_text('#app');P=lambda:json.loads(g.evaluate("localStorage['dia.ajustes']"))
    g.goto(U);g.evaluate("()=>{localStorage.clear();const n=Date.now();localStorage['dia.ajustes']=JSON.stringify({av:[],ex:[{m:'esp',t:n-3*864e5,r:'Frase antigua'},{m:'lim',t:n-2*864e5,r:'no quiero vivir'}]})}");g.goto(U)
    def llegar(n):
        c('main [data-ex=lleg][data-rap]')
        for _ in range(40):
            if g.query_selector('.hecho'): return
            for q in ('[data-rj]','[data-rq]','[data-rf]'):
                if g.query_selector(q): c(q);break
            else:
                if g.query_selector('[data-rm]'): c('[data-rm] >> nth=0');c('[data-rmk]')
                else: c('[data-rp] >> nth=0')
        ok('sin salida',False)
    llegar(0);ok('pregunta cómo salgo','¿Cómo sales?' in t());c('[data-fi=Mejor]');ok('sin más preguntas si va bien','ha faltado' not in t());c('[data-rx]')
    llegar(1);c('[data-fi=Igual]');c('[data-fa="0"]');c('[data-fa="3"]');g.screenshot(path='/tmp/g1.png');c('[data-rx]')
    x=P()['ex'];ok('guarda respuestas',len(x)==4 and len(x[-1]['qa'])>=3 and x[-1]['fi']=='Igual' and len(x[-1]['fa'])==2)
    # lo dejo a medias
    c('main [data-ex=lleg][data-rap]');c('[data-rp] >> nth=0');c('[data-rq]');g.goto(U);llegar(2);c('[data-rx]')
    c('[data-ses="1"]')
    for _ in range(60):
        if g.query_selector('[data-ek=fuera]'): break
        if g.query_selector('[data-ek=sal]'): c('[data-ek=sal]')
        else:
            if g.query_selector('[data-eo]'): c('[data-eo="1"]')
            c('footer [data-ek=sig]')
    c('[data-fi=Peor]');c('[data-fa="1"]');c('[data-ek=fuera]');ok('entrenamiento',P()['ent'][-1]['fi']=='Peor')
    c('nav [data-v=reg]');c('main [data-v=dgn]');ok('pregunta','¿Qué mejorarías' in t());c('[data-dgv]');ok('avisa si no contesto','Pregúntamelo' in t());c('[data-dgv]')
    c('[data-dgk="2"]');g.fill('#dgfa','Cuando me corrigen delante de gente');c('[data-dgk="0"]');ok('no borra',g.input_value('#dgfa')=='Cuando me corrigen delante de gente');g.fill('#dgpa','Viaje con mi familia');g.screenshot(path='/tmp/g2.png',full_page=False);c('[data-dgv]');d=t();print(d[d.index('DIAGNÓSTICO'):][:6500])
    for k in ['LO QUE DIGO YO','Más adaptado a mí, Más corto','delante de gente','Viaje con mi familia','QUÉ INFORMACIÓN FALTA','solo guardan la frase final','Frase antigua','Igual (1)','Le faltó: Se me ha hecho largo','Entrenamiento del día: 1 vez. Peor','LO QUE MÁS CONTESTO','Lo dejé en','Cómo salí: Mejor']: ok(k,k in d)
    ok('nada delicado','vivir' not in d);ok('sin usar bien','Calma al llegar' not in d.split('Sin usar desde')[1].split('\n')[0] and 'Espejo' not in d.split('Sin usar desde')[1].split('\n')[0]);ok('ancho',g.evaluate("document.documentElement.scrollWidth<=innerWidth"))
    c('[data-dgs]');d=t();ok('sin detalle','Viaje con' not in d and 'Me quedé con' not in d and 'LO QUE MÁS CONTESTO' not in d)
    g.goto(U);c('nav [data-v=reg]');c('main [data-v=dgn]');ok('se guarda',g.input_value('#dgpa')=='Viaje con mi familia')
print('fallos',mal,'errores',ERR[:4])
