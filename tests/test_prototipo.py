from pathlib import Path
from time import perf_counter
from hashlib import sha1
from playwright.sync_api import sync_playwright, expect
import math

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / 'prototipo/index.html'
raw = HTML.read_bytes()
blob = sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest()
print('GRAPE | Testes automatizados do protótipo (RF01–RF03)', flush=True)
print('Git blob testado: ' + blob, flush=True)
print('Motor: Chromium / Playwright | Cobertura: V8 precise coverage', flush=True)
print('Ambiente: Playwright, dados fictícios, sem Supabase real\n', flush=True)
start = perf_counter()
results = []
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    cdp = page.context.new_cdp_session(page)
    cdp.send('Debugger.enable')
    cdp.send('Profiler.enable')
    cdp.send('Profiler.startPreciseCoverage', {'callCount': True, 'detailed': True})
    page.set_content(raw.decode())
    def run(name, fn):
        t = perf_counter()
        try:
            fn()
            results.append(True)
            print(f'PASS  {name}  ({(perf_counter()-t)*1000:.0f} ms)', flush=True)
        except Exception as error:
            results.append(False)
            print(f'FAIL  {name}: {error}', flush=True)
    def ev(expr, arg=None):
        return page.evaluate(expr, arg)
    valid = dict(nome='Julia Demonstração', username='@julia.demo', rede='Instagram', nicho='Moda', localizacao='São Paulo', seguidores='15000')
    def unit_normalization():
        assert ev("() => normalizeUsername('  @JULIA.DEMO  ')") == 'julia.demo'
        assert ev("() => profileKey('Instagram', '@JULIA.DEMO')") == 'instagram|julia.demo'
        assert ev("() => profileKey('TikTok', '@JULIA.DEMO')") != 'instagram|julia.demo'
    def unit_valid():
        assert ev('d => validateProfile(d)', valid) == ''
        assert ev('d => validateProfile(d)', dict(valid, seguidores='', localizacao='')) == ''
        assert ev('d => validateProfile(d)', dict(valid, seguidores='0')) == ''
    def unit_invalid():
        for changes in [dict(nome=''),dict(nome='a'*121),dict(username='@'),dict(username='a'*81),dict(username='a b'),dict(rede='Outra'),dict(nicho=''),dict(nicho='a'*101),dict(localizacao='a'*121),dict(seguidores='-1'),dict(seguidores='1.5'),dict(seguidores='NaN')]:
            assert ev('d => validateProfile(d)',dict(valid,**changes)),changes
    def unit_register():
        assert ev("() => registerProfile({rede:'Instagram',username:'@MARINA.EXEMPLO'})") is False
        assert ev("() => registerProfile({rede:'TikTok',username:'@MARINA.EXEMPLO'})") is True
        assert ev("() => registerProfile({rede:'TikTok',username:'marina.exemplo'})") is False
    def integration_guard():
        ev('() => { show(2); document.getElementById("cadForm").dispatchEvent(new Event("submit",{cancelable:true})); }')
        expect(page.locator('#login')).to_be_visible()
        expect(page.locator('#cadastro')).to_be_hidden()
    def integration_login():
        page.locator('#password').fill('incorreta')
        page.locator('#loginForm button[type=submit]').click()
        expect(page.locator('#loginError')).to_be_visible()
        page.locator('#toggle').click(); expect(page.locator('#password')).to_have_attribute('type','text')
        page.locator('#toggle').click(); expect(page.locator('#password')).to_have_attribute('type','password')
        page.locator('#password').fill('GrapeDemo2026!')
        page.locator('#loginForm button[type=submit]').click()
        expect(page.locator('#cadastro')).to_be_visible()
    def fill(data):
        for key,value in data.items():
            if key=='rede': page.locator('#rede').select_option(label=value)
            else: page.locator('#'+key).fill(value)
    def submit(): page.locator('#cadForm button[type=submit]').click()
    def integration_invalid():
        fill(dict(valid, username='a b')); submit()
        expect(page.locator('#cadError')).to_contain_text('username válido')
        page.locator('#clear').click(); expect(page.locator('#nome')).to_have_value('')
    def integration_success():
        fill(valid); submit()
        expect(page.locator('#alertTitle')).to_have_text('Cadastro realizado com sucesso')
        expect(page.locator('#details')).to_contain_text('@julia.demo')
        page.locator('#back').click(); expect(page.locator('#nome')).to_have_value('')
    def integration_duplicate():
        fill(dict(valid, username='@JULIA.DEMO')); submit()
        expect(page.locator('#alertTitle')).to_have_text('Perfil já cadastrado')
        expect(page.locator('#alertText')).to_contain_text('Nenhum novo registro foi criado')
        page.locator('#back').click(); expect(page.locator('#username')).to_have_value('@JULIA.DEMO')
    def integration_text():
        fill(dict(valid, nome='<img src=x onerror=alert(1)>', username='@outro.demo', seguidores='', localizacao='')); submit()
        expect(page.locator('#details')).to_contain_text('<img src=x onerror=alert(1)>')
        assert page.locator('#details img').count()==0
        expect(page.locator('#details')).to_contain_text('Não informado')
    def integration_logout():
        page.locator('#exit').click()
        expect(page.locator('#login')).to_be_visible()
        expect(page.locator('#password')).to_have_value('')
        expect(page.locator('#password')).to_have_attribute('type','password')
        assert page.locator('#details').inner_text()==''
    for name,fn in [('UNIT normalização e chave composta',unit_normalization),('UNIT validação de dados válidos',unit_valid),('UNIT rejeição de entradas inválidas (12 casos)',unit_invalid),('UNIT registro e unicidade simulada',unit_register),('INT bloqueio de navegação sem sessão',integration_guard),('INT login inválido/válido e visibilidade de senha',integration_login),('INT validação de formulário e limpeza',integration_invalid),('INT cadastro e confirmação',integration_success),('INT duplicidade e preservação do formulário',integration_duplicate),('INT renderização de entrada como texto',integration_text),('INT logout e limpeza da interface',integration_logout)]:
        run(name,fn)
    cov=cdp.send('Profiler.takePreciseCoverage')['result']
    entries=[item for item in cov if cdp.send('Debugger.getScriptSource',{'scriptId':item['scriptId']})['scriptSource']==raw.decode().split('<script>')[-1].split('</script>')[0]]
    assert len(entries)==1,[(x['url'],x['scriptId']) for x in cov]
    entry=entries[0]; source=cdp.send('Debugger.getScriptSource',{'scriptId':entry['scriptId']})['scriptSource']
    assert source==raw.decode().split('<script>')[-1].split('</script>')[0]
    ranges=[r for f in entry['functions'] for r in f['ranges']]
    # Innermost V8 range wins for nested functions/branches. Offsets are UTF-16.
    covered=[False]*len(source)
    for r in sorted(ranges,key=lambda r:r['endOffset']-r['startOffset'],reverse=True):
        covered[r['startOffset']:r['endOffset']]=[r['count']>0]*(r['endOffset']-r['startOffset'])
    total=len(source.encode('utf-8')); used=sum(len(c.encode('utf-8')) for c,hit in zip(source,covered) if hit)
    pct=100*used/total
    cdp.send('Profiler.stopPreciseCoverage');browser.close()
print(f'\nTESTS: {sum(results)} passed | {len(results)-sum(results)} failed | {len(results)} total')
print(f'TIME: {perf_counter()-start:.2f} s')
print(f'COVERAGE (JavaScript, bytes V8): {used}/{total} = {pct:.2f}%')
print(f'PERCENTUAL INTEIRO: {math.floor(pct)}% (arredondado para baixo)')
print('RESULTADO: '+('PASSED' if all(results) else 'FAILED'))
raise SystemExit(0 if all(results) else 1)