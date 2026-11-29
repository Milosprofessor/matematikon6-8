"""Stvarna provera oblasti Sličnost u sintetičkom Chromium profilu."""
import functools, http.server, json, os, pathlib, sys, threading
from playwright.sync_api import sync_playwright

here=pathlib.Path(__file__).resolve().parent
root=here.parents[2]
d=json.loads((root/'qa/phase2/g8-extracted.json').read_text())
area=sys.argv[1] if len(sys.argv)>1 else 'slicnost'
last={'slicnost':'slicnost-pravougli','tacka-prava-ravan':'poliedar','linearne-jednacine':'slozene-nejednacine','prizma':'prizma-zapremina','piramida':'piramida-elementi'}[area]
pool={t['id']:t for t in d['bank'] if 'test:'+area in t['sources']}
assert len(pool)==10
key='matematikon68-progress-v1-8'
class Silent(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Silent,directory=str(root/'dist/pages')))
threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ['QA_CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
    ctx=browser.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True)
    page=ctx.new_page()
    base=f'http://127.0.0.1:{srv.server_port}/'
    page.goto(base)
    page.evaluate("([key,last])=>{localStorage.setItem(key,JSON.stringify({lastLesson:last}));localStorage.setItem('matematikon68-script','latn')}",[key,last])
    page.goto(base+'#/test/8/'+area);page.reload()
    page.get_by_role('button',name='Počni proveru').tap()
    seen=[]
    while len(seen)<len(pool):
        card=page.locator('.task-card')
        id=card.get_attribute('data-task-id')
        assert id not in seen and id in pool,id
        t=pool[id]
        if t['kind']=='choice':card.locator('.choices button').nth(t['choices'].index(t['answer'])).tap()
        else:card.locator('input').fill(t['answer'])
        card.get_by_role('button',name='Proveri',exact=True).tap()
        seen.append(id)
    page.get_by_role('heading',name='Rezultat: 10/10',exact=True).wait_for()
    page.wait_for_function("([k,a])=>JSON.parse(localStorage.getItem(k)).tests[a]?.last===10",arg=[key,area])
    page.reload()
    page.get_by_text('Najbolji rezultat:',exact=False).first.wait_for()
    assert '10/10' in page.get_by_text('Najbolji rezultat:',exact=False).first.inner_text()
    (here/(area+'-check.json')).write_text(json.dumps({'area':area,'ids':sorted(seen),'score':10,'stored':True,'viewport':'390×844 emulirani dodir'},ensure_ascii=False,indent=2)+'\n')
    browser.close()
srv.shutdown()
print(area+': 10/10, rezultat ostao posle osvežavanja.')
