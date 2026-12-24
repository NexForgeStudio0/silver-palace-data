"""Conservative official announcement collector; never deletes existing records."""
import json
from pathlib import Path
from urllib.request import Request, urlopen
from html.parser import HTMLParser

SOURCE = "https://www.elementagames.com/en-us/newsDetail/?id=14"
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts=[]
    def handle_data(self, data):
        self.parts.append(data.strip())

def collect():
    with urlopen(Request(SOURCE, headers={"User-Agent":"SilverPalaceAssistant/1.0"}), timeout=30) as response:
        page=Page()
        page.feed(response.read(4000000).decode("utf-8", errors="replace"))
    text=" ".join(page.parts)
    title="Silver Palace Sets Global Launch Date for December 14, 2026"
    if title not in text or "Silver Palace" not in text:
        raise RuntimeError("Official source not validated; existing data preserved")
    return {"title":title,"date":"2026-10-31","url":SOURCE,"source":"Elementa"}

def main():
    path=Path("data.json")
    data=json.loads(path.read_text(encoding="utf-8"))
    for key in ("news","events","codes"):
        if not isinstance(data.get(key),list):
            raise ValueError("Invalid data schema: "+key)
    item=collect()
    if not any(isinstance(x,dict) and x.get("url")==item["url"] for x in data["news"]):
        data["news"].append(item)
        temp=path.with_suffix(".tmp")
        temp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        temp.replace(path)
    print("Official source validated; existing entries preserved")

if __name__=="__main__":
    main()
