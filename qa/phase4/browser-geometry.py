"""Direktne putanje lekcija, učenički prikaz i prikaz časa na lokalnom Pages-u."""
import functools, http.server, json, math, os, pathlib, re, threading
from playwright.sync_api import sync_playwright, expect

root=pathlib.Path(__file__).resolve().parents[2]
class Silent(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
    def copyfile(self,source,outputfile):
        try: super().copyfile(source,outputfile)
        except (BrokenPipeError,ConnectionResetError): pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Silent,directory=root/'dist/pages'))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/'

def open_lab(page,route,kind):
    page.goto(url+'#/lekcija/'+route)
    page.reload()
    page.get_by_text('Istraži menjajući podatke',exact=True).click()
    lab=page.locator(f'[data-geometry="{kind}"]')
    expect(lab).to_be_visible()
    return lab

def coords(node):
    return [tuple(map(float,item.split(','))) for item in node.get_attribute('points').split()]

def change_range(node,desired):
    node.focus()
    now=int(node.input_value())
    for _ in range(abs(now-desired)): node.press('ArrowRight' if desired>now else 'ArrowLeft')
    expect(node).to_have_value(str(desired))

with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ['QA_CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
    for touch in (False,True):
        page=browser.new_page(viewport={'width':390 if touch else 1366,'height':844 if touch else 768},has_touch=touch,is_mobile=touch)
        errors=[]
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.goto(url)
        page.evaluate("localStorage.setItem('matematikon68-script','latn')")
        tri=open_lab(page,'6/trougao/zbir-uglova-trougla','triangles')
        before=coords(tri.locator('[data-geometry-triangle]'))
        change_range(tri.get_by_role('slider',name='Ugao kod temena A'),90)
        after=coords(tri.locator('[data-geometry-triangle]'))
        assert before!=after
        A,B,C=after
        assert abs((B[0]-A[0])*(C[0]-A[0])+(B[1]-A[1])*(C[1]-A[1]))<0.001
        expect(tri.get_by_text('90° + 60° + 30° = 180°.',exact=True)).to_be_visible()
        page.get_by_role('button',name='Pokreni čas').click()
        expect(page.locator('main')).to_have_class('lesson-page class-mode')
        assert tri.get_by_role('button',name='Vrati početne uglove').bounding_box()['height']>=56
        tri.get_by_role('button',name='Vrati početne uglove').click()
        expect(tri.get_by_text('50° + 60° + 70° = 180°.',exact=True)).to_be_visible()

        pit=open_lab(page,'7/pitagorina-teorema/pitagorina-teorema','pythagoras')
        expect(pit.locator('li')).to_have_count(1)
        expect(pit.locator('li').first).to_have_text('a² + b² = c²')
        for _ in range(4):pit.get_by_role('button',name='Sledeći korak').click()
        expect(pit.locator('li')).to_have_count(5)
        expect(pit.locator('li').last).to_contain_text('= 5 cm')
        old=coords(pit.locator('[data-square="c"]'))
        change_range(pit.get_by_role('slider',name='Kateta a (cm)'),6)
        assert coords(pit.locator('[data-square="c"]'))!=old
        expect(pit.locator('li')).to_have_count(1)
        for _ in range(4):pit.get_by_role('button',name='Sledeći korak').click()
        expect(pit.locator('li').last).to_contain_text('≈ 7,21 cm')
        if os.environ.get('QA_SCREENSHOTS'):pit.screenshot(path=os.environ['QA_SCREENSHOTS']+('/pit-touch.png' if touch else '/pit-desktop.png'))

        tales=open_lab(page,'8/slicnost/talesova-teorema','tales')
        old_x=tales.locator('[data-segment="MN"]').get_attribute('x1')
        half=tales.get_by_role('button',name='Na polovinu')
        if touch:half.tap()
        else:half.click()
        line=tales.locator('[data-segment="MN"]')
        assert line.get_attribute('x1')!=old_x
        def slope(el):
            x1,y1,x2,y2=[float(el.get_attribute(a)) for a in ('x1','y1','x2','y2')]
            return (y2-y1)/(x2-x1)
        assert math.isclose(slope(line),slope(tales.locator('[data-segment="BC"]')),abs_tol=1e-9)
        expect(tales.get_by_text('AM = 7,5 cm · AN = 5 cm',exact=True)).to_be_visible()
        expect(tales.locator('.frac')).to_have_count(3)
        page.get_by_role('button',name='Ћир',exact=True).click()
        expect(tales.get_by_role('heading',name='Паралелни пресек у Талесовој теореми')).to_be_visible()
        expect(tales.get_by_role('img',name=re.compile('50 посто'))).to_be_visible()
        assert page.evaluate('document.documentElement.scrollWidth<=window.innerWidth+1')
        assert not errors,errors
        print(json.dumps({'touch':touch,'triangle':True,'lessonProjectorMode':True,'pythagorasFiveSteps':True,'talesParallel':True,'bothScripts':True}))
        page.close()
    browser.close()
server.shutdown()
