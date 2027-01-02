import unittest
from collect_codes import *

def facts(status='reported', amount=2, deadline=''):
    return dict(status=status,deadline=deadline,rewards={'ounces':('온스',20000),'book':('책',amount)},official=[])
class RedeemTests(unittest.TestCase):
    def test_agreement(self):
        a={'NEWCODE':facts(),'ONEONLY':facts()}
        b={'NEWCODE':facts(),'ONLYOWL':facts()}
        data={'news':[['keep']],'events':[1],'codes':[]}
        got=merge_codes(data,a,b)
        self.assertEqual(got['codes'][0][0],'NEWCODE')
        self.assertNotIn('ONEONLY',[r[0] for r in got['codes']])
        self.assertEqual(got['codes'][0][4],[['온스',20000],['책',2]])
        self.assertEqual(got['news'],data['news'])
        self.assertEqual(got['events'],data['events'])
        self.assertEqual(merge_codes(got,a,b),got)
    def test_conflicts_and_retention(self):
        a={'SHIBUYA':facts('reported_expired'), 'SP777':facts()}
        b={'SHIBUYA':facts('ended',3), 'SP777':facts()}
        got=merge_codes({'codes':[]},a,b)
        row=next(r for r in got['codes'] if r[0]=='SHIBUYA')
        self.assertEqual(row[5],'reported_expired')
        self.assertEqual(row[4],[])
        self.assertEqual(row[3],'')
        got2=merge_codes(got,{'SP777':facts()},{'SP777':facts()})
        self.assertIn(row,got2['codes'])
    def test_expiry(self):
        self.assertEqual(agreed_deadline('12월 21일, 23:59 UTC+8','Dec 14, 2026 – Dec 21, 2026 23:59 (UTC+8)'),'2026-12-22T00:59:00+09:00')
        self.assertEqual(agreed_deadline('종료일 미발표','Dec 21, 2026 23:59 (UTC+8)'),'')
        self.assertEqual(agreed_deadline('12월 20일, 23:59 UTC+8','Dec 21, 2026 23:59 (UTC+8)'),'')
    def test_official(self):
        u='https://silverpalace.elementagames.com/ko-kr/newsDetail?id=123'
        self.assertEqual(official_candidates('리딤코드: FESTIVAL2027\n코드 입력 안내 ABC',u),{'FESTIVAL2027':u})
        self.assertEqual(official_candidates('리딤코드: FESTIVAL2027','https://other.com'),{})
        got=merge_codes({'codes':[]},{'SP777':facts()},{'SP777':facts()},{'FESTIVAL2027':u})
        row=next(r for r in got['codes'] if r[0]=='FESTIVAL2027')
        self.assertEqual((row[4],row[5]),([], 'official'))
    def test_reject_failures(self):
        for fn in (parse_tooltip,parse_owl):
            with self.assertRaises(ValueError): fn(b'<html>error</html>')
        with self.assertRaises(ValueError): merge_codes({'codes':[]},{'ONE':facts()},{'TWO':facts()})
        self.assertFalse(valid_row(['ABC',0,'<script>','']))
        self.assertFalse(valid_row(['ABC',0,'ok','',[],'reported',['https://example.com']]))
    def test_realistic_markup(self):
        t='<section id="active"><li class="sp-cr" data-code="NEWCODE"><code>NEWCODE</code><p class="sp-cr-end">종료일 미확인</p><ul class="sp-cr-rw"><li><button><img src="/img/sp/items/ounces.webp" alt="온스"><span>20,000</span></button></li></ul></li></section>'
        o='<section id="global"><article class="news-code is-live"><code>NEWCODE</code><ul aria-label="Rewards"><li><span><img src="/assets/items/sp-ounces.webp"><b>×20,000</b></span><span class="reward-name">Ounces</span></li></ul></article></section>'
        a=parse_tooltip(t.encode()); b=parse_owl(o.encode())
        self.assertEqual(merge_codes({'codes':[]},a,b)['codes'][0][4],[['온스',20000]])
    def test_tooltip_mail_only_placeholder(self):
        def card(reward):
            return ('<section id="active"><li class="sp-cr" data-code="SILVERPALACESPB">'
                    '<code>SILVERPALACESPB</code><p class="sp-cr-end">플레이어 제보: 만료됨</p>'
                    '<ul class="sp-cr-rw">'+reward+'</ul></li></section>').encode()
        marker='<li class="sp-cr-tbc">보상은 우편으로 옵니다</li>'
        parsed=parse_tooltip(card(marker))
        self.assertEqual(parsed['SILVERPALACESPB']['rewards'],{})
        b={'SILVERPALACESPB':facts('ended')}
        row=next(r for r in merge_codes({'codes':[]},parsed,b)['codes'] if r[0]=='SILVERPALACESPB')
        self.assertEqual(row[4],[])
        for malformed in ('', '<li>보상은 우편으로 옵니다</li>',
                          '<li class="sp-cr-tbc">잘못된 구조</li>',
                          marker+'<li>Unknown item</li>',
                          '<li class="sp-cr-tbc"><img src="/missing.webp">보상은 우편으로 옵니다</li>'):
            with self.subTest(malformed=malformed):
                with self.assertRaisesRegex(ValueError,'Tooltip reward layout changed'):
                    parse_tooltip(card(malformed))
if __name__=='__main__':unittest.main()
