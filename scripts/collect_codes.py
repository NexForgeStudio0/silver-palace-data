"""Collect public redeem-code facts; require agreement between two independent lists."""
import json
import os
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlsplit

TOOLTIP = 'https://tooltip.gg/ko/silver-palace/codes/'
OWL = 'https://gachaowl.com/games/silver-palace/codes/'
OFFICIAL = re.compile(r'https://silverpalace\.elementagames\.com/(?:ko-kr|en-us)/newsDetail\?id=\d+')
CODE = re.compile(r'[A-Za-z0-9_-]{3,64}')
STATES = {'reported', 'uncertain', 'reported_expired', 'official'}
KST = timezone(timedelta(hours=9))
BASE = [
    ['SP1214',2,'12.14 사용 확인 보고',''], ['SP777',2,'12.14 사용 보고',''],
    ['SP888',2,'12.14 사용 보고',''], ['SILVERGIFT',2,'12.14 사용 보고',''],
    ['SILVERPALACESPB',3,'12.20 사용 확인 보고 · 출처 상이',''],
    ['JPOOH',2,'12.20 사용 확인 보고 · 출처 상이',''],
    ['SILVERPALACE1214',0,'기간 종료','2026-12-22T00:59:00+09:00'],
]
FULL_NAMES = {
    'the-science-of-all-things-volume-iii':'〈만물 연구〉 확장편',
    'the-science-of-all-things-volume-i':'〈만물 연구〉 입문편',
}
def clean(text):
    return ' '.join(text.split()).replace('<','〈').replace('>','〉')
def slug(url):
    return Path(urlsplit(url).path).stem.removeprefix('sp-')
def qty(text):
    text = clean(text).replace('×','').replace(',','').strip()
    if not text.isdigit() or not 0 < int(text) <= 10**12:
        raise ValueError('Unexpected reward quantity')
    return int(text)
def add_card(result, code, entry):
    if not CODE.fullmatch(code) or code.upper() in result:
        raise ValueError('Unexpected or duplicate code')
    result[code.upper()] = entry
def fetch(url):
    with urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0','Accept':'text/html'}), timeout=30) as res:
        if res.status != 200 or urlsplit(res.geturl()).netloc != urlsplit(url).netloc:
            raise ValueError('Source did not return expected page')
        body = res.read(3_000_001)
    if len(body) > 3_000_000:
        raise ValueError('Unexpected source size')
    return body
def parse_tooltip(body):
    from lxml import html
    doc=html.fromstring(body, parser=html.HTMLParser(encoding='utf-8'))
    result={}
    for c in doc.xpath('//*[@id="active" or @id="old-codes"]//li[contains(@class,"sp-cr") and @data-code]'):
        code=c.get('data-code')
        if c.xpath('.//code/text()') != [code]:
            raise ValueError('Tooltip code mismatch')
        end=' '.join(c.xpath('.//p[contains(@class,"sp-cr-end")]//text()'))
        old='is-old' in c.get('class','').split()
        meta={clean(dt.text_content()):clean(dt.getnext().text_content()) for dt in c.xpath('.//dt') if dt.getnext() is not None}
        status='ended' if old else 'reported_expired' if re.search('만료|종료됨|expired',end,re.I) else 'reported'
        links=[u for u in c.xpath('.//dd//a/@href') if OFFICIAL.fullmatch(u)]
        rewards={}
        for img in c.xpath('.//ul[contains(@class,"sp-cr-rw")]//img[@alt]'):
            key=slug(img.get('src',''))
            name=FULL_NAMES.get(key,clean(img.get('alt','')))
            if not key or not name or key in rewards:
                raise ValueError('Unexpected Tooltip reward')
            rewards[key]=(name,qty(img.getparent().text_content()))
        # The source can explicitly say rewards arrive by mail without item details.
        # Only accept the exact sole placeholder inside the reward list, not arbitrary
        # missing or malformed reward elements. Keep the reward facts unknown.
        placeholders=c.xpath('.//ul[contains(@class,"sp-cr-rw")]/li')
        mail_only=(len(placeholders)==1 and
                   'sp-cr-tbc' in placeholders[0].get('class','').split() and
                   clean(placeholders[0].text_content())=='보상은 우편으로 옵니다' and
                   not placeholders[0].xpath('.//img'))
        if not rewards and not mail_only and not re.search('보상 확인|Rewards to confirm',c.text_content(),re.I):
            raise ValueError('Tooltip reward layout changed')
        add_card(result,code,dict(status=status,deadline=meta.get('종료',meta.get('Ends','')),rewards=rewards,official=links))
    if not 1 <= len(result) <= 100:
        raise ValueError('Tooltip code list missing or unexpected')
    return result
