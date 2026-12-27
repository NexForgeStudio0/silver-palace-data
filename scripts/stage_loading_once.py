import base64, hashlib, re, json, html, sys
from pathlib import Path
from html.parser import HTMLParser
from collections import Counter
root=Path(sys.argv[1])
source=(root/'index.html').read_text(encoding='utf-8')
class Frames(HTMLParser):
    def __init__(self):
        super().__init__()
        self.docs={}
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='iframe' and 'srcdoc' in a:self.docs[a['id']]=a['srcdoc']
parser=Frames();parser.feed(source)
assert set(parser.docs)=={'home','office'}
office=parser.docs['office']
pattern=re.compile(r'data:image/webp;base64,([A-Za-z0-9+/=]+)')
from collections import Counter
references=Counter(m[0] for m in pattern.finditer(office))
assert len(list(pattern.finditer(office)))==1461
# Preserve the exact, embedded full-size character illustrations and the dashboard hero.
# Small icons are kept inline, avoiding hundreds of individual requests.
full=re.search(r'const spFullOriginal=\{.*?\};',office,re.S)
assert full
keep=set(m[0] for m in pattern.finditer(full[0]))
hero=re.search(r'<img alt="실버 팰리스 마을 전경" class="city" src="([^"]+)"',office)
assert hero; keep.add(hero[1])
# Keep a full character image inline only inside its own primary lookup, while
# splitting duplicate occurrences elsewhere where possible.
out=root/'assets';out.mkdir(exist_ok=True)
dimensions={}
asset_count=0
def webp_dims(raw):
    p=12
    while p+8<=len(raw):
        k=raw[p:p+4]; n=int.from_bytes(raw[p+4:p+8],'little'); b=raw[p+8:p+8+n]
        if k==b'VP8X' and len(b)>=10:return [1+int.from_bytes(b[4:7],'little'),1+int.from_bytes(b[7:10],'little')]
        if k==b'VP8L' and len(b)>=5 and b[0]==47:
            v=int.from_bytes(b[1:5],'little');return [1+(v&16383),1+((v>>14)&16383)]
        if k==b'VP8 ' and len(b)>=10 and b[3:6]==b'\x9d\x01\x2a':return [int.from_bytes(b[6:8],'little')&16383,int.from_bytes(b[8:10],'little')&16383]
        p+=8+n+(n%2)
    raise ValueError('WebP dimensions missing')
def replace(m):
    global asset_count
    uri=m[0]
    if len(uri)<=8192 or (m.start()>=full.start() and m.end()<=full.end()) or uri==hero[1]:
        return uri
    raw=base64.b64decode(m[1],validate=True)
    assert raw[:4]==b'RIFF' and raw[8:12]==b'WEBP'
    name=hashlib.sha256(raw).hexdigest()+'.webp'; path=out/name
    if not path.exists():path.write_bytes(raw)
    assert path.read_bytes()==raw
    dimensions[name]=webp_dims(raw);asset_count+=1
    return 'assets/'+name
result=pattern.sub(replace,office)
# Verify lossless extraction before modifying any image loading behavior.
assetpat=re.compile(r'assets/([0-9a-f]{64}\.webp)')
assert assetpat.sub(lambda m:'data:image/webp;base64,'+base64.b64encode((out/m[1]).read_bytes()).decode(),result)==office
def rep(old,new,expected=1):
    global result
    count=result.count(old)
    assert count==expected,(old[:80],count)
    result=result.replace(old,new)
# Native lazy loading for catalogue list images and static non-dashboard images.
# Existing detail images remain eager. No text, dimensions, or styles are altered here.
rep('<img src="${spGalleryCards[n]?.[0]||portraits[n][0]}"','<img loading="lazy" src="${spGalleryCards[n]?.[0]||portraits[n][0]}"')
rep('<img alt="${x.name}" src="${v3M[x.name].img}"','<img loading="lazy" alt="${x.name}" src="${v3M[x.name].img}"')
rep('<img class="matIcon" src="${matData[i][4]}"','<img class="matIcon" loading="lazy" src="${matData[i][4]}"')
rep("""<img alt="'+x[0]+'" src="'+x[6]+'" """.rstrip(),"""<img loading="lazy" alt="'+x[0]+'" src="'+x[6]+'" """.rstrip())
for alt in ['신데렐라 공식 일러스트','막이 내린 뒤 일러스트','숨겨진 책장 일러스트']:
    old='<img alt="'+alt+'" src="assets/'
    n=result.count(old)
    if n:rep(old,'<img loading="lazy" alt="'+alt+'" src="assets/',n)
# Motive detail renderer starts with the exact high-resolution art; reserve its
# aspect ratio before loading and reveal only after decoding. No thumbnail flash.
# Only motive images use this dimension map, avoiding a large global table.
key_pattern=re.compile(r'assets/([a-f0-9]{64}\.webp)')
artmatch=re.search(r'const art=(\{.*?\});',result,re.S)
assert artmatch
art=json.loads(artmatch[1])
artkeys={m[1] for v in art.values() for url in v.values() if isinstance(url,str) for m in key_pattern.finditer(url)}
artdims={k:dimensions[k] for k in sorted(artkeys)}
rep('const motiveDetailRoot=document.getElementById(\'mDetail\');',
    'const spMotiveImageDims='+json.dumps(artdims,separators=(',',':'))+';const motiveDetailRoot=document.getElementById(\'mDetail\');')
