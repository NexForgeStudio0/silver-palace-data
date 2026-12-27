from playwright.sync_api import sync_playwright
import json,sys
builds=json.load(open('scripts/character_builds_once.json'))
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for label,viewport in [('PC',{'width':1440,'height':900}),('mobile',{'width':390,'height':844})]:
  page=browser.new_page(viewport=viewport, is_mobile=(label=='mobile'),has_touch=(label=='mobile'),device_scale_factor=1)
  errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto('http://127.0.0.1:8765/index.html#archive',wait_until='load',timeout=120000)
  frame=page.frame_locator('#office')
  frame.locator('#charGrid .charCard').first.wait_for(timeout=60000)
  page.locator('#office').wait_for(state='visible',timeout=60000)
  names=frame.locator('#charGrid .charCard h3').all_text_contents()
  expected=set(builds)
  assert {('탐정' if n.startswith('탐정 (') else n) for n in names}==expected,(names,expected)
  for i,name in enumerate(names):
   key='탐정' if name.startswith('탐정 (') else name
   v=builds[key]
   frame.locator('#charGrid .charCard button').nth(i).click(timeout=30000)
   frame.locator('.growthTabs [data-tab=rec]').click(timeout=30000)
   panel=frame.locator('.spBuild')
   assert panel.get_attribute('data-character')==key
   t=panel.inner_text()
   for item in v['epiphany']+v['gear']:
    assert item['name'] in t,(key,item)
   for item in v['engraving']:
    assert item['stat'] in t
   assert panel.get_by_role('link',name='캐릭터별 공략 출처').get_attribute('href')==v['source']
   if key=='신데렐라':
    panel.scroll_into_view_if_needed()
    page.screenshot(path='/tmp/sp-'+label+'.png')
    frame.locator('.growthTabs [data-tab=intro]').click()
    assert frame.locator('#profileIntro').is_visible()
    frame.locator('.growthTabs [data-tab=rec]').click()
    assert panel.is_visible()
   assert panel.evaluate('(el)=>el.scrollWidth<=el.clientWidth+2'), (label,key)
   frame.locator('#closeChar').click()
  print(label,'OK:',len(names),'profiles, all recommendations. page errors:',errors[:10],flush=True)
  assert not any('spBuild' in e or 'spVerifiedBuilds' in e for e in errors)
  page.close()
 browser.close()
