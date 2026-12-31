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
    elif url=='https://raw.githubusercontent.com/NexForgeStudio0/silver-palace-data/main/data.json':
        path=Path('data.json')
    elif url=='https://raw.githubusercontent.com/NexForgeStudio0/silver-palace-data/main/perf-20261227/farm-data.json':
        path=Path('perf-20261227/farm-data.json')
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
            # The public feed is served from the checkout, rather than always simulating a network failure.
            navigate(frame,mobile,'소식 및 정보','navNews')
            news_status=frame.locator('#newsColumn .newsTools span')
            news_status.filter(has_text='자동 갱신 확인 ·').wait_for(timeout=15000)
            official=json.loads(Path('data.json').read_text())
            assert official['news']
            for row in official['news'][:3]:
                assert row[2] in frame.locator('#newsColumn').inner_text(),row
            # Curated summaries are rendered as plain text in the matching official accordion.
            for row in [x for x in official['news'] if x[3]]:
                search=frame.get_by_role('searchbox',name='공지 검색')
                search.fill(row[2])
                item=frame.locator('#newsList details').filter(has_text=row[2]).first
                item.locator('summary').click()
                assert item.locator('.newsAccordionBody p').inner_text()==row[3]
                search.fill('')
            for title,url in official.get('eventSources',{}).items():
                assert frame.locator('#officialNews').evaluate("""(el,title)=>{
                  const row=window.spLiveEvents.data.find(x=>x[0]===title);
                  return row?spEventLink(row):null
                }""",title)==url
            def check_issues(menu):
                issues=[i for i in official.get('knownIssues',[]) if menu in i['menus']]
                panel=frame.locator('#'+menu+' > .spKnownIssues')
                if issues:
                    panel.wait_for(state='visible')
                    for issue in issues:
                        assert issue['text'] in panel.inner_text()
                        assert panel.locator('a[href="'+issue['source']+'"]').count()>=1
                else:
                    assert panel.count()==0
            print(name,'validated public news feed and accurate update status OK',flush=True)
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
            check_issues('motives')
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
            navigate(frame,mobile,'육성 일지','navPlanner')
            check_issues('planner')
            navigate(frame,mobile,'재료 도감','navMaterials')
            frame.locator('#matGrid .matCard').first.click(timeout=15000)
            frame.locator('#matDialog').wait_for(state='visible',timeout=10000)
            frame.locator('#matDialog button').first.click(timeout=10000)
            # Confirm gift-to-character mappings use the existing party headshot profiles, not gallery artwork.
            gift_script=Path('perf-20261227/growth-preview.js').read_text()
            gift_rows=json.loads(gift_script.split('const D=',1)[1].split(';\nconst g=',1)[0])['gift']
            office=Path('perf-20261227/office.html').read_text()
            party_portraits=json.loads(office.split('const portraits=',1)[1].split(';',1)[0])
            portraits={n:ASSET_BASE+'assets/'+v[0].rsplit('/',1)[-1] for n,v in party_portraits.items()}
            # Confirm the complete embedded data matches the verified source and every item exists.
            root=Path('index.html').read_text()
            embedded=json.loads(root.split('const spGiftPreferencesData=',1)[1].split(';\n',1)[0])
            embedded_portraits=json.loads(root.split('const spGiftPreferencePortraits=',1)[1].split(';\n',1)[0])
            assert embedded==gift_rows and len(gift_rows)==26
            names={n for row in gift_rows for n in row[3]}
            assert set(embedded_portraits)==names and len(names)==19
            assert all(ASSET_BASE+'assets/'+embedded_portraits[n][0]==portraits[n] for n in names)
            gallery={v['new'] for v in manifest}|{v['old'] for v in manifest}
            assert all(v[0] not in gallery and Path('perf-20261227/assets',v[0]).is_file() and all(25<=f<=75 for f in v[1:]) for v in embedded_portraits.values())
            missing=frame.locator('#materials').evaluate('''(el,names)=>{
                const norm=s=>s.normalize('NFKC').trim().replace(/[〈《]/g,'<').replace(/[〉》]/g,'>');
                const all=new Map(V3ALL[0].map(x=>[norm(x[0]),x[0]]));
                return names.filter(name=>!all.has(norm(name))||!window.spHasMaterial(all.get(norm(name))));
            }''',[row[0] for row in gift_rows])
            assert not missing,missing
            # Exercise one-, two-, three- and four-character cards, including an exclusive gift
            # and punctuation in the gift name. Full 26-card desktop run passed on 89eca93.
            for gift_name,base_affinity,bonus,characters in [gift_rows[i] for i in (0,2,8,18)]:
                actual_name=frame.locator('#materials').evaluate('''(el,name)=>{
                    const norm=s=>s.normalize('NFKC').trim().replace(/[〈《]/g,'<').replace(/[〉》]/g,'>');
                    const row=V3ALL[0].find(x=>norm(x[0])===norm(name));
                    if(!row||!window.spHasMaterial(row[0]))return null;
                    window.spOpenMaterialName(row[0]);return row[0];
                }''',gift_name)
                assert actual_name, gift_name
                prefs=frame.locator('#matDetail .spGiftPrefs')
                prefs.wait_for(state='visible',timeout=10000)
                assert frame.locator('#matDetail h1').inner_text()==actual_name
                assert prefs.locator('.spGiftPerson strong').all_text_contents()==characters, gift_name
                assert prefs.locator('.spGiftPerson img').count()==len(characters)
                assert prefs.locator('.spGiftPerson img').evaluate_all('(imgs)=>imgs.map(i=>i.src)')==[portraits[n] for n in characters], gift_name
                assert '+'+str(base_affinity+bonus if bonus else base_affinity) in prefs.locator('p').inner_text().replace(',',''),gift_name
                for n in range(len(characters)):
                    im=wait_image(frame,f'#matDetail .spGiftPerson:nth-child({n+1}) img')
                    assert im.evaluate('''(i)=>{
                        const crop=i.parentElement,r=crop.getBoundingClientRect(),ir=i.getBoundingClientRect();
                        return i.naturalWidth===360&&i.naturalHeight===360&&crop.classList.contains('spGiftFace')&&getComputedStyle(crop).overflow==='hidden'&&r.width>=56&&r.width<=60&&ir.width>r.width*1.8&&ir.height>r.height*1.8;
                    }''')
                frame.locator('#matDialog button').first.click(timeout=10000)
            print(name,'26 gift mappings and 4 rendered preference cases (1-4 characters), affinity and face-focused party profiles OK',flush=True)
            navigate(frame,mobile,'리딤코드','navRedeem')
            frame.locator('#spRedeem').wait_for(state='visible',timeout=10000)
            print(name,'materials and redeem OK',flush=True)
            assert not any('/farm-guide.js' in u for u in requested),'farm code loaded before navigation'
            navigate(frame,mobile,'파밍 안내','navFarm')
            farm=frame.locator('#spFarm')
            farm.wait_for(state='visible',timeout=12000)
            frame.locator('#spFarm[data-live-data="verified"]').wait_for(state='attached',timeout=12000)
            check_issues('spFarm')
            assert frame.locator('.spFarmGroup').count()==5
            assert frame.locator('.spFarmGroup[open]').count()==1
            assert frame.locator('.spFarmCard').count()==3
            # Use the same main-content gutters as the other menus, even on wide monitors.
            def check_farm_width():
                geometry=farm.evaluate('''(e)=>{
                    const m=e.parentElement,r=e.getBoundingClientRect(),p=m.getBoundingClientRect(),s=getComputedStyle(m);
                    return {left:r.left,right:r.right,width:r.width,
                        mainLeft:p.left+parseFloat(s.borderLeftWidth)+parseFloat(s.paddingLeft),
                        mainRight:p.right-parseFloat(s.borderRightWidth)-parseFloat(s.paddingRight),
                        viewport:document.documentElement.clientWidth,overflow:e.scrollWidth-e.clientWidth};
                }''')
                assert abs(geometry['left']-geometry['mainLeft'])<=2 and abs(geometry['right']-geometry['mainRight'])<=2,geometry
                assert geometry['right']<=geometry['viewport']+1 and geometry['overflow']<=2,geometry
                return geometry
            print(name,'farm fills content area',check_farm_width(),flush=True)
            if not mobile:
                page.set_viewport_size({'width':1920,'height':1080})
                wide=check_farm_width()
                assert wide['width']>1100,wide
                print('widescreen farm fills content area',wide,flush=True)
                page.set_viewport_size(viewport)
            frame.locator('.spFarmCard summary').first.click(timeout=10000)
            frame.locator('.spFarmReward').filter(has_text='온스').first.click(timeout=10000)
            assert farm.is_hidden()
            assert frame.locator('#materials').is_visible()
            assert frame.locator('#matDetail h1').inner_text()=='온스'
            assert frame.locator('#matDetail .spGiftPrefs').count()==0
            frame.locator('#matDialog button').first.click()
            navigate(frame,mobile,'파밍 안내','navFarm')
            frame.get_by_role('button',name='초기화',exact=True).click()
            frame.get_by_role('searchbox',name='파밍 검색').fill('근원의 수정 책갈피')
            assert '0개 챌린지' in frame.locator('#spFarm .spFarmNote').first.inner_text()
            frame.get_by_role('combobox',name='난이도').select_option('2')
            assert '1개 챌린지' in frame.locator('#spFarm .spFarmNote').first.inner_text()
            assert '근원의 수정 책갈피' in frame.locator('.spFarmCard[open]').inner_text()
            frame.get_by_role('button',name='초기화',exact=True).click()
            # Equipment entrance locations are searchable and point to verified map pins.
            search=frame.get_by_role('searchbox',name='파밍 검색')
            search.fill('왕권신수설')
            boulder=frame.locator('.spFarmCard[open]')
            assert boulder.count()==1
            assert '금융구' in boulder.inner_text() and '볼더의 맹공' in boulder.inner_text()
            assert boulder.locator('a.spFarmMap').get_attribute('href')=='https://tooltip.gg/ko/silver-palace/map/#p=gauntlet-20404'
            search.fill('금융구')
            assert frame.locator('.spFarmCard[open]').count()==1
            frame.get_by_role('button',name='초기화',exact=True).click()
            frame.get_by_role('button',name='장비 재정비',exact=True).click()
            assert frame.locator('.spFarmCard').count()==8
            assert frame.locator('.spFarmCard .spFarmTitle small:last-child').count()==8
            for card in frame.locator('.spFarmCard').all():
                card.locator('summary').click()
            assert len(set(frame.locator('a.spFarmMap').evaluate_all('(els)=>els.map(a=>a.href)')))==8
            frame.get_by_role('button',name='초기화',exact=True).click()
            search.fill('모르그 거리 참사')
            assert '찬란한 세월' in frame.locator('.spFarmHotel').inner_text()
            assert 'IV–VI' in frame.locator('.spFarmHotel').inner_text()
            assert '리버사이드구' in frame.locator('.spFarmHotel').inner_text()
            search.fill('피맺힌 원한')
            assert '획득처 미확인' in frame.locator('.spFarmHotel').inner_text()
            assert frame.locator('.spFarmHotel .spFarmBook').count()==1
            frame.get_by_role('button',name='초기화',exact=True).click()
            frame.get_by_role('button',name='깨달음',exact=True).click()
            assert frame.locator('.spFarmHotelGroup').count()==5
            assert frame.get_by_role('combobox',name='난이도').is_disabled()
            assert frame.locator('.spFarmHotel .spFarmBook').count()==29
            assert '5단계 2★' in frame.locator('.spFarmHotel .spFarmBook').filter(has_text='통행의 대가').text_content()
            check_farm_width()
            frame.get_by_role('button',name='초기화',exact=True).click()
            frame.get_by_role('button',name='사건 회고',exact=True).click()
            assert frame.locator('.spFarmCard').count()==2
            frame.locator('.spFarmCard summary').first.click()
            assert '주 3회' in frame.locator('.spFarmCard[open]').inner_text()
            navigate(frame,mobile,'데이터 관리','navBackup')
            navigate(frame,mobile,'캐릭터 도감','navArchive')
            assert farm.is_hidden()
            assert frame.locator('aside a.active').evaluate_all('(els)=>els.map(e=>e.id)')==['navArchive']
            print(name,'farm lazy load, compact groups, search, stage rewards, links, validated data and menu selection OK',flush=True)

            assert page.url.startswith(BASE),page.url
            assert not errs,errs
            page.close()
        browser.close()
if __name__=='__main__':main()
