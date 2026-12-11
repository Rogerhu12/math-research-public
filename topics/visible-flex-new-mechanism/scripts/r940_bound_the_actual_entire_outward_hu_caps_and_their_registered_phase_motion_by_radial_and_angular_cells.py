"""Outward integer intervals for the actual complete two-lobe cap, including the positive circle clock."""
from fractions import Fraction as Q
from math import isqrt,factorial,comb
import numpy as np
S=1<<48
def rat(x):
    return x if isinstance(x,(int,Q)) else Q.from_float(float(x))
def I(q):
    q=Q(q);return (q.numerator*S//q.denominator,-((-q.numerator*S)//q.denominator))
def span(q,r):return (I(q)[0],I(r)[1])
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[1],-a[0])
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    v=[q*r for q in a for r in b];return (min(v)//S,-((-max(v))//S))
def div(a,b):
    if b[0]<=0:raise ArithmeticError(('interval denominator',a,b))
    return (min(x*S//y for x in a for y in b),max(-((-x*S)//y) for x in a for y in b))
def square(a):
    j=max(abs(t) for t in a);i=0 if a[0]<=0<=a[1] else min(abs(t) for t in a)
    return (i*i//S,-((-j*j)//S))
def root(q):
    l=isqrt(max(0,q[0])*S);a=max(0,q[1])*S;u=isqrt(a)
    return (l,u+(u*u<a))
def intersect(a,b):
    q=(max(a[0],b[0]),min(a[1],b[1]))
    if q[0]>q[1]:raise ValueError(('disjoint equal quantities',a,b))
    return q
def unite(a,b):return (min(a[0],b[0]),max(a[1],b[1]))
ZERO=I(0);ONE=I(1)
PI=span(Q(31415926535897932,10**16),Q(31415926535897933,10**16))

def factors(x): # exact turn coordinate modulo 1; enclose both trig values
    v=x%1;k=(4*v+Q(1,2)).numerator//(4*v+Q(1,2)).denominator
    w=2*(v-Q(k,4));a=mul(I(w),PI);aa=square(a)
    sy=a;cy=ONE;s=a;c=ONE
    for j in range(1,11):
        s=neg(div(mul(s,aa),I(2*j*(2*j+1))));sy=add(sy,s)
        c=neg(div(mul(c,aa),I((2*j-1)*2*j)));cy=add(cy,c)
    err=I(Q(1,factorial(21)))[1];cy=add(cy,(-err,err));sy=add(sy,(-err,err))
    return [(cy,sy),(neg(sy),cy),(neg(cy),neg(sy)),(sy,neg(cy))][k%4]
def real_angle(x):
    m=max(map(abs,x));err=I((Q(m,S)**3)/6)[1]
    si=intersect(add(x,(-err,err)),(-S,S));co=intersect(sub(ONE,div(square(x),I(2))),(-S,S)) if m==0 else (max(-S,S-I(Q(m,S)**2/2)[1]),S)
    return co,si
def cut(t):
    t=min(Q(1),max(Q(0),t));return 1-t**3*(10-15*t+6*t*t)

def local_controls(rows,knots,l,r):
    # Change to the Bernstein basis exactly on a single nonzero knot span.
    d=5;B=[];samples=[]
    for j in range(6):
        t=Q(j,5);x=l+(r-l)*t;v=[Q(int(knots[i]<=x<knots[i+1])) for i in range(len(knots)-1)]
        if x==knots[-1]:v=[Q(0)]*len(v)
        for k in range(1,6):
            v=[(v[i]*(x-knots[i])/(knots[i+k]-knots[i]) if knots[i+k]>knots[i] else 0)
              +(v[i+1]*(knots[i+k+1]-x)/(knots[i+k+1]-knots[i+1]) if knots[i+k+1]>knots[i+1] else 0)
               for i in range(len(v)-1)]
        B.append([comb(d,i)*t**i*(1-t)**(d-i) for i in range(6)])
        samples.append([sum(z*w for z,w in zip(v[3:-3],row)) for row in rows])
    for k in range(6):
        j=next(j for j in range(k,6) if B[j][k]);B[k],B[j]=B[j],B[k];samples[k],samples[j]=samples[j],samples[k]
        q=B[k][k];B[k]=[a/q for a in B[k]];samples[k]=[a/q for a in samples[k]]
        for j in range(6):
            if j==k:continue
            q=B[j][k];B[j]=[a-q*b for a,b in zip(B[j],B[k])];samples[j]=[a-q*b for a,b in zip(samples[j],samples[k])]
    return [span(min(v),max(v)) for v in zip(*samples)]

def certify(c,a,b,nraw,kmax,npart=8,nt=256):
    a,b=map(rat,(a,b));alpha,dx,dz=map(rat,c[-3:])
    # For the exact sine/cosine of a fixed tilt use its tighter rational Taylor bounds.
    co=span(sum((-1)**j*alpha**(2*j)/factorial(2*j) for j in range(11))-abs(alpha)**22/factorial(22),
            sum((-1)**j*alpha**(2*j)/factorial(2*j) for j in range(11))+abs(alpha)**22/factorial(22))
    si=span(sum((-1)**j*alpha**(2*j+1)/factorial(2*j+1) for j in range(11))-abs(alpha)**23/factorial(23),
            sum((-1)**j*alpha**(2*j+1)/factorial(2*j+1) for j in range(11))+abs(alpha)**23/factorial(23))
    N=nraw-6;rows=[list(map(rat,x)) for x in c[:-3].reshape(-1,N)]
    labels=[(k,t) for k in range(kmax+1) for t in range(3) if k or t!=1];assert len(rows)==len(labels)
    edges=list(map(rat,np.linspace(0,1,nraw-4)));knots=[Q(0)]*5+edges+[Q(1)]*5
    trig=[]
    for j in range(nt):
        block=[]
        for k in range(kmax+1):
            cs,sn=factors(Q(k*(2*j+1),2*nt));er=mul(I(Q(k,nt)),PI)[1]
            block.append((intersect(add(cs,(-er,er)),(-S,S)),intersect(add(sn,(-er,er)),(-S,S))))
        trig.append(block)
    domains=[(Q(0),a,[(0,0)]*len(rows))]
    for lo,hi in zip(edges,edges[1:]):
        for j in range(npart):
            x=lo+(hi-lo)*j/npart;y=lo+(hi-lo)*(j+1)/npart
            domains.append((a+(b-a)*x,a+(b-a)*y,local_controls(rows,knots,x,y)))
    domains.append((b,Q(106,100),[(0,0)]*len(rows)))
    upper=I(0)[1];rawmod=clockmod=0;mind=S;bad=0;witness={};width=div(mul(I(2),PI),I(nt))
    for l,r,vals in domains:
        R=span(l,r);zref=span(Q(315,1000),Q(315,1000)+min(Q(67,100),Q(141,100)*(Q(106,100)-l)
                                                              if l>=Q(595,1000) else Q(67,100)))
        hz=span(-Q(1,10**40),min(Q(68,100),Q(28,10)*r+Q(1,10**40)))
        H=span(cut((r-a)/(rat(.69)-a)),cut((l-a)/(rat(.69)-a)))
        dataset=[];speeds=[]
        for modes in trig:
            cs,sn=modes[1]
            dr=dt=dz0=dru=dtu=dzu=ZERO
            for (k,t),val in zip(labels,vals):
                ck,sk=modes[k]
                if t==0:dr=add(dr,mul(val,ck));dru=sub(dru,mul(I(k),mul(val,sk)))
                elif t==1:dt=add(dt,mul(val,sk));dtu=add(dtu,mul(I(k),mul(val,ck)))
                else:dz0=add(dz0,mul(val,ck));dzu=sub(dzu,mul(I(k),mul(val,sk)))
            cev=mul(H,add(add(mul(sub(co,ONE),mul(R,cs)),mul(si,hz)),I(dx)))
            he=add(dr,mul(cev,cs));ht=sub(dt,mul(cev,sn))
            vz=sub(mul(H,sub(sub(mul(si,mul(R,cs)),mul(sub(co,ONE),hz)),I(dz))),dz0)
            norm=root(add(add(square(add(R,he)),square(ht)),square(add(zref,vz))))[1]
            if norm>upper:upper=norm;witness['maximum_radius_cell']=[float(l),float(r)]
            dataset.append((he,ht,vz))
            if r<=a or l>=b:speed=ONE
            else:
                q=mul(H,mul(sub(co,ONE),sn))
                Te=sub(div(sub(dru,dt),R),mul(q,cs));Tt=add(ONE,add(div(add(dr,dtu),R),mul(q,sn)))
                Tz=add(div(dzu,R),mul(H,mul(si,sn)))
                speed=root(add(square(Te),add(square(Tt),square(Tz))))
            speeds.append(speed)
        mind=min(mind,min(x[0] for x in speeds))
        mean=div((sum(x[0] for x in speeds),sum(x[1] for x in speeds)),I(nt))
        if mean[0]<=0:bad+=1;continue
        step=[mul(width,sub(div(s,mean),ONE)) for s in speeds]
        # Reflection in the meridian gives exactly zero phase defect at 0, pi and 2pi.
        shifts=[None]*nt
        for lo,hi in ((0,nt//2),(nt//2,nt)):
            prefix=[ZERO];suffix=[ZERO]
            for j in range(lo,hi):prefix.append(add(prefix[-1],step[j]))
            for j in reversed(range(lo,hi)):suffix.append(sub(suffix[-1],step[j]))
            for j in range(lo,hi):
                delta=step[j];piece=unite(ZERO,delta)
                pa=add(prefix[j-lo],piece);pb=sub(suffix[hi-j-1],piece)
                shifts[j]=neg(intersect(pa,pb))
        def diameter(cells):
            united=[(min(v[i][0] for v in cells),max(v[i][1] for v in cells)) for i in range(3)]
            return root(add(square((0,united[0][1]-united[0][0])),add(square((0,united[1][1]-united[1][0])),
                     square((0,united[2][1]-united[2][0])))))[1]
        rawmod=max(rawmod,diameter(dataset));adjusted=[]
        for (he,ht,vz),delta in zip(dataset,shifts):
            co1,si1=real_angle(delta)
            adjusted.append((add(mul(sub(co1,ONE),R),sub(mul(co1,he),mul(si1,ht))),
                             add(mul(si1,add(R,he)),mul(co1,ht)),vz))
        clockmod=max(clockmod,diameter(adjusted))
    side=root(add(square(I(Q(1351,1000))),square(I(Q(315,1000)))))[1]
    # Every reported numerator is a strict integer bound in units 2^-48.
    return dict(scale=2**48,cap_radius_upper=upper,diameter_upper=2*max(side,upper),
         raw_material_motion_upper=rawmod if not bad else None,arclength_material_motion_upper=clockmod if mind>0 and not bad else None,
         least_normalized_tangent_speed=mind,angular_clock_unresolved_radial_cells=bad,
         radial_cells=len(domains),angular_cells=nt,locations=witness)

def main(paths):
    from pathlib import Path
    import json,sys,importlib.util
    f,p,pc,lb,driver,parent,raw,output=map(Path,paths)
    def module(x,k):
        spec=importlib.util.spec_from_file_location(k,x);mod=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod);return mod
    F,P,C,B,D=[module(x,k) for x,k in zip((f,p,pc,lb,driver),'FPCBD')]
    rad=D.reference(F,P,C,B,raw)
    records=next(parent.rglob('outward-complete-phases.json'));rawrows=json.loads(records.read_text())
    clock=next(parent.rglob('complete-arclength-cap-movie.json'))
    cn=len(json.loads(clock.read_text())['accepted']);jobs=[('circumference-'+str(cn),clock.parent/('complete-arclength-cap-%02d.npz'%cn))]
    for row in rawrows:
        if row.get('scale_power_of_two')!=0:continue
        if not isinstance(row.get('candidate'),str):continue
        matches=list(parent.rglob(Path(row['candidate']).name))
        if matches:jobs.append(('raw-'+str(len(jobs)),matches[0]))
    if len(jobs)==1:
        jobs+= [('raw-last',x) for x in sorted(parent.rglob('outward-paired-15-0.npz'))]
    output.mkdir(parents=True,exist_ok=True);out={}
    for label,path in jobs:
        data=np.load(path)
        key=next((k for k in ('coefficient','c','candidate') if k in data and data[k].ndim==1 and len(data[k])==183),None)
        if key is None:raise ValueError((str(path),[(k,data[k].shape) for k in data]))
        result=certify(data[key],rad.a,rad.b,15,6)
        result['file']=path.name
        out[label]=result
        (output/'entire-cap-diameter-and-all-compensated-material-phases.json').write_text(json.dumps(out,indent=2))
        print(label,path.name,{k:val/S for k,val in result.items() if k.endswith(('_upper','_speed')) and val is not None},flush=True)

if __name__=='__main__':
    import sys
    main(sys.argv[1:])