old="const show=k=>{im.src=pair[k];im.alt=name+' '+(k==='before'?'승급 전':'승급 후');"
new="""const show=k=>{const url=pair[k];const d=spMotiveImageDims[url.split('/').pop()];im.style.visibility='hidden';if(d){im.width=d[0];im.height=d[1];im.style.aspectRatio=d[0]+' / '+d[1];}im.src=url;const reveal=()=>{if(im.src===new URL(url,document.baseURI).href)im.style.visibility='visible';};if(im.complete&&im.naturalWidth)reveal();else im.decode().then(reveal,reveal);im.alt=name+' '+(k==='before'?'승급 전':'승급 후');"""
rep(old,new)
# Anticipate a hovered/focused/touched motive's primary original image, without
# fetching the entire gallery or changing ownership/filters.
rep('new MutationObserver(showOriginalMotive).observe(motiveDetailRoot,{childList:true});showOriginalMotive();',
    """new MutationObserver(showOriginalMotive).observe(motiveDetailRoot,{childList:true});showOriginalMotive();const preloaded=new Set();function prefetchMotive(e){const card=e.target.closest?.('#mGrid .charCard');const name=card?.querySelector('h3')?.textContent;const pair=art[name];const url=pair?.before||pair?.after;if(!url||preloaded.has(url)||!url.startsWith('assets/'))return;preloaded.add(url);const image=new Image();image.fetchPriority='low';image.src=url;}document.addEventListener('pointerover',prefetchMotive,{passive:true});document.addEventListener('focusin',prefetchMotive);document.addEventListener('pointerdown',prefetchMotive,{passive:true});""")
# Eliminate first paint with a small thumbnail until the existing observer selects the original.
rep('const controls=document.createElement(\'div\');controls.className=\'spMotiveInlineArt\';',
    'const controls=document.createElement(\'div\');controls.className=\'spMotiveInlineArt\';im.style.visibility=\'hidden\';')
# The original home iframe is retained byte-for-byte. Only the office iframe
# stops being an enormous srcdoc attribute and is loaded as a same-origin resource.
office_tag=re.search(r'<iframe hidden="" id="office" onload="officeLoaded\(\)" srcdoc="[^"]*" title="[^"]*"></iframe>',source,re.S)
assert office_tag
new_index=source[:office_tag.start()]+'<iframe hidden="" id="office" onload="officeLoaded()" title="탐정 사무소"></iframe><div id="spOfficeLoading" role="status" hidden>사무소 불러오는 중…</div>'+source[office_tag.end():]
oldscript=re.search(r'let officeReady=false,pendingOffice=null;.*?</script>',new_index,re.S)
assert oldscript
newcode="""let officeReady=false,pendingOffice=null,officeStarted=false,officeTimer=null;
function officeStatus(visible){const e=document.getElementById('spOfficeLoading');if(e)e.hidden=!visible;}
function startOffice(){if(officeStarted)return;officeStarted=true;officeStatus(true);const f=document.getElementById('office');f.src='office.html';officeTimer=setTimeout(()=>{if(!officeReady){const e=document.getElementById('spOfficeLoading');e.textContent='사무소 연결이 지연되고 있습니다. 메인 화면의 버튼을 눌러 다시 시도하세요.';officeStarted=false;}},20000);}
function officeLoaded(){const frame=document.getElementById('office');if(!officeStarted||!frame.contentDocument?.getElementById('navDash'))return;const fonts=frame.contentDocument?.fonts?.ready||Promise.resolve();Promise.resolve(fonts).catch(()=>{}).then(()=>{requestAnimationFrame(()=>{void frame.contentDocument?.documentElement.offsetWidth;requestAnimationFrame(()=>{officeReady=true;clearTimeout(officeTimer);officeStatus(false);if(pendingOffice){const args=pendingOffice;pendingOffice=null;showOffice(...args)}})})})}
function showOffice(v,save=true){if(v&&!officeReady){pendingOffice=[v,save];startOffice();return}pendingOffice=null;officeStatus(false);document.getElementById('home').hidden=v;const frame=document.getElementById('office');frame.hidden=!v;if(save){if(v)frame.contentDocument.getElementById('navDash').click();location.replace(v?'#office':'#home')}}"""
new_index=new_index[:oldscript.start()]+newcode+'</script>'+new_index[oldscript.end():]
new_index=new_index.replace('</style><script>function getOfficePage()', '#spOfficeLoading{position:fixed;z-index:5;bottom:20px;left:50%;transform:translateX(-50%);padding:10px 18px;background:#172335;color:#e8d9bb;border:1px solid #a58b58;border-radius:7px;text-align:center;font:14px system-ui,sans-serif;max-width:90%;box-sizing:border-box}#spOfficeLoading[hidden]{display:none}</style><script>function getOfficePage()',1)
assert len(new_index.encode())<160000
# The office file is intended to be opened through the existing home shell.
result=result.replace('<meta charset="utf-8"/>','<meta charset="utf-8"/>',1)
(root/'index.html').write_text(new_index,encoding='utf-8')
(root/'office.html').write_text(result,encoding='utf-8')
(root/'_headers').write_text('/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n',encoding='utf-8')
assert len(result.encode())<20*1024*1024
print(json.dumps({'original_bytes':len(source.encode()),'home_bytes':len(new_index.encode()),'office_bytes':len(result.encode()),'external_references':asset_count,'unique_assets':len(dimensions),'asset_bytes':sum(p.stat().st_size for p in out.glob('*.webp')),'image_bytes_verified':True}))

