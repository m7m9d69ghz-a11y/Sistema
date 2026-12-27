# Chequeo y Cuéntame ya no salen en Inicio. Su código sigue, y las pruebas entran por este botón
import largo
from playwright.sync_api import BrowserContext
_n=BrowserContext.new_page
JS="""(()=>{const f=()=>{const p=document.querySelector('.cat .panel');if(p&&!document.querySelector('.tar[data-ex=pulso]')){const s=document.createElement('div');s.innerHTML='<button class="tar" data-ex="pulso">Chequeo (prueba)</button>';p.closest('main').prepend(s.firstChild)}};new MutationObserver(f).observe(document,{childList:true,subtree:true})})()"""
def new_page(self,*a,**k):
    g=_n(self,*a,**k);g.add_init_script(JS);return g
BrowserContext.new_page=new_page