def parse_owl(body):
    from lxml import html
    doc=html.fromstring(body, parser=html.HTMLParser(encoding='utf-8'))
    result={}
    for c in doc.xpath('//*[@id="global"]//article[contains(@class,"news-code")]'):
        code=clean(c.xpath('string(.//code)'))
        cls=c.get('class','').split()
        if not ('is-live' in cls or 'is-ended' in cls):
            raise ValueError('Unknown GachaOwl code status')
        note=' '.join(c.xpath('.//p[contains(@class,"news-text")]//text()'))
        status='ended' if 'is-ended' in cls else 'uncertain' if re.search(r'no longer works|reported expired|may not work',note,re.I) else 'reported'
        rewards={}
        for li in c.xpath('.//ul[@aria-label="Rewards"]/li'):
            key=slug(li.xpath('string(.//img/@src)'))
            name=clean(li.xpath('string(.//span[contains(@class,"reward-name")])'))
            if not key or not name or key in rewards:
                raise ValueError('Unexpected GachaOwl reward')
            rewards[key]=(name,qty(li.xpath('string(.//b)')))
        add_card(result,code,dict(status=status,deadline=clean(c.xpath('string(.//p[contains(@class,"news-period")])')),rewards=rewards))
    if not 1 <= len(result) <= 100:
        raise ValueError('GachaOwl global code list missing or unexpected')
    return result
def agreed_deadline(tooltip, owl):
    # Only an explicitly corroborated date + time + timezone, never the mail expiry.
    a=re.search(r'(\d{1,2})월\s*(\d{1,2})일[, ]+\s*(\d{2}):(\d{2})(?::(\d{2}))?\s*UTC([+-]\d{1,2})(?::(\d{2}))?',tooltip)
    b=list(re.finditer(r'([A-Z][a-z]{2})\s+(\d{1,2}),\s*(\d{4})\s+(\d{2}):(\d{2})(?::(\d{2}))?\s*\(UTC([+-]\d{1,2})(?::(\d{2}))?\)',owl))
    if not a or not b: return ''
    m,d,h,minute,sec,z,zm=a.groups()
    mon,day,year,hr,mi,se,zone,zmin=b[-1].groups()
    if (int(m),int(d),int(h),int(minute),int(sec or 0),int(z),int(zm or 0))!=(datetime.strptime(mon,'%b').month,int(day),int(hr),int(mi),int(se or 0),int(zone),int(zmin or 0)):
        return ''
    offset=timedelta(hours=int(z),minutes=(-1 if z.startswith('-') else 1)*int(zm or 0))
    return datetime(int(year),int(m),int(d),int(h),int(minute),int(sec or 0),tzinfo=timezone(offset)).astimezone(KST).isoformat()
def official_candidates(text, url):
    if not OFFICIAL.fullmatch(url): return {}
    result={}
    # Explicit code labels only. Do not infer codes from titles, links or random capitalized words.
    for match in re.finditer(r'(?:리딤\s*코드|쿠폰\s*코드|교환\s*코드|redeem\s*code|redemption\s*code)\s*[:：]\s*[「“"\x27`]?([A-Z0-9_-]{4,64})(?![A-Za-z0-9_-])',text):
        code=match.group(1)
        if not code.isdigit() and code not in {'KST','UTC','CODE','NONE','REDEEM','REDEMPTION','NULL'}:
            result[code]=url
    return result
def valid_row(row):
    if not isinstance(row,list) or len(row) not in (4,7): return False
    c,n,note,end=row[:4]
    if not isinstance(c,str) or not CODE.fullmatch(c) or type(n)!=int or not 0<=n<=100 or not isinstance(note,str) or len(note)>=500 or re.search('[<>]',note): return False
    if end:
        try:
            if not re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(Z|[+-]\d{2}:\d{2})',end) or datetime.fromisoformat(end).tzinfo is None: return False
        except (TypeError,ValueError): return False
    elif end!='': return False
    if len(row)==4: return True
    rewards,state,sources=row[4:]
    return (isinstance(rewards,list) and len(rewards)<=30 and all(isinstance(x,list) and len(x)==2 and isinstance(x[0],str) and 0<len(x[0])<200 and not re.search('[<>]',x[0]) and type(x[1])==int and 0<x[1]<=10**12 for x in rewards)
            and state in STATES and isinstance(sources,list) and 1<=len(sources)<=4 and all(isinstance(u,str) and (u in (TOOLTIP,OWL) or OFFICIAL.fullmatch(u)) for u in sources))
