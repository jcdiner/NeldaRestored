from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport={'width':1000,'height':720}); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)))
    g.goto('file:///home/claude/work/help/Neldnock.html'); g.screenshot(path='help/s1.png')
    f=lambda n:g.evaluate('n=>T.findIndex(t=>t.t===n)',n)
    for k,n in enumerate(['Basic Nelda Controls','Glossary','All About NeldNock.ini','Passwords to Each Lesson','Lesson Three:  Our Friend, the Skull']):
        g.evaluate('i=>show(i)',f(n)); 
        if k==0: g.click('#body a[data-k=popup] >> nth=0')
        g.screenshot(path=f'help/s{k+2}.png')
    # click every link in every topic; confirm it lands somewhere with content
    r=g.evaluate('''()=>{let n=0,bad=[];for(let i=0;i<T.length;i++){show(i);const L=[...document.querySelectorAll('#view a')];for(const a of L){n++;const t=T[+a.dataset.t];if(!t||!(t.n+t.b))bad.push([i,a.outerHTML.slice(0,80)])}}return [n,bad,T.filter(t=>!(t.n+t.b)).length]}'''); print(r,errs)
    g.click('.tabs button[data-m=s]'); g.fill('#q','custard'); print('search hits',g.locator('#list a').count()); g.screenshot(path='help/s7.png'); b.close()
