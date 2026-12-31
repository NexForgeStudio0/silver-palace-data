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
    def test_preserves_verified_summary_and_extra_data(self):
        url = "https://silverpalace.elementagames.com/ko-kr/newsDetail?id=450"
        old = {"news": [["업데이트", "2026-12-31", "알려진 문제", "확인된 안내", url]],
               "events": [["keep"]], "codes": [["keep"]],
               "knownIssues": [{"id": "issue"}], "eventSources": {"보상": "source"}}
        row = ["업데이트", "2026-12-31", "알려진 문제", "", url]
        self.assertEqual(merge_news(old, [row]), old)
        self.assertEqual(row[3], "")
        newer = [*row[:3], "새 안내", url]
        self.assertEqual(merge_news(old, [newer])["news"][0], newer)
    def test_failure(self):
        with self.assertRaises(ValueError):
            merge_news({"news":[],"events":[],"codes":[]},[])
        with self.assertRaises(ValueError):
            item_from_card("A","2026-12-24","뉴스","https://example.com/","B")

if __name__=="__main__":
    unittest.main()
