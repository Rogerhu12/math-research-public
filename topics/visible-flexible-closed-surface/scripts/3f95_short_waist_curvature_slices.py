"""Continue only the unpaid cooriented curvature tiles using the diameter bound of that same field."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    result=importlib.util.module_from_spec(spec);spec.loader.exec_module(result)
    return result


G=module('3f95_short_waist_cooriented_child_cover')
M=module('3f95_short_waist_correlated_radial')
S,T,I=G.S,G.T,G.I
M.T=T;M.S=S;M.I=I;M.box=G.box;M.rat=G.rat


def angular_tables(count,indices,ks,half):
    def trig(k,cos):
        n=((2*indices+1)*k+int(cos)*count)%(4*count)
        sign=np.where(n<=2*count,1.,-1.)*(-1)**(half*k)
        t=np.minimum(n%(2*count),2*count-n%(2*count))
        radius=(S.D.PI*k/(2*count)).h
        return (S.D.small_trig(I(t)*S.D.PI/(2*count))*I(sign)+I(-radius,radius))[None,:]
    co=[trig(int(k),True)[0] for k in ks];si=[trig(int(k),False)[0] for k in ks]
    modes=[]
    for order in range(3):
        c,s=((co,si),([-x for x in si],co),([-x for x in co],[-x for x in si]))[order]
        modes.append(T.stack([I(np.full(len(indices),int(order==0)))]+
                             [z*int(k)**order for z,k in zip(c+s,list(ks)*2)]))
    return (trig(1,True),trig(1,False),modes),trig(3,True),trig(3,False)


def principal(jets,curvature):
    v,u,a,b,d=jets[1:];n=S.cross(v,u)
    denom=S.norm2(n).sqrt()
    e,f,g=S.norm2(v),S.dot(v,u),S.norm2(u)
    l,m,h=[S.dot(x,n)/denom for x in (a,b,d)]
    out=[]
    for sgn in (-1,1):
        z=curvature*e+sgn*l
        out.extend([z.l,(z*(curvature*g+sgn*h)-(curvature*f+sgn*m).square()).l])
    return np.array([float(np.min(x)) for x in out])


def run(o):
    prev=json.loads(o.prior.read_text());v=prev['bounds']
    sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    assert sha(o.field)==prev['archive'] and prev['source']==sha(Path(G.__file__))
    radius=Q(o.radius);limit=G.rat(1/radius)
    assert 0<radius<=Q(37,100) and Q(float(v[3]))<(5*radius)**2
    assert v[1]>.37000000001 and v[2]<2 and v[4]>0 and v[6]>.37000000001 and v[7]>.86250000001
    assert prev['remaining']==len(prev['unpaid'])==len(set(map(tuple,prev['unpaid'])))
    coeff=T.Coeff(o.field,o.arc);assert coeff.sha==prev['field'];M.exact_at(coeff.arc)
    parent=S.F.Bound();charts={}
    for j,half,i in prev['unpaid']:
        charts.setdefault((j,half),[]).extend([(Q(i*o.split+t,prev['rad']*o.split),
                                                Q(i*o.split+t+1,prev['rad']*o.split)) for t in range(o.split)])
    worst=np.full(4,np.inf);unpaid=[];count=0
    for (j,half),spans in charts.items():
        root= (j%2==0);flat= (j>=2)
        assert all(l>max(S.d,Q(906,1000)) for l,h in spans)
        base=M.parts(parent,spans,root,flat,False)
        vol=S.rows([G.box(l,h) for l,h in spans])
        dr=G.extra(base,vol,flat,False,False)
        r,rv,rvv,z,zv,zvv,b,bs,bss,c,cs,css=base
        raw=([r,rv,rvv],[z,zv,zvv],[G.rat(S.eps)*x for x in (b,bs,bss)],
             [G.rat(S.eps)*x for x in (c,cs,css)])
        pars=coeff.params(spans,base,root,flat)
        # All derivatives of each signed angular frequency use the same cell center and half index.
        for first in range(0,o.angles,o.chunk):
            ids=np.arange(first,min(first+o.chunk,o.angles),dtype=np.int64)
            tb,cn,sn=angular_tables(o.angles,ids,coeff.ks,half)
            bare,delta,fit=G.physical(raw,cn,sn),G.physical(dr,cn,sn),T.jets(pars,tb)
            jets=[G.H.plus(G.H.plus(x,y),z) for x,y,z in zip(bare,delta,fit)]
            lo=principal(jets,limit);worst=np.minimum(worst,lo)
            if np.min(lo)<=0:unpaid.append([j,half,first,int(ids[-1]),lo.tolist()])
            count+=len(spans)*len(ids)
    assert count==prev['remaining']*o.split*o.angles
    return dict(field=coeff.sha,archive=prev['archive'],prior_sha=sha(o.prior),source=sha(Path(__file__)),
                radius=str(radius),bound_norm2=v[3],material_lower=prev['material_lower'],
                parent_half_rows=prev['remaining'],cells=count,lower=worst.tolist(),unpaid_chunks=len(unpaid),
                first=unpaid[:5],complete_geometry=not unpaid)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('field',type=Path);p.add_argument('prior',type=Path)
    p.add_argument('--split',type=int,default=2);p.add_argument('--angles',type=int,default=16384)
    p.add_argument('--arc',type=int,default=16000);p.add_argument('--chunk',type=int,default=256)
    p.add_argument('--radius',default='0.36875');p.add_argument('--receipt',type=Path)
    o=p.parse_args();r=run(o);print(json.dumps(r),flush=True)
    if o.receipt:o.receipt.write_text(json.dumps(r))
