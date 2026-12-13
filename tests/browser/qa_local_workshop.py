"""Chromium UI + real loopback HTTP backend via a test-only bridge.

This environment blocks navigation to localhost. The harness loads the actual
server HTML/assets and forwards browser fetch requests to the actual local
server through Playwright's binding. Browser transport/CSP are NOT e2e tested.
No real workbook content; fault injection lives only in this script.
"""
import copy
import http.client as http_client
import json
import os
from pathlib import Path
import sys
import tempfile
import threading
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root))
sys.path.insert(0,str(root/'tests'))
from test_consult_interventions import fixture
from tools.consult_interventions import Library, CATALOG, REVIEW, CODE, ACTIVITY_SHEETS, FIELDS
from tools.local_workshop import LocalServer


def browser_library():
    data=fixture(); out={k:[] for k in data}
    titles=['Localizar pistas em um aviso','Comparar frações em representações',
            'Interpretar observações de um experimento','Revisar uma explicação textual',
            'Relacionar diferentes representações']
    components=['Língua Portuguesa (demo)','Matemática (demo)','Ciências (demo)',
                'Língua Portuguesa (demo)','Matemática (demo)']
    for repeat in range(3):
        for i,sheet in enumerate(ACTIVITY_SHEETS):
            original=data[CATALOG][i][CODE]; code=f'SYN-{repeat}-{i}'; aid=f'SYN-A-{repeat}-{i}'
            a=copy.deepcopy(data[sheet][0]); c=copy.deepcopy(data[CATALOG][i]);
            for row in (a,c):row[CODE]=code; row['Componente']=components[i]
            a['ID']=aid; c['ID atividade']=aid
            a['Etapas registradas no catálogo']='6º ano (demo); 8º ano (demo)'
            c['Etapas do catálogo (não aprovadas)']='6º ano (demo); 8º ano (demo)'
            values={'titulo':titles[i]+f' · exemplo {repeat+1}',
                    'materiais':'Materiais autorais fictícios, adequados à atividade.',
                    'retomada':'Apresente uma situação fictícia. Convide a turma a explicar a estratégia escolhida e compare os caminhos de resolução.',
                    'nova_evidencia':'Apresente outra situação, sem indicar previamente a estratégia. Solicite uma explicação do procedimento.',
                    'criterio_observavel':'Explica a estratégia utilizada e identifica os elementos relevantes.',
                    'adaptacao':'Permita diferentes modos de registrar a explicação e ajuste os materiais conforme a necessidade.',
                    'duracao_estimada':'25 min'}
            a.update({FIELDS[k]:v for k,v in values.items()}); out[sheet].append(a);out[CATALOG].append(c)
            for j,stage in enumerate(('6º ano (demo)','8º ano (demo)')):
                row=copy.deepcopy([r for r in data[REVIEW] if r[CODE]==original][j]); row[CODE]=code; row['ID atividade']=aid; row['Componente']=components[i];row['Etapa registrada']=stage;out[REVIEW].append(row)
    return Library(out,'synthetic')


