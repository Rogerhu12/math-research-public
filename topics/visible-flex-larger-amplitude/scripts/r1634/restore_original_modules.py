"""Reconstruct the original Python programs and check their complete contents."""
from pathlib import Path
import sys,json,hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1])
out.mkdir(parents=True,exist_ok=True)
entries=json.loads((root/'variants.json').read_text())
text=(root/'basis.txt').read_text().splitlines()
assert list(entries)==["turns","components","first","rays","fixed","common","whitened"]
for name,(digest,pieces) in entries.items():
    lines=[]
    for item in pieces:
        if isinstance(item,str):lines.append(item)
        else:
            a,b=item
            assert 0<=a<b<=len(text)
            lines.extend(text[a:b])
    raw=('\n'.join(lines)+'\n').encode()
    assert hashlib.sha256(raw).hexdigest()==digest
    compile(raw,name+'.py','exec')
    with (out/(name+'.py')).open('xb') as f:f.write(raw)
