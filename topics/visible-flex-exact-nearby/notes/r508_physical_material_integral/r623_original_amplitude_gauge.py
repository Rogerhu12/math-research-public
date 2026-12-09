"""Read the original amplitude gauge on the two literal high P7 fields."""
import argparse
from fractions import Fraction as F
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess
import zipfile

import numpy as np

from r623_adaptive_reference_residual import ENDPOINT
from r623_endpoint_measurements import decimal, dyad, sqrt_up
from r623_negative_material_loads import mesh_from


def fine(x,sign):
    m=10**88
    y=(x*m).__floor__() if sign<0 else (x*m).__ceil__()
    q,r=divmod(abs(y),m)
    return ('-' if y<0 else '')+f'{q}.{r:088d}'


def sha(path):
    with open(path,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def read_wave(dirn,ck_path,prices,nodes,out):
    anchor=dyad(nodes[2032])
    if float(anchor)!=5.244888502563817:raise ValueError('different amplitude mark')
    ck=json.loads(ck_path.read_text())
    if ck['identity']['direction']!=dirn or ck['endpointSHA256']!=ENDPOINT[dirn] or ck['end']!=3930:
        raise ValueError('wrong complete physical wave')
    found=set()
    for f in prices.glob('*/*.json'):
        obj=json.loads(f.read_text())
        if obj.get('direction')!=dirn:continue
        source=f.with_suffix('.npz')
        if sha(source)!=obj['output']:raise ValueError('changed radial locator')
        with np.load(source) as z:
            rows=z['rows']; t=float(anchor)
            selected=rows[(rows[:,1]<=t+2e-14)&(rows[:,2]>=t-2e-14)]
            found.update(map(int,selected[:,0]))
    if not found:raise ValueError('amplitude mark outside archived physical field')
    candidates=[]; separate=[[],[]]; hashes=[]
    ledger=ck['ledger']; orient=lambda i: i if dirn=='south-to-north' else 3929-i
    for pack in ledger:
        hit={i for i in found if pack['first']<=orient(i)<pack['end']}
        if not hit:continue
        f=out/(dirn+'-packet.zip')
        api='repos/'+os.environ['GITHUB_REPOSITORY']+'/actions/artifacts/'+str(int(pack['artifact']['id']))+'/zip'
        with f.open('wb') as save:
            subprocess.run(['gh','api',api],stdout=save,check=True)
        if sha(f)!=pack['artifact']['digest']:raise ValueError('changed original packet')
        with zipfile.ZipFile(f) as archive:
            raw=archive.read('blocks.json')
            if hashlib.sha256(raw).hexdigest()!=pack['manifestSHA256']:raise ValueError('wrong subset manifest')
            manifest=json.loads(raw)
            if manifest['identity']!=ck['identity']:raise ValueError('changed physical identity')
            for ent in manifest['blocks']:
                if not any(min(ent['nativeFirst'],ent['nativeLast'])<=i<=max(ent['nativeFirst'],ent['nativeLast']) for i in hit):continue
                file=out/'one-original-block.npz'
                file.write_bytes(archive.read(ent['name']))
                if sha(file)!=ent['sha256']:raise ValueError('wrong P7 coefficients')
                with np.load(file) as z:
                    for si,(i,tt,local) in enumerate(zip(z['native'],z['interval'],z['local'])):
                        if int(i) not in hit:continue
                        a,b=map(dyad,tt)
                        lo,hi=(a+(b-a)*dyad(v) for v in local)
                        if not lo<=anchor<=hi:continue
                        x=(anchor-lo)/(hi-lo)
                        poly=z['bernstein'][si,:,: ,0,0]
                        if poly.shape!=(8,ent['K']+1):raise ValueError('wrong angle order')
                        beta=[math.comb(7,k)*x**k*(1-x)**(7-k) for k in range(8)]
                        n=192
                        leading=[sum(v*dyad(y) for v,y in zip(beta,poly[:,j])) for j in range(n)]
                        a0=F(43,100);a1=dyad(.43);interval=sorted((a0,a1));sl=F(0);su=F(0)
                        for j in range(1,n):
                            # j=1 is decreasing; j>=2 is increasing throughout this interval.
                            q=sorted((1-a*a)*j*a**(j-1) for a in interval)
                            signed=sorted(leading[j]*w for w in q)
                            sl+=signed[0];su+=signed[1]
                        a=interval[1]
                        tail=dyad(np.max(abs(poly[:,n:]))) * a**(n-1)*(n-(n-1)*a)/(1-a)**2
                        root=sqrt_up(F(2)); rlo=F(2)/root
                        low=min((sl-tail)*rlo,(sl-tail)*root);high=max((su+tail)*rlo,(su+tail)*root)
                        candidates.append((low,high))
                        for n0,aa in enumerate((a0,a1)):
                            v=sum((1-aa*aa)*j*aa**(j-1)*leading[j] for j in range(1,n))
                            separate[n0].append((min((v-tail)*rlo,(v-tail)*root),max((v+tail)*rlo,(v+tail)*root)))
                        hashes.append([int(i),str(lo),str(hi),ent['sha256'],ent['K'],fine(root*tail,1)])
                file.unlink()
        f.unlink()
    if not candidates:raise ValueError('amplitude mark absent from selected P7 cells')
    low=max(c[0] for c in candidates);high=min(c[1] for c in candidates)
    if low>high:raise ValueError('inconsistent true values on a shared seam')
    boxes=[[fine(max(v[0] for v in a),-1),fine(min(v[1] for v in a),1)] for a in separate]
    return dict(lower=fine(low,-1),upper=fine(high,1),rational43over100=boxes[0],binary64=boxes[1],anchor=str(anchor),originalNode=2032,
                input=ENDPOINT[dirn],originalCells=hashes)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('weights','verified','forward','reverse','out'):p.add_argument(k,type=Path)
    o=p.parse_args();nodes,_=mesh_from(o.weights);o.out.mkdir(exist_ok=True,parents=True)
    data={d:read_wave(d,ck/'checkpoint.json',o.verified,nodes,o.out) for d,ck in
          [('south-to-north',o.forward),('north-to-south',o.reverse)]}
    (o.out/'true-high-amplitude-gauges.json').write_text(json.dumps(data,sort_keys=True)+'\n')
    print('TRUE_R623_HIGH_AMPLITUDE_GAUGES',json.dumps(data,sort_keys=True),flush=True)
