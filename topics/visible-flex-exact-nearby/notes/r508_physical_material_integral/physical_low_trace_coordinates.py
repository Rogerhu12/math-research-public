"""Physical orthonormal cosine tests of the 17 frozen incident and opposite material traces."""
import argparse
import json
from pathlib import Path
import numpy as np
from complete_material_turning_traces import rows
from r508_material_scalar import Ball, Scalar, root_table, ballstack, dot_matrix
from verified_material_wave_panels import basis, ScalarAngular
from verified_finite_cap_trial import metric
from r508_material_field import scalar_fields


def projections(data, old, new, old_opp, new_opp, side):
    t=(4.671418214845624,6.230920331077978)[side]
    root=Ball(t,3e-15); l,r=root.hull(); n=4096;cs=root_table(n)
    clk=[a for a in map(json.loads,(data/'clock.ndjson').read_text().splitlines()) if a['l']<=l and r<=a['r']]
    if len(clk)!=1:raise ValueError('single reference clock cell required')
    w=metric(clk[0],l,r)[2].rng();J=w*w
    Z=Scalar(data/'meta.json',data/'jets.bin');A=ScalarAngular(Z,n,cs)
    i=Z.times.searchsorted(l,'right')-1
    if i<0 or r>Z.times[i+1]:raise ValueError('single scalar cell required')
    (v,va,_,_),(p,_,_,_)=scalar_fields(A,i,l,r,'after' if side else 'before')
    W=2*v.rng()-(p.rng()*p.rng()+va.rng()*va.rng())/J
    m=(J*W*W.sqrt()).recip()
    own,other=rows(old,new,root),rows(old_opp,new_opp,root)
    with np.load(data/'cols.npz') as f:
        if list(f['orders'])!=list(range(8,25)):raise ValueError('incomplete incident basis')
        for j in range(17):
            if j in (2,5):continue
            h=np.zeros(269);p=np.zeros(269)
            h[:65]=f['boundary'][:,j];p[:145]=(2*side-1)*f['flux'][0,0,:,j]
            own[j]=ballstack([Ball(h),Ball(p)])
    a=Ball(.43,2e-16);c=cs[0];den=1+a*a+2*a*c
    cx=((1+a*a)*c+2*a)/den
    chain=[Ball(np.ones(n)),cx]
    for j in range(2,16):chain.append(2*cx*chain[-1]-chain[-2])
    orth=ballstack([chain[0]]+[Ball(2.).sqrt()*x for x in chain[1:]])
    transpose=lambda f:Ball(f.c.T,np.broadcast_to(f.r,f.c.shape).T)
    F=basis(268,n,cs,2)[0];scale=10**10
    result={}
    for tag,fields in [('inc',own),('opp',other)]:
        for k,lab in [(0,'h'),(1,'p')]:
            cf=ballstack([z.at(k) for z in fields]);y=dot_matrix(cf,F)
            factor=m if k else Ball(1.)
            u=y*factor
            coord=dot_matrix(u*A.weight,transpose(orth))/n
            l1=Ball(cf.mag()).sum(axis=1)
            # Degree 268; the weight times cos(j*x(y)) (and m for p) is analytic
            # with modulus below 1000 on |Im y|=.044, j<=15. This covers all trapezoid aliases.
            coord+=Ball(0.,np.broadcast_to((l1*1e-60+1e-65).mag()[:,None],coord.c.shape))
            lower,upper=coord.hull()
            lo=np.floor(np.nextafter(lower*scale,-np.inf)).astype('int64')
            hi=np.ceil(np.nextafter(upper*scale,np.inf)).astype('int64')
            if max(np.max(np.abs(lo)),np.max(np.abs(hi)))>2**50:raise ValueError('coordinate scale')
            centers=lo+(hi-lo)//2;err=np.max(np.maximum(centers-lo,hi-centers))
            norm=(u*u*A.weight).sum(axis=1)/n+Ball(0.,((l1*l1)*1e-60+1e-65).mag())
            tails=norm-(coord*coord).sum(axis=1)
            tail=np.sqrt(np.maximum(0.,tails.hull()[1]))
            result[tag+lab]=dict(center=centers.tolist(),radius=int(err),
                                 complementL2=np.nextafter(tail,np.inf).tolist())
    return dict(side=side,indices=list(range(8,25)),low=list(range(16)),scale=scale,fields=result)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('data','old','new','old_opp','new_opp'):p.add_argument(k,type=Path)
    p.add_argument('side',type=int,choices=[0,1]);p.add_argument('output',type=Path)
    opts=vars(p.parse_args());out=opts.pop('output')
    d=projections(**opts);text=json.dumps(d,separators=(',',':'))+'\n';out.write_text(text)
    small={k:(v['radius'],max(v['complementL2'])) for k,v in d['fields'].items()}
    print(json.dumps(dict(side=d['side'],scale=d['scale'],ranges=small)),flush=True)
