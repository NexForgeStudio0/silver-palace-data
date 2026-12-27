"""Small browser smoke test: home, desktop/mobile menus and actual artwork."""
from playwright.sync_api import sync_playwright
import os, shutil, time, json, mimetypes
from pathlib import Path
from urllib.parse import urlsplit
BASE='https://silverpalace.nexforgestudio.workers.dev/'
ASSET_BASE='https://nexforgestudio0.github.io/silver-palace-data/perf-20261227/'
def serve(route):
    # Simulate the live Worker, which serves only the homepage, and the separate CORS-enabled public origin.
    url=route.request.url
    if url.startswith(BASE) and urlsplit(url).path=='/':
        path=Path('index.html')
    elif url.startswith(ASSET_BASE):
        path=Path('perf-20261227')/urlsplit(url).path.split('/perf-20261227/',1)[1]
    else:
        return route.abort()
    if not path.is_file():return route.fulfill(status=404,body='Not found')
    route.fulfill(status=200,body=path.read_bytes(),headers={'Content-Type':mimetypes.guess_type(path.name)[0] or 'application/octet-stream','Access-Control-Allow-Origin':'*'})
def wait_image(frame,selector):
    im=frame.locator(selector).first
    im.wait_for(state='visible',timeout=20000)
    for _ in range(120):
        if im.evaluate('(i)=>i.complete&&i.naturalWidth>0&&getComputedStyle(i).visibility==="visible"'):
            return im
        time.sleep(.15)
    raise AssertionError(f'image did not load: {selector}')
def navigate(frame, mobile, name, target):
    if not mobile:
        frame.locator('#'+target).click(timeout=12000)
    else:
        group='catalog' if target in ('navArchive','navMotive','navMaterials') else 'more'
        frame.locator(f'#mobileNav [data-group="{group}"]').click(timeout=12000)
        frame.locator('#mobileChoices').get_by_role('button',name=name,exact=True).click(timeout=12000)
def main():
    with sync_playwright() as p:
        chrome=shutil.which('google-chrome') or shutil.which('google-chrome-stable')
        args={'headless':True,'args':['--no-sandbox','--disable-dev-shm-usage']}
        if chrome:args['executable_path']=chrome
        browser=p.chromium.launch(**args)
        for name,viewport in [('desktop',{'width':1440,'height':900}),('mobile',{'width':390,'height':844})]:
            print('Start',name,flush=True)
            mobile=name=='mobile'
            page=browser.new_page(viewport=viewport,is_mobile=mobile,has_touch=mobile)
            errs=[];page.on('pageerror',lambda e:(errs.append(str(e)),print('PAGE ERROR:',e,flush=True)))
            requested=[];page.on('request',lambda r:requested.append(r.url))
            # No live third-party network requests needed for deterministic offline UI testing.
            page.route('**/*',serve)
            page.goto(BASE,wait_until='domcontentloaded',timeout=45000)
            home=page.frame_locator('#home')
            home.get_by_role('button',name='탐정 사무소 입장',exact=False).wait_for(timeout=30000)
            assert page.locator('#office').get_attribute('src') is None
            assert not any('/office.html' in u for u in requested),'office fetched on home'
            print(name,'lazy home OK',flush=True)
            home.get_by_role('button',name='탐정 사무소 입장',exact=False).click(timeout=15000)
            try:
                page.locator('#office').wait_for(state='visible',timeout=45000)
            except Exception:
                print('Office diagnostic:',page.locator('#office').evaluate('(f)=>({src:f.src,url:f.contentDocument?.URL,ready:f.contentDocument?.readyState,nav:!!f.contentDocument?.getElementById("navDash"),text:f.contentDocument?.body?.innerText?.slice(0,150)})'),flush=True)
                print('Requests:',requested[-15:],flush=True)
                raise
            frame=page.frame_locator('#office')
            frame.locator('#dashboard').wait_for(state='visible',timeout=15000)
            assert ASSET_BASE+'office.html' in requested, requested[-5:]
            wait_image(frame,'#dashboard .city')
            navigate(frame,mobile,'캐릭터 도감','navArchive')
            cards=frame.locator('#charGrid .portrait img')
            assert cards.count()==21
            for attempt in range(120):
                state=cards.evaluate_all('(imgs)=>imgs.map(i=>({complete:i.complete,width:i.naturalWidth,height:i.naturalHeight,src:i.src}))')
                if all(i['complete'] and i['width']>0 for i in state):break
                time.sleep(.15)
            manifest=json.loads(Path('perf-20261227/character-card-previews.json').read_text())
            expected={ASSET_BASE+'assets/'+v['new'] for v in manifest}
            assert all(i['complete'] and 0<i['width']<=640 and 0<i['height']<=640 for i in state),state
            assert {i['src'] for i in state}==expected,state
            print(name,'21 lightweight character list images loaded',flush=True)
            frame.locator('#charGrid .charCard button').filter(has_text='신데렐라').first.click(timeout=15000)
            wait_image(frame,'#charDetail .detailPortrait')
            frame.locator('.growthTabs [data-tab=rec]').click(timeout=10000)
            assert '불꽃과 재' in frame.locator('.spBuild').inner_text()
            frame.locator('#closeChar').click(timeout=10000)
            print(name,'character and recommendations OK',flush=True)
            navigate(frame,mobile,'동기 도감','navMotive')
            frame.locator('#mGrid .charCard button').first.click(timeout=15000)
            im=wait_image(frame,'#mDetail .detailPortrait[data-original-ready="1"]')
            src=im.get_attribute('src'); assert src.startswith(ASSET_BASE+'assets/'),src
            assert im.evaluate('(i)=>i.naturalWidth===2560&&i.naturalHeight===1280')
            print(name,'motive artwork OK',src[:100],flush=True)
            after=frame.locator('#mDetail .spMotiveInlineArt [data-kind=after]')
            if after.count():
                after.click(timeout=10000)
                im=wait_image(frame,'#mDetail .detailPortrait[data-original-ready="1"]')
                assert im.evaluate('(i)=>i.naturalWidth===2560&&i.naturalHeight===1280')
                print(name,'ascended artwork OK',im.get_attribute('src')[:100],flush=True)
            frame.locator('#mClose').click(timeout=10000)
            navigate(frame,mobile,'재료 도감','navMaterials')
            frame.locator('#matGrid .matCard').first.click(timeout=15000)
            frame.locator('#matDialog').wait_for(state='visible',timeout=10000)
            frame.locator('#matDialog button').first.click(timeout=10000)
            navigate(frame,mobile,'리딤코드','navRedeem')
            frame.locator('#spRedeem').wait_for(state='visible',timeout=10000)
            print(name,'materials and redeem OK',flush=True)
            assert page.url.startswith(BASE),page.url
            assert not errs,errs
            page.close()
        browser.close()
if __name__=='__main__':main()
