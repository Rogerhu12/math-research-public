"""Integrate the pure radial term of the two moderate Born sources.
The input is the signed physical metric archive used by R524. All angular dependence
has already disappeared from this term after division of the body density by Q.
"""
import argparse
import hashlib
import json
from decimal import Decimal, localcontext
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball, prefix

def high(a):
    return float(np.nextafter(np.max(a.c+a.r),np.inf))

def low(a):
    return float(np.nextafter(np.min(a.c-a.r),-np.inf))

def enclosure(a,b):
    return Ball.endpoints(np.nextafter(a,-np.inf),np.nextafter(b,np.inf))

def convolution(n):
    with localcontext() as ctx:
        ctx.prec=75
        def value(i):
            if i in (0,n):return 0.
            v=Decimal(i)/Decimal(n)
            return float((4-1/(v*(1-v))).exp())
        val=np.array([value(i) for i in range(n+1)])
    lo=np.minimum(val[:-1],val[1:])*(1-2e-15)
    hi=np.maximum(val[:-1],val[1:])*(1+2e-15)+1e-300
    gb=enclosure(lo,hi);gb=gb/(gb.sum()/n)
    return gb,prefix(gb)/n

def clock_packet(rows,root,t,s):
    out=[]
    for key,index in [('k',1),('kp',2)]:
        lower=np.full(len(t),np.inf);upper=np.full(len(t),-np.inf)
        for row in rows:
            l,r=row['l'],row['r']
            ids=np.where((s+r>=low(root)-3e-14)&(t+l<=high(root)+3e-14))[0]
            if len(ids)==0:continue
            left=np.maximum(l,np.nextafter(low(root)-s[ids],-np.inf))
            right=np.minimum(r,np.nextafter(high(root)-t[ids],np.inf))
            good=left<=right;ids=ids[good];left=left[good];right=right[good]
            if len(ids)==0:continue
            a,b=Ball(l),Ball(r);q=(2*enclosure(left,right)-a-b)/(b-a)
            coeff=[Ball.endpoints(*x) for x in row[key]]
            v=coeff[-1]
            for c in reversed(coeff[:-1]):v=c+q*v
            v=v+Ball(0.,row['remainder'][index])
            if key=='k':v=-v
            lower[ids]=np.minimum(lower[ids],v.c-v.r)
            upper[ids]=np.maximum(upper[ids],v.c+v.r)
        if not np.all(np.isfinite(lower+upper)):raise ValueError('missing material time interval')
        out.append(enclosure(lower,upper))
    return out

def observe(directory,n):
    if n<32 or n&(n-1):raise ValueError('require dyadic shape mesh')
    roots=directory/'roots.json';clock=directory/'metric.ndjson'
    if hashlib.sha256(roots.read_bytes()).hexdigest()!='09e60b969e3f7256ca72ca705ec467454b2f1e505b09bf0ab162a7c58700f418' or hashlib.sha256(clock.read_bytes()).hexdigest()!='ae8823bc76ff19d9a6b483fbdc94400c6a004cf5779ce0cf24422e81c9635ab2':raise ValueError('physical archive mismatch')
    root=Ball.endpoints(*json.loads(roots.read_text())[1]['root'])
    rows=[json.loads(i) for i in clock.read_text().splitlines()]
    # h=1/64, e=1/32; one shape cell has physical length dt=he/n.
    mesh=np.arange(2*n,37*n);dt=1/(2048*n);t=mesh*dt;s=(mesh+1)*dt
    q0,qp0=clock_packet(rows,root,t,s)
    g,F=convolution(n);shapes=[]
    for start in (2,8):
        value=Ball(np.zeros(len(t)));der=Ball(np.zeros(len(t)))
        for where,amp in [(start,1),(start+7,-2),(start+21,2),(start+28,-1)]:
            idx=mesh-where*n;inside=(0<=idx)&(idx<n)
            tc=np.where(idx>=n,1.,0.);tr=np.zeros(len(t))
            z=enclosure((F.c-F.r)[idx[inside]],(F.c+F.r)[idx[inside]+1])
            tc[inside]=z.c;tr[inside]=z.r
            sc=np.zeros(len(t));sr=sc.copy();sc[inside]=g.c[idx[inside]];sr[inside]=g.r[idx[inside]]
            value=value+amp*Ball(tc,tr);der=der+(2048*amp)*Ball(sc,sr)
        shapes.append((value,der))
    # Interpolate through the whole rectangle strictly enclosing both R540 selected points.
    radii=np.array([6.31627e-8,4.80249e-7])*(1+1e-14)
    q=q0;qp=qp0
    for radius,(value,der) in zip(radii,shapes):
        q=q+Ball(0.,radius)*value;qp=qp+Ball(0.,radius)*der
    qi=q.recip();basis=(qi*qi/ q.sqrt())/32
    prices=[];totAbs=Ball(0.);totEnd=Ball(0.);totPrefix=Ball(0.)
    for radius,(value,der) in zip(radii,shapes):
        row=basis*(2*qp*der-2.5*qp*qp*qi*value)
        prim=dt*prefix(row);maximum=Ball(high(Ball(prim.mag())))
        # Each subinterval partial is a fraction of its enclosing increment.
        # The convex hull of its two prefix bounds covers every such partial.
        total=dt*Ball(row.mag()).sum()
        end=prim.at(-1)
        prices.append({'derivativeIntegral':[low(end),high(end)],'maxPrefixAbs':high(maximum),'integralAbsDerivative':high(total)})
        totAbs=totAbs+total*radius;totEnd=totEnd+Ball(end.mag())*radius;totPrefix=totPrefix+maximum*radius
    gradient=Ball(0.);inverse=Ball(0.);speed=Ball(0.)
    for radius,(value,der) in zip(radii,shapes):
        inverse=inverse+radius*dt*Ball((.5*qi/q.sqrt()*value).mag()).sum()
        speed=speed+radius*dt*Ball((.5*value/q.sqrt()).mag()).sum()
        gradient=gradient+radius*dt*Ball(((der-1.5*qp*qi*value)*qi/q.sqrt()).mag()).sum()
    return dict(shapeCells=n,physicalCells=len(t),qLower=low(q),scalarSourcePartial=prices,variation=high(totAbs),endMagnitude=high(totEnd),prefixMagnitude=high(totPrefix),deltaInvZ=high(inverse),deltaZ=high(speed),deltaKprimeOverZ3=high(gradient))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('directory',type=Path);p.add_argument('--shape-cells',type=int,default=256)
    a=p.parse_args();print(json.dumps(observe(a.directory,a.shape_cells),indent=2))
