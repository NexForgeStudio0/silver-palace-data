import json
import unittest
from html import escape
from collect_farm import FILE, parse, validate

class FarmCollectorTests(unittest.TestCase):
    def setUp(self):
        self.base=json.loads(FILE.read_text(encoding='utf-8'))['entries']
        self.cards=[]
        for i,x in enumerate(self.base):
            rows=''.join('<tr>'+''.join('<td>'+escape(v.replace('수량 변동','정해진 수량 없음'))+'</td>' for v in row)+'</tr>' for row in x['rows'])
            self.cards.append(f'<li id="gauntlet-{i}" class="db-card gauntlet"><p class="gl__meta"><span>{escape(x["group"])}</span><a class="gl__cost">기력 {x["cost"]}pt 소모</a></p><h2 class="gl__name">{escape(x["name"])}</h2><p class="gl__desc">{escape(x["limit"])}</p><table>{rows}</table></li>')
    def test_full_snapshot(self):
        self.assertEqual(parse('<html>'+''.join(self.cards)+'</html>',self.base),self.base)
    def test_partial_snapshot(self):
        with self.assertRaises(ValueError):
            parse('<html>'+''.join(self.cards[:-1])+'</html>',self.base)
    def test_invalid_cost(self):
        first=self.cards[0].replace(f'기력 {self.base[0]["cost"]}pt 소모','기력 unknown 소모')
        with self.assertRaises(ValueError):
            parse('<html>'+first+''.join(self.cards[1:])+'</html>',self.base)
    def test_invalid_reward(self):
        invalid=json.loads(json.dumps(self.base))
        invalid[0]['rows'][1][1]='???'
        with self.assertRaises(ValueError):
            validate(invalid,self.base)
