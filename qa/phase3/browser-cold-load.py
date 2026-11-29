"""Hladno učitavanje Pages-a pod podputanjom, sa sintetičkim profilima."""
import gzip, http.server, json, os, pathlib, threading, urllib.parse
from playwright.sync_api import sync_playwright, expect

ROOT=pathlib.Path(__file__).resolve().parents[2]
external=os.environ.get('QA_WORKER_ORIGIN')
BUILD=ROOT/('dist/client' if external else 'dist/pages')
PREFIX='/' if external else '/matematikon6-8/'
class Pages(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*args): super().__init__(*args,directory=str(BUILD))
    def do_GET(self):
        if self.path.startswith(PREFIX):
            self.path='/'+self.path[len(PREFIX):]
            return super().do_GET()
        self.send_error(404)
    def log_message(self,*args): pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Pages)
threading.Thread(target=server.serve_forever,daemon=True).start()
origin=external or f'http://127.0.0.1:{server.server_port}{PREFIX}'

def js_size(requests):
    return sum(len(gzip.compress((BUILD/path).read_bytes(),mtime=0)) for path in sorted(set(requests)))

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ['QA_CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
    for touch in (False,True):
        context=browser.new_context(viewport={'width':390 if touch else 1366,'height':844 if touch else 768},has_touch=touch,is_mobile=touch)
        page=context.new_page()
        fetched=[];errors=[]
        def observe(req):
            path=urllib.parse.urlparse(req.url).path
            if path.startswith(PREFIX) and path.endswith('.js'):fetched.append(path[len(PREFIX):])
        page.on('request',observe)
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.goto(origin,wait_until='networkidle')
        expect(page.get_by_role('heading',name='Који разред бираш?')).to_be_visible()
        assert fetched and not any('course-' in path for path in fetched),fetched
        home=js_size(fetched)
        if not external:assert home<90000,home
        page.get_by_role('button',name='Lat',exact=True).click()
        expect(page.get_by_role('heading',name='Koji razred biraš?')).to_be_visible()
        tile=page.locator('button.grade-card.g6')
        if touch:tile.tap()
        else:tile.click()
        expect(page.get_by_role('heading',name='6. razred',exact=True)).to_be_visible()
        assert any('course-' in path for path in fetched),fetched
        for grade,route in [(6,'celi-brojevi/sabiranje'),(7,'s7-statistika/s7-podaci'),(8,'slicnost/talesova-teorema')]:
            page.goto(origin+f'#/lekcija/{grade}/{route}')
            page.reload()
            expect(page.locator('main article.task-card').first).to_be_visible()
            assert page.evaluate("localStorage.getItem('matematikon68-script')")=='latn'
        page.goto(origin+'#/lekcija/6/nepostojeca/nema')
        expect(page.get_by_role('heading',name='Stranica nije pronađena')).to_be_visible()
        page.get_by_role('button',name='Nazad na razred').click()
        expect(page.get_by_role('heading',name='6. razred',exact=True)).to_be_visible()
        assert not errors,errors
        print(json.dumps({'runtime':'Worker lokalno' if external else 'Pages','touch':touch,'homeJavaScriptGzip':home,'homeCourseRequest':False,'afterGradeSelectionCourseRequest':True,'directLessons':3,'unknownRouteSafe':True}))
        context.close()
    browser.close()
server.shutdown()
