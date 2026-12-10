"""Read the real material error for V_model = -2 q W(v_b,g_A)^(-3/2)."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import numpy as np

def sha(b):return hashlib.sha256(b).hexdigest()
def read(path,digest):
    b=path.read_bytes()
    if sha(b)!=digest:raise ValueError(str(path))
    return b

def calculate(geometry,gauss,clock):
    raw=read(geometry,'fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec')
    g=json.loads(gzip.decompress(raw))
    metric=sorted(json.loads(read(clock,'c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599')),key=lambda x:x['l'])
    read(gauss,'2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a')
    with np.load(gauss) as a:
        la,ra=a['left'],a['right'];F=a['upper'][0]+1.8850001e-9
        assert len(la)==12877 and a['width_X'][0]==0
    nd=np.array(g['nodes']);edges=np.array([v['l'] for v in metric]+[metric[-1]['r']]);s,n=edges[0],edges[-1]
    assert len(g['rows'])==4119 and len(metric)==3483 and len(nd)==4120 and np.array_equal(la[1:],ra[:-1])
    pts=np.unique(np.r_[la,ra,nd,edges,5.44,5.46]);pts=pts[(pts>=s)&(pts<=n)]
    l,r=pts[:-1],pts[1:];m=list(np.searchsorted(edges,l,'right')-1);e=list(np.searchsorted(nd,l,'right')-1)
    k=np.searchsorted(la,l,'right')-1
    assert np.all(k>=0) and np.all(la[k]<=l) and np.all(r<=ra[k])
    u=lambda x:np.nextafter(np.maximum(0,np.asarray(x))*(1+2e-8)+1e-140,np.inf)
    terms=[]
    for i,j,f,h,lo,hi in zip(e,m,F[k],r-l,l,r,strict=True):
        row=g['rows'][i];geom=row['G'];base=row['B'];met=metric[j]
        assert nd[i]<=lo<hi<=nd[i+1] and met['l']<=lo<hi<=met['r']
        p=row['jets'][:3];iw=u(max(geom['iw'],base['iw']));L=7./2048
        # Same original held, once only. v,p,a are in the reference metric.
        amp=1.715475e-7*bool(geom['shell'])
        v,pt,at=u(np.array(p)+amp*np.array([2.32*L**2,iw*2.32*L,iw*.789*L**2])*(1+2e-6))
        # Both model and actual use the same w_A. Only differences of the field enter.
        dw=u(2*v+(1+u(geom['ds']))*((3.08+pt)*pt+(1.44+at)*at))
        wlo=max(.6299,geom['W'])*(1-1e-9);joint=wlo-dw
        if joint<=.60:raise ValueError('comparison root')
        q=u(max(map(abs,met['q'])));w=u(min(1.726,geom['w']))
        f=min(u(f),u(row['F'][1]))
        cost=u(np.array([3*q*dw/joint**2.5,3*w*w*f/wlo**2.5]))
        terms.append(cost)
    terms=np.array(terms)
    dt=u(r-l)
    return l,r,dt,terms

def report(l,r,dt,t):
    up=lambda x:float(np.nextafter(x*(1+1e-7)+1e-140,np.inf))
    pieces=[]
    for mask in [np.ones(len(dt),bool),l<5.46,r>5.44]:
        pieces.append([up(np.sum(dt[mask]*t[mask,i])) for i in range(2)])
    cost=t.sum(1);s,n=l[0],r[-1];ms,mn=map(sum,pieces[1:])
    moments=[up(np.sum(dt[l<5.46]*(r[l<5.46]-s)*cost[l<5.46])*144.647),
             up(np.sum(dt[r>5.44]*(n-l[r>5.44])*cost[r>5.44])*47.444)]
    return dict(rows=len(l),massTerms=pieces,wholeMass=up(sum(pieces[0])),south=up(ms),north=up(mn),endpointMoment=moments)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for f in ['geometry','gauss','clock','output']:p.add_argument(f,type=Path)
    a=p.parse_args();l,r,h,t=calculate(a.geometry,a.gauss,a.clock)
    np.savez_compressed(a.output,l=l,r=r,rates=t)
    print(json.dumps(report(l,r,h,t)),sha(a.output.read_bytes()))
