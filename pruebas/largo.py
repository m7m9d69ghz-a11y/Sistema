# Las pruebas de la versión larga entran directas a ella, sin pasar por el ejercicio corto
from playwright.sync_api import BrowserContext
_n=BrowserContext.new_page
def _p(self,*a,**k):
    g=_n(self,*a,**k);g.add_init_script("window.KAIROS_LARGO=1");return g
BrowserContext.new_page=_p
