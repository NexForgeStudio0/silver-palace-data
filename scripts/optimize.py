"""Publish the losslessly split site to Cloudflare Pages' optimized output."""
from pathlib import Path
import hashlib
import re
import shutil

def main():
    root=Path(".")
    out=root/"optimized"
    out.mkdir(exist_ok=True)
    names=("index.html","office.html","_headers","data.json")
    for name in names:
        shutil.copy2(root/name,out/name)
    shutil.copytree(root/"assets",out/"assets",dirs_exist_ok=True)
    refs=set()
    for name in ("index.html","office.html"):
        data=(out/name).read_text(encoding="utf-8")
        assert len(data.encode()) < 25*1024*1024, name
        refs.update(re.findall(r'assets/([a-f0-9]{64}\.webp)',data))
    for name in refs:
        assert hashlib.sha256((out/"assets"/name).read_bytes()).hexdigest()==name[:-5], name
    print(f"Verified {len(refs)} original WebP assets.")
if __name__=="__main__":
    main()

