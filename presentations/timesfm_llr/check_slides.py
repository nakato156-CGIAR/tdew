"""Inspect rendered Reveal slides in Chromium and preserve review screenshots."""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE / '_output'

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path='C:/Program Files/Google/Chrome/Application/chrome.exe',headless=True)
        page = browser.new_page(viewport={'width':1280,'height':720},device_scale_factor=1)
        errors=[]
        external_requests=[]
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.on('request',lambda r: external_requests.append(r.url) if r.url.startswith(('https://','http://')) else None)
        page.route('https://**/*',lambda route: route.abort())
        page.route('http://**/*',lambda route: route.abort())
        page.goto((OUT/'index.html').as_uri(),wait_until='networkidle')
        page.wait_for_function('window.Reveal && Reveal.isReady()')
        page.evaluate('Reveal.configure({width:1280,height:720,margin:0,transition:"none"})')
        count=page.evaluate('Reveal.getTotalSlides()')
        assert count==24, count
        assert page.locator('.slides section aside.notes').count()==24
        shots=OUT/'review'
        shots.mkdir(exist_ok=True)
        results=[]
        for i in range(count):
            page.evaluate('(i)=>Reveal.slide(i)',i)
            page.wait_for_timeout(90)
            data=page.evaluate('''() => {
              const s=Reveal.getCurrentSlide(), r=s.getBoundingClientRect();
              const content=s.querySelector('.content'), source=s.querySelector('.source');
              const cr=content.getBoundingClientRect(), sr=source.getBoundingClientRect();
              // La caja de maquetación ignora el recorte: un ancestro con overflow
              // oculto ya impide que lo que sobresale llegue a pintarse.
              const visto = el => {
                let b = el.getBoundingClientRect();
                for(let a = el.parentElement; a && a !== s; a = a.parentElement){
                  const cs = getComputedStyle(a);
                  if(cs.overflow === 'visible' && cs.overflowX === 'visible' && cs.overflowY === 'visible') continue;
                  const c = a.getBoundingClientRect();
                  b = {left:Math.max(b.left,c.left), right:Math.min(b.right,c.right),
                       top:Math.max(b.top,c.top), bottom:Math.min(b.bottom,c.bottom)};
                }
                return b;
              };
              const bad=[...s.querySelectorAll('h2,p,td,th,img,.stats,.process')].filter(el=>!el.closest('.notes')).filter(el=>{
                const b=visto(el);
                if(b.right<=b.left || b.bottom<=b.top) return false;
                return b.right>r.right+1 || b.left<r.left-1 || b.bottom>r.bottom+1;
              }).map(el=>({tag:el.tagName,text:el.textContent.slice(0,80)}));
              return {title:s.querySelector('h2').textContent,contentBottom:cr.bottom-r.top,
                sourceTop:sr.top-r.top, overlap:cr.bottom>sr.top-8,
                overflow:bad,images:[...s.querySelectorAll('img')].map(im=>({src:im.getAttribute('src').slice(0,60),loaded:im.complete&&im.naturalWidth>0})),
                sourceFont:getComputedStyle(source).fontSize};
            }''')
            data['slide']=i+1
            results.append(data)
            page.screenshot(path=str(shots/f'{i+1:02}.png'))
        main_result = next(i for i, r in enumerate(results) if 'cinco modelos' in r['title'])
        page.evaluate('(i)=>Reveal.slide(i)', main_result)
        page.add_style_tag(content='.reveal {filter: grayscale(1)}')
        page.screenshot(path=str(shots/f'{main_result+1:02}-grayscale.png'))
        page.evaluate('Reveal.next()')
        assert page.evaluate('Reveal.getIndices().h')==main_result+1
        page.evaluate('Reveal.prev()')
        assert page.evaluate('Reveal.getIndices().h')==main_result
        browser.close()
    report={'slides':results,'browser_errors':errors,'external_requests':external_requests,
            'notes_count':24,'navigation':'next/prev conforme',
            'url':str(OUT/'index.html'),'viewport':'1280 × 720'}
    (HERE/'evidence/browser_verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    bad=[r for r in results if r['overlap'] or r['overflow'] or not all(im['loaded'] for im in r['images'])]
    print(json.dumps({'count':count,'browser_errors':errors,'problems':bad},ensure_ascii=False,indent=2))
    assert not errors and not bad and not external_requests

if __name__=='__main__':
    main()
