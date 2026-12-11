from playwright.sync_api import sync_playwright
from pathlib import Path
import os
import tempfile
root=Path(__file__).resolve().parents[2] / "prototypes/recomposicao"
output=Path(os.environ.get("MOTOR_QA_OUTPUT",tempfile.gettempdir()))
output.mkdir(parents=True,exist_ok=True)
chrome=os.environ.get("MOTOR_BROWSER_PATH")
# This environment blocks URL navigation, including intercepted local origins.
# Inline the unchanged source files solely inside the browser test harness.
html=(root/'index.html').read_text().replace('<link rel="stylesheet" href="style.css">','<style>'+(root/'style.css').read_text()+'</style>').replace('<script defer src="app.js"></script>','').replace('</body>','<script>'+(root/'app.js').read_text()+'</script></body>')
def load(page):
 page.set_content(html,wait_until='load')
 page.wait_for_selector('.result')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=chrome)
 errors=[]
 page=b.new_page(viewport={'width':1440,'height':1050},device_scale_factor=1)
 page.on('pageerror',lambda e:errors.append(str(e)))
 load(page);page.wait_for_selector('#title:visible');page.screenshot(path=str(output/'motor_v51_desktop.png'),full_page=True,animations='disabled')
 page.evaluate("document.querySelector('.workspace').classList.add('stacked')");page.screenshot(path=str(output/'motor_v51_alternativa.png'),full_page=True,animations='disabled');page.evaluate("document.querySelector('.workspace').classList.remove('stacked')")
 assert page.locator('.result').count()==6
 page.select_option('#component','Matemática');assert page.locator('.result').count()==2
 page.select_option('#stage','8º ano (demo)');assert page.locator('.result').count()==1
 page.locator('.result').click();assert 'proporcionalidade' in page.locator('#title').inner_text()
 page.fill('#note','Ajuste fictício para discussão');page.click('#add');assert page.locator('#planCount').inner_text()=='1';assert page.locator('#add').is_disabled();assert page.locator('#localStatus').get_attribute('data-state')=='included';assert page.locator('#viewPlan').evaluate('(x)=>document.activeElement===x')
 page.fill('#search','inexistente');assert page.locator('.result').count()==0 and page.locator('#empty').is_visible()
 page.get_by_role('button',name='Editar Investigar relações de proporcionalidade').click();assert page.locator('#note').input_value()=='Ajuste fictício para discussão'
 page.fill('#note','Ajuste revisado');assert page.locator('#localStatus').get_attribute('data-state')=='editing';assert 'Ajuste revisado' not in page.locator('#plans').inner_text();page.click('#add');assert 'Ajuste revisado' in page.locator('#plans').inner_text()
 page.screenshot(path=str(output/'motor_v51_plano.png'),full_page=True,animations='disabled')
 page.get_by_role('button',name='Remover Investigar relações de proporcionalidade').click();assert page.locator('#planCount').inner_text()=='0'
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 # Rapid selection and change of motion preference: final content is synchronous.
 page.evaluate("select('SYN-L1');select('SYN-L2');select('SYN-M1')")
 assert 'frações' in page.locator('#title').inner_text()
 assert page.locator('#stepReview').get_attribute('aria-current')=='step'
 assert page.evaluate("document.querySelector('#proposal').getAnimations().length<=1")
 page.emulate_media(reduced_motion='reduce')
 page.wait_for_function('document.getAnimations().length===0')
 page.close()
 for width in (320,390,768):
  page=b.new_page(viewport={'width':width,'height':844},device_scale_factor=1,reduced_motion='reduce')
  page.on('pageerror',lambda e:errors.append(str(e)))
  load(page);assert page.locator('.catalog').is_visible() and not page.locator('#detail').is_visible()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  page.locator('.result').nth(1).click();assert page.locator('#title').is_visible() and not page.locator('.catalog').is_visible()
  assert page.locator('#title').evaluate('(x)=>document.activeElement===x')
  assert page.evaluate('document.getAnimations().length===0')
  page.locator('summary').click();assert page.locator('#materials').is_visible()
  page.fill('#note','Ajuste fictício móvel');page.click('#add');assert page.locator('#planCount').inner_text()=='1'
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  if width==390:page.screenshot(path=str(output/'motor_v51_mobile.png'),full_page=True)
  page.click('#back');assert page.locator('.catalog').is_visible() and page.locator('.result').nth(1).evaluate('(x)=>document.activeElement===x')
  page.locator('.result').nth(1).click();assert page.locator('#note').input_value()=='Ajuste fictício móvel'
  page.close();page=b.new_page(viewport={'width':width,'height':844});load(page);assert page.locator('#planCount').inner_text()=='0'
  page.close()
 assert not errors,errors
 b.close()
print('PASS: desktop + 320, 390, 768 px; filters, empty, select, note, add/update/remove, return focus, reduced motion, reload reset, no overflow, no JS errors')
