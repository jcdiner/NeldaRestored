from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport={'width':900,'height':560}); errs=[]; g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file:///home/claude/work/help/Neldnock.html')
    f=lambda n:g.evaluate('n=>T.findIndex(t=>t.t===n)',n)
    for k,n in enumerate(['Cheat Codes, Bonuses, and So Forth','Frequently Asked Questions','The 1,000,000 Point Bonus','Contents']): g.evaluate('i=>show(i)',f(n)); g.screenshot(path=f'help/v{k}.png')
    print(g.evaluate('''()=>{let n=0,bad=0;for(let i=0;i<T.length;i++){show(i);for(const a of document.querySelectorAll('#view a')){n++;const t=T[+a.dataset.t];if(!t||!(t.n+t.b))bad++}}return [n,bad]}'''),errs); b.close()
