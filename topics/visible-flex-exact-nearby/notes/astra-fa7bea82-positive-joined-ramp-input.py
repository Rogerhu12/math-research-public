"""Read only new positive trial sections from the original immutable completed log."""
from pathlib import Path
import base64,gzip,hashlib,json
w=Path('waist-input');d=Path('positive-input/r288-sections');d.mkdir(exist_ok=True)
have={};head=None;hh=hashlib.sha256();size=0
for line in gzip.open(w/'complete192.log.gz','rb'):
    hh.update(line);size+=len(line)
    if b'R150_CAYLEY_ARRAY_HEADER ' in line:
        h=json.loads(line.split(b'R150_CAYLEY_ARRAY_HEADER ',1)[1])
        head=h if h['role']=='positive_state_192' and h['index']<=2048 else None
        chunks=[]
    elif head is not None and b'R150_CAYLEY_ARRAY_CHUNK ' in line:
        k,i,c,n,p=line.split(b'R150_CAYLEY_ARRAY_CHUNK ',1)[1].strip().split(b' ',4)
        assert (k.decode(),int(i),int(c),int(n))==(head['role'],head['index'],len(chunks),head['chunks'])
        chunks.append(p)
        if len(chunks)==int(n):
            blob=base64.b64decode(b''.join(chunks),validate=True);raw=gzip.decompress(blob)
            assert len(blob)==head['gzip_bytes'] and hashlib.sha256(blob).hexdigest()==head['gzip_sha256']
            assert len(raw)==head['bytes']==394240 and hashlib.sha256(raw).hexdigest()==head['raw_sha256']
            e=int(i)
            assert e not in have;have[e]=head['raw_sha256']
            (d/(str(e)+'.bin')).write_bytes(raw)
            head=None
assert size==385060616 and hh.hexdigest()=='9639a88473373dd1e670fa2541af7a1d0bf2c29f5ff769ef14864ebcdd425eac'
assert set(range(0,2049,32))<=set(have)
(d/'index.json').write_text(json.dumps(have,sort_keys=True))
print('admitted',len(have),size,hh.hexdigest())
