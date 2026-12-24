"""Build a lossless preview without modifying the live index."""
import base64, hashlib, re
from pathlib import Path
from collections import Counter

def main():
    source=Path("index.html").read_text(encoding="utf-8")
    out=Path("optimized")
    assets=out/"assets"
    assets.mkdir(parents=True,exist_ok=True)
    pattern=re.compile(r"data:image/webp;base64,([A-Za-z0-9+/=]+)")
    counts=Counter()
    def replace(m):
        raw=base64.b64decode(m[1],validate=True)
        if raw[:4]!=b"RIFF" or raw[8:12]!=b"WEBP":
            raise ValueError("Invalid WebP")
        name=hashlib.sha256(raw).hexdigest()+".webp"
        counts[name]+=1
        target=assets/name
        if not target.exists(): target.write_bytes(raw)
        assert target.read_bytes()==raw
        return "assets/"+name
    result=pattern.sub(replace,source)
    assert counts and len(result)<len(source)
    assert not pattern.search(result)
    (out/"index.html").write_text(result,encoding="utf-8")
    print(f"Image references: {sum(counts.values())}; unique: {len(counts)}")
    print(f"HTML bytes: {len(source.encode())} -> {len(result.encode())}")
if __name__=="__main__":
    main()
