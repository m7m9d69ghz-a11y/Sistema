# Giro y Soltar: cada camino, retomar tras salir y proponer primero lo que mejor ha ido
from playwright.sync_api import sync_playwright
import subprocess,time,atexit,json
mal=0;ERR=[]
def ok(n,c):
    global mal
    if not c: mal+=1
    print('ok ' if c else 'FALLO',n)
srv=subprocess.Popen(['python3','-m','http.server','8141','-d','.'],stdout=-3,stderr=-3);atexit.register(srv.kill);time.sleep(1)
with sync_playwright() as p:
    g=p.chromium.launch().new_context(viewport={'width':390,'height':800}).new_page();g.set_default_timeout(4000);g.on('pageerror',lambda e:ERR.append(str(e)))
    U='http://localhost:8141/index.html';t=lambda:g.inner_text('main');g.goto(U)
    def foto(n): g.wait_for_timeout(450);g.screenshot(path=f'/tmp/g_{n}.png')
    def ay():
        if g.query_selector('[data-rj]'): g.click('[data-rj]')
    def toca(*l):
        ay()
        if g.query_selector('[data-rmk]'):
            for x in l: g.locator('[data-rm]',has_text=x).first.click()
            g.click('[data-rmk]')
        else: g.locator('main [data-rp]',has_text=l[0]).first.click()
    def num(n): g.click(f'.nums [data-rp="{n}"]')
    def salta(): ay();g.click('[data-rq]')
    def frase():
        ay()
        for r in range(g.locator('.rapc').count()): g.locator('.rapc').nth(r).locator('button').first.click()
        foto('frase');g.click('[data-rc]')
    def fuera(): g.click('[data-rx]')
    foto('inicio')
    # cedido
    g.click('main [data-ex=giro]');foto('g1');num(3);foto('g2');toca('Nada de esto');ok('sin básicos salta la pregunta','Un minuto' in t());salta();foto('g3');toca('He cedido');toca('Que se enfade');ay();ok('explica el miedo','se acumula' in t());frase();toca('Lo digo hoy');foto('g4');toca('Andar');foto('g5')
    g.goto(U);g.click('main [data-ex=giro]');ok('retoma al volver','Andar diez minutos' in t() and bool(g.query_selector('[data-rz]')));g.click('[data-rz="1"]');num(6);foto('g6')
    x=json.loads(g.evaluate("localStorage['dia.ajustes']"))['ex'][-1];ok('guarda medida y acción',x['a']==3 and x['b']==6 and x['ac']=='Andar diez minutos');ok('guarda respuestas',len(x['qa'])>5);ok('frase al final','Yo quería' in t());fuera()
    # cuerpo
    g.click('main [data-ex=giro]');num(4);toca('Comer','Dormir');toca('Sí, sobre todo');salta();ok('viene del cuerpo: directo a hacer','Haz una cosa' in t() and g.inner_text('main [data-rp] >> nth=0')=='Comer algo');toca('Andar');g.click('[data-rz="1"]');num(7);fuera()
    # dolido
    g.click('main [data-ex=giro]');num(4);toca('Silencio');toca('Un poco');salta();toca('Algo me');toca('Rabia','Celos');g.click('[data-rm] >> nth=0');g.click('[data-rmk]');g.click('[data-rm] >> nth=0');g.click('[data-rmk]');toca('Lo suelto');ok('propone lo que mejor ha ido','andar diez minutos' in t() and g.inner_text('main [data-rp] >> nth=0')=='Andar diez minutos');toca('Ducharme');g.click('[data-rz="0"]');ok('si no puede, algo pequeño','algo pequeño' in t());salta();num(4);ok('igual','Ya le has hecho caso' in t());fuera()
    # conmigo, y no lo sé
    g.click('main [data-ex=giro]');num(2);toca('Nada');salta();toca('Estoy mal');toca('No valgo','Siempre');ok('amigo','no valgo' in t());toca('Yo te quiero');toca('Acabar una');toca('Llamar');g.click('[data-rz="1"]');num(1);ok('muy bajo: avisa','llama hoy' in t());foto('g7');fuera()
    g.click('main [data-ex=giro]');num(2);toca('Nada');salta();toca('No lo sé');ok('no lo sé: directo a hacer','Haz una cosa' in t());g.click('[data-ra]');ok('atrás','debajo' in t());toca('No lo sé');toca('Andar');g.click('[data-rz="1"]');num(3);fuera()
    # Soltar
    def resp():
        ay();g.click('[data-rq]')
    def juego():
        ay()
        if g.query_selector('[data-rs]'):
            foto('s3')
            for _ in range(4): g.click('[data-rs="0"]');g.click('[data-rk]')
        else: foto('s3b');g.click('[data-rq]')
    def ini(): g.click('main [data-ex=solt]');num(8);foto('s1');toca('Frente','Cejas','Sienes','Clavículas');ok('zona a zona','Sube las cejas' in t());foto('s2');salta();toca('El trabajo','Que algo');juego()
    ini();toca('No depende');foto('s4');toca('Lo que va');foto('s5');toca('Preparar');ay();ok('no lo llevo yo','no lo llevo yo' in t());foto('s6');resp();num(5);foto('s7');ok('lo mío','Preparar lo primero' in t());fuera()
    ini();toca('Sí, pero');ok('su rato','diez minutos' in t());toca('Mañana por la mañana');resp();num(9);ok('muy fuerte: avisa','No te quedes solo' in t());fuera()
    ini();toca('Sí, hoy');toca('Pedir ayuda');g.goto(U);g.click('main [data-ex=solt]');ok('Soltar retoma','Pedir ayuda' in t());g.click('[data-rz="1"]');resp();num(2);ok('ocupado','Ya te has ocupado' in t());fuera()
    g.click('nav [data-v=reg]');ok('en Historial','Mis últimos' in t());g.goto(U)
    g.set_viewport_size({'width':320,'height':600});g.click('main [data-ex=giro]');num(3);ok('cabe en móvil pequeño',g.evaluate("document.documentElement.scrollWidth<=320"))
print('errores',ERR);print('fallos',mal)
