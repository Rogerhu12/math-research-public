"""All-time Gram coefficients of the explicit C2 quintic interpolation of actual physical BVP states."""
import argparse
from fractions import Fraction as Q
import json
from math import comb
from pathlib import Path

import numpy as np

import curvature_witness as kw
import domain
import material_bounds as mb

I=mb.I


def times(n):
    val=[float(Q(-16,100)+Q(31*i,100*(n-1))) for i in range(n)]
    return sorted(val,key=lambda v:(v<0,abs(v)))


def weights(j,n):
    idx=np.arange(max(0,min(j-2,n-6)),max(0,min(j-2,n-6))+6)
    w=[]
    for k in idx:
        poly=[Q(1)]
        for l in idx:
            if k==l:continue
            new=[Q(0)]*(len(poly)+1)
            for m,co in enumerate(poly):
                new[m]+=co*Q(j-int(l),int(k-l));new[m+1]+=co/Q(int(k-l))
            poly=new
        w.append((poly[1],2*poly[2]))
    return idx,w


def true_metric(ref,arc,root,j,p,nAngles=192):
    J,R,S,T,C=domain.J,domain.R,domain.S,domain.T,domain.C
    tb=R.table(nAngles,ref.ks);co=R.trig(nAngles,3,True);si=R.trig(nAngles,3,False)
    out=[]
    for q in p:
        v=Q(1)-Q(float(q));sub=[(v,v)];top=j==0
        ph=C.parts(root,sub,top,False,v<=S.d)
        raw=T.jets(ref.params(sub,ph,top,False),tb)
        V,U,_,_,_=J.jets(ph,raw,co,si)
        E,G=R.even_mean(S.norm2(V)),R.even_mean(S.norm2(U))
        out.append([float(E.l.item()),float(E.h.item()),float(G.l.item()),float(G.h.item())])
    x=np.array(out)
    return I(x[:,0,None],x[:,1,None]),I(x[:,2,None],x[:,3,None])


def angular_derivative(X,ids):
    n=X.shape[1];weights=[]
    for j in ids:
        use,v,_=kw.weights(n,int(j))
        l,h=np.zeros(n),np.zeros(n);l[use],h[use]=v.l,v.h
        weights.append((l,h))
    lo,hi=np.moveaxis(np.array(weights),1,0)
    center=(lo+hi)/2;rad=np.nextafter(np.maximum(hi-center,center-lo),np.inf)
    z=np.moveaxis(X,1,0).reshape(n,-1)
    value=center@z
    mag=abs(center)@abs(z);err=rad@abs(z);gamma=4*n*np.finfo(float).eps
    loss=np.nextafter(gamma*mag+(1+gamma)*err+1e-270,np.inf)
    def form(x):return np.moveaxis(x.reshape(len(ids),len(X),3),0,1)
    return I(form(np.nextafter(value-loss,-np.inf)),form(np.nextafter(value+loss,np.inf)))


def dot(a,b):return sum(a[...,i]*b[...,i] for i in range(3))


def absolute(z):
    return I(np.minimum(np.minimum(abs(z.l),abs(z.h)),np.where(z.l*z.h<=0,0,np.inf)),
             np.maximum(abs(z.l),abs(z.h)))


def gram(E,F,G):
    return (absolute(E+G)+((E-G).square()+4*F.square()).sqrt())/2


def split(z):
    work=list(z);lo=[work[0]];hi=[work[-1]]
    while len(work)>1:
        work=[(a+b)/2 for a,b in zip(work,work[1:])]
        lo.append(work[0]);hi.append(work[-1])
    return lo,list(reversed(hi))


def enclosure(v,u,metric,depth):
    E,G=metric
    coefficients=[]
    for j in range(11):
        a=b=c=0
        for i in range(max(0,j-5),min(j,5)+1):
            k=j-i
            scale=domain.S.D.rat(Q(comb(5,i)*comb(5,k),comb(10,j)))
            a=a+scale*dot(v[i],v[k]);b=b+scale*dot(v[i],u[k]);c=c+scale*dot(u[i],u[k])
        coefficients.append((a/E-1,b/(E*G).sqrt(),c/G-1))
    work=[list(zip(*coefficients))]
    for _ in range(depth):
        work=[side for trio in work for side in zip(*(split(axis) for axis in trio))]
    return max(float(np.max(gram(a,b,c).h)) for block in work for a,b,c in zip(*block))


