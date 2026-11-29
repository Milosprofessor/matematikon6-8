"""Stvarni statički UI na desktopu i emuliranom dodiru; samo sintetički profili."""
import functools, http.server, json, os, pathlib, re, sys, threading
from playwright.sync_api import sync_playwright

root=pathlib.Path(__file__).resolve().parents[3]
data=json.loads((root/'qa/phase2/g8-extracted.json').read_text())
bank={t['id']:t for t in data['bank']}
lessons=data['lessons']
if len(sys.argv)>1:
    lessons=[l for l in lessons if l['id'] in sys.argv[1:]]
    assert lessons,sys.argv
class Silent(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Silent,directory=str(root/'dist/pages')))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/#/lekcija/8/'
key='matematikon68-progress-v1-8'

def pythagoras(text):
    normalized=''.join(text.split()).replace('^2','²')
    assert 'a²+b²=c²' in normalized, text
def stacked(loc):
    for geo in loc.locator('.frac:visible').evaluate_all("""els=>els.map(el=>[...el.children].map(child=>{
      const r=child.getBoundingClientRect();return [r.y,r.height,getComputedStyle(child).borderBottomWidth]
    }))"""):
        (ty,th,bar),(by,bh,_)=geo
        assert th>0 and bh>0 and ty<by and float(bar[:-2])>0,geo
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ['QA_CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
    for l in lessons:
        out=pathlib.Path(__file__).parent/l['id']
        out.mkdir(exist_ok=True)
        rows=[]
        for width,height,touch in [(1366,768,False),(390,844,True)]:
            ctx=browser.new_context(viewport={'width':width,'height':height},has_touch=touch,is_mobile=touch)
            page=ctx.new_page()
            errors=[]
            page.on('pageerror',lambda e: errors.append(str(e)))
            page.add_init_script("localStorage.setItem('matematikon68-script','latn')")
            page.goto(base+l['area']+'/'+l['id']);page.locator('.task-card').wait_for()
            def click(loc):loc.tap() if touch else loc.click()
            section=page.locator('.learn-column')
            examples=section.locator('details').filter(has=page.locator('summary',has_text='Rešeni primer' if l.get('worked') else 'Primer sa postupkom'))
            assert examples.count()==(len(l['worked']) if l.get('worked') else 1), (l['id'],section.locator('summary').all_text_contents())
            for e in examples.all():
                if e.get_attribute('open') is None:click(e.locator('summary'))
            if l['id'] in ('s8-prizma','s8-piramida','s8-zapremina'):
                lab=section.locator('section.e8-lab')
                model=lab.get_by_role('img',name='Prostorni model prema izabranim dimenzijama')
                before=model.locator('polygon').first.get_attribute('points')
                lab.get_by_role('slider',name='Okretanje').fill('65')
                assert model.locator('polygon').first.get_attribute('points')!=before
                lab.get_by_role('combobox',name='Prikaz').select_option('presek')
                lab.get_by_role('heading',name='Trougao u ravni preseka').wait_for()
                lab.get_by_role('combobox',name='Prikaz').select_option('mreža')
                slider=lab.get_by_role('slider',name='Tok animacije (%)')
                slider.fill('0')
                assert model.locator('polygon').count()>2
                slider.fill('100')
                lab.get_by_role('combobox',name='Prikaz').select_option('telo')
                if l['id']=='s8-prizma':
                    lab.get_by_role('combobox',name='Osnova').select_option('6')
                    assert model.locator('polygon').count()==8
                assert 'cm³' in lab.inner_text()
            if l['id'] in ('s8-funkcija','s8-znak','s8-sistemi','s8-model'):
                lab=section.locator('section.e8-lab')
                if l['id'] in ('s8-funkcija','s8-znak'):
                    lab.get_by_role('slider',name='Nagib k').fill('0')
                    lab.get_by_role('slider',name='Odsečak n').fill('0')
                    assert 'Za svako x vrednost je nula.' in lab.inner_text()
                    lab.get_by_role('slider',name='Nagib k').fill('3')
                    lab.get_by_role('slider',name='Odsečak n').fill('-2')
                    click(lab.get_by_role('button',name='Proveri grafik'))
                    lab.get_by_text('Oba uslova su ispunjena.',exact=True).wait_for()
                    assert lab.get_by_role('table').locator('td').last.inner_text()=='4'
                else:
                    select=lab.get_by_role('combobox',name='Primer')
                    for index,expected in [('1','Nema zajedničkih rešenja.'),('2','Beskonačno mnogo rešenja.'),('3','Jedinstven presek.'),('4','Beskonačno mnogo rešenja.'),('5','Nema zajedničkih rešenja.')]:
                        select.select_option(index)
                        assert expected in lab.inner_text()
                    select.select_option('0')
                    lab.get_by_role('combobox',name='Metoda').select_option('eliminacija')
                    for _ in range(2):click(lab.get_by_role('button',name='Sledeći korak'))
                    assert 'Tačan par je (3; 1)' in lab.inner_text()
            if l['id'] in ('s8-valjak','s8-kupa','s8-lopta'):
                lab=section.locator('section.e8-lab')
                model=lab.get_by_role('img',name='Prostorni model prema izabranim dimenzijama')
                options=lab.get_by_role('combobox',name='Prikaz')
                options.select_option('presek')
                assert model.locator('polygon').count()>2
                lab.get_by_role('heading',name='Trougao u ravni preseka').wait_for()
                if l['id']=='s8-lopta':
                    lab.get_by_role('slider',name='Poluprečnik (cm)',exact=True).fill('5')
                    slider=lab.get_by_role('slider',name='Rastojanje ravni (% poluprečnika)')
                    slider.fill('60')
                    assert '4 cm' in lab.get_by_role('img',name='Katete su vodoravna i uspravna duž').text_content()
                    click(lab.get_by_role('checkbox',name='Presek sfere (kružnica)'))
                    assert 'Presek sfere je kružnica.' in lab.inner_text()
                    slider.fill('100')
                    assert 'Presek je jedna tačka.' in lab.inner_text()
                else:
                    options.select_option('mreža')
                    assert lab.locator('svg[aria-label*="Mreža valjka"], svg[aria-label*="tangentna kružna osnova"]').count()==1
                options.select_option('rotacija')
                animation=lab.get_by_role('slider',name='Tok animacije (%)')
                animation.fill('50');before=model.locator('polygon').last.get_attribute('points')
                animation.fill('100')
                assert before!=model.locator('polygon').last.get_attribute('points')
                assert 'cm³' in lab.inner_text()


            assert not re.search(r'\[\[frac:|undefined|NaN',section.inner_text())
            if l['id'] in ('kratko-obnavljanje-7','prizma-mreza'):pythagoras(examples.inner_text())
            if l['id'] in ('samerljive-duzi','talesova-teorema','stavovi-slicnosti','primene-slicnosti','slicnost-pravougli'):
                assert examples.locator('.frac:visible').count()>=2
                stacked(examples)
            for i,id in enumerate(l['work']):
                card=page.locator('.task-card')
                assert card.get_attribute('data-task-id')==id,(l['id'],id,card.get_attribute('data-task-id'))
                t=bank[id]
                if id in ('o8-ms-1','o8-ms-2','sw-space-hidden-0'):
                    svg=card.locator('.precise-diagram svg')
                    assert svg.locator('[data-vertex]').count()==8
                    assert svg.locator('path.dashed').count()==3
                if id=='sw-plane-four-0':
                    assert set(card.locator('.precise-diagram [data-vertex]').evaluate_all("els=>els.map(e=>e.dataset.vertex)"))==set('ABCD')
                if id=='o8-pro-5':assert 'A∉α' in card.inner_text()
                if id=='o8-pro-7':assert card.locator('.precise-diagram').count()==0
                if id=='sw-normal-angle-0':assert 'Upiši samo broj' in card.inner_text()
                if id=='o8-ln-5':
                    assert card.locator('.precise-diagram .accent-dot').count()==0
                if id=='svodjenje-jednacina-2':
                    assert 'najmanji pozitivan ceo broj' in card.inner_text()
                if id=='o8-pj-5':assert 'uzastopna cela broja' in card.inner_text()
                if id=='prizma-mreza-10':assert 'Slična kopija' in card.inner_text()
                if id=='prizma-zapremina-9':assert 'stalnim horizontalnim presekom' in card.inner_text()
                if id=='prizma-mreza-9':assert 'bez poklopca' in card.inner_text()
                if id=='8-4k': assert card.locator('.precise-diagram').count()==0
                if id in ('8-4a','8-4g','8-4i','8-4j','sw-tales-remaining-0'):
                    svg=card.locator('.precise-diagram svg')
                    vertices=svg.locator('[data-vertex]').evaluate_all(
                        "els=>Object.fromEntries(els.map(e=>[e.dataset.vertex,[+e.getAttribute('cx'),+e.getAttribute('cy')]]))")
                    def z(k):return complex(*vertices[k])
                    if id=='8-4i':
                        origin=svg.locator('circle.accent-dot')
                        vertices['O']=[float(origin.get_attribute(k)) for k in ('cx','cy')]
                        assert abs(((z('A')-z('B'))/(z('C')-z('D'))).imag)<1e-7
                        assert abs(abs(z('A')-z('O'))/abs(z('O')-z('C'))-.5)<1e-7
                    else:
                        o,a,b,c,d='OABCD' if id in ('8-4g','8-4j') else 'AMNBC'
                        assert abs(((z(a)-z(b))/(z(c)-z(d))).imag)<1e-7
                        if id=='8-4g':assert abs(abs(z(a)-z(o))/abs(z(c)-z(o))-1/3)<1e-7
                    caption=card.locator('figcaption').inner_text()
                    assert 'OA:OC=OB:OD' not in caption
                if id in ('o8-sp-1','o8-sp-2','sw-right-reverse-0'):
                    svg=card.locator('.precise-diagram svg')
                    pts=svg.locator('[data-vertex]').evaluate_all(
                        "els=>Object.fromEntries(els.map(e=>[e.dataset.vertex,[+e.getAttribute('cx'),+e.getAttribute('cy')]]))")
                    a,b,c,d=(complex(*pts[k]) for k in 'ABCD')
                    assert abs(abs(c-d)**2-abs(a-d)*abs(b-d))<1e-7
                    if id=='o8-sp-1':
                        assert abs(abs(b-d)/abs(a-d)-4/25)<1e-7
                        assert '10' not in svg.locator('text').all_text_contents()
                if id=='8-7f':assert 'ravnom tlu' in card.inner_text()
                if id=='8-7i':assert 'objekta koji model predstavlja' in card.inner_text()
                if id in ('8r-3','8r-4','sw-r7-area-0','sw-r7-triangle-0','sw-r7-perimeter-0','8-1i','8-2h','8-4c'):
                    assert 'Upiši samo broj' in card.inner_text()
                solution_check=i==0 or id in ('8r-3','8r-4','sw-r7-error-0','sw-r7-triangle-0','8-4a','8-4k','piramida-elementi-10') or '[[frac:' in t['solution']
                if solution_check:
                    if t['kind']=='choice':click(card.locator('.choices button').nth(next(i for i,c in enumerate(t['choices']) if c!=t['answer'])))
                    else:card.locator('input').fill('9999')
                    for _ in range(2):click(card.get_by_role('button',name='Proveri',exact=True))
                    assert card.locator('.feedback.bad').count()==1
                    click(card.get_by_role('button',name='Nagoveštaj'))
                    click(card.get_by_role('button',name='Prikaži postupak'))
                    if '[['+'frac:' in t['solution']:
                        card.locator('.frac:visible').first.wait_for()
                        stacked(card)
                    if id in ('8r-4','sw-r7-triangle-0','piramida-elementi-10'):pythagoras(card.inner_text())
                    if id=='sw-r7-error-0':assert 'kvadrat desne je 25' in card.inner_text()
                if t['kind']=='choice':click(card.locator('.choices button').nth(t['choices'].index(t['answer'])))
                else:card.locator('input').fill(t['answer'])
                click(card.get_by_role('button',name='Proveri',exact=True))
                assert card.locator('.feedback.good').count()==1,id
                rows.append({'id':id,'width':width,'level':t['level'],'status':'pass'})
                if i+1<len(l['work']):click(page.get_by_role('button',name='Sledeći zadatak'))
            page.wait_for_function("(a)=>JSON.parse(localStorage.getItem(a[0])||'{}').knowledgeAttempts?.length===a[1]",arg=[key,len(l['work'])])
            page.reload()
            page.locator('.feedback.good').wait_for()
            click(page.locator('.script-switch button').first)
            assert re.search('[А-Яа-я]',page.locator('h1').inner_text())
            assert not errors, errors
            rows.append({'width':width,'lesson':l['id'],'progress_reload':True,'cyrillic':True,'status':'pass'})
            ctx.close()
        (out/'browser.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
        print(l['id'],len(rows),flush=True)
    browser.close()
srv.shutdown()
