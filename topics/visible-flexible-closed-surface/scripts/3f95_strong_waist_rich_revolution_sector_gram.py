"""Bound a complete rotational-waist Gram on its exactly verified D3 fundamental sector."""
import argparse
import hashlib
import importlib.util
import json
import resource
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

spec=importlib.util.spec_from_file_location('whole',Path(__file__).with_name('3f95_strong_waist_rich_revolution_gram.py'))
F=importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)
C,T,S,I=F.C,F.T,F.S,F.I
ordinary_mean=C.mean


def threefold(path):
    with np.load(path,allow_pickle=False) as file:
        ks=file['ks']
        m=len(ks)
        if not np.array_equal(ks,np.arange(1,m+1)):raise ValueError('nonconsecutive physical spectrum')
        coeff=file['c'].reshape(-1,2*m+1,3)
        check=np.zeros_like(coeff)
        check[:,0,2]=coeff[:,0,2]
        for k in ks:
            if k%3==0:check[:,k,2]=coeff[:,k,2]
            else:
                check[:,k,0]=coeff[:,k,0]
                check[:,m+k,1]=coeff[:,k,0]*(1 if k%3==1 else -1)
        if not np.array_equal(check,coeff):raise ValueError(('non-D3 literal controls',str(path)))


def trig(n,k,cos):
    if n%6:raise ValueError('full angular lattice must divide into six congruent sectors')
    j=np.arange(n//6+1,dtype=np.int64)
    t=(4*j*int(k)+(n if cos else 0))%(4*n)
    p=t%(2*n);p=np.minimum(p,2*n-p)
    return (S.D.small_trig(I(p)*S.D.PI/(2*n))*I(np.where(t<=2*n,1.,-1.)))[None,:]


def table(n,ks):
    pairs=[(trig(n,k,True)[0],trig(n,k,False)[0]) for k in ks]
    layers=[]
    for order in range(3):
        cs=[];sn=[]
        for k,(c,s) in zip(ks,pairs,strict=True):
            x,y=((c,s),(-s,c),(-c,-s))[order]
            cs.append(x*int(k)**order);sn.append(y*int(k)**order)
        layers.append(T.stack([I(np.full(n//6+1,int(order==0)))]+cs+sn))
    return trig(n,1,True),trig(n,1,False),layers


def even_mean(x):
    # Reflected interior nodes complete one 2pi/3 period. Only invariant scalar
    # contractions of the reference E and G and of their radial derivatives
    # use this mean. The signed F is evaluated at each angular node.
    def whole(a):return np.concatenate([a,a[:,-2:0:-1]],axis=1)
    return ordinary_mean(I(whole(x.l),whole(x.h)))


def pack(rows):
    return [[a,b,str(l),str(h)] for a,b,l,h in rows]


def main():
    p=argparse.ArgumentParser()
    for name in ('parent','reference','field','out'):p.add_argument(name,type=Path)
    p.add_argument('--goal',type=float,required=True);p.add_argument('--rad',type=int,default=512)
    p.add_argument('--angles',nargs='+',type=int,default=[768,1152,1536,2304,3072,4608,6144])
    p.add_argument('--arc',type=int,default=32768)
    o=p.parse_args()
    for f in (o.parent,o.reference,o.field):threefold(f)
    C.mean=even_mean
    # All coefficient tensors use the identical fixed root and arc quadrature.
    # Share its enclosure and leave exact_at's scalar endpoints unchanged.
    from functools import lru_cache
    T.Arc=lru_cache(maxsize=1)(T.Arc)
    family=F.Family(o.parent,o.reference,o.field,o.arc)
    print(json.dumps(dict(stage='prepared',peak_RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)),flush=True)
    cs=[family.orig,family.corr,family.ref]
    identity=dict(parent=F.sha(o.parent),reference_archive=F.sha(o.reference),metric=family.ref.sha,
                  corrected_archive=F.sha(o.field),physical=family.amp,goal=o.goal,rad=o.rad,arc=o.arc,
                  angles=o.angles,consumer=F.sha(__file__),base_source=F.sha(F.__file__))
    levels=[];root=S.F.Bound();lower=peak=0.
    edges=sorted({Q(i,o.rad) for i in range(o.rad+1)}|{S.d,family.v,Q(1,10),Q(1,4),Q(1,2),Q(3,4)})
    rows=[(a,b,l,h) for a in (True,False) for b in (True,False) for l,h in zip(edges,edges[1:]) if not b or l>=family.v]
    paid=2*family.v;checkpoint=o.out.with_suffix('.state')
    if checkpoint.exists():
        old=json.loads(checkpoint.read_text())
        if old['identity']!=identity:raise ValueError('foreign interval checkpoint')
        levels=old['levels'];lower=old['lower'];peak=old['peak'];paid=Q(old['paid'])
        rows=[(a,b,Q(l),Q(h)) for a,b,l,h in old['rows']]
    for n in o.angles[len(levels):]:
        if not rows:break
        if paid+sum((h-l for _,_,l,h in rows),Q(0))!=4:raise ArithmeticError('radial cover on entry')
        partial=checkpoint.with_suffix('.partial')
        done=set()
        if partial.exists():
            rec=json.loads(partial.read_text())
            if rec['identity']!=identity:raise ValueError('different in-level job')
            if rec['n']==n:
                done=set(tuple(k) for k in rec['groups'])
                paid=Q(rec['paid']);peak=rec['peak'];lower=rec['lower']
            else:rec=None
        else:rec=None
        degree=2*max(4,*(len(x.ks) for x in cs))
        factor=1-(S.D.PI*degree/n).square()/2
        if factor.l<=0 or n<=2*max(4,len(family.ref.ks)):raise ArithmeticError('angular resolution')
        tb,tc,tr=[table(n,z.ks) for z in cs]
        cn,sn=trig(n,3,True),trig(n,3,False)
        missed=[(a,b,Q(l),Q(h)) for a,b,l,h in rec['unpaid']] if rec else []
        greatest=rec['greatest'] if rec else 0.;tested=len(rows)
        for side in (True,False):
            for flat in (True,False):
                for early in (True,False):
                    key=(side,flat,early)
                    if key in done:continue
                    selected=[(l,h) for a,b,l,h in rows if (a,b,h<=S.d)==(side,flat,early)]
                    for i in range(0,len(selected),4):
                        sub=selected[i:i+4];mid=[((l+h)/2,(l+h)/2) for l,h in sub]
                        vals=[]
                        for deriv,seq in enumerate((mid,sub)):
                            ph=C.parts(root,seq,side,flat,early)
                            jets=family.jet(seq,ph,side,flat,tb,tc)
                            ref=T.jets(family.ref.params(seq,ph,side,flat),tr)
                            vals.append(C.sheet(ph,cn,sn,jets,ref,der=bool(deriv)))
                        (cen,e0,g0),(diff,e,g)=vals
                        lower=max(lower,C.raylow(cen[0]/e0,cen[1]/(e0*g0).sqrt(),cen[2]/g0))
                        span=S.rows([C.rat((h-l)/2) for l,h in sub]);dx=I(-span.h,span.h)
                        a,b,c=[z+dx*d for z,d in zip(cen,diff,strict=True)]
                        a=a/e;b=b/(e*g).sqrt();c=c/g
                        norm=((a+c).square().sqrt()+((a-c).square()+4*b.square()).sqrt())/(2*factor)
                        for ub,(l,h) in zip(np.max(norm.h,axis=1),sub,strict=True):
                            if not np.isfinite(ub):raise ArithmeticError('nonfinite upper')
                            greatest=max(greatest,float(ub))
                            if ub<=o.goal:peak=max(peak,float(ub));paid+=h-l
                            else:missed.append((side,flat,l,h))
                    done.add(key)
                    groupstate=dict(identity=identity,n=n,groups=sorted(done),paid=str(paid),peak=peak,lower=lower,
                                    greatest=greatest,unpaid=pack(missed))
                    tpath=partial.with_suffix('.part-tmp')
                    tpath.write_text(json.dumps(groupstate));tpath.replace(partial)
        rows=[(a,b,x,y) for a,b,l,h in missed for x,y in ((l,(l+h)/2),((l+h)/2,h))]
        if paid+sum((h-l for _,_,l,h in rows),Q(0))!=4:raise ArithmeticError('radial cover on exit')
        levels.append(dict(angles=n,sector_nodes=n//6+1,rows=tested,unpaid=len(missed),
                           upper=max(peak,greatest),lower=lower,paid=str(paid)))
        tmp=checkpoint.with_suffix('.pending')
        tmp.write_text(json.dumps(dict(identity=identity,levels=levels,lower=lower,peak=peak,paid=str(paid),rows=pack(rows))))
        tmp.replace(checkpoint)
        print(json.dumps(levels[-1]),flush=True)
        if lower>o.goal:break
    result=dict(**identity,whole=not rows,history=levels,lower=lower,upper=levels[-1]['upper'])
    o.out.write_text(json.dumps(result));print(json.dumps(result),flush=True)


if __name__=='__main__':
    main()
