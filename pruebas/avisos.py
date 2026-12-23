from playwright.sync_api import sync_playwright
from PIL import Image
import json,subprocess,time
srv=subprocess.Popen(['python3','-m','http.server','8123','-d','.'],stdout=-3,stderr=-3);time.sleep(1)
U='http://localhost:8123/index.html'; nube={}
def sb(r):
    q=r.request
    if '/auth/' in q.url: return r.fulfill(json={'access_token':'a','refresh_token':'r2','expires_in':3600,'user':{'id':'u','email':'x'}})
    if q.method=='POST':
        for x in json.loads(q.post_data): nube[x['id']]=x
        return r.fulfill(status=201,body='')
    if q.method=='DELETE': return r.fulfill(status=204,body='')
    return r.fulfill(json=[{'id':k,'data':v['data'],'upd':v['upd']} for k,v in nube.items()])
ERR=[]
borr=[]
def sb2(r):
    q=r.request
    if '/functions/v1/push' in q.url: return r.fulfill(json={'key':'BEl62iUYgUivxIkv69yViEuiBIa-Ib9-SkvMeAtA3LFgDzkrxZJjSgSnfckjBJuBkr3qBUYIHBQFLXYp5Nksh8U'})
    if q.method=='DELETE' and 'noche-av' in q.url:
        for k in [k for k in nube if k.startswith('noche-av')]: del nube[k]
    if q.method=='GET' and 'not.like' in q.url: return r.fulfill(json=[])
    if q.method=='POST' and 'push_subs' in q.url: borr.append(q.post_data); return r.fulfill(status=201,body='')
    return sb(r)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':390,'height':1250},locale='es-ES',timezone_id='Europe/Rome',service_workers='block'); g=c.new_page();g.add_init_script("localStorage['dia.cats']='[0,1,2,3]'");g.add_init_script("setInterval(()=>{const q=document.querySelector('footer [data-opr]');q&&q.click()},15)"); g.set_default_timeout(5000); er=[]; n=0
    g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:m.type=='error' and 'Error' in m.text and ERR.append(m.text[:400])); c.route('https://x.supabase.co/**',sb2)
    g.add_init_script("""Object.defineProperty(window,'Notification',{value:{requestPermission:async()=>'granted'}});window.PushManager=window.PushManager||function(){};Object.defineProperty(navigator,'serviceWorker',{value:{controller:null,register:async()=>{},addEventListener(){},ready:Promise.resolve({pushManager:{getSubscription:async()=>null,subscribe:async()=>({endpoint:'https://e/1',toJSON:()=>({endpoint:'https://e/1',keys:{}})})}})}})""")
    g.goto(U); g.evaluate("()=>{localStorage.setItem('sys.sbcfg',JSON.stringify({url:'https://x.supabase.co',key:'k'}));localStorage.setItem('sys.sb',JSON.stringify({at:'o',rt:'r',exp:0,uid:'u'}))}"); g.reload()
    def s():
        global n; g.wait_for_timeout(100); g.screenshot(path=f'pruebas/v{n}.png'); n+=1
    s(); g.click('[data-v=aj]'); s(); g.click('[data-v=av]'); s(); g.click('[data-avon]'); g.wait_for_timeout(1200); print('estado',g.inner_text('main .box >> nth=0')); s()
    A={k:v['data'] for k,v in nube.items() if k.startswith('noche-av')}
    print(len(A),'avisos'); [print(k,A[k]['fecha'],A[k]['hora'],A[k]['text'],'|',A[k].get('lugar')) for k in sorted(A)[:3]]
    g.fill('[data-avh="3"]','00:00'); g.click('[data-avt="120"]'); g.wait_for_timeout(2500)
    A={k:v['data'] for k,v in nube.items() if k.startswith('noche-av')};
    print([(k[9:],A[k]['fecha'][5:],A[k]['hora']) for k in sorted(A) if k.endswith('diario')][:5])
    g.click('.ic'); g.fill('[data-gn="0"]','Ana'); g.fill('[data-gt="0"]','+34 600 000 000'); g.keyboard.press('Tab'); g.click('.ic')
    g.click('[data-ex=sos]'); g.click('[data-v=ayuda]'); s(); print(g.get_attribute('a.tel >> nth=0','href'),g.locator('a.tel').count()); g.click('[data-vuelvo]'); g.click('[data-close]')
    g.click('[data-ex=pulso]'); g.click('[data-como=nuevo]'); g.click('[data-co=Tranquilo]'); g.click('[data-cv=Calma]'); g.click('[data-cm]'); g.click('[data-co^="Ahora no"]') if g.query_selector('[data-co^="Ahora no"]') else (g.click('[data-cv^=Nada]'),g.click('[data-cm]')); g.click('footer .go'); g.wait_for_timeout(2500)
    from datetime import date; h=date.today().isoformat(); print('pulso de hoy quitado:', not any(k.startswith(f'noche-av.{h}') and k.endswith('pulso') for k in nube)); print('ajustes en nube', 'noche-ajustes' in nube)
    g.goto(U+'?open=noche-av.2026-12-22.0.prac'); print('abre desde aviso:',g.inner_text('.nom'))
    print('errores',er)
    O=Image.new('RGB',(400*n,1250))
    for i in range(n):O.paste(Image.open(f'pruebas/v{i}.png'),(400*i,0))
    O.save('pruebas/v.png')
finally: srv.kill()
print('consola',ERR[:3])
