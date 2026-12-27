"""Build the versioned, lossless site; leave the original data update workflow unchanged."""
from pathlib import Path
import hashlib, re, shutil, json

def main():
    root=Path('.')
    out=root/'optimized'
    version='perf-20261227'
    out.mkdir(exist_ok=True)
    for name in ('index.html','data.json'):
        shutil.copy2(root/name,out/name)
    shutil.copytree(root/version,out/version,dirs_exist_ok=True)
    (out/'_headers').write_text('/'+version+'/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n',encoding='utf-8')
    refs=set(re.findall(r'assets/([a-f0-9]{64}\.webp)',(out/version/'office.html').read_text(encoding='utf-8')))
    for name in refs:
        assert hashlib.sha256((out/version/'assets'/name).read_bytes()).hexdigest()==name[:-5], name
    assert len(refs)==581
    manifest=json.loads((out/version/'character-card-previews.json').read_text(encoding='utf-8'))
    assert len(manifest)==21
    for entry in manifest:
        for field in ('old','new'):
            name=entry[field]; raw=(out/version/'assets'/name).read_bytes()
            assert hashlib.sha256(raw).hexdigest()==name[:-5], name
        assert entry['preview_bytes'] < entry['original_bytes']
    print('Verified 21 character card previews; original artwork retained.')
    for html in out.rglob('*.html'):
        assert html.stat().st_size < 25*1024*1024, html
    print(f'Verified {len(refs)} original WebP assets; initial HTML { (out/"index.html").stat().st_size } bytes.')
if __name__=='__main__':main()
