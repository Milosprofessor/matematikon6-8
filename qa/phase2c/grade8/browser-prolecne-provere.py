"""Pokreće izabrane prolećne provere, samo sa sintetičkim podacima."""
import functools, http.server, json, os, pathlib, sys, threading
from playwright.sync_api import sync_playwright

here=pathlib.Path(__file__).resolve().parent
root=here.parents[2]
d=json.loads((root/'qa/phase2/g8-extracted.json').read_text())
checks={}
for id in sys.argv[1:]:
    checks[id]={x['id']:x for x in d['bank'] if 'test:'+id in x['sources']}
    assert checks[id],id
assert checks
class Silent(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Silent,directory=str(root/'dist/pages')))
threading.Thread(target=srv.serve_forever,daemon=True).start()
key='matematikon68-progress-v1-8'
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ['QA_CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
    for id,pool in checks.items():
        ctx=browser.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,reduced_motion='reduce')
        page=ctx.new_page()
        page.add_init_script("localStorage.setItem('matematikon68-script','latn')")
        page.goto(f'http://127.0.0.1:{srv.server_port}/#/test/8/'+id)
        page.get_by_role('button',name='Počni proveru',exact=True).tap()
        seen=set()
        for i in range(len(pool)):
            card=page.locator('.task-card')
            tid=card.get_attribute('data-task-id')
            assert tid in pool and tid not in seen
            seen.add(tid);t=pool[tid]
            if t['kind']=='choice':card.locator('.choices button').nth(t['choices'].index(t['answer'])).tap()
            else:card.locator('input').fill(t['answer'])
            card.get_by_role('button',name='Proveri',exact=True).tap()
            card.locator('.feedback.good').wait_for()
            page.get_by_role('button',name='Sledeći zadatak' if i+1<len(pool) else 'Pogledaj rezultat',exact=True).tap()
        page.get_by_role('heading',name=f'Rezultat: {len(pool)}/{len(pool)}',exact=True).wait_for()
        page.wait_for_function("([k,id,n])=>JSON.parse(localStorage.getItem(k)).tests[id]?.last===n",arg=[key,id,len(pool)])
        page.reload()
        page.get_by_role('heading',name=f'Rezultat: {len(pool)}/{len(pool)}',exact=True).wait_for()
        assert page.locator('details.lesson-explore').count()==len(pool)
        (here/(id+'-check.json')).write_text(json.dumps({'id':id,'items':sorted(seen),'score':len(pool),'stored':True,'solutions':True},ensure_ascii=False,indent=2)+'\n')
        print(id,len(pool),flush=True)
        ctx.close()
    browser.close()
srv.shutdown()
