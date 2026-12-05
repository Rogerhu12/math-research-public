"""Bound the actual C2 gluing error from both exact spindle rims into their mixed collars at all times."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
import r939_refine_only_the_unresolved_spindle_curvature_boxes_and_include_the_exact_compact_normal_fields as ref
c=ref.c;a=ref.a


def box(lo,hi):
    if isinstance(lo,F):lo=a.av(lo);hi=a.av(hi)
    else:lo=arb(float(lo));hi=arb(float(hi))
    return arb((lo+hi)/2,(hi-lo)/2)


def split(X):
    row=[X]
    for i in range(1,len(X)):row.append((row[-1][:-1]+row[-1][1:])/2)
    return np.stack([q[0] for q in row]),np.stack([q[-1] for q in row[::-1]])


def restrict(q,i,n):
    for l in reversed(range(n)):q=split(q)[(i>>l)&1]
    return q


def arange(v):
    return [box(min(q),max(q)) for q in v.T]


def mm(A,B):
    return [[sum(v*w for v,w in zip(r,k)) for k in zip(*B)] for r in A]


def product(A,x):
    return [sum(q*p for q,p in zip(row,x)) for row in A]


def rotation(qu,angle):
    x,y,z,w=qu;den=sum(v**2 for v in qu)
    if not den>0:raise ArithmeticError('quaternion')
    q=[[1-2*(y*y+z*z)/den,2*(x*y-z*w)/den,2*(x*z+y*w)/den],
       [2*(x*y+z*w)/den,1-2*(x*x+z*z)/den,2*(y*z-x*w)/den],
       [2*(x*z-y*w)/den,2*(y*z+x*w)/den,1-2*(x*x+y*y)/den]]
    co,si=angle.cos(),angle.sin()
    return mm(q,[[co,-si,0],[si,co,0],[0,0,1]])


def cap_fields(S,h,k,rot,side,angle,theta,nodes,position):
    ca,sa=theta.cos(),theta.sin();beta=side*angle-k;cb,sb=beta.cos(),beta.sin()
    x=sa*cb;d=(1-x**2).sqrt()
    fp=((1-h**2*x**2)/(1-x**2)).sqrt()
    psi=(sa*sb/ca).atan()/h;co,si=psi.cos(),psi.sin()
    def derivative(xj,pj):
        dj=-x*xj/d
        return product(rot,[S*fp*xj,S*h*(dj*si+d*co*pj),S*h*(dj*co-d*si*pj)])
    js=derivative(-side*ca*cb/S,-side*sb/(S*h*d**2))
    ju=derivative(-side*sa*sb,side*sa*ca*cb/(h*d**2))
    if not position:return js,ju
    # Integrate the real incomplete elliptic first coordinate directly on [0,1].
    # nodes contains closed rational cells for v^2. Intervals enclose the averaged integrand.
    f=sum((1+(1-h**2)*x**2*v/(1-x**2*v)).sqrt() for v in nodes)/len(nodes)
    jp=product(rot,[S*x*f,S*h*d*si,S*h*(d*co-1)])
    return jp


def rim_controls(q,z,e):
    import math
    den=1<<29;n=q.shape[1]-1
    weights=[F(math.comb(n,j))*z**j*(1-z)**(n-j) for j in range(n+1)]
    w=np.array([int(p*den) for p in weights],dtype=np.int64)
    qt=q.astype(object)
    raw=np.asarray(sum(qt[:,i]*int(w[i]) for i in range(len(w)))//den,dtype=np.int64)
    # Each original radial control has error e. The nonnegative weights sum exactly to one.
    radius=e+1+(np.abs(q).max(axis=(0,1))*(n+1)+den-1)//den
    return raw,radius


def correction_jets(delta,side,pole,inner,S,rows,coeff):
    low,high=sorted([side*(pole-inner*S),side*(pole-(inner+delta)*S)])
    result=[arb(0) for _ in range(6)]
    for row,cw in zip(rows,coeff):
        if not cw:continue
        sc,ws,wu,ls,lu=map(a.frac,[row[0],row[3],row[4],row[6],row[7]])
        dist=max(F(0),low-sc,sc-high)
        ec=1-dist**2/ws**2
        if ec<=0:continue
        e=a.av(ec);ps=2/a.av(ws);pu=2*e.sqrt()/a.av(wu)
        pss=2/a.av(ws**2);puu=2/a.av(wu**2)
        ls=a.av(abs(ls));lu=a.av(abs(lu));L=ls*a.av(ws)+lu*a.av(wu)*e.sqrt()
        q=L**2/2;qs=L*ls;qu=L*lu
        w=e**4;ds=4*e**3*ps;du=4*e**3*pu
        ss=12*e**2*ps**2+4*e**3*pss
        su=12*e**2*ps*pu;uu=12*e**2*pu**2+4*e**3*puu
        vals=(w*q,ds*q+w*qs,du*q+w*qu,ss*q+2*ds*qs+w*ls**2,
              su*q+ds*qu+du*qs+w*ls*lu,uu*q+2*du*qu+w*(lu**2+L*lu))
        amp=a.av(abs(a.frac(cw)))*sum(a.av(a.frac(x))**2 for x in row[8:11]).sqrt()
        result=[old+amp*v for old,v in zip(result,vals)]
    return result


def test_width(delta,entry,B0,S,inner,extra):
    w=delta/a.av(F(239999999,1000000000));S0=a.av(S);d=w
    # Quintic transition and its first two one-sided radial derivatives.
    weight=10*d**3
    ws=30*d**2/(a.av(F(239999999,1000000000))*S0)
    wss=60*d/(a.av(F(239999999,1000000000))*S0)**2
    P=S0*a.av(inner).sin();Pmax=S0*(a.av(inner)+delta).sin()
    m0,ms,mu=[a.av(F(x)) for x in entry['rim_ceilings']]
    css,csu,cuu=[a.av(F(x)) for x in entry['second_mismatch_ceilings']]
    distance=S0*delta
    d0=m0+distance*ms+distance**2*css/2
    ds=ms+distance*css;du=mu+distance*csu
    es=ws*d0+weight*ds+extra[1];eu=weight*du+extra[2]
    q=(es**2+(eu/P)**2).sqrt()
    hss=wss*d0+2*ws*ds+weight*css+extra[3]
    hsu=(ws*du+weight*csu+extra[4])/P+eu/P**2
    huu=(weight*cuu+extra[5]+Pmax*es)/P**2
    H=(hss+huu+abs(hss-huu))/2+hsu
    if not q<1:return None
    return (B0+H)/(1-q)**2


def run(cfg,out):
    ctx.prec=120;depth=cfg['time_level'];na=cfg['angles'];B=arb('1.3875');pad=F(1,20)
    with np.load('input/movie-0.npz') as z:
        s=list(map(a.frac,z['s']));t=list(map(a.frac,z['times']))
        S=a.frac(z['S']);pole=a.frac(z['pole']);inner=a.frac(z['inner']);outer=a.frac(z['outer'])
        # The defining gate uses the stored dyadic outer−inner, including its rounding convention.
        width=outer-inner
        T=a.spline_controls(z['times'])
        Poses=[(T@a.fractions(z[f'C_{k}']),T@a.fractions(z[f'quat_{k}']),
                T@a.fractions(z[f'h_phase_yaw_{k}'])) for k in (0,1)]
    with np.load('atlas/time-radial-fourier-enclosures.npz') as z:
        f=[z[f'field_{j}'] for j in range(3)];er=[z[f'error_{j}'] for j in range(3)];ix=z['radial_indices']
    with np.load('repaired/normal-fields.npz') as z:cor=z['rows'];cw=z['coefficients']
    report=dict(source=47495688726,time_slices=(len(t)-1)*2**depth,angles=na,directed_strips=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save();nodes=[box(F(i*i,32**2),F((i+1)**2,32**2)) for i in range(32)]
    # Use actual angular midlines for position, full closed sectors for the two tangent differences.
    tables=c.lookup(na,f[0].shape[-3]);ids=np.arange(na);du=arb.pi()/na
    for capid,sg in enumerate((-1,1)):
        rim=sg*(pole-inner*S);other=sg*(pole-(inner+pad)*S);lo,hi=sorted((rim,other))
        active=[row for row,wc in zip(cor,cw) if wc and lo<a.frac(row[0])+a.frac(row[3]) and hi>a.frac(row[0])-a.frac(row[3])]
        selected=[i for i,j in enumerate(ix) if s[j]<=hi and s[j+1]>=lo]
        i=next(i for i,j in enumerate(ix) if s[j]<=rim<=s[j+1])
        j=ix[i];v=(rim-s[j])/(s[j+1]-s[j])
        Fmax=[]
        for field,p in [(2,0),(1,1),(0,2)]:
            Fmax.append(a.derivative_bound(f[field][:,:,selected],er[field],p))
        C,Q,par=Poses[capid]
        hlo=min(par[:,:,0].flat);hhi=max(par[:,:,0].flat)
        angle=a.av(inner+pad);e=angle.sin()**2;S0=a.av(S)
        kval=[]
        for h in [a.av(hlo),a.av(hhi)]:
            for v2 in [arb(0),e]:
                k=h/S0*((1-v2)/(1-h**2*v2)).sqrt()
                kval.extend([k,1/(S0**2*k)])
        B0=arb(max(int(np.ceil(float(x.upper())*1e9))+1 for x in kval))/10**9
        assert all(x<B0 for x in kval)
        Pmax=S0*angle.sin()
        second=[Fmax[0]+B0,Fmax[1]+1+B0*Pmax,Fmax[2]+Pmax+B0*Pmax**2]
        def ceiling(q):
            k=int(np.ceil(float(q.upper())*1e7))+2
            assert q<arb(k)/10**7
            return str(F(k,10**7))
        record=dict(side=sg,input_radial_cell=int(j),overlapping_physical_supports=len(active),extended_cap_curvature=ceiling(B0),
                    second_mismatch_ceilings=[ceiling(d) for d in second])
        maxima=[0.,0.,0.]
        for ep in range(len(t)-1):
            vals=[];errs=[]
            for jj in range(2):
                val,ee=rim_controls(f[jj][ep,:,i],v,er[jj])
                vals.append(val);errs.append(ee)
            for ti in range(2**depth):
                cp=restrict(C[ep],ti,depth);qu=arange(restrict(Q[ep],ti,depth));hp=arange(restrict(par[ep],ti,depth))
                h,k,yaw=hp;rot=rotation(qu,k+yaw)
                q=[ref.subpieces(vv,ti,depth,0)[:,None].copy() for vv in vals]
                cfix=np.array([int(w*a.Q) for w in cp.flat],np.int64).reshape(4,3)
                q[0][:,0,0,:,0]-=cfix
                err=[z+3*depth+1 for z in errs]
                zero=c.angular(q[0],err[0],0,tables,na)
                su=ref.jets(q[0],err[0],[1],tables,na,ids)[0]
                ss=ref.jets(q[1],err[1],[0],tables,na,ids)[0]
                for ang in range(na):
                    u=(2*ang+1)*arb.pi()/na
                    pc=cap_fields(S0,h,k,rot,sg,u,a.av(inner),nodes,True)
                    tc,vc=cap_fields(S0,h,k,rot,sg,arb(u,du),a.av(inner),nodes,False)
                    def normdiff(x,y):
                        return sum(abs(box(x[0][ang,l],x[1][ang,l])-y[l]).upper()**2 for l in range(3)).sqrt()
                    ds=normdiff(ss,tc);da=normdiff(su,vc);dp=normdiff(zero,pc)+du*da
                    for jmax,x in enumerate([dp,ds,da]):
                        if not x<arb(maxima[jmax]):
                            maxima[jmax]=np.nextafter(float(x.upper()),np.inf)
                            assert x<arb(float(maxima[jmax]))
        record['rim_ceilings']=[ceiling(arb(w)) for w in maxima]
        # Conservative positive rational lower bound for the exact stored transition width.
        assert width>=F(239999999,1000000000)
        good=None
        for amount in range(1,2001):
            d=F(amount,40000);extra=correction_jets(d,sg,pole,inner,S,cor,cw)
            k=test_width(a.av(d),record,a.av(F(record['extended_cap_curvature'])),S,inner,extra)
            if k is None or not k<B:break
            good=[str(d),str(k)]
        record['proved_angular_width']=good
        report['directed_strips'].append(record);save()
        print('SPINDLE_TRUE_MIXED_STRIP',json.dumps(record),flush=True)

if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
