"""An exterior half-plane gives an exact broken-chord lower bound. Price all upper/lower material comparisons before building a zero set."""
from pathlib import Path
import sys,json
import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
import spherical as hemi
import tube
R=1.03;S=1.22;H=6.42;L=2.72;DY=.62
def lower(nu,nl):
    z=np.linspace(-1.,0.,nl)[:,None];u=2*np.pi*np.arange(nu)/nu
    rho=np.sqrt(1-z*z)
    N=np.stack(np.broadcast_arrays(rho*np.cos(u),rho*np.sin(u),z),axis=-1).reshape(-1,3)
    return np.array([0.,DY,0.])+S*N,N
def proc(src):
    tube.S=S;tube.H=H
    ph,_,_=tube.upper(src,12,48,17,0.);P,N,_=tube.upper(src,38,120,5,0.)
    Q,V=lower(48,13)
    return ph,lower(48,13),P[0],N[0]
def projected_cost(P,Q,mx,e,Z,A):
    f=np.array([-e[1],e[0],0.]);p=P@e;q=Q@e;pf=P@f;qf=Q@f
    up=P[:,2,None]-Z;dn=Z-Q[None,:,2];pe=p[:,None];qe=q[None,:]
    straight=(dn*pe+up*qe)/(dn+up)
    radius=np.hypot(p-A,P[:,2]-Z)[:,None]+np.hypot(q-A,Q[:,2]-Z)[None,:]
    cost=np.where(straight>=A,cdist(P,Q),np.hypot(radius,pf[:,None]-qf))
    return float(np.min(cost-mx))
def route(src,out):
    ph,(Q,V),P,N=proc(src);mx=np.maximum.reduce([cdist(x,Q) for x in ph])
    B=cKDTree(P+R*N);A=P-R*N;o=np.array([0.,DY,0.])
    # No information at the hard pieces is changed when these exterior centers are introduced.
    zs=[2.10,2.18,2.25,2.32,2.39];coords=np.arange(-5.,5.01,.08)
    records=[]
    for z in zs:
        C=np.stack(np.broadcast_arrays(coords[:,None],coords[None,:],z),axis=-1).reshape(-1,3)
        gap=B.query(C)[0]-2*R
        gap=np.minimum(gap,hemi.nearest(np.linalg.norm((C-o)[:,:2],axis=1),C[:,2],S+R,1.,0.)-2*R)
        diam=np.full(len(C),-np.inf)
        for block in np.array_split(A,12):diam=np.maximum(diam,cdist(C,block).max(axis=1))
        diam=np.maximum(diam,hemi.far(np.linalg.norm((C-o)[:,:2],axis=1),C[:,2],S-R,1.,0.))+2*R
        take=(gap>.025)&(diam<9.99);X=C[take]
        for deg in range(0,360,12):
            e=np.array([np.cos(np.deg2rad(deg)),np.sin(np.deg2rad(deg)),0.])
            val=X@e;idx=np.argmax(val);su=val[idx]
            # Original chord pairs need no added detour, including pairs whose farthest frame is the initial one.
            active=mx>cdist(ph[0],Q)+.00002
            mx0=np.where(active,mx,-1.e3)
            lo=-2.;hi=6.
            for _ in range(24):
                c=(lo+hi)/2
                if projected_cost(ph[0],Q,mx0,e,z,c)>.0001:hi=c
                else:lo=c
            price=hi
            records.append(dict(angle=deg,z=z,physical_required=price,core_required=price+R,
                     available_projection=float(su),coordinate=X[idx].tolist(),margin=float(su-price-R),
                     cheapest_chord_surplus=projected_cost(ph[0],Q,mx0,e,z,su-R)))
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    (out/'whole-spatial-plate-families.json').write_text(json.dumps(records,separators=(',',':')))
    print('TRUE_EXTERNAL_PLATES',len(records),sum(r['margin']>0 for r in records),
          json.dumps(sorted(records,key=lambda r:-r['margin'])[:5],separators=(',',':')),flush=True)
if __name__=='__main__':route(Path(sys.argv[1]),Path(sys.argv[2]))