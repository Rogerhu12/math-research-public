"""Reconstruct all original Python entry points without rerunning research."""
import sys,hashlib,json
from pathlib import Path

here=Path(__file__).resolve().parent
out=Path(sys.argv[1])
out.mkdir(exist_ok=True,parents=True)
template=(here/'basis.txt').read_text().splitlines()
for word,(digest,parts) in json.loads((here/'variants.json').read_text()).items():
    assert word in ('measure','initial','wall','variation','collect','center')
    lines=[]
    for block in parts:
        if isinstance(block,str):
            lines.append(block)
        else:
            a,b=block
            assert 0<=a<b<=len(template)
            lines.extend(template[a:b])
    data=('\n'.join(lines)+'\n').encode()
    assert hashlib.sha256(data).hexdigest()==digest
    compile(data,word+'.py','exec')
    with (out/(word+'.py')).open('xb') as f:f.write(data)
