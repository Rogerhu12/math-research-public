"""Separate the true curvature pressure and measured Gauss defect in optical columns."""
import argparse
import gzip
import hashlib
import io
import json
import math
from pathlib import Path
import zipfile
import numpy as np


def load(path, sha):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=sha:raise ValueError(str(path))
    return raw

def measure(geometry,gauss,clock):
    geom=json.loads(gzip.decompress(load(geometry,'fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec')))
    with zipfile.ZipFile(gauss) as arc:
        b=arc.read('negative-gauss-time-budgets.npz')
        assert hashlib.sha256(b).hexdigest()=='2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a'
    with np.load(io.BytesIO(b)) as z:
        la,ra,F=z['left'],z['right'],z['upper'][0]+1.8850001e-9
    assert len(geom['rows'])==4119 and len(la)==12877 and np.array_equal(la[1:],ra[:-1])
    met=sorted(json.loads(load(clock,'c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599')),key=lambda r:r['l'])
    e=np.array(geom['nodes']);c=np.array([r['l'] for r in met]+[met[-1]['r']])
    ends=np.unique(np.r_[e,c,la,ra]);ends=ends[(ends>=c[0])&(ends<=c[-1])]
    fees=[]; curvature=[]
    for l,r in zip(ends[:-1],ends[1:]):
        i,j,k=[np.searchsorted(f,l,'right')-1 for f in (e,c,la)]
        assert e[i]<=l<r<=e[i+1] and c[j]<=l<r<=c[j+1] and la[k]<=l<r<=ra[k]
        row=geom['rows'][i];cell=met[j];G=row['G']
        dt=r-l;ql=cell['q'][0];iq=dt/math.sqrt(ql) if ql>0 else np.inf
        if r-4.671418214845324<.0008:
            iq=min(iq,2*math.sqrt(dt/20.35))
        if 6.230920331079878-l<.0008:
            iq=min(iq,2*math.sqrt(dt/2.1964))
        if not math.isfinite(iq):raise ArithmeticError('uncovered q zero')
        # 1/Q<1.977; dx/dX = Q(r+ + r-)/2. All four groups share this leaf.
        f=min(F[k],row['F'][1])
        fee=3*min(G['w'],1.726)**3*f/max(G['W'],.6299)**1.5*iq
        fees.append(fee)
        curvature.append(2*dt*math.sqrt(max(0,cell['q'][1]))*min(G['w'],1.726)/math.sqrt(max(G['W'],.6299)))
    geometric=sum(fees)*(1+1e-7)
    return dict(rows=len(fees),geometric=geometric,
                curvatureMaterial=sum(curvature)*(1+1e-7),
                fourGroup=geometric*1.977/.7369748*4*1.433928**2*(1+1e-7),
                meanPair=geometric*2*(41/36)**2*(1+1e-7))

def main():
    p=argparse.ArgumentParser()
    for k in ('geometry','gauss','clock','out'):p.add_argument(k,type=Path)
    a=p.parse_args();res=measure(a.geometry,a.gauss,a.clock)
    a.out.write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res))
if __name__=='__main__':main()