def run():
    output=Path(os.environ.get('MOTOR_QA_OUTPUT',tempfile.gettempdir()));output.mkdir(parents=True,exist_ok=True)
    with LocalServer(browser_library()) as server:
        thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        requests=[]
        def http(method,path,headers=None,body=None):
            c=http_client.HTTPConnection('127.0.0.1',server.server_port,timeout=4)
            try:
                c.request(method,path,body,headers or {}); r=c.getresponse();return {'status':r.status,'body':r.read().decode('utf-8')}
            finally:c.close()
        def bridge(source,path,options):
            assert path in ('/local/v1/catalog','/local/v1/detail')
            payload=json.loads(options['body']); requests.append((path,payload))
            headers={**options['headers'],'Origin':server.origin,'Sec-Fetch-Site':'same-origin'}
            return http('POST',path,headers,options['body'].encode())
        boot=http('GET','/')['body']
        style=http('GET','/style.css')['body']; transport=http('GET','/local_transport.js')['body']; app=http('GET','/app.js')['body']
        # Simulate network interruption and deliberately late completion; every
        # successful response is fetched from the real server via Python HTTP.
        shim="""window.__qa={failCatalog:1,failDetail:0,denyDetail:false,delay:{},completed:[]};
        window.fetch=async function(path,opts){
          const q=window.__qa, body=JSON.parse(opts.body), isDetail=path.endsWith('/detail');
          if(!isDetail && q.failCatalog-->0) throw new TypeError('test network interruption');
          if(isDetail && q.failDetail-->0) throw new TypeError('test network interruption');
          const headers={...opts.headers}; if(isDetail && q.denyDetail) headers['X-Motor-Session']='expired-test';
          const result=await window.motorTestRequest(path,{headers,body:opts.body});
          if(isDetail && q.delay[body.descritor]) await new Promise(resolve=>setTimeout(resolve,q.delay[body.descritor]));
          if(isDetail) q.completed.push(body.descritor+'|'+body.etapa);
          return new Response(result.body,{status:result.status,headers:{'Content-Type':'application/json'}});
        };"""
        html=boot.replace('<link rel="stylesheet" href="style.css">','<style>'+style+'</style>').replace('<script defer src="local_transport.js"></script>','').replace('<script defer src="app.js"></script>','').replace('</body>','<script>'+shim+'</script><script>'+transport+'</script><script>'+app+'</script></body>')
        def load(page):
            page.expose_binding('motorTestRequest',bridge)
            page.set_content(html,wait_until='load');page.wait_for_selector('#retryCatalog:visible');page.click('#retryCatalog');page.wait_for_selector('.result')
            assert page.locator('#count').inner_text()=='30 proposta(s)'
        try:
            with sync_playwright() as p:
                browser=p.chromium.launch(executable_path=os.environ.get('MOTOR_BROWSER_PATH') or None)
                errors=[]
                page=browser.new_page(viewport={'width':1440,'height':1050},device_scale_factor=1)
                page.on('pageerror',lambda e:errors.append(str(e)));load(page)
                assert page.locator('.result').count()==24
                assert page.locator('#pageLabel').inner_text()=='Página 1 de 2'
                page.click('#next');assert page.locator('.result').count()==6
                page.click('#prev');assert page.locator('.result').count()==24
                # Select two stages of same descriptor rapidly. Delay first to
                # test that an obsolete answer cannot overwrite current detail.
                page.evaluate("window.__qa.delay['SYN-0-0']=700")
                page.locator('.result').nth(0).click();page.wait_for_selector('#empty[data-state="loading"]:visible')
                page.screenshot(path=str(output/'motor_v52_carregando.png'),full_page=True,animations='disabled')
                page.evaluate("window.__qa.delay['SYN-0-0']=0")
                page.locator('.result').nth(1).click();page.wait_for_selector('#proposal:visible')
                assert '8º ano' in page.locator('#context').inner_text()
                page.wait_for_function('window.__qa.completed.length>=2')
                assert '8º ano' in page.locator('#context').inner_text()
                page.fill('#note','Ajuste fictício da etapa 8');page.click('#add');assert page.locator('#planCount').inner_text()=='1'
                # Failure in a different context cannot expose the old proposal.
                page.evaluate('window.__qa.failDetail=1');page.locator('.result').nth(0).click();page.wait_for_selector('#retryDetail:visible')
                assert not page.locator('#proposal').is_visible();assert page.locator('#planCount').inner_text()=='1'
                page.screenshot(path=str(output/'motor_v52_erro.png'),full_page=True,animations='disabled')
                page.click('#retryDetail');page.wait_for_selector('#proposal:visible');assert '6º ano' in page.locator('#context').inner_text();assert page.locator('#note').input_value()==''
                page.fill('#note','Ajuste fictício da etapa 6');page.click('#add');assert page.locator('#planCount').inner_text()=='2'
                page.locator('.result').nth(1).click();page.wait_for_selector('#proposal:visible');assert page.locator('#note').input_value()=='Ajuste fictício da etapa 8'
                page.select_option('#component','Língua Portuguesa (demo)');page.select_option('#stage','8º ano (demo)')
                assert page.locator('#count').inner_text()=='6 proposta(s)';assert page.locator('#proposal').is_visible();assert 'Falha na consulta' not in page.locator('#feedback').inner_text()
                page.screenshot(path=str(output/'motor_v52_desktop.png'),full_page=True,animations='disabled')
                page.fill('#search','nenhuma correspondência');assert page.locator('.result').count()==0;assert not page.locator('#proposal').is_visible()
                page.click('#clear');page.evaluate('window.__qa.denyDetail=true');page.locator('.result').nth(0).click();page.wait_for_function('state.locked===true');assert page.locator('#component').is_disabled();assert page.locator('#planCount').inner_text()=='2';assert page.locator('#title').inner_text()==''
                page.close()
                for width in (320,390,768):
                    page=browser.new_page(viewport={'width':width,'height':844},device_scale_factor=1,reduced_motion='reduce')
                    page.on('pageerror',lambda e:errors.append(str(e)));load(page)
                    assert page.locator('.result').count()==8
                    page.locator('.result').nth(0).click();page.wait_for_selector('#proposal:visible');assert page.locator('#title').evaluate('(x)=>document.activeElement===x')
                    page.fill('#note','Ajuste móvel fictício');page.click('#back');assert page.locator('.result').nth(0).evaluate('(x)=>document.activeElement===x')
                    page.locator('.result').nth(0).click();page.wait_for_selector('#proposal:visible');assert page.locator('#note').input_value()=='Ajuste móvel fictício'
                    page.locator('summary').click();page.click('#add');assert page.locator('#planCount').inner_text()=='1';assert page.evaluate('document.getAnimations().length===0');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
                    if width==390:page.screenshot(path=str(output/'motor_v52_mobile.png'),full_page=True)
                    page.close()
                assert not errors,errors
                browser.close()
            assert all(set(body)==({'edicao'} if path.endswith('/catalog') else {'edicao','descritor','componente','etapa'}) for path,body in requests)
            print('PASS: browser bridge + real HTTP; catalog retry, pagination, late responses, context isolation, detail retry, access denial, plan preservation, 1440/320/390/768px, focus and reduced motion; no notes sent')
        finally:server.shutdown();thread.join()

if __name__=='__main__':run()
