"""Read the two verified physical cubics and every adjacent parent header on the ten cells."""
import hashlib
import io
import json
import struct
import sys
import zipfile
from pathlib import Path

GROUP = '80a80acb6e9fe892cf2ce78919b55d3d71db882d973c72a6f45898c070178b3c'
REPORT = 'd2769738337d3685366c29e499b3b0a692e0e064b852e1f2aefb758ec4bcd63b'
def sha(b):
    return hashlib.sha256(b).hexdigest()

def north_headers(archive, report):
    if sha(archive) != GROUP or sha(report) != REPORT:
        raise ValueError('different fixed physical input')
    measured = {(r['l'],r['r']):r for r in json.loads(report)['rows']}
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        fname, = [s for s in z.namelist() if s.endswith('39/16212781065/native-coefficients/rows.bin')]
        data=z.read(fname)
        stem=fname[:-len('16212781065/native-coefficients/rows.bin')]
        hashes=json.loads(z.read(stem+'section-hashes.json'))
        if sha(data)!=hashes['16212781065/native-coefficients/rows.bin'] or data[:10]!=b'MTERM001\x08\x04':
            raise ValueError('different section 39 physical bank')
    pos=10; result=[]; matched=set()
    while pos<len(data):
        h=struct.unpack_from('<10d',data,pos); pos+=80
        for k in range(32):
            n=struct.unpack_from('<H',data,pos)[0]
            if n>709:raise ValueError('bad angular header')
            pos+=2+8*n
        item=measured.get(h[:2])
        if item:
            if tuple(item['header'])!=h[2:6]:raise ValueError('different native cubic')
            matched.add(h[:2])
        result.append(dict(l=h[0],r=h[1],header=h[2:6],physical=None if not item else item['physical']))
    if pos!=len(data) or matched!=set(measured):raise ValueError('missing expected native rows')
    result.sort(key=lambda r:r['l'])
    overlaps=[r for r in result if 6.232<r['r'] and r['l']<6.253]
    if any(x['r']!=y['l'] for x,y in zip(overlaps,overlaps[1:])):raise ValueError('incomplete local cubic chain')
    return dict(sectionSHA=sha(data),physicalSHA=REPORT,rows=overlaps)


def write_inputs(root, out):
    """Use the exact eight frozen R497 leaf packets and original section 39."""
    import numpy as np
    from r633_local_bare_force_on_closed_fields import original_force
    from r633_continuous_angular_state_prices import read, WEIGHTS
    nodes=read(root/'weights.zip','installed-weights.npz',WEIGHTS)['nodes']
    values, receipts, pulls=original_force(root/'bareleaves',nodes)
    force=np.nextafter(np.array(values,dtype='<f8'),np.inf)
    if sha(force.tobytes())!='bf454715803483e5e1a4b5f4fcfbdea587e5df810c5357513312fd47c9589740':
        raise ValueError('wrong full R497 material force')
    (out/'original-bare-reference-force.f64').write_bytes(force.tobytes())
    with zipfile.ZipFile(root/'original-four.zip') as z:
        for n in z.namelist():
            if Path(n).name in ('features.zip','original-test-actions.json','clock.json','full-material-coefficient-budgets.json.gz'):
                (out/Path(n).name).write_bytes(z.read(n))
    header=north_headers((root/'group9.zip').read_bytes(),Path(__file__).with_name('r633-two-northern-cubic-radii.json').read_bytes())
    (out/'current-original-north-headers.json').write_text(json.dumps(header,sort_keys=True,indent=2)+'\n')

if __name__=='__main__':
    root,out=map(Path,sys.argv[1:])
    out.mkdir(parents=True,exist_ok=True)
    write_inputs(root,out)
