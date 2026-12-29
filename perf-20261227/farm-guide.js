(()=>{
'use strict';
let DATA=[{"group":"일상 준비","cost":30,"rows":[["레벨별 보상","ILv. 10","IILv. 20","IIILv. 30","IVLv. 40","VLv. 50","VILv. 60"],["<만물 연구> 숙련편","–","–","수량 변동","수량 변동","수량 변동","수량 변동"],["<만물 연구> 확장편","–","수량 변동","수량 변동","–","수량 변동","수량 변동"],["<만물 연구> 진화편","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["<만물 연구> 입문편","수량 변동","수량 변동","–","–","–","–"],["온스","1,600","2,300","3,000","3,800","4,500","5,000"],["명성","150","150","150","150","150","150"],["적 레벨","5","29","35","41","53","61"]],"name":"실전 훈련"},{"group":"일상 준비","cost":30,"rows":[["레벨별 보상","ILv. 10","IILv. 20","IIILv. 30","IVLv. 40","VLv. 50","VILv. 60"],["근원의 수정 책갈피","–","–","수량 변동","수량 변동","수량 변동","수량 변동"],["재연의 도금 책갈피","–","수량 변동","수량 변동","–","수량 변동","수량 변동"],["기교의 블루스틸 책갈피","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["음모의 종이 책갈피","수량 변동","수량 변동","–","–","–","–"],["온스","1,600","2,300","3,000","3,800","4,500","5,000"],["명성","150","150","150","150","150","150"],["적 레벨","5","29","35","41","53","61"]],"name":"동기 분석"},{"group":"일상 준비","cost":30,"rows":[["레벨별 보상","ILv. 10","IILv. 20","IIILv. 30","IVLv. 40","VLv. 50","VILv. 60"],["온스","33,000","46,500","61,500","76,500","90,000","100,000"],["명성","150","150","150","150","150","150"],["적 레벨","5","29","35","41","53","61"]],"name":"자금 조달"},{"group":"잠재 능력 탐색","cost":30,"rows":[["레벨별 보상","ILv. 20","IILv. 30","IIILv. 40","IVLv. 50","VLv. 60","VILv. 70"],["정제 고온 원액","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["온스","1,600","2,300","3,000","3,800","4,500","5,000"],["명성","150","150","150","150","150","150"],["적 레벨","10","32","39","45","57","66"]],"name":"연소 실험"},{"group":"잠재 능력 탐색","cost":30,"rows":[["레벨별 보상","ILv. 20","IILv. 30","IIILv. 40","IVLv. 50","VLv. 60","VILv. 70"],["정제 응축 원액","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["온스","1,600","2,300","3,000","3,800","4,500","5,000"],["명성","150","150","150","150","150","150"],["적 레벨","10","32","39","45","57","66"]],"name":"응결 실험"},{"group":"잠재 능력 탐색","cost":30,"rows":[["레벨별 보상","ILv. 20","IILv. 30","IIILv. 40","IVLv. 50","VLv. 60","VILv. 70"],["정제 전도 원액","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["온스","1,600","2,300","3,000","3,800","4,500","5,000"],["명성","150","150","150","150","150","150"],["적 레벨","10","32","39","45","57","66"]],"name":"전격 실험"},{"group":"잠재 능력 탐색","cost":30,"rows":[["레벨별 보상","ILv. 20","IILv. 30","IIILv. 40","IVLv. 50","VLv. 60","VILv. 70"],["정제 암질 원액","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["온스","1,600","2,300","3,000","3,800","4,500","5,000"],["명성","150","150","150","150","150","150"],["적 레벨","10","32","39","45","57","66"]],"name":"중력 실험"},{"group":"잠재 능력 탐색","cost":30,"rows":[["레벨별 보상","ILv. 20","IILv. 30","IIILv. 40","IVLv. 50","VLv. 60","VILv. 70"],["정제 붕괴 원액","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["온스","1,600","2,300","3,000","3,800","4,500","5,000"],["명성","150","150","150","150","150","150"],["적 레벨","10","32","39","45","57","66"]],"name":"방사 실험"},{"group":"잠재 능력 탐색","cost":30,"rows":[["레벨별 보상","ILv. 20","IILv. 30","IIILv. 40","IVLv. 50","VLv. 60","VILv. 70"],["정제 순질 원액","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["온스","1,600","2,300","3,000","3,800","4,500","5,000"],["명성","150","150","150","150","150","150"],["적 레벨","10","32","39","45","57","66"]],"name":"정화 실험"},{"group":"잠재 능력 탐색","cost":30,"rows":[["레벨별 보상","ILv. 20","IILv. 30","IIILv. 40","IVLv. 50","VLv. 60","VILv. 70"],["정제 부식 원액","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["온스","1,600","2,300","3,000","3,800","4,500","5,000"],["명성","150","150","150","150","150","150"],["적 레벨","10","32","39","45","57","66"]],"name":"부식 실험"},{"group":"장비 재정비","cost":30,"rows":[["레벨별 보상","ILv. 20","IILv. 40","IIILv. 60","IVLv. 70","VLv. 80","VILv. 80"],["불꽃과 재","Lv. 20","Lv. 40","Lv. 60","Lv. 70","Lv. 70","Lv. 70"],["도시의 나사","Lv. 20","Lv. 40","Lv. 60","Lv. 70","Lv. 70","Lv. 70"],["온스","500","500","500","500","500","500"],["명성","150","150","150","150","150","150"],["적 레벨","32","39","45","57","66","80"]],"name":"늑대왕의 사냥"},{"group":"장비 재정비","cost":30,"rows":[["레벨별 보상","ILv. 20","IILv. 40","IIILv. 60","IVLv. 70","VLv. 80","VILv. 80"],["안녕, 다이아 잭","Lv. 20","Lv. 40","Lv. 60","Lv. 70","Lv. 70","Lv. 70"],["사냥과 사냥감","Lv. 20","Lv. 40","Lv. 60","Lv. 70","Lv. 70","Lv. 70"],["온스","500","500","500","500","500","500"],["명성","150","150","150","150","150","150"],["적 레벨","32","39","45","57","66","80"]],"name":"감독관의 통제"},{"group":"장비 재정비","cost":30,"rows":[["레벨별 보상","ILv. 20","IILv. 40","IIILv. 60","IVLv. 70","VLv. 80","VILv. 80"],["봉사와 보호","Lv. 20","Lv. 40","Lv. 60","Lv. 70","Lv. 70","Lv. 70"],["엘리트주의","Lv. 20","Lv. 40","Lv. 60","Lv. 70","Lv. 70","Lv. 70"],["온스","500","500","500","500","500","500"],["명성","150","150","150","150","150","150"],["적 레벨","32","39","45","57","66","80"]],"name":"불량아들의 소동"},{"group":"장비 재정비","cost":30,"rows":[["레벨별 보상","ILv. 20","IILv. 40","IIILv. 60","IVLv. 70","VLv. 80","VILv. 80"],["왕권신수설","Lv. 20","Lv. 40","Lv. 60","Lv. 70","Lv. 70","Lv. 70"],["생명 시뮬라크르","Lv. 20","Lv. 40","Lv. 60","Lv. 70","Lv. 70","Lv. 70"],["온스","500","500","500","500","500","500"],["명성","150","150","150","150","150","150"],["적 레벨","32","39","45","57","66","80"]],"name":"볼더의 맹공"},{"group":"장비 재정비","cost":30,"rows":[["레벨별 보상","ILv. 20","IILv. 40","IIILv. 60","IVLv. 70","VLv. 80","VILv. 80"],["거리의 진흙 연맹","Lv. 20","Lv. 40","Lv. 60","Lv. 70","Lv. 70","Lv. 70"],["시종의 규범","Lv. 20","Lv. 40","Lv. 60","Lv. 70","Lv. 70","Lv. 70"],["온스","500","500","500","500","500","500"],["명성","150","150","150","150","150","150"],["적 레벨","32","39","45","57","66","80"]],"name":"이국의 도전"},{"group":"장비 재정비","cost":30,"rows":[["레벨별 보상","ILv. 20","IILv. 40","IIILv. 60","IVLv. 70","VLv. 80","VILv. 80"],["실버 스트림 이전의 빛","Lv. 20","Lv. 40","Lv. 60","Lv. 70","Lv. 70","Lv. 70"],["의사의 선서","Lv. 20","Lv. 40","Lv. 60","Lv. 70","Lv. 70","Lv. 70"],["온스","500","500","500","500","500","500"],["명성","150","150","150","150","150","150"],["적 레벨","32","39","45","57","66","80"]],"name":"기사의 결투"},{"group":"장비 재정비","cost":30,"rows":[["레벨별 보상","ILv. 20","IILv. 40","IIILv. 60","IVLv. 70","VLv. 80","VILv. 80"],["백년의 지식","Lv. 20","Lv. 40","Lv. 60","Lv. 70","Lv. 70","Lv. 70"],["영혼의 속삭임","Lv. 20","Lv. 40","Lv. 60","Lv. 70","Lv. 70","Lv. 70"],["온스","500","500","500","500","500","500"],["명성","150","150","150","150","150","150"],["적 레벨","32","39","45","57","66","80"]],"name":"질주하는 등불"},{"group":"장비 재정비","cost":30,"rows":[["레벨별 보상","ILv. 20","IILv. 40","IIILv. 60","IVLv. 70","VLv. 80","VILv. 80"],["꽃들과 운명","Lv. 20","Lv. 40","Lv. 60","Lv. 70","Lv. 70","Lv. 70"],["타고난 은수저","Lv. 20","Lv. 40","Lv. 60","Lv. 70","Lv. 70","Lv. 70"],["온스","500","500","500","500","500","500"],["명성","150","150","150","150","150","150"],["적 레벨","32","39","45","57","66","80"]],"name":"도주범의 계략"},{"group":"수법 축적","cost":30,"rows":[["레벨별 보상","ILv. 10","IILv. 20","IIILv. 30","IVLv. 40","VLv. 50","VILv. 60"],["히어로의 계승","–","–","–","–","수량 변동","수량 변동"],["히어로의 챌린지","–","–","수량 변동","수량 변동","수량 변동","수량 변동"],["히어로의 깨달음","–","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["히어로의 본능","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["온스","1,600","2,300","3,000","3,800","4,500","5,000"],["명성","150","150","150","150","150","150"],["적 레벨","10","32","39","45","57","66"]],"name":"히어로의 길"},{"group":"수법 축적","cost":30,"rows":[["레벨별 보상","ILv. 10","IILv. 20","IIILv. 30","IVLv. 40","VLv. 50","VILv. 60"],["가디언의 계승","–","–","–","–","수량 변동","수량 변동"],["가디언의 챌린지","–","–","수량 변동","수량 변동","수량 변동","수량 변동"],["가디언의 깨달음","–","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["가디언의 본능","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["온스","1,600","2,300","3,000","3,800","4,500","5,000"],["명성","150","150","150","150","150","150"],["적 레벨","10","32","39","45","57","66"]],"name":"가디언의 강인함"},{"group":"수법 축적","cost":30,"rows":[["레벨별 보상","ILv. 10","IILv. 20","IIILv. 30","IVLv. 40","VLv. 50","VILv. 60"],["아웃로의 계승","–","–","–","–","수량 변동","수량 변동"],["아웃로의 챌린지","–","–","수량 변동","수량 변동","수량 변동","수량 변동"],["아웃로의 깨달음","–","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["아웃로의 본능","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["온스","1,600","2,300","3,000","3,800","4,500","5,000"],["명성","150","150","150","150","150","150"],["적 레벨","10","32","39","45","57","66"]],"name":"아웃로의 집념"},{"group":"수법 축적","cost":30,"rows":[["레벨별 보상","ILv. 10","IILv. 20","IIILv. 30","IVLv. 40","VLv. 50","VILv. 60"],["빅팀의 계승","–","–","–","–","수량 변동","수량 변동"],["빅팀의 챌린지","–","–","수량 변동","수량 변동","수량 변동","수량 변동"],["빅팀의 깨달음","–","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["빅팀의 본능","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["온스","1,600","2,300","3,000","3,800","4,500","5,000"],["명성","150","150","150","150","150","150"],["적 레벨","10","32","39","45","57","66"]],"name":"빅팀의 계시"},{"group":"수법 축적","cost":30,"rows":[["레벨별 보상","ILv. 10","IILv. 20","IIILv. 30","IVLv. 40","VLv. 50","VILv. 60"],["세이비어의 계승","–","–","–","–","수량 변동","수량 변동"],["세이비어의 챌린지","–","–","수량 변동","수량 변동","수량 변동","수량 변동"],["세이비어의 깨달음","–","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["세이비어의 본능","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["온스","1,600","2,300","3,000","3,800","4,500","5,000"],["명성","150","150","150","150","150","150"],["적 레벨","10","32","39","45","57","66"]],"name":"세이비어의 손길"},{"group":"수법 축적","cost":30,"rows":[["레벨별 보상","ILv. 10","IILv. 20","IIILv. 30","IVLv. 40","VLv. 50","VILv. 60"],["윗니스의 계승","–","–","–","–","수량 변동","수량 변동"],["윗니스의 챌린지","–","–","수량 변동","수량 변동","수량 변동","수량 변동"],["윗니스의 깨달음","–","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["윗니스의 본능","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["온스","1,600","2,300","3,000","3,800","4,500","5,000"],["명성","150","150","150","150","150","150"],["적 레벨","10","32","39","45","57","66"]],"name":"윗니스의 심판"},{"group":"사건 회고","cost":60,"rows":[["레벨별 보상","ILv. 20","IILv. 30","IIILv. 40","IVLv. 50","VLv. 60","VILv. 70"],["병 속의 호문쿨루스 배아","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["<만물 연구> 확장편","–","–","수량 변동","수량 변동","수량 변동","수량 변동"],["재연의 도금 책갈피","–","–","수량 변동","수량 변동","수량 변동","수량 변동"],["<만물 연구> 진화편","수량 변동","수량 변동","–","–","–","–"],["기교의 블루스틸 책갈피","수량 변동","수량 변동","–","–","–","–"],["온스","8,750","11,500","14,500","16,800","18,750","20,000"],["명성","300","300","300","300","300","300"],["적 레벨","32","42","49","62","70","80"]],"name":"영원과 찰나","limit":"제한: 주 3회 · 한도 공유 대상 이별과 소각"},{"group":"사건 회고","cost":60,"rows":[["레벨별 보상","ILv. 20","IILv. 30","IIILv. 40","IVLv. 50","VLv. 60","VILv. 70"],["불멸의 담금질 체인소드","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동","수량 변동"],["<만물 연구> 확장편","–","–","수량 변동","수량 변동","수량 변동","수량 변동"],["재연의 도금 책갈피","–","–","수량 변동","수량 변동","수량 변동","수량 변동"],["<만물 연구> 진화편","수량 변동","수량 변동","–","–","–","–"],["기교의 블루스틸 책갈피","수량 변동","수량 변동","–","–","–","–"],["온스","8,750","11,500","14,500","16,800","18,750","20,000"],["명성","300","300","300","300","300","300"],["적 레벨","32","42","49","62","70","80"]],"name":"이별과 소각","limit":"제한: 주 3회 · 한도 공유 대상 영원과 찰나"}];
const host=document.getElementById('spFarm');
if(!host||host.dataset.ready==='true')return;
const $=id=>document.getElementById(id);
const groups=['일상 준비','잠재 능력 탐색','수법 축적','장비 재정비','사건 회고'];
const stages=['I','II','III','IV','V','VI'];
// Curated locations verified against Tooltip.gg's Korean challenge and map pages.
// Kept separate from automatically refreshed challenge rewards so a partial DB update cannot erase them.
const EQUIPMENT_LOCATIONS={
 '늑대왕의 사냥':['펠릭스구','20401'],
 '감독관의 통제':['초소구','20402'],
 '불량아들의 소동':['교회 남쪽 구역','20403'],
 '볼더의 맹공':['금융구','20404'],
 '이국의 도전':['메도우구','20405'],
 '기사의 결투':['교회 북쪽 구역','20406'],
 '질주하는 등불':['브릿지헤드구','20407'],
 '도주범의 계략':['교회 북쪽 구역','20408']
};
const HOTEL_SOURCE='https://spcompanion.com/ko/guides/how-to-get-epiphanies/';
const HOTEL_REGION='리버사이드구 · 모르그 거리';
const HOTEL_GROUPS=[
 {name:'찬란한 세월',stage:'IV–VI',books:['모르그 거리 참사','무인도 생존기','아첨과 진심','신데렐라','빨간 구두','은 속의 검','마지막 잎새']},
 {name:'속삭임과 비화',stage:'III–V',books:['안녕, 기사의 시대','죽은 자의 귀환','메도우구의 이발사','일어나 보니 벌레','소년의 번뇌','비열한 자의 왕관','다이아몬드 목걸이']},
 {name:'모던 에이지',stage:'III–V',books:['쇠락한 저택의 몰락','성기사의 노래','마견의 저주','죽음이 우리를 갈라놓을 때까지','벼락의 일격','말단 관리의 죽음','사랑하는 이를 죽여라']},
 {name:'단계별 계획 보상',books:['성난 바다의 흰 그림자','되살아난 괴물','통행의 대가','신부와 빵 도둑'],notes:['1단계 1★ · 3단계 2★','2단계 1★ · 4단계 2★','5단계 2★','6단계 2★']},
 {name:'획득처 미확인',books:['암굴왕의 복수','피맺힌 원한','인간 비극','죽음을 부르는 어깨'],notes:['검증 중','검증 중','검증 중','검증 중']}
];
const mk=(tag,cls,txt)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e};
const itemMap=new Map((typeof V3ALL!=='undefined'&&Array.isArray(V3ALL[0])?V3ALL[0]:[]).map(x=>[x[0],x]));
const normalize=s=>String(s??'').normalize('NFKC').toLowerCase().replace(/[\s<>〈〉《》]/g,'');
const findItem=name=>itemMap.get(name)||itemMap.get(name.replace(/</g,'〈').replace(/>/g,'〉'));
function row(name,value){
 const x=findItem(name),key=x?.[0]||name,can=!!window.spHasMaterial?.(key);
 const e=mk(can?'button':'div','spFarmReward');if(can){e.type='button';e.onclick=()=>{$('navMaterials').click();window.spOpenMaterialName(key)}}
 if(x?.[3]){const img=mk('img');img.alt='';img.width=36;img.height=36;img.loading='lazy';img.decoding='async';img.src=x[3];e.append(img)}
 e.append(mk('span','spFarmRewardName',name),mk('b','',value==='수량 변동'?'수량 변동':value));
 return e
}
const css=mk('style');css.textContent=`
#spFarm{box-sizing:border-box;width:100%;min-width:0;max-width:none;margin:0;color:#e8d9bb;overflow-wrap:anywhere}
#spFarm[hidden]{display:none!important}
#spFarm *{box-sizing:border-box}
#spFarm .spFarmTop{display:grid;gap:12px;margin:14px 0}
#spFarm .spFarmFilters,#spFarm .spFarmControls{display:flex;gap:7px;flex-wrap:wrap;align-items:center}
#spFarm .spFarmFilters button,#spFarm .spFarmControls button{font:inherit;font-size:13px;border:1px solid #536079;background:#202d43;color:#e8d9bb;padding:8px 11px;border-radius:6px;cursor:pointer}
#spFarm .spFarmFilters button[aria-pressed=true]{background:#c4ac7b;color:#121c30;border-color:#c4ac7b}
#spFarm input,#spFarm select{background:#172538;color:#e8d9bb;border:1px solid #56627a;padding:10px;border-radius:6px;max-width:100%;font:inherit}
#spFarm input{flex:1;min-width:130px;min-height:42px}
#spFarm .spFarmGroup{border:1px solid #62573e;background:#202d43;border-radius:9px;margin:0 0 10px;overflow:hidden}
#spFarm summary{cursor:pointer;list-style:none;min-height:44px;display:flex;align-items:center;gap:9px;padding:11px 13px}
#spFarm summary::-webkit-details-marker{display:none}
#spFarm summary::before{content:'›';font-size:20px;color:#c4ac7b;flex:none;transition:transform .14s}
#spFarm details[open]>summary::before{transform:rotate(90deg)}
#spFarm summary:focus-visible,#spFarm button:focus-visible{outline:2px solid #e1c58b;outline-offset:-2px}
#spFarm .spFarmGroup>summary{font-weight:700;color:#ead9b6}
#spFarm .spFarmCount{margin-left:auto;font-size:12px;color:#c6b48d;font-weight:400;white-space:nowrap}
#spFarm .spFarmGrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:8px;padding:0 10px 10px}
#spFarm .spFarmCard{border:1px solid #4c5b72;border-radius:7px;background:#182538;min-width:0}
#spFarm .spFarmCard>summary{align-items:center}
#spFarm .spFarmTitle{display:flex;flex-direction:column;min-width:0;gap:4px;flex:1}
#spFarm .spFarmTitle strong{font-size:15px;color:#ead9b6}
#spFarm .spFarmTitle small{font-size:11px;color:#bac5d5;line-height:1.4}
#spFarm .spFarmCost{font-size:12px;color:#dec284;white-space:nowrap}
#spFarm .spFarmRewards{display:grid;gap:5px;padding:0 9px 10px}
#spFarm .spFarmReward{display:flex;align-items:center;gap:8px;min-width:0;text-align:left;width:100%;min-height:42px;padding:6px 8px;border:1px solid #48566c;background:#24334a;color:#e8d9bb;border-radius:5px;font:inherit}
#spFarm button.spFarmReward{cursor:pointer}
#spFarm button.spFarmReward:hover{border-color:#c4ac7b}
#spFarm .spFarmReward img{width:36px;height:36px;object-fit:contain;flex:none;margin:0}
#spFarm .spFarmRewardName{flex:1;min-width:0;font-size:13px;overflow-wrap:anywhere}
#spFarm .spFarmReward b{font-size:12px;color:#dec284;flex:none;white-space:nowrap}
#spFarm .spFarmNote{font-size:12px;color:#b5c1d2;line-height:1.6}
#spFarm .spFarmSource{font-size:12px;color:#d8bd87;text-decoration:underline}
#spFarm .spFarmLocation{display:grid;gap:5px;border:1px solid #62573e;border-radius:6px;background:#202d43;padding:10px;font-size:12px;line-height:1.5;color:#ead9b6}
#spFarm .spFarmMap{display:inline-block;justify-self:start;color:#e6cd97;text-decoration:underline;padding:5px 0;font-weight:700}
#spFarm .spFarmLocation p,#spFarm .spFarmHotelBody p{margin:0}
#spFarm .spFarmHotel{border:1px solid #62573e;background:#202d43;border-radius:9px;margin:0 0 10px;overflow:hidden}
#spFarm .spFarmHotel>summary{font-weight:700;color:#ead9b6}
#spFarm .spFarmHotelBody{display:grid;gap:9px;padding:0 10px 10px}
#spFarm .spFarmHotelGroup{border:1px solid #4c5b72;border-radius:7px;background:#182538;min-width:0}
#spFarm .spFarmBooks{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));gap:5px;padding:0 9px 9px}
#spFarm .spFarmBook{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:8px;border:1px solid #48566c;background:#24334a;color:#e8d9bb;border-radius:5px;font-size:13px;min-width:0}
#spFarm .spFarmBook small{max-width:50%;flex:0 1 auto;text-align:right;font-size:11px;color:#dec284}
#spFarm .spFarmHotel a:focus-visible,#spFarm .spFarmMap:focus-visible{outline:2px solid #e1c58b}

@media(max-width:800px){#spFarm .spFarmGrid{grid-template-columns:minmax(0,1fr)}#spFarm summary{padding:10px}#spFarm .spFarmFilters button{padding:7px 9px}}
`;document.head.append(css);
const heading=mk('header'),head=mk('div');head.append(mk('h2','','파밍 안내'));heading.append(head);
const top=mk('div','spFarmTop'),filters=mk('div','spFarmFilters'),controls=mk('div','spFarmControls'),search=mk('input'),level=mk('select'),clear=mk('button','','초기화'),summary=mk('small','spFarmNote'),list=mk('div');
search.type='search';search.placeholder='챌린지, 장비, 깨달음, 재료, 지역 검색';search.setAttribute('aria-label','파밍 검색');
level.setAttribute('aria-label','난이도');stages.forEach((s,i)=>{const o=mk('option','',s+' 단계');o.value=String(i);level.append(o)});
clear.type='button';summary.setAttribute('aria-live','polite');
controls.append(search,level,clear);top.append(filters,controls,summary);
const source=mk('a','spFarmSource','챌린지 데이터 출처 · SilverPalace.life');source.href='https://silverpalace.life/ko/database/gauntlets/';source.target='_blank';source.rel='noopener noreferrer';
const note=mk('p','spFarmNote','팬 DB 기준 · 정해진 드롭 수량이 없으면 수량 변동으로 표시합니다. 이벤트 및 실제 보상은 게임에서 확인하세요.');
host.replaceChildren(heading,top,list,note,source);
let cat='전체';const openGroups=new Set([groups[0]]),openCards=new Set();
const valid=(f,l)=>f.rows.slice(1).filter(r=>r[0]!=='적 레벨'&&r[l+1]&&r[l+1]!=='–');
function extLink(label,href,cls='spFarmSource'){
 const a=mk('a',cls,label);a.href=href;a.target='_blank';a.rel='noopener noreferrer';return a
}
function locationBlock(f){
 const loc=EQUIPMENT_LOCATIONS[f.name],box=mk('div','spFarmLocation');
 box.append(mk('strong','',loc?'위치 · '+loc[0]:'지도 위치 미확인'),
  mk('p','spFarmNote','F2 → 어젠다 → 챌린지 → 장비 재정비 → '+f.name),
  mk('p','spFarmNote','해금: 자아 극복·1 완료 및 위기 등급 2 달성. 탐정 사무소 다락방의 거울에서 해금 의뢰 진행. 이후 어젠다에서 도전 장소 추적.'));
 if(f.name==='볼더의 맹공')box.append(mk('p','spFarmNote','상대: 무기 밀반입자·브론즈 핑거'));
 if(loc)box.append(extLink('지도에서 실제 입구 보기','https://tooltip.gg/ko/silver-palace/map/#p=gauntlet-'+loc[1],'spFarmMap'));
 return box
}
function hotelMatches(q){
 return HOTEL_GROUPS.map(g=>{
  const byGroup=!q||normalize('깨달음').includes(q)||normalize('힐베르트 호텔').includes(q)||normalize(HOTEL_REGION).includes(q)||normalize(g.name).includes(q);
  return {...g,books:g.books.map((name,i)=>({name,note:g.notes?.[i]})).filter(b=>byGroup||normalize(b.name).includes(q))};
 }).filter(g=>g.books.length)
}
let hotelOpen=false;const openHotelGroups=new Set();
function renderHotel(matched,q){
 const section=mk('details','spFarmHotel'),ss=mk('summary');
 ss.append(mk('span','','깨달음 획득처'),mk('span','spFarmCount',matched.reduce((n,g)=>n+g.books.length,0)+'종'));
 section.append(ss);section.open=!!q||cat==='깨달음'||hotelOpen;
 const content=mk('div','spFarmHotelBody');section.append(content);
 function build(){
  if(content.childElementCount)return;
  const where=mk('div','spFarmLocation');
  where.append(mk('strong','','힐베르트 호텔 진입 위치 · '+HOTEL_REGION),
   mk('p','spFarmNote','입장: 탐정 사무소 입구의 초대장 → 메이드와 대화 → 마차 탑승. 의뢰 → 사업 확장 → 힐베르트 호텔에서 추적.'),
   mk('p','spFarmNote','해금: 잿더미 신데렐라 제3막 제2절 「신뢰」 완료. 찬란한 세월 I 완료 후 나머지 경로가 열리며, 선행 난이도를 클리어해야 다음 단계에 도전할 수 있습니다.'),
   mk('p','spFarmNote','5성 지정 보상: 명성 40 · 위기 등급 4(자아 극복·3). 투숙 지원에서 책 두 권을 지정한 뒤 스위트룸을 완료하고 상자를 열면 기력 60당 그중 한 권을 획득합니다. 아래 난이도는 지정 보상 가능 구간이며 상단 챌린지 난이도와 별개입니다.'),
   extLink('호텔 입장 안내','https://spcompanion.com/ko/guides/hilberts-hotel/'),extLink('깨달음 보상 출처',HOTEL_SOURCE),extLink('단계별 계획 보상 출처','https://tooltip.gg/ko/silver-palace/guides/epiphanies/'));
  content.append(where);
  for(const g of matched){
   const details=mk('details','spFarmHotelGroup'),title=mk('summary'),label=mk('span','spFarmTitle');
   label.append(mk('strong','',g.name));
   if(g.stage)label.append(mk('small','','힐베르트 호텔 · '+g.stage+' 단계'));
   title.append(label,mk('span','spFarmCount',g.books.length+'종'));details.append(title);
   details.open=!!q||openHotelGroups.has(g.name);
   details.addEventListener('toggle',()=>{if(!q){if(details.open)openHotelGroups.add(g.name);else openHotelGroups.delete(g.name)}});
   const grid=mk('div','spFarmBooks');
   for(const b of g.books){
    const item=mk('div','spFarmBook');
    item.append(mk('span','',b.name),mk('small','',b.note||'5성 지정 가능'));
    grid.append(item)
   }
   details.append(grid);content.append(details)
  }
 }
 section.addEventListener('toggle',()=>{if(section.open)build();if(!q&&cat==='전체')hotelOpen=section.open});
 if(section.open)build();return section
}
function render(){
 const q=normalize(search.value),l=Number(level.value||0);
 const available=DATA.filter(f=>(cat==='전체'||f.group===cat)&&(!q||[f.name,f.group,EQUIPMENT_LOCATIONS[f.name]?.[0],...valid(f,l).map(r=>r[0])].some(n=>normalize(n).includes(q))));
 const hotel=(cat==='전체'||cat==='깨달음')?hotelMatches(q):[];
 for(const b of filters.children)b.setAttribute('aria-pressed',String(b.dataset.cat===cat));
 summary.textContent=(cat==='깨달음'?'깨달음 '+hotel.reduce((n,g)=>n+g.books.length,0)+'종':available.length+'개 챌린지 · '+stages[l]+' 단계'+(q&&hotel.length?' · 깨달음 '+hotel.reduce((n,g)=>n+g.books.length,0)+'종':''));
 level.disabled=cat==='깨달음';
 list.replaceChildren();
 for(const group of groups){
  const matched=available.filter(f=>f.group===group);if(!matched.length)continue;
  const section=mk('details','spFarmGroup'),gs=mk('summary');gs.append(mk('span','',group),mk('span','spFarmCount',matched.length+'개'));section.append(gs);section.open=!!q||cat!== '전체'||openGroups.has(group);
  section.addEventListener('toggle',()=>{if(!q&&cat==='전체'){if(section.open)openGroups.add(group);else openGroups.delete(group)}});
  const grid=mk('div','spFarmGrid');section.append(grid);
  function build(){if(grid.childElementCount)return;
   for(const f of matched){
    const card=mk('details','spFarmCard'),ss=mk('summary'),title=mk('span','spFarmTitle');
    const stage=(f.rows[0]?.[l+1]||'').replace(/^(I+V?|VI?)(Lv)/,'$1 · $2'),enemy=f.rows.find(r=>r[0]==='적 레벨')?.[l+1];
    title.append(mk('strong','',f.name),mk('small','',stage+(enemy?' · 적 Lv. '+enemy:'')));
    if(f.group==='장비 재정비')title.append(mk('small','','위치 · '+(EQUIPMENT_LOCATIONS[f.name]?.[0]||'미확인')+(f.name==='볼더의 맹공'?' · 브론즈 핑거':'')));
    ss.append(title,mk('span','spFarmCost','기력 '+f.cost));card.append(ss);
    const body=mk('div','spFarmRewards');card.append(body);
    const paint=()=>{if(body.childElementCount)return;if(f.group==='장비 재정비')body.append(locationBlock(f));if(f.limit)body.append(mk('p','spFarmNote',f.limit));for(const r of valid(f,l))body.append(row(r[0],r[l+1]));};
    card.open=!!q||openCards.has(f.name);
    card.addEventListener('toggle',()=>{if(card.open){paint();if(!q)openCards.add(f.name)}else if(!q)openCards.delete(f.name)});
    if(card.open)paint();grid.append(card)
   }
  }
  section.addEventListener('toggle',()=>{if(section.open)build()});if(section.open)build();list.append(section)
 }
 if(hotel.length)list.append(renderHotel(hotel,q));
 if(!available.length&&!hotel.length)list.append(mk('p','spFarmNote','선택한 분류와 난이도에서 검색 결과가 없습니다. 다른 난이도를 선택하거나 검색어를 지워 보세요.'));
}
for(const n of ['전체',...groups,'깨달음']){const b=mk('button','',n);b.type='button';b.dataset.cat=n;b.onclick=()=>{cat=n;render()};filters.append(b)}
search.addEventListener('input',render);level.addEventListener('change',render);clear.onclick=()=>{cat='전체';search.value='';level.value='0';openGroups.clear();openGroups.add(groups[0]);openCards.clear();hotelOpen=false;openHotelGroups.clear();render()};
host.dataset.ready='true';render();
// Render embedded last-known-good data immediately; update only after validation.
const sourceURL='https://raw.githubusercontent.com/NexForgeStudio0/silver-palace-data/main/perf-20261227/farm-data.json';
function validSnapshot(d){
 if(d?.source!=='https://silverpalace.life/ko/database/gauntlets/'||!Array.isArray(d.entries)||d.entries.length<DATA.length||d.entries.length>150)return false;
 const names=new Set(),covers=new Set();
 for(const f of d.entries){
  if(typeof f.name!=='string'||!f.name.trim()||f.name.length>120||names.has(f.name)||!groups.includes(f.group)||!Number.isInteger(f.cost)||f.cost<1||f.cost>300||typeof f.limit!=='string'||f.limit.length>300||!Array.isArray(f.rows)||f.rows.length<3||f.rows.length>80)return false;
  const distinct=new Set();
  for(const [i,r] of f.rows.entries()){
   if(!Array.isArray(r)||r.length!==7||!r.every(v=>typeof v==='string'&&v.length>0&&v.length<=120)||distinct.has(r[0]))return false;distinct.add(r[0]);
   if(i===0){if(r[0]!=='레벨별 보상'||r.slice(1).some((v,l)=>!new RegExp('^'+stages[l]+'Lv\\. [0-9]{1,3}$').test(v)))return false}
   else if(r.slice(1).some(v=>!/^(?:[0-9][0-9,]*|Lv\. [0-9]{1,3}|–|수량 변동)$/.test(v)))return false
  }
  if(!distinct.has('적 레벨'))return false;names.add(f.name);covers.add(f.group)
 }
 return covers.size===groups.length&&DATA.every(f=>names.has(f.name));
}
fetch(sourceURL,{cache:'no-cache',credentials:'omit',signal:typeof AbortSignal.timeout==='function'?AbortSignal.timeout(6000):undefined}).then(r=>{if(!r.ok)throw Error('HTTP '+r.status);return r.json()}).then(d=>{if(!validSnapshot(d))return;const canonical=x=>JSON.stringify(x.map(({name,group,cost,rows,limit})=>({name,group,cost,rows,limit:limit||''})));if(canonical(d.entries)!==canonical(DATA)){DATA=d.entries;render()}host.dataset.liveData='verified'}).catch(()=>{});
})();