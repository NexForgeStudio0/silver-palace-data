import unittest
from collect import merge_news, item_from_card, valid_news

class CollectTest(unittest.TestCase):
    def test_merge(self):
        url="https://silverpalace.elementagames.com/ko-kr/newsDetail?id=390"
        row=item_from_card("수정사항 및 최적화 안내","2026-12-24","공지사항",url,"수정사항 및 최적화 안내")
        self.assertTrue(valid_news(row))
        self.assertEqual(row[0],"오류 수정")
        old={"news":[["공지","2026-12-11","기존","", "244"]],"events":[["keep"]],"codes":[["keep"]]}
        new=merge_news(old,[row,row])
        self.assertEqual(len(new["news"]),2)
        self.assertEqual(new["events"],old["events"])
        self.assertEqual(new["codes"],old["codes"])
        self.assertEqual(merge_news(new,[row]),new)
        self.assertEqual(len(old["news"]),1)
    def test_failure(self):
        with self.assertRaises(ValueError):
            merge_news({"news":[],"events":[],"codes":[]},[])
        with self.assertRaises(ValueError):
            item_from_card("A","2026-12-24","뉴스","https://example.com/","B")

if __name__=="__main__":
    unittest.main()