def main():
    p=argparse.ArgumentParser(description=__doc__);cmd=p.add_subparsers(dest="cmd",required=True)
    t=cmd.add_parser("times");t.add_argument("n",type=int)
    c=cmd.add_parser("price");c.add_argument("reference",type=Path);c.add_argument("states",type=Path);c.add_argument("out",type=Path)
    c.add_argument("--target",choices=domain.REFERENCES,required=True);c.add_argument("--n",type=int,required=True)
    c.add_argument("--latitudes",type=int,default=21);c.add_argument("--angles",type=int,default=41)
    c.add_argument("--offset",type=int,default=4);c.add_argument("--arc",type=int,default=16384);c.add_argument("--split",type=int,default=1)
    a=p.parse_args()
    if a.n<6:raise ValueError("six actual time nodes required")
    if a.cmd=="times":
        for v in times(a.n):print(repr(v))
        return
    coeff,archive=domain.REFERENCES[a.target]
    if domain.sha(a.reference)!=archive:raise ValueError("different metric container")
    ar=domain.T.Arc(a.arc);domain.C.exact_at(ar);ref=domain.J.Local(a.reference,ar)
    if ref.sha!=coeff:raise ValueError("different metric coefficients")
    root=domain.S.F.Bound();ordered=times(a.n);ix=np.argsort(ordered)
    st=json.loads((a.states/"receipt.json").read_text())
    if st["metric"]!=coeff:raise ValueError("different physical family")
    report=dict(target=a.target,metric=coeff,source=mb.digest(Path(__file__)),
                time_nodes=a.n,split=a.split,angles=a.angles,latitudes=a.latitudes,charts=[])
    for chart in (5,0):
        V=[];U=[];hashes=[]
        for i in ix:
            path=a.states/f"case-{i}-chart-{chart}.npz"
            if not path.is_file():raise ValueError(("missing time node",int(i),ordered[i]))
            ident=mb.digest(path)
            if not any(r["A"]==ordered[i] and r["chart"]==chart and r["archive"]==ident for r in st["positions"]):
                raise ValueError("physical state receipt differs")
            hashes.append(ident)
            with np.load(path,allow_pickle=False) as z:
                rad=z["p"];field=z["cartesian_jets"]
            ri=np.unique(np.round(np.linspace(0,len(rad)-1,a.latitudes)).astype(int))
            n=field.shape[2];ang=(np.arange(a.angles)*n//a.angles+a.offset)%n
            V.append(I(field[ri,1][:,ang]));U.append(angular_derivative(field[ri,0],ang))
        metric=true_metric(ref,ar,root,chart,rad[ri]);der=[]
        for j in range(a.n):
            ids,w=weights(j,a.n)
            pair=[]
            for arr in (V,U):
                pair.append(tuple(sum(domain.S.D.rat(h[k])*arr[i] for i,h in zip(ids,w)) for k in (0,1)))
            der.append(pair)
        peak=0.;per=[]
        for j in range(a.n-1):
            controls=[]
            for z,arr in enumerate((V,U)):
                x,y=arr[j],arr[j+1];d,e=der[j][z];f,g=der[j+1][z]
                controls.append((x,x+d/5,x+2*d/5+e/20,y-2*f/5+g/20,y-f/5,y))
            bound=enclosure(controls[0],controls[1],metric,a.split)
            per.append(bound);peak=max(peak,bound)
        row=dict(chart=chart,full_time_held_Gram_upper=peak,per_interval=per,
                 actual_fields=hashes,radial_indices=ri.tolist(),angular_indices=ang.tolist())
        report["charts"].append(row);print(json.dumps(row,allow_nan=False),flush=True)
    tmp=a.out.with_suffix(".tmp");tmp.write_text(json.dumps(report,allow_nan=False)+"\n");tmp.replace(a.out)


if __name__=="__main__":main()
