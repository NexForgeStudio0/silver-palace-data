"""Refresh public gauntlet facts only after full validation. Preserve last known data on failure."""
from pathlib import Path
import json
import re
import urllib.request
from lxml import html

URL = 'https://silverpalace.life/ko/database/gauntlets/'
FILE = Path('perf-20261227/farm-data.json')
GROUPS = {'일상 준비','잠재 능력 탐색','수법 축적','장비 재정비','사건 회고'}
STAGES = ['I','II','III','IV','V','VI']
VALUE = re.compile(r'(?:[0-9][0-9,]*|Lv\. [0-9]{1,3}|–|수량 변동)\Z')

def clean(value):
    return ' '.join(value.split())

def cls(name):
    return "contains(concat(' ', normalize-space(@class), ' '), ' "+name+" ')"

def one(node, path):
    result = node.xpath(path)
    if len(result) != 1:
        raise ValueError('Unexpected source structure: '+path)
    return result[0]

def validate(entries, baseline):
    if not isinstance(entries,list) or not len(baseline) <= len(entries) <= 150:
        raise ValueError('Unexpected challenge count')
    names=set()
    groups=set()
    for f in entries:
        name=f['name']
        if not name or len(name)>120 or name in names or f['group'] not in GROUPS:
            raise ValueError('Invalid or duplicate challenge')
        if type(f['cost']) != int or not 1 <= f['cost'] <= 300 or len(f['limit'])>300:
            raise ValueError('Invalid cost or limit')
        rows=f['rows']
        if not 3 <= len(rows) <= 80:
            raise ValueError('Incomplete reward table')
        seen=set()
        for i,r in enumerate(rows):
            if len(r)!=7 or not all(isinstance(v,str) and 0<len(v)<=120 for v in r) or r[0] in seen:
                raise ValueError('Malformed or duplicate reward row')
            seen.add(r[0])
            if i==0:
                if r[0]!='레벨별 보상' or not all(re.fullmatch(stage+r'Lv\. [0-9]{1,3}',value) for stage,value in zip(STAGES,r[1:])):
                    raise ValueError('Unexpected stage header')
            elif not all(VALUE.fullmatch(v) for v in r[1:]):
                raise ValueError('Unknown reward form')
        if '적 레벨' not in seen:
            raise ValueError('Missing enemy levels')
        names.add(name)
        groups.add(f['group'])
    if groups!=GROUPS or any(x['name'] not in names for x in baseline):
        raise ValueError('Partial / renamed / missing challenge data: manual review required')
    return entries

def parse(raw, baseline):
    tree=html.fromstring(raw)
    cards=tree.xpath("//li[starts-with(@id,'gauntlet-') and "+cls('gauntlet')+"]")
    if len(set(c.get('id') for c in cards))!=len(cards):
        raise ValueError('Duplicate source IDs')
    entries=[]
    for card in cards:
        name=clean(one(card,".//*["+cls('gl__name')+"]").text_content())
        group=clean(one(card,".//*["+cls('gl__meta')+"]/span").text_content())
        cost_text=clean(one(card,".//*["+cls('gl__cost')+"]").text_content())
        cost=re.fullmatch(r'기력 ([0-9]+)pt 소모',cost_text,re.IGNORECASE)
        if cost is None:
            raise ValueError('Unexpected vitality field')
        table=one(card,'.//table')
        rows=[]
        for tr in table.xpath('.//tr'):
            row=[clean(c.text_content()).replace('정해진 수량 없음','수량 변동') for c in tr.xpath('./th|./td')]
            if row and row[0]=='레벨별 보상':
                row=[row[0]]+[re.sub(r'^(I{1,3}|IV|V|VI)\s+Lv',r'\1Lv',x) for x in row[1:]]
            rows.append(row)
        limit=next((clean(e.text_content()) for e in card.xpath(".//*["+cls('gl__desc')+"]") if clean(e.text_content()).startswith('제한:')),'')
        entries.append({'name':name,'group':group,'cost':int(cost.group(1)),'rows':rows,'limit':limit})
    return validate(entries,baseline)

def download():
    request=urllib.request.Request(URL,headers={'User-Agent':'Silver Palace Assistant public challenge data verifier','Accept':'text/html','Accept-Language':'ko-KR,ko;q=0.9'})
    with urllib.request.urlopen(request, timeout=30) as response:
        if response.geturl()!=URL or response.status!=200:
            raise RuntimeError('Unexpected source response')
        raw=response.read(12_000_001)
    if len(raw)>12_000_000:
        raise ValueError('Source exceeds size limit')
    return raw

def main():
    data=json.loads(FILE.read_text(encoding='utf-8'))
    if data.get('source')!=URL:
        raise ValueError('Unexpected saved source')
    baseline=validate(data['entries'],data['entries'])
    entries=parse(download(),baseline)
    if entries==baseline:
        print(f'No changes: {len(entries)} challenges verified')
        return
    # Require a second identical complete response before replacing current data.
    if entries != parse(download(),baseline):
        raise ValueError('Source changed during verification')
    out={'source':URL,'entries':entries}
    tmp=FILE.with_suffix('.tmp')
    tmp.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    tmp.replace(FILE)
    print(f'Updated verified data: {len(entries)} challenges')

if __name__=='__main__':
    main()
