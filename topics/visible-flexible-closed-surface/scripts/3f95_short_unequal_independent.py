"""Independent identity, holding support, global-bound and binary-mesh audit of the unequal packet refinement."""
import argparse, hashlib, json, struct
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for data in iter(lambda:f.read(1024*1024),b''):
            h.update(data)
    return h.hexdigest()

def read(path):
    return json.loads(path.read_text())

def mesh(path):
    vertices={}; edges={}; grip=set(); volume=0.; count=0; low=1.
    with path.open('rb') as f:
        f.read(80); n,=struct.unpack('<I',f.read(4))
        for it in range(n):
            data=f.read(50); vals=struct.unpack('<12fH',data); nrm=vals[:3]
            pts=(vals[3:6],vals[6:9],vals[9:12]); ids=[]
            for p in pts:
                if p not in vertices: vertices[p]=len(vertices)
                ids.append(vertices[p])
                if abs(p[0])<=.1109999 and .00465<=p[1]<=.00505 and p[2]==0:
                    grip.add(p)
            A,B,C=pts
            x,y,z=[u-v for u,v in zip(B,A)]
            l,m,o=[u-v for u,v in zip(C,A)]
            norm=(y*o-z*m,z*l-x*o,x*m-y*l)
            prod=sum(u*v for u,v in zip(norm,nrm))
            if not prod>0: raise ValueError('degenerate or oppositely oriented STL triangle')
            low=min(low,prod)
            volume+=sum(u*v for u,v in zip(norm,A))/6.
            for a,b in zip(ids,ids[1:]+ids[:1]):
                key=(min(a,b),max(a,b))
                if key not in edges:edges[key]=1 if a<b else -1
                elif edges[key]==(1 if b<a else -1):edges[key]=0
                else:raise ValueError('repeated or non-oppositely-oriented edge')
        if f.read(1):raise ValueError('trailing STL bytes')
    if n!=79284 or len(vertices)-len(edges)+n!=2 or any(edges.values()) or path.stat().st_size>=5000000: raise ValueError('mesh topology/size')
    return dict(file=path.name,hash=digest(path),n=n,V=len(vertices),E=len(edges),bytes=path.stat().st_size,vol=volume,min_double_area=low,grip=len(grip)),grip

def run(root,dev,frames):
    seed='69d46e4e2fed01107898f8d8c40547b06c911d81c83733b61d30fd2e83f97b41'
    assert digest(dev/'3f95_strong_unequal_packet_seed.py')==seed
    chain=[];active=[];bound=[]
    for j,(folder,fname) in enumerate([('unequal-9-12-4','peak-06.npz'),('unequal-13-18-6','peak-08.npz'),('unequal-decoupled-11-15-6','phase-03.npz')]):
        path=root/folder/fname
        with np.load(path,allow_pickle=False) as z:
            assert list(z['background'])==chain and str(z['seed'])==seed
            co=z['C']; tx=list(map(Q.from_float,z['tx'])); ty=list(map(Q.from_float,z['ty']))
            assert not np.any(np.isnan(co)) and len(tx)==12+co.shape[0] and len(ty)==12+co.shape[1]
            pairs=np.argwhere(np.any(co!=0,axis=(2,3)))
            for i,h in pairs:
                assert tx[i+3]>=Q('.1109999') or ty[h+9]<=Q('.00465') or ty[h+3]>=Q('.00505')
            active.append(len(pairs))
            bound.append([float(min(tx)),float(max(tx)),float(min(ty)),float(max(ty))])
        chain.append(digest(path))
    uppers=['native-gram','d133-sixth','cd1e-p116-gram','34a2-local-gram']
    lowers=['native-point','d133-point','cd1e-point','34a2-point']
    previous=Q(1,10**6);gaps=[]
    for j,(up,low) in enumerate(zip(uppers,lowers)):
        a,b=[read(dev/('packet-unequal-'+p+'.json')) for p in (up,low)]
        assert (a.get('target') or a.get('seed'))==seed and a.get('fields',[])==chain[:j] and b['fields']==chain[:j]
        U=Q(a['whole_upper'],a['units']);L=Q(b['lower'],b['unit'])
        assert L<=U<previous
        gaps.append(str(previous-U));previous=L
    g=read(dev/'packet-unequal-34a2-local-geometry.json')
    assert g['fields']==chain and g['seed']==seed and g['passed']
    du=g['units'];d=g['directed'];hi=lambda k:Q(d[k][1],du);lo=lambda k:Q(d[k][0],du)
    assert lo('reach')>hi('D')/10 and lo('held_ratio')>Q(1,20) and lo('H_ratio')>Q(1,5)
    assert hi('K')*hi('reach')<1 and lo('support')>hi('reach') and lo('det')>0 and lo('volume')>0
    mr=[];grips=[]
    for p in frames:
        r,h=mesh(p);mr.append(r);grips.append(h)
    if len(grips)==3:
        assert grips[0]==grips[1]==grips[2] and len(grips[0])>0 and mr[0]['vol']>mr[2]['vol']
    return dict(seed=seed,fields=chain,active_controls=active,support_bounds=bound,gaps=gaps,geometry=digest(dev/'packet-unequal-34a2-local-geometry.json'),meshes=mr)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('checkpoints','dev'):p.add_argument(k,type=Path)
    p.add_argument('frames',type=Path,nargs='*')
    a=p.parse_args();print(json.dumps(run(a.checkpoints,a.dev,a.frames)))
