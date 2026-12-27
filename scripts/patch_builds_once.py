from pathlib import Path
import html,json,sys
path=Path(sys.argv[1])
data=json.loads(Path(sys.argv[2]).read_text())
assert len(data)==20
assert all(len(v['gear'])==len(v['epiphany'])==2 and len(v['slots'])==4 and v['engraving'] for v in data.values())
s=path.read_text()
def replace(old,new):
 global s
 a=html.escape(old,quote=True); b=html.escape(new,quote=True)
 assert s.count(a)==1, (old[:100],s.count(a))
 s=s.replace(a,b,1)
code="""const spVerifiedBuilds=__DATA__;
const spBuildStyle=document.createElement('style');
spBuildStyle.id='sp-character-build-style';
spBuildStyle.textContent=`
#growthContent .spBuild{display:grid;gap:18px;margin:18px 0 4px;color:#e8d9bb}
#growthContent .spBuild h3{margin:0 0 9px;color:#d6bc88;font-size:16px}
#growthContent .spBuild h4{font-size:14px;color:#c4ac7b;margin:0 0 8px}
#growthContent .spBuildGrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px}
#growthContent .spBuildCard{border:1px solid #58617a;background:#172335;border-radius:7px;padding:12px;display:grid;gap:5px;min-width:0;align-content:start}
#growthContent .spBuildCard strong{color:#ead6ae;line-height:1.4;overflow-wrap:anywhere}
#growthContent .spBuildCard small{color:#aebbd0;line-height:1.45;overflow-wrap:anywhere}
#growthContent .spBuildCard .spBuildRank{color:#cfb581;font-size:11px}
#growthContent .spBuildCard:first-child{border-color:#a58b58}
#growthContent .spBuildTags{display:flex;flex-wrap:wrap;gap:7px}
#growthContent .spBuildTag{display:inline-flex;align-items:center;gap:5px;border:1px solid #58617a;background:#1b2b40;border-radius:5px;padding:6px 9px;font-size:12px;line-height:1.4}
#growthContent .spBuildTag b{color:#d4b77e;font-size:10px;font-weight:600}
#growthContent .spBuildTag[data-priority=우선]{border-color:#a58b58}
#growthContent .spBuildSlots{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px;margin-top:8px}
#growthContent .spBuildSlots div{display:grid;gap:2px;border-bottom:1px solid #45516a;padding:7px 4px;min-width:0}
#growthContent .spBuildSlots small{color:#aebbd0;font-size:11px}
#growthContent .spBuildSlots span{font-size:13px;overflow-wrap:anywhere}
#growthContent .spBuildNote{font-size:12px;color:#aebbd0;margin:0;line-height:1.5}
#growthContent .spBuildSource{display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;font-size:12px;color:#aebbd0;border-top:1px solid #45516a;padding-top:10px}
#growthContent .spBuildSource a{color:#d6bc88;text-decoration:underline}
@media(max-width:520px){#growthContent .spBuildGrid{grid-template-columns:minmax(0,1fr)}#growthContent .spBuildCard{padding:10px}#growthContent .spBuild{gap:15px}}
`;
document.head.append(spBuildStyle);
function spBuildDetails(n){
 const v=spVerifiedBuilds[n];
 if(!v)return '';
 const card=(x,i,gear)=>`<article class="spBuildCard"><small class="spBuildRank">${i?'대체':'추천'}</small><strong>${esc(x.name)}${gear?' · 4세트':''}</strong>${gear?`<small>${esc(x.effect)}</small>`:''}${x.area?`<small>획득: ${esc(x.area)}</small>`:''}</article>`;
 const tags=(a)=>a.map(x=>`<span class="spBuildTag" data-priority="${esc(x.priority||'')}">${x.priority?`<b>${esc(x.priority)}</b>`:''}${esc(x.stat||x)}</span>`).join('');
 return `<div class="spBuild" data-character="${esc(n)}">
 <section><h3>추천 깨달음</h3><div class="spBuildGrid">${v.epiphany.map((x,i)=>card(x,i,false)).join('')}</div></section>
 <section><h3>추천 각인</h3><div class="spBuildTags">${tags(v.engraving)}</div>${v.engravingNote?`<p class="spBuildNote">${esc(v.engravingNote)}</p>`:''}</section>
 <section><h3>추천 장비</h3><div class="spBuildGrid">${v.gear.map((x,i)=>card(x,i,true)).join('')}</div></section>
 <section><h4>우선 능력치</h4><div class="spBuildTags">${tags(v.priority)}</div><h4 style="margin-top:14px">추천 세트 5성 장비의 추가 능력치</h4><div class="spBuildSlots">${v.slots.map(x=>`<div><small>${esc(x[0])}</small><span>${esc(x[1])}</span></div>`).join('')}</div></section>
 <div class="spBuildSource"><span>팬 공략 참고 · 2026.12.27 확인</span><a href="${esc(v.source)}" target="_blank" rel="noopener noreferrer">캐릭터별 공략 출처</a>${v.engravingSource?`<a href="${esc(v.engravingSource)}" target="_blank" rel="noopener noreferrer">능력치 참고 출처</a>`:''}</div></div>`;
}
""".replace('__DATA__',json.dumps(data,ensure_ascii=False,separators=(',',':')))
replace('const old=showGrowth;showGrowth=function(tab)',code+'\nconst old=showGrowth;showGrowth=function(tab)')
replace("out.insertAdjacentHTML('beforeend',link(c.recurl))}else if(tab==='info')","out.insertAdjacentHTML('beforeend',link(c.recurl)+spBuildDetails(n))}else if(tab==='info')")
replace("b.textContent='추천 동기';b.onclick","b.textContent='추천 세팅';b.onclick")
path.write_text(s)
print('Patched 20 character recommendations:',path)

