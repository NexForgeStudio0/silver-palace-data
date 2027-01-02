"""Collect recent official Korean news metadata; fail closed and preserve existing data."""
import json
import os
import re
from datetime import date
from pathlib import Path

LIST_URL = "https://silverpalace.elementagames.com/ko-kr/news"
DETAIL = re.compile(r"https://silverpalace\.elementagames\.com/ko-kr/newsDetail\?id=\d+$")
VALID_CATEGORIES = {"공지", "업데이트", "점검", "오류 수정", "보상", "개발자 소식"}
BROWSER_TIMEOUT = 45000

def normalized(value):
    return " ".join(value.split())

def classify(title, tag):
    if "스튜디오 편지" in title or "개발팀" in title:
        return "개발자 소식"
    if "점검" in title:
        return "점검"
    if "수정" in title or "최적화" in title:
        return "오류 수정"
    if "보급" in title or "보상" in title:
        return "보상"
    if "업데이트" in title or "버전" in title:
        return "업데이트"
    return "공지"

def item_from_card(title, day, tag, url, verified_title):
    title = normalized(title)
    if title != normalized(verified_title) or not DETAIL.fullmatch(url):
        raise ValueError("Official news detail did not match listing")
    if date.fromisoformat(day).isoformat() != day:
        raise ValueError("Invalid official date")
    title = title.replace("<", "〈").replace(">", "〉")
    if not title or len(title) >= 500:
        raise ValueError("Invalid official title")
    return [classify(title, tag), day, title, "", url]

def valid_news(row):
    if not isinstance(row, list) or len(row) != 5:
        return False
    c,d,t,s,u = row
    try:
        return (c in VALID_CATEGORIES and date.fromisoformat(d).isoformat()==d
                and all(isinstance(v,str) and len(v)<500 and not re.search(r"[<>]",v) for v in (t,s))
                and bool(t) and isinstance(u,str)
                and bool(re.fullmatch(r"\d+|https://silverpalace\.elementagames\.com/(?:ko-kr|en-us)/newsDetail\?id=\d+",u)))
    except (TypeError, ValueError):
        return False

def merge_news(data, collected):
    for key in ("news","events","codes"):
        if not isinstance(data.get(key),list):
            raise ValueError("Invalid data schema: "+key)
    if not collected or not all(valid_news(x) for x in data["news"]+collected):
        raise ValueError("No verified official news or invalid news schema")
    by_id = {str(x[4]).split("id=")[-1]:x for x in data["news"]}
    for row in collected:
        key = str(row[4]).split("id=")[-1]
        previous = by_id.get(key)
        # Preserve a verified summary only for the same dated headline. The publisher
        # reuses notice IDs for successive updates, so old summaries can become stale.
        if previous and previous[1:3] == row[1:3] and not row[3] and previous[3]:
            row = [*row[:3], previous[3], row[4]]
        by_id[key] = row
    result = sorted(by_id.values(), key=lambda row:(row[1],row[4]), reverse=True)
    if len(result)>1000:
        raise ValueError("Feed exceeds site limit")
    return {**data,"news":result}

def collect_once(official_hints=None):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        context = browser.new_context(locale="ko-KR")
        # Let the public page load its usual assets. Its initial animation can
        # otherwise remain over the news cards and intercept normal clicks.
        page = context.new_page()
        page.set_default_timeout(BROWSER_TIMEOUT)
        def listing():
            response = page.goto(LIST_URL,wait_until="domcontentloaded",timeout=40000)
            if response is None or response.status>=400:
                raise RuntimeError("Official list unavailable")
            page.locator("article.news-card h3").first.wait_for(state="visible")
            return page.locator("article.news-card")
        cards = listing()
        rows = cards.evaluate_all("""els => els.map(e => ({
            title:e.querySelector('h3')?.innerText.trim(),
            day:e.querySelector('time')?.innerText.trim(),
            tag:e.querySelector('.news-card__tag')?.innerText.trim()
        }))""")
        if not rows or len(rows)>30:
            raise RuntimeError("Unexpected official list length")
        output=[]
        for row in rows:
            # Resolve actual published IDs by following cards, never guessing identifiers.
            if output:
                cards=listing()
            card=cards.filter(has=page.get_by_role("heading",name=row["title"],exact=True)).filter(has_text=row["day"])
            if card.count()!=1:
                raise RuntimeError("Official listing changed while checking; previous feed preserved")
            card.click()
            page.wait_for_url(DETAIL,wait_until="domcontentloaded")
            heading=page.locator("main h1").first
            heading.wait_for(state="visible")
            output.append(item_from_card(row["title"],row["day"],row["tag"],page.url,heading.inner_text()))
            if official_hints is not None:
                from collect_codes import official_candidates
                official_hints.update(official_candidates(page.locator("main").inner_text(),page.url))
            print("Verified:",output[-1][1],output[-1][2],output[-1][4])
        browser.close()
        return output

def collect(official_hints=None):
    from playwright.sync_api import TimeoutError as PlaywrightTimeout
    # Retry a transient load/navigation failure once with a fresh browser.
    # Partial results and hints are discarded, and persistent failures remain visible.
    for attempt in range(2):
        hints = {} if official_hints is not None else None
        try:
            rows = collect_once(hints)
        except PlaywrightTimeout:
            if attempt:
                raise
            print("Official page load timed out; retrying once with a fresh browser", flush=True)
            continue
        if official_hints is not None:
            official_hints.update(hints)
        return rows

def main():
    path = Path("data.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    hints = {}
    updated = merge_news(data, collect(hints))
    hint_path = Path(os.environ.get('RUNNER_TEMP','/tmp')) / 'sp-official-code-hints.json'
    hint_path.write_text(json.dumps(hints,ensure_ascii=False),encoding='utf-8')
    if updated!=data:
        temp=path.with_suffix(".tmp")
        temp.write_text(json.dumps(updated,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        temp.replace(path)
    print(f"Official source validated: {len(updated['news'])} saved news entries; existing data preserved")

if __name__=="__main__":
    main()