def merge_codes(data, tooltip, owl, official=None):
    official=official or {}
    if not isinstance(data.get('codes'),list) or not all(valid_row(x) for x in data['codes']):
        raise ValueError('Invalid existing codes feed; no changes')
    if not tooltip or not owl or not set(tooltip)&set(owl):
        raise ValueError('Sources do not corroborate any code')
    rows={r[0].upper():r for r in data['codes']}
    for r in BASE: rows.setdefault(r[0].upper(),r)
    for code in sorted(set(tooltip)&set(owl) | set(official)):
        a,b=tooltip.get(code),owl.get(code)
        old=rows.get(code)
        sources=[]
        rewards=[]
        deadline=''
        state='official' if code in official else 'reported'
        note='공식 공지에서 코드 확인 · 보상 및 유효 기간 추가 확인 필요' if code in official else '외부 DB 2곳 교차 확인 · 실제 교환 여부는 게임 내 확인 필요'
        if a and b:
            sources=[TOOLTIP,OWL]
            # The same reward identity and quantity must occur in both independently maintained lists.
            ar,br=a['rewards'],b['rewards']
            if ar and {k:v[1] for k,v in ar.items()}=={k:v[1] for k,v in br.items()}:
                rewards=[[v[0],v[1]] for k,v in ar.items()]
            elif not ar or not br or ar!=br:
                note+=' · 보상 정보 불일치/미확인'
            deadline=agreed_deadline(a['deadline'],b['deadline'])
            if a['status'] in ('ended','reported_expired') and b['status']=='ended':
                state='reported_expired'
                note+=' · 두 출처에서 종료 보고'
            elif a['status']!='reported' or b['status']!='reported':
                state='uncertain'
                note+=' · 사용 가능 여부 보고 상이'
            if deadline: note+=' · 종료 시각 교차 확인'
            for u in a.get('official',[]):
                if u not in sources: sources.append(u)
        if code in official and official[code] not in sources: sources.append(official[code])
        if not (a and b) and old and len(old)==7:
            # A later official mention must not erase previously verified reward data.
            rewards=old[4]
            sources=list(dict.fromkeys(old[6]+sources))[:4]
        # No guesses or destructive loss on a missing deadline. Existing confirmed dates stay in force.
        if not deadline and old: deadline=old[3]
        row=[code,0,note,deadline,rewards,state,sources]
        if not valid_row(row): raise ValueError('Invalid collected code: '+code)
        rows[code]=row
    # Keep old records even if a source removed them. No duplicates, case-insensitive.
    new_keys=[k for k in rows if k not in {x[0].upper() for x in BASE+data['codes']}]
    result=[rows[k] for k in new_keys]+[v for k,v in rows.items() if k not in new_keys]
    if len(result)>1000: raise ValueError('Feed exceeds limit')
    return {**data,'codes':result}
def main():
    path=Path('data.json')
    data=json.loads(path.read_text(encoding='utf-8'))
    hint_file=Path(os.environ.get('RUNNER_TEMP','/tmp'))/'sp-official-code-hints.json'
    official=json.loads(hint_file.read_text(encoding='utf-8')) if hint_file.exists() else {}
    if not isinstance(official,dict) or not all(CODE.fullmatch(k) and OFFICIAL.fullmatch(v) for k,v in official.items()):
        raise ValueError('Invalid official hints')
    updated=merge_codes(data,parse_tooltip(fetch(TOOLTIP)),parse_owl(fetch(OWL)),official)
    if updated!=data:
        temp=path.with_suffix('.tmp')
        temp.write_text(json.dumps(updated,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        temp.replace(path)
    print('Redeem sources validated:',len(updated['codes']),'codes; official news hints:',len(official))
    for row in updated['codes']:
        print(row[0],row[3] or 'no announced deadline',row[5] if len(row)==7 else 'legacy')
if __name__=='__main__':
    main()
