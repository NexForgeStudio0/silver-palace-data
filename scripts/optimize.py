"""Build a lossless preview without modifying the live index."""
import base64, hashlib, re, json
from pathlib import Path
from collections import Counter

def dimensions(raw):
    p=12
    while p+8<=len(raw):
        kind=raw[p:p+4]
        n=int.from_bytes(raw[p+4:p+8],"little")
        b=raw[p+8:p+8+n]
        if kind==b"VP8X" and len(b)>=10:
            return [1+int.from_bytes(b[4:7],"little"),1+int.from_bytes(b[7:10],"little")]
        if kind==b"VP8L" and len(b)>=5 and b[0]==47:
            v=int.from_bytes(b[1:5],"little")
            return [1+(v&16383),1+((v>>14)&16383)]
        if kind==b"VP8 " and len(b)>=10 and b[3:6]==b"\x9d\x01\x2a":
            return [int.from_bytes(b[6:8],"little")&16383,int.from_bytes(b[8:10],"little")&16383]
        p+=8+n+(n%2)
    return None

def main():
    source=Path("index.html").read_text(encoding="utf-8")
    out=Path("optimized")
    assets=out/"assets"
    assets.mkdir(parents=True,exist_ok=True)
    pattern=re.compile(r"data:image/webp;base64,([A-Za-z0-9+/=]+)")
    counts=Counter()
    sizes={}
    frequencies=Counter(m[0] for m in pattern.finditer(source))
    budget=20*1024*1024
    base_size=len(pattern.sub("assets/"+"0"*64+".webp",source).encode())
    inline=set()
    for uri,n in sorted(frequencies.items(),key=lambda item:(-item[1],len(item[0]))):
        cost=max(0,len(uri)-76)*n
        if base_size+cost<=budget and len(uri)<=256*1024:
            inline.add(uri)
            base_size+=cost
    def replace(m):
        if m[0] in inline:
            return m[0]
        raw=base64.b64decode(m[1],validate=True)
        if raw[:4]!=b"RIFF" or raw[8:12]!=b"WEBP":
            raise ValueError("Invalid WebP")
        name=hashlib.sha256(raw).hexdigest()+".webp"
        counts[name]+=1
        size=dimensions(raw)
        if size and all(size): sizes[name]=size
        target=assets/name
        if not target.exists(): target.write_bytes(raw)
        assert target.read_bytes()==raw
        return "assets/"+name
    result=pattern.sub(replace,source)
    assert counts and len(result)<len(source)
    # Apply intrinsic aspect ratios before external image metadata arrives.
    css="".join('img[src$="/'+name+'"],img[src="assets/'+name+'"]{aspect-ratio:auto '+str(w)+' / '+str(h)+';}' for name,(w,h) in sizes.items())
    style="<style id='asset-intrinsic-ratios'>"+css+"</style>"
    # Set intrinsic dimensions as soon as dynamic image elements are inserted.
    runtime="""<script>
    (() => {
      const sizes = """+json.dumps(sizes,separators=(",",":"))+""";
      function prepare(img) {
        const key=(img.getAttribute('src')||'').split('/').pop();
        const size=sizes[key];
        if (!size) return;
        if (!img.hasAttribute('width') && !img.hasAttribute('height')) {
          img.setAttribute('width',size[0]);
          img.setAttribute('height',size[1]);

        }
      }
      new MutationObserver(records => {
        for (const r of records) {
          if (r.type==='attributes') prepare(r.target);
          else for (const node of r.addedNodes) {
            if (node.nodeType!==1) continue;
            if (node.matches('img')) prepare(node);
            node.querySelectorAll('img').forEach(prepare);
          }
        }
      }).observe(document.documentElement,{subtree:true,childList:true,attributes:true,attributeFilter:['src']});
    })();
    </script>"""
    style+=runtime
    result,n=re.subn(r"</head\s*>",lambda m:style+m[0],result,count=1,flags=re.I)
    if n==0:
        result=style+result
    assert style in result
    print(f"External images with intrinsic ratios: {len(sizes)}")
    assert len(result.encode()) < 25*1024*1024
    (out/"_headers").write_text("/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n",encoding="utf-8")
    print(f"Inline image references: {sum(frequencies[u] for u in inline)}")
    (out/"index.html").write_text(result,encoding="utf-8")
    print(f"Image references: {sum(counts.values())}; unique: {len(counts)}")
    print(f"HTML bytes: {len(source.encode())} -> {len(result.encode())}")
if __name__=="__main__":
    main()
