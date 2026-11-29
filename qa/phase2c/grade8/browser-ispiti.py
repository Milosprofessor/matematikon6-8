"""Dijagnostika i autorske simulacije: čuvanje, tačan unos, bodovanje i postupak."""
import functools, http.server, json, os, pathlib, sys, threading
from playwright.sync_api import sync_playwright

here=pathlib.Path(__file__).resolve().parent
root=here.parents[2]
data=json.loads((root/'qa/phase2/g8-extracted.json').read_text())['bank']
extras={'s8-simA':'2160','s8-simB':'900','s8-simC':'24'}
class Silent(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Silent,directory=str(root/'dist/pages')))
threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ['QA_CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
    for id in sys.argv[1:] or ['s8-dijagnoza','s8-simA','s8-simB','s8-simC']:
        timed=id in extras
        key='matematikon68-priprema-v1-'+id
        bank=sorted([t for t in data if 'test:'+id in t['sources']],key=lambda t:int(t['id'].rsplit('-',1)[1]))
        assert len(bank)==(20 if timed else 10)
        ctx=browser.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,reduced_motion='reduce')
        page=ctx.new_page()
        page.add_init_script("localStorage.setItem('matematikon68-script','latn')")
        page.goto(f'http://127.0.0.1:{srv.server_port}/#/test/8/'+id)
        page.get_by_role('button',name='Započni simulaciju' if timed else 'Samostalno vežbanje').tap()
        if timed:
            page.get_by_role('timer').wait_for()
            assert page.get_by_text('Nagoveštaj',exact=True).count()==0
        def card(i):return page.locator('section.content-card').filter(has=page.get_by_role('heading',name=f'{i+1}. zadatak',exact=True))
        for i,t in enumerate(bank):
            c=card(i)
            if t['kind']=='choice':c.get_by_role('radio').nth(t['choices'].index(t['answer'])).check()
            else:c.locator('input').first.fill(t['answer'])
            if i==0:
                page.wait_for_function("([k,id])=>Boolean(JSON.parse(localStorage.getItem(k))?.answers[id])",arg=[key,t['id']])
                page.reload();c=card(i)
                if t['kind']=='choice':assert c.get_by_role('radio').nth(t['choices'].index(t['answer'])).is_checked()
                else:assert c.locator('input').first.input_value()==t['answer']
                if timed:page.get_by_role('timer').wait_for()
        if timed:card(19).locator('input').nth(1).fill(extras[id])
        page.get_by_role('button',name='Završi test',exact=True).tap()
        page.get_by_role('button',name='Potvrdi predaju',exact=True).tap()
        result=page.get_by_role('heading',name=f'Rezultat {len(bank)} / {len(bank)}',exact=True)
        result.wait_for()
        for i in range(len(bank)):
            assert '1 / 1' in card(i).locator('summary').inner_text(),(id,i)
        page.wait_for_function("k=>JSON.parse(localStorage.getItem(k)).done",arg=key)
        page.reload();result.wait_for()
        (here/(id+'-exam.json')).write_text(json.dumps({'id':id,'tasks':len(bank),'score':len(bank),'timed':timed,'extra':timed,'restored_attempt':True,'retained_result':True},ensure_ascii=False,indent=2)+'\n')
        print(id,len(bank),flush=True);ctx.close()
    browser.close()
srv.shutdown()
