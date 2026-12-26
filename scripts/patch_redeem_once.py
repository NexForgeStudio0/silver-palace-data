from pathlib import Path
import html
import re
import sys

p=Path(sys.argv[1] if len(sys.argv)>1 else 'index.html')
b=p.read_bytes()
def patch(old,new):
    global b
    x=html.escape(old,quote=True).encode()
    y=html.escape(new,quote=True).encode()
    if b.count(x)!=1: raise ValueError('Unexpected previous HTML: '+old[:100])
    b=b.replace(x,y,1)

patch('쿠폰 보상 및 사용 기간을 확인하세요. 한국 시간 기준 · 정보 확인 2026.12.24',
      '쿠폰 보상 및 사용 기간 · 한국 시간 기준')
patch('자동 갱신이 아닌 수동 확인 목록입니다.',
      '매시간 공식 공지와 외부 DB를 확인합니다. 접속 시 및 30분마다 업데이트하며, 확인되지 않은 정보와 만료 보고는 구분합니다.')
patch('<a href="https://tooltip.gg/silver-palace/codes/" target="_blank" rel="noopener noreferrer">Tooltip.gg ↗</a> · <a href="https://silverpalace.life/ko/codes/"',
      '<a href="https://tooltip.gg/ko/silver-palace/codes/" target="_blank" rel="noopener noreferrer">Tooltip.gg ↗</a> · <a href="https://gachaowl.com/games/silver-palace/codes/" target="_blank" rel="noopener noreferrer">GachaOwl ↗</a> · <a href="https://silverpalace.life/ko/codes/"')

patch('function rewardCards(end,n){const rows=end?[["리액터 결정","1,600"],["기타 육성 재료",""]]:[["온스","20,000"],["<만물 연구> 확장편",n],["재연의 도금 책갈피",n]];',
      '''function rewardCards(c){const n=c[1];const rows=Array.isArray(c[4])?c[4].map(([name,qty])=>[name.replace(/〈만물 연구〉/g,"<만물 연구>"),qty.toLocaleString("ko-KR")]):c[0]==="SILVERPALACE1214"?[["리액터 결정","1,600"],["기타 육성 재료",""]]:n?[["온스","20,000"],["<만물 연구> 확장편",n],["재연의 도금 책갈피",n]]:[];if(!rows.length)return '<p class="muted">보상 정보 확인 중</p>';''')
patch('const expired=c=>!!c[3]&&Date.now()>=Date.parse(c[3]);',
      '''const expired=c=>!!c[3]&&Date.now()>=Date.parse(c[3]);const unavailable=c=>expired(c)||c[5]==='reported_expired';const deadline=c=>c[3]?'종료 시각: '+new Date(c[3]).toLocaleString('ko-KR',{timeZone:'Asia/Seoul',hour12:false})+' (KST)':'사용 기간: 종료일 미발표';const codeState=c=>expired(c)?'기간 종료':c[5]==='reported_expired'?'만료 보고':c[5]==='uncertain'?'사용 여부 확인 필요':c[5]==='official'?'공식 공지 확인':'사용 가능 보고';const sourceLinks=c=>Array.isArray(c[6])?c[6].map(u=>'<a href="'+u+'" target="_blank" rel="noopener noreferrer">'+(u.includes('tooltip.gg')?'Tooltip.gg':u.includes('gachaowl.com')?'GachaOwl':'공식 공지')+' ↗</a>').join(' · '):'';''')
patch('active:codes.filter(c=>!expired(c)&&!used.includes(c[0])).length,done:codes.filter(c=>used.includes(c[0])).length,expired:codes.filter(expired).length',
      'active:codes.filter(c=>!unavailable(c)&&!used.includes(c[0])).length,done:codes.filter(c=>used.includes(c[0])).length,expired:codes.filter(unavailable).length')
patch("expired:'기간 종료',all:'전체'", "expired:'기간 종료·만료 보고',all:'전체'")
patch('done=used.includes(code),end=expired(c);if(!(tab===\'all\'||tab===\'active\'&&!done&&!end||tab===\'done\'&&done||tab===\'expired\'&&end))',
      'done=used.includes(code),end=expired(c),closed=unavailable(c);if(!(tab===\'all\'||tab===\'active\'&&!done&&!closed||tab===\'done\'&&done||tab===\'expired\'&&closed))')
patch("${end?'2026.12.14 12:00 ~ 2026.12.22 00:59 (KST)':'사용 기간: 종료일 미발표'}","${deadline(c)}")
patch("${end?'rdExpired':''}","${closed?'rdExpired':''}")
patch("${done?'사용 완료':end?'기간 종료':'사용 가능 보고'}","${done?'사용 완료':codeState(c)}")
patch('${rewardCards(end,n)}<small>${note} · 기존 수집 정보, 실제 보상 확인 필요</small>',
      '${rewardCards(c)}<small>${note}</small>${sourceLinks(c)?\'<p>출처: \'+sourceLinks(c)+\'</p>\':\'\'}')
# Preserve backward compatibility with the original four-column public feed.
old=r"""const validCode=x=>Array.isArray(x)&&x.length===4&&/^[A-Za-z0-9_-]{1,64}$/.test(x[0])&&Number.isInteger(x[1])&&x[1]>=0&&x[1]<=100&&safeText(x[2])&&(x[3]===''||typeof x[3]==='string'&&/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(Z|[+-]\d{2}:\d{2})$/.test(x[3])&&Number.isFinite(Date.parse(x[3])));"""
new=old.replace('x.length===4',"[4,7].includes(x.length)&&typeof x[0]==='string'").removesuffix(';')+r"""&&(x.length===4||Array.isArray(x[4])&&x[4].length<=30&&x[4].every(r=>Array.isArray(r)&&r.length===2&&safeText(r[0])&&r[0].length>0&&r[0].length<200&&Number.isSafeInteger(r[1])&&r[1]>0&&r[1]<=1e12)&&['reported','uncertain','reported_expired','official'].includes(x[5])&&Array.isArray(x[6])&&x[6].length>0&&x[6].length<=4&&x[6].every(u=>typeof u==='string'&&(u==='https://tooltip.gg/ko/silver-palace/codes/'||u==='https://gachaowl.com/games/silver-palace/codes/'||/^https:\/\/silverpalace\.elementagames\.com\/(ko-kr|en-us)\/newsDetail\?id=\d+$/.test(u))));"""
patch(old,new)
patch('merge(R.data,d.codes||[],x=>x[0]);','''merge(R.data,d.codes||[],x=>x[0].toUpperCase());if(d.codes?.length){const order=new Map(d.codes.map((x,i)=>[x[0].toUpperCase(),i]));R.data.sort((a,b)=>(order.get(a[0].toUpperCase())??1000)-(order.get(b[0].toUpperCase())??1000))}''')
patch('기본 피드는 GitHub에서 매시간 공식 소식을 확인해 갱신합니다.',
      '기본 피드는 GitHub에서 매시간 공식 소식과 리딤코드를 확인해 갱신합니다.')
p.write_bytes(b)
