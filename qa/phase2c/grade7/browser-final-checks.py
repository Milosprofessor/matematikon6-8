"""Pokreće sve prolećne provere u izolovanim profilima, bez stvarnih učeničkih podataka."""
import functools,http.server,json,os,pathlib,sys,threading
from playwright.sync_api import sync_playwright

root=pathlib.Path(__file__).resolve().parents[3]
index,count=map(int,sys.argv[1:3])
bank=json.loads((root/'qa/phase2/g7-extracted.json').read_text())['bank']
checks={}
for t in bank:
    for source in t['sources']:
        if source.startswith('test:s7-'):
            checks.setdefault(source.split(':',1)[1],{})[t['id']]=t
assert len(checks)==25
class Silent(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Silent,directory=str(root/'dist/pages')))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/#/test/7/'
rows=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ['QA_CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
    for cid in sorted(checks)[index::count]:
        pool=checks[cid]
        ctx=browser.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,reduced_motion='reduce')
        page=ctx.new_page()
        page.add_init_script("localStorage.setItem('matematikon68-script','latn')")
        page.goto(base+cid)
        page.get_by_role('button',name='Počni proveru',exact=True).tap()
        seen=set()
        for i in range(len(pool)):
            card=page.locator('.task-card'); tid=card.get_attribute('data-task-id')
            assert tid and tid not in seen and tid in pool,(cid,tid,seen)
            seen.add(tid);t=pool[tid]
            if tid=='s7-polugodiste-9':
                assert 'Na svakoj polovini tog prečnika' in card.inner_text()
            if t['kind']=='choice':card.locator('.choices button').nth(t['choices'].index(t['answer'])).tap()
            else:card.locator('input').fill(t['answer'])
            card.get_by_role('button',name='Proveri',exact=True).tap()
            assert card.locator('.feedback.good').count()==1,(cid,tid)
            first=i==0 and cid=='s7-godisnja'
            if first:
                page.locator('.storage-pending').wait_for(state='detached')
                page.reload();page.locator('.feedback.good').wait_for()
            page.get_by_role('button',name='Pogledaj rezultat' if i+1==len(pool) else 'Sledeći zadatak',exact=True).tap()
        page.get_by_role('heading',name=f'Rezultat: {len(pool)}/{len(pool)}',exact=True).wait_for()
        page.locator('.storage-pending').wait_for(state='detached')
        state=page.evaluate("()=>JSON.parse(localStorage.getItem('matematikon68-progress-v1-7'))")
        assert state['tests'][cid]['last']==len(pool)
        assert seen==set(pool)
        assert page.locator('details.lesson-explore').count()==len(pool)
        rows.append({'check':cid,'tasks':len(pool),'score':len(pool),'stored':True,'solutions':True})
        ctx.close()
    browser.close()
srv.shutdown()
out=pathlib.Path(os.environ['QA_CHECK_OUTPUT']);out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print(len(rows),'provera',sum(x['tasks'] for x in rows),'kartica')
