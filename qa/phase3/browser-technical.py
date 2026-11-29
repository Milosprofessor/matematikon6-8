"""Test lokalnog Pages izlaza na desktopu i emuliranom dodiru; samo sintetički profili."""
import functools, http.server, json, os, pathlib, subprocess, threading
from playwright.sync_api import sync_playwright, expect

ROOT=pathlib.Path(__file__).resolve().parents[2]
fixture=json.loads(subprocess.check_output(['node','qa/phase3/scope-fixture.mjs'],cwd=ROOT,text=True).splitlines()[-1])
class Silent(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
    def copyfile(self,source,outputfile):
        try: super().copyfile(source,outputfile)
        except (BrokenPipeError,ConnectionResetError): pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Silent,directory=ROOT/'dist/pages'))
threading.Thread(target=server.serve_forever,daemon=True).start()
origin=f'http://127.0.0.1:{server.server_port}/'
key='matematikon68-progress-v1-6'

def route(page,path):
    page.goto(origin+'#/'+path)
    page.reload()

def set_range(locator,value):
    locator.focus()
    locator.press('Home')
    minimum=int(locator.get_attribute('min'))
    for _ in range(value-minimum): locator.press('ArrowRight')

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ['QA_CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
    for phone in (False,True):
        page=browser.new_page(viewport={'width':390,'height':844} if phone else {'width':1366,'height':768},has_touch=phone,is_mobile=phone)
        errors=[]
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.goto(origin)
        work=fixture['work']
        page.evaluate("""([k,ids])=>{localStorage.setItem('matematikon68-script','latn');localStorage.setItem(k,JSON.stringify({lessonWork:{sabiranje:{taskIds:ids,current:ids.indexOf('6-4i'),tasks:{},run:0}}}))}""",[key,work])
        route(page,'lekcija/6/celi-brojevi/sabiranje')
        card=page.locator('[data-task-id="6-4i"]')
        card.get_by_role('textbox').fill('4 kg')
        card.get_by_role('button',name='Proveri',exact=True).click()
        expect(card.get_by_text('Nije tačno. Pokušaj ponovo.')).to_be_visible()
        card.get_by_role('textbox').fill('4°C')
        card.get_by_role('button',name='Proveri',exact=True).click()
        expect(card.get_by_text('Tačno! Bravo.')).to_be_visible()
        page.wait_for_function('(k)=>JSON.parse(localStorage.getItem(k)).lessonWork.sabiranje.tasks["6-4i"].result.attemptCount===2',arg=key)
        page.reload()
        expect(card.get_by_text('Tačno! Bravo.')).to_be_visible()
        # Two quizzes of 10 items with different scope. The first best score and legacy data survive.
        quiz_id=fixture['pair'][0]['area']
        quiz_grade=fixture['pair'][0]['grade']
        quiz_key='matematikon68-progress-v1-'+str(quiz_grade)
        for i,case in enumerate(fixture['pair']):
            page.evaluate("""([k,data])=>{const p=JSON.parse(localStorage.getItem(k)||'{}');p.completed=data.completed;p.lastLesson=data.last;
            p.tests={[data.area]:{last:7,best:8,total:10},...p.tests};localStorage.setItem(k,JSON.stringify(p))}""",[quiz_key,case])
            route(page,f'test/{quiz_grade}/{quiz_id}')
            old=page.get_by_text('Raniji rezultat (skup zadataka nije zabeležen):',exact=False)
            expect(old).to_be_visible()
            page.get_by_role('button',name='Počni proveru').click()
            pool={task['id']:task for task in case['cards']}
            seen=[]
            for j in range(len(pool)):
                active=page.locator('.task-card')
                active_id=active.get_attribute('data-task-id')
                task=pool[active_id]
                if i==1 and j==0:
                    if task['kind']=='input':active.get_by_role('textbox').fill('99999')
                    else:active.locator('.choices button').nth(next(k for k,c in enumerate(task['choices']) if c!=task['answer'])).click()
                    active.get_by_role('button',name='Proveri',exact=True).click()
                    expect(active.get_by_text('Nije tačno. Pokušaj ponovo.')).to_be_visible()
                if task['kind']=='input':active.get_by_role('textbox').fill(task['answer'])
                else:active.locator('.choices button').nth(task['choices'].index(task['answer'])).click()
                active.get_by_role('button',name='Proveri',exact=True).click()
                seen.append(active_id)
            assert len(set(seen))==10
            expect(page.get_by_role('heading',name=f'Rezultat: {10-i}/10')).to_be_visible()
            page.wait_for_function('([k,a,n])=>JSON.parse(localStorage.getItem(k)).tests[a]?.last===n',arg=[quiz_key,case['key'],10-i])
            page.reload()
            expect(page.get_by_text('Najbolji rezultat za ovaj skup zadataka:',exact=False)).to_contain_text(f'{10-i}/10')
        persisted=page.evaluate('k=>JSON.parse(localStorage.getItem(k)).tests',quiz_key)
        assert persisted[quiz_id]=={'last':7,'best':8,'total':10}
        assert [persisted[c['key']]['best'] for c in fixture['pair']]==[10,9]

        route(page,'lekcija/8/s8-funkcije/s8-funkcija')
        lab=page.locator('.e8-lab').filter(has_text='Grafik i tabela')
        set_range(lab.get_by_role('slider',name='Nagib k'),3)
        set_range(lab.get_by_role('slider',name='Odsečak n'),-2)
        lab.get_by_role('button',name='Proveri grafik').click()
        expect(lab.get_by_text('Oba uslova su ispunjena.')).to_be_visible()
        lab.get_by_role('slider',name='Nagib k').press('Home')
        expect(lab.get_by_text('Oba uslova su ispunjena.')).to_have_count(0)
        lab.get_by_role('button',name='Proveri grafik').click()
        expect(lab.get_by_text('Proveri prvo odsečak',exact=False)).to_be_visible()

        k8='matematikon68-progress-v1-8'
        page.evaluate("""([k,ids])=>{const p=JSON.parse(localStorage.getItem(k)||'{}');p.lessonWork??={};
        p.lessonWork['s8-kupa']={taskIds:ids,current:ids.indexOf('s8-kupa-6'),tasks:{},run:0};
        localStorage.setItem(k,JSON.stringify(p));}""",[k8,fixture['exactWork']])
        route(page,'lekcija/8/s8-kupe/s8-kupa')
        lab=page.locator('.e8-lab').filter(has_text='Prostorna laboratorija')
        exact=page.locator('[data-task-id="s8-kupa-6"]')
        exact.get_by_role('textbox').fill('314 l')
        exact.get_by_role('button',name='Proveri',exact=True).click()
        expect(exact.get_by_text('Nije tačno. Pokušaj ponovo.')).to_be_visible()
        exact.get_by_role('textbox').fill('100π l')
        exact.get_by_role('button',name='Proveri',exact=True).click()
        expect(exact.get_by_text('Tačno! Bravo.')).to_be_visible()
        view=lab.get_by_role('combobox',name='Prikaz')
        expect(lab.get_by_role('slider',name='Okretanje')).to_be_visible()
        view.select_option('mreža')
        expect(lab.get_by_role('slider',name='Okretanje')).to_have_count(0)
        expect(lab.get_by_role('slider',name='Uvećanje (%)')).to_have_count(0)
        expect(lab.get_by_role('slider',name='Poluprečnik (cm)')).to_be_visible()
        view.select_option('presek')
        expect(lab.get_by_role('slider',name='Okretanje')).to_be_visible()
        assert not errors,errors
        print(('touch 390×844' if phone else 'desktop 1366×768')+': jedinice i tačno π, 10/10 naspram 9/10, istorija rezultata, grafik i ravna mreža OK.')
        page.close()
    browser.close()
server.shutdown()
