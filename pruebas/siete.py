# Seguimiento, niveles, conversación difícil, ciclo, objetivo del mes (v300)
from playwright.sync_api import sync_playwright
import os,json
F=os.environ.get('FOTOS');mal=0;ERR=[]
def ok(n,c):
    global mal
    if not c: mal+=1
    print('ok ' if c else 'FALLO',n)
import subprocess,time,atexit
srv=subprocess.Popen(['python3','-m','http.server','8135','-d','.'],stdout=-3,stderr=-3);atexit.register(srv.kill);time.sleep(1)
with sync_playwright() as p:
    g=p.chromium.launch().new_context(viewport={'width':396,'height':804},locale='es-ES',timezone_id='Europe/Rome',service_workers='block').new_page();g.add_init_script("localStorage['dia.cats']='[0,1,2,3]'");g.set_default_timeout(3000)
    g.on('pageerror',lambda e:ERR.append(str(e)[:300]));g.on('console',lambda m:m.type=='error' and 'Error' in m.text and ERR.append(m.text[:300]))
    U='http://localhost:8135/index.html';c=g.click;t=lambda:g.inner_text('main')
    def f(x): F and g.screenshot(path=f'{F}/S{x}.png')
    def co(x): c(f'main [data-co^="{x}"]')
    def cv(*l):
        for x in l: c(f'[data-cv="{x}"]')
        c('[data-cm]')
    def tx(x): g.fill('#ch',x);c('[data-ct]')
    def ini(l=[],aj={}):
        g.goto(U);g.evaluate("([l,a])=>{localStorage.clear();const n=Date.now();localStorage['dia.calmas']=JSON.stringify({upd:1,l:l.map(x=>({v:2,...x,t:n-x.h*36e5}))});if(Object.keys(a).length){const b={av:[],...a};if(b.dn){b.dich={};l.forEach((x,i)=>b.dn[i]&&(b.dich[n-x.h*36e5]=b.dn[i]))}localStorage['dia.ajustes']=JSON.stringify(b)}}",[l,aj]);g.goto(U)
    def ab(m):
        g.query_selector(f'main [data-ex={m}]') or g.wait_for_timeout(5);c(f'main .tar[data-ex={m}]')
        if g.query_selector('.opt[data-ex]'): c(f'main .opt[data-ex={m}]')
        g.query_selector('footer [data-como=nuevo]') and c('footer [data-como=nuevo]')
    def fin(n=14):
        for _ in range(n):
            if g.query_selector('.hola'): return
            assert 'undefined' not in t() and 'NaN' not in t(),t()
            if g.query_selector('#ch'): g.query_selector('#ch').input_value() or c('.ejm >> nth=0');c('[data-ct]')
            elif g.query_selector('main [data-cv]'): c('main [data-cv] >> nth=0');c('[data-cm]')
            elif g.query_selector('main [data-co^="Seguir con esta"]'): c('main [data-co^="Seguir con esta"]')
            elif g.query_selector('main [data-co]'): c('main [data-co] >> nth=0')
            else: c('footer .go')
    ult=lambda:json.loads(g.evaluate("localStorage['dia.calmas']"))['l'][-1]
    dich=lambda:list(json.loads(g.evaluate("localStorage['dia.ajustes']")).get('dich',{}).values())
    # limite, nivel 1
    ini();ab('lim');ok('sin nada pendiente empieza normal','¿Qué necesitas?' in t());co('Decir que no');co('Mi pareja');c('main [data-cv] >> nth=0');c('[data-cm]');c('main [data-cv] >> nth=1');c('[data-cm]');c('main [data-co] >> nth=0')
    for _ in range(3): c('.ejm >> nth=0');c('[data-ct]')
    c('[data-ct]');cv('Que se enfade');f('xuno');ok('te contestan','¿En serio? Siempre igual contigo.' in t() and 'Nivel 1' in t());co('Mira quién habla');f('xve');ok('explica el ataque','se ha perdido por el camino' in t());co('Probar');co('Entiendo que te moleste');c('footer .go');ok('nivel 1, una ronda','¿Cuándo se lo dices?' in t());co('Mañana');co('Mejor');fin();x=ult();ok('guardado',x['modo']=='lim' and 'Mira quién habla' in x['xH'] and 'zS' not in x and 'xTy' not in x and not x.get('xOk'));ok('en Inicio','Quería decir esto' in t())
    # seguimiento
    L=dict(modo='lim',tema='Mi pareja',frase='Esta semana no puedo ayudarte',hacer='Poner un límite',fin='Mejor')
    ini([dict(L,h=30)]);ab('lim');f('zini');ok('pregunta que paso','¿Qué pasó?' in t() and 'Esta semana no puedo' in t());co('Todavía no');co('Me dio miedo');ok('ajusta','practicamos también su respuesta' in t() and '¿Qué necesitas?' in t());ok('apuntado',dich()==['Todavía no']);co('Decir que no');co('Mi pareja');ok('el aviso se va','practicamos también' not in t())
    c('[data-ca]');c('[data-ca]') if '¿Qué necesitas?' not in t() else 0;ok('atrás funciona','¿Qué necesitas?' in t())
    ini([dict(L,h=30)]);ab('lim');co('Ahora no');ok('se puede saltar','¿Qué necesitas?' in t() and dich()==[] if g.evaluate("localStorage['dia.ajustes']") else True)
    ini([dict(L,h=30)]);ab("lim");co('Sí, y fue bien');cv('Lo dije corto');ok('recuerda que ayuda','te ayuda esto. Lo dije corto' in t())
    ini([dict(L,h=600)]);ab('lim');ok('lo viejo no se pregunta','¿Qué necesitas?' in t())
    # niveles
    ini([dict(L,h=900+i) for i in range(5)],{'dn':['Sí, y fue bien']*5});ab('lim');co('Decir que no');co('El trabajo');c('main [data-cv] >> nth=0');c('[data-cm]');c('main [data-cv] >> nth=1');c('[data-cm]');c('main [data-co] >> nth=0')
    for _ in range(3): c('.ejm >> nth=0');c('[data-ct]')
    c('[data-ct]');cv('Que no diga nada');n=0
    while 'Cuándo se lo dices' not in t() and n<9:
        n+=1;q=[e for e in g.query_selector_all('main [data-co]') if any(w in e.inner_text() for w in ['Esta vez no','hoy no puedo','Yo no puedo'])];q[0].click();c('footer .go')
    ok('nivel 3, tres rondas',n==3 and 'sin ceder y sin atacar' in t());co('Hoy');co('Mejor');fin();ok('firme cuenta',ult().get('xOk')==1)
    # amigo
    A=dict(modo='ami',callo='Soy un desastre',amigo='Un mal día no te define',mHaz='Preguntar a alguien que sepa',fin='Mejor')
    ini([dict(A,h=50)]);ab('ami');ok('amigo pregunta','Preguntar a alguien' in t());co('Sí, y me costó');ok('costó','entrena más' in t());tx('Soy un desastre');f('mcree');ok('se repite y recuerda','Ya te lo dijiste otra vez' in t() and 'no te define' in t());co('Casi del todo');cv('Me sale solo');c('main [data-co] >> nth=0');tx('He gritado en casa');c('.ejm >> nth=0');c('[data-ct]');c('footer .go');f('mhaz');ok('hacer algo','Pedir perdón por eso' in t());co('Pedir perdón');co('Un poco');ok('baja','Pesa menos' in t());co('No');co('Mejor');fin();x=ult();ok('amigo guardado',x['cr1']=='Casi del todo' and x['cr2']=='Un poco')
    # paces
    ini([dict(modo='tes',tema='Mi pareja',cicYo='Subo el tono',cicEl='Se calla',cambio='Pedir diez minutos y volver',h=70,fin='Mejor')]);ab('tes');ok('paces pregunta','¿Has podido hacerlo?' in t());co('Sí, y fue');cv('Respiré antes de hablar');co('Entender');co('Mi pareja')
    while '¿qué haces tú?' not in t(): c('.ejm >> nth=0');c('[data-ct]')
    ok('cuenta discusiones','número 2' in t());cv('Me callo y me cierro','Subo el tono');cv('Insiste más');f('ciclo');ok('ciclo','La otra persona: insiste más' in t() and 'estoy mal y aún no sé' in t() and 'Bajar la voz' in t());c('main [data-cv] >> nth=0');c('[data-cm]');co('No');co('Mejor');fin();ok('ciclo guardado','cierro' in ult()['cicYo'])
    # eco
    E1=dict(modo='eco',eTipo='Que me rechazan o se alejan',absoluto='Que se va a ir',justo=['Tenía examen al día siguiente'],hacer='Esperar hasta mañana y mirar otra vez',fin='Mejor')
    ini([dict(E1,h=90),dict(E1,h=40)],{'dn':['No, no era para tanto',None]});ab('eco');f('ecoz');ok('eco comprueba','¿Ha sido así?' in t());co('No, no');ok('cuenta aciertos','De 2 veces, fue así en 0' in t());co('Que me');tx('Tardó en contestar');co('Mi pareja');cv('Que se va a ir');f('ecree');ok('historial del miedo','2 veces' in t() and 'En 2 de ellas' in t());co('Casi');co('Solo es');ok('explicación propia','Tenía examen' in t());cv('Tenía examen al día siguiente');cv('Enfadarme o atacar');co('Esperar');c('main [data-cv] >> nth=0');c('[data-cm]');co('Un poco');ok('lo has bajado tú','Lo has bajado tú' in t());co('Mejor');fin()
    # nudo
    ini([dict(modo='proc',pens=['No me valora'],justo=['Puedo preguntarlo'],fin='Mejor',h=400,tema='Mi pareja')]);ab('proc');co('Con calma');g.query_selector('[data-cv="Nada de eso"]') and cv('Nada de eso');co('Mi pareja');tx('No me saludó')
    for _ in range(12):
        if 'Qué frase te viene' in t(): break
        if g.query_selector('main [data-cv]'): c('main [data-cv] >> nth=0');c('[data-cm]')
        elif g.query_selector('main [data-co]'): c('main [data-co] >> nth=0')
        else: c('footer .go')
    pe=g.get_attribute('main [data-cv] >> nth=0','data-cv');g.evaluate("p=>{}",pe);c('main [data-cv] >> nth=0');c('[data-cm]');co('Lo estoy');c('main [data-cv] >> nth=0');c('[data-cm]');ok('mide',' comparado con antes' in t());co('Igual');f('reta');ok('lleva la contraria','un poco la contraria' in t());c('.ejm >> nth=0');c('[data-ct]');ok('sigue',bool(t()) and 'undefined' not in t());fin(20);ok('nudo termina',ult()['modo']=='proc')
    PE=pe;ini([dict(modo='proc',pens=[PE],justo=['Puedo preguntarlo mañana'],fin='Mejor',h=400,tema='Mi pareja')]);ab('proc');co('Tres');g.query_selector('[data-cv="Nada de eso"]') and cv('Nada de eso');co('Mi pareja');tx('No me saludó')
    for _ in range(12):
        if '¿qué es?' in t() or 'más justa contigo' in t(): break
        q=g.query_selector(f'[data-cv="{PE}"]')
        if q: q.click();c('[data-cm]')
        elif g.query_selector('main [data-cv]'): c('main [data-cv] >> nth=0');c('[data-cm]')
        elif g.query_selector('main [data-co]'): c('main [data-co] >> nth=0')
        else: c('footer .go')
    print('  nudo corto:',t()[:200].replace('\n',' / '))
    if '¿qué es?' in t(): ok('dice que se repite','ya lo apuntaste otra vez' in t());co('Un poco');ok('ofrece lo que sirvió','Puedo preguntarlo mañana' in t())
    # ensayo
    ini([dict(modo='proc',paso='Me cambiaron el turno sin avisar',fin='Mejor',h=20)]);ab('prac');'¿Cuál practico?' in t() and c('main [data-co] >> nth=0');co('En el trabajo');f('pesc');ok('escena real','Me cambiaron el turno' in t());co('Me cambiaron');ok('la usa','Esta vez lo cambias tú' in t());fin(12);ok('ensayo guardado',ult()['esc'].startswith('Me cambiaron'))
    Q=dict(modo='prac',p='Si me interrumpen, digo "déjame acabar"')
    ini([dict(Q,h=60),dict(Q,h=50),dict(Q,h=40)],{'dn':['Sí, y me salió']*2});ab('prac');ok('ensayo pregunta','¿Te ha tocado usarlo?' in t());co('Sí, pero no');co('Me pudo');ok('sin castigo','falta repetirlo' in t());fin(20);ok('sube de nivel','«' in ult().get('xH',''))
    # arranque
    ini([dict(modo='arr',tarea='Llamar al banco',prox='buscar el teléfono',est2='Queda más, sigo otro día',fin='Mejor',h=22)]);g.wait_for_timeout(5);ok('en la tarjeta','Sigues con: llamar al banco' in t());ab('arr');co('He avanzado');ok('sigue por donde iba','buscar el teléfono' in t());c('.ejm >> nth=0');c('[data-ct]');c('main [data-cv] >> nth=0');c('[data-cm]');co('Ya los');f('queda');co('Sigo otros');ok('otra ronda','Diez minutos' in t());co('Ya los');co('Queda');tx('mandarlo');co('Mejor');fin();x=ult();ok('arranque guardado',x['tarea']=='Llamar al banco' and x['prox']=='mandarlo' and 'prox0' not in x)
    R1=dict(modo='arr',tarea='Llamar al banco',fin='Igual')
    ini([dict(R1,h=60),dict(R1,h=30)],{'dn':['No la he tocado',None]});ab('arr');co('No la he');f('decide');ok('a la segunda, decide','Decide de verdad' in t());co('Soltarla');co('Mejor');fin();ini([dict(R1,h=30,est2='Soltada')]);ab('arr');ok('soltada no vuelve','¿Cuál es tu caso?' in t())
    # objetivo
    ini([dict(modo='lim',h=3,frase='x')]);ok('propone objetivo','Elige un objetivo' in t());f('ini1');c('[data-v=obj]');f('obj1');c('[data-obj=antes]');f('obj2');c('[data-obn="2"]');ok('semana','Semana 1: a medias' in t());c('[data-atras]');f('ini2');ok('en Inicio','Decir lo que siento antes' in t() and 'Entrenarlo con' in t());c('main .box .alt[data-ex]');ok('abre el que toca','Ensayo' in t() or 'Paces' in t())
    # foco
    ini();ab('foco');f('fc1');co('Con los sonidos');ok('un minuto','0:5' in t() or '1:00' in t());f('fc2');co('Ya está');co('Muchas');ok('volver cuenta','repetición bien hecha' in t());cv('Cosas pendientes');ok('manda a Plan','Plan está para eso' in t());co('Al empezar');co('Mejor');fin();ok('foco guardado',ult()['fcV']=='Al empezar una tarea' and 'fcR' not in ult())
    ini([dict(modo='foco',fcV='Al comer',h=30+i) for i in range(5)]);ab('foco');ok('seguimiento','¿Te acordaste?' in t());co('Sí, y fue');cv('Lo dije corto');ok('sube a tres','3 minutos' in t());co('Caminando');co('Me ha');ok('si agobia, cambia','ojos abiertos' in t())
    # plan
    ini();ab('plan');tx('comprar pan\nllamar a casa, lavadora\nun trámite');cv('Comprar pan','Llamar a casa','Lavadora','Un trámite');ok('no deja cuatro','Has marcado 4' in t());c('[data-cv="Un trámite"]') if g.get_attribute('[data-cv="Un trámite"]','aria-pressed')=='true' else 0
    for x in ['Comprar pan','Llamar a casa','Lavadora']:
        if g.get_attribute(f'[data-cv="{x}"]','aria-pressed')!='true': c(f'[data-cv="{x}"]')
    c('[data-cm]');co('Por la noche');co('Por la mañana');f('pl2');co('Después de comer');tx('coger la bolsa');co('Un paseo');co('Que se me olvide');f('pl3');ok('ordenado por horas',t().index('llamar a casa')<t().index('comprar pan') and 'undefined' not in t());co('Mejor');fin();f('plini');ok('en Inicio','Mi plan de' in t() and 'coger la bolsa' in t());c('[data-plk="0"]');ok('se tacha','1 de 3' in t());ok('cuenta como hecho','He avanzado' in dich());c('[data-plk="0"]');ok('se desmarca',dich()==[])
    # pedir y escuchar
    ini();ab('lim');co('Pedir');co('Mi pareja');tx('avisarme si llegas tarde');tx('llegas tarde y no lo sé');co('preocupado');ok('frase','Cuando llegas tarde y no lo sé, me siento preocupado. ¿Podrías avisarme si llegas tarde?' in g.input_value('#ch'));f('pide');c('[data-ct]');co('Pedir algo');co('Hoy');co('Mejor');fin();ok('queda pendiente','Quería decir esto' in t())
    ini();ab('lim');co('Escuchar');f('oye');co('Pues busca');ok('explica','llega pronto' in t());co('Probar');co('Uf, vienes');c('footer .go');co('Te has sentido');c('footer .go');c('main [data-co] >> nth=0');n=0
    while 'Con quién lo vas a usar' not in t() and n<4:
        n+=1;c('main [data-co^=Seguir]') if g.query_selector('main [data-co^=Seguir]') else c('footer .go')
    co('Con mi pareja');co('Mejor');fin();ok('escuchar guardado','Pues busca' in ult()['oH'] and 'oN' not in ult())
    # todos los objetivos
    ini();c('[data-v=obj]');f('ob0');c('[data-obj=todos]');f('ob1');ok('rota','Las próximas semanas' in t());c('[data-atras]');ok('esta semana','Todos mis objetivos. Esta semana' in t())
    a=g.evaluate("()=>{const a=JSON.parse(localStorage['dia.ajustes']);a.obj.f-=8*864e5;localStorage['dia.ajustes']=JSON.stringify(a);return 1}");g.goto(U);ok('a la semana cambia','Parar antes de actuar' in t() and 'undefined' not in t())
    # inicio
    g.evaluate("localStorage.clear()");g.add_init_script("localStorage.removeItem('dia.cats')");g.goto(U);f('ini301');ok('solo cada día abierta',g.locator('.cat .tar').count()==3);c('[data-cat="3"]');g.wait_for_timeout(500);f('cat');ok('abre crecer','Foco' in t() and bool(g.query_selector('.tar[data-ex=foco]')));g.add_init_script("localStorage['dia.cats']='[0,1,2,3]'")
    # alba por niveles
    A0=dict(modo='alba',wAng='Mi casa',wGra='x',comp='Cenar sin móvil',wCu='Cenando',wFr='Una cosa cada vez',fin='Mejor')
    def al():
        cv('Contento');c('main [data-co] >> nth=0');c('.ejm >> nth=0');c('[data-ct]');cv('Me atreví');c('main [data-co] >> nth=0');co('Esta mañana');cv('Aprender algo')
    ini([dict(A0,h=30)]);ab('alba');al();ok('alba nivel 1','¿Con qué idea miras el día?' in t())
    ini([dict(A0,h=30+24*i) for i in range(3)]+[dict(modo='proc',pens=['Se va a enfadar'],fin='Igual',h=50)]);ab('alba');al();f('wlio');ok('alba nivel 2','sube de nivel' in t() and 'Se te repite últimamente' in t());co('Se va a enfadar');f('walt');cv('Es una posibilidad, no un hecho');ok('termina','Miro el día así: es una posibilidad' in t());co('Mejor');fin();ok('guarda',ult()['wLio']=='Se va a enfadar')
    ini([dict(A0,h=30+24*i) for i in range(10,0,-1)]+[dict(A0,h=20,wLio='Se va a enfadar',wFr='Si pasa, veré qué hago')]);ab('alba');f('wver');ok('comprueba al día siguiente','¿Qué pasó con este pensamiento?' in t() and 'Se va a enfadar' in t());co('Apareció y le');ok('lo reconoce','verlo venir' in t());al();co('Se va a enfadar');ok('ofrece lo que sirvió','ya le contestaste' in t());c('main [data-cv] >> nth=0');c('[data-cm]');co('Pregunto');f('wfin');ok('alba nivel 3','Si aparece «Se va a enfadar»: pregunto' in t())
    # alba cuando no se siente nada
    ini();ab('alba');cv('Vacío, no siento nada');f('vacio');ok('no le hace agradecer','No te voy a pedir que agradezcas' in t());co('Una ducha');ok('acaba corto','Con eso hoy ya has cumplido' in t());co('Un poco');fin();ok('queda como compromiso','Una ducha' in t())
    ini([dict(modo='alba',wAsi='Vacío, no siento nada',comp='x',wCu='y',h=30+24*i) for i in range(2)]);ab('alba');cv('Vacío, no siento nada');ok('si se repite, ayuda','a un médico o a un psicólogo' in t())
    ini();ab('alba');cv('Sin ganas');ok('elige','¿Qué te vendría mejor hoy?' in t());co('Entender');ok('lleva a Nudo','¿Cuánto tienes ahora?' in t())
    # diagnostico
    ini([dict(L,h=30,cicYo=''),dict(E1,h=60)],{'dn':['Sí, y fue bien','No, no era para tanto'],'obj':{'id':'antes','f':0}});c('[data-v=buz]');c('[data-dgv]');x=t();ok('diagnóstico nuevo',all(y in x for y in ['MI OBJETIVO DEL MES','EN LA VIDA REAL','Límite, nivel 1 de 3','de 1 comprobados, fue así en 0']) and 'undefined' not in x and 'NaN' not in x)
    print('errores',ERR);print('fallos',mal+len(ERR))
