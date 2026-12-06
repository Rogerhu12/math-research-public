"""An outward norming set for one whole continuous prefix of a stored spindle movie."""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path
from functools import lru_cache
from math import comb
import numpy as np
from flint import arb,ctx
import r940_certify_the_normal_tube_over_every_material_latitude_azimuth_and_time_of_the_actual_extended_capped_spindle_motion as cover

h=cover.h;I=h.I;A=h.A
ctx.prec=185


def values(row,y,degree):
    weights=[I(comb(degree,j))*product(y,j)*product(1-y,degree-j) for j in range(degree+1)]
    return sum((v[:,None,None]*c for v,c in zip(weights,[row[k] for k in range(degree+1)])),I(0))


def product(x,n):
    p=I(1)
    for _ in range(n):p=p*x
    return p if n else I(np.ones_like(x.l))


def linrows(v,w):
    # Output radial, temporal, scalar field. The original node axis has length three.
    return sum((v[:,j,None,:]*w[j][None,:,:] for j in range(3)),I(0))


@lru_cache(None)
def cheb(N):
    return tuple((1-(arb.pi()*j/N).cos())/2 for j in range(N+1))


def timeweights(s0,s1,nodes,N):
    s=[A(s0)+(A(s1)-A(s0))*v for v in cheb(N)]
    nodes=[A(Q(float(t))) for t in nodes]
    weights=[]
    for i,a in enumerate(nodes):
        part=[]
        for t in s:
            lag=arb(1)
            for j,b in enumerate(nodes):
                if i!=j:lag*= (t*t-b*b)/(a*a-b*b)
            first=t/a*lag;second=t*t/(a*a)*lag
            part.append([first if n//2%2 else second for n,j in cover.FIELDS])
        weights.append(h.from_arb(part))
    return h.stack(weights),s


@lru_cache(None)
def angles(N):
    assert N%4==0
    return [(h.from_arb([(2*arb.pi()*n*j/N).cos() for j in range(N//4+1)]),
             h.from_arb([(2*arb.pi()*n*j/N).sin() for j in range(N//4+1)])) for n in cover.MODES]


def ref_single(f,i,t):
    """A0=R/w, P0=(d_q R). Analytic on each entire physical piece."""
    z=f.top*t
    if i>=2:
        a=(f.top*(f.H+z-f.c)/(1+t)).sqrt()/f.lam
        p=-t*a+(1-t*t)*f.top*f.c/(f.lam**2*a*(1+t)**2)
        if i==3:return a,p
    w=(1-t*t).sqrt()
    if i==0:
        R,d,_=f.hyp(z)
        return R/w,f.top*w*d
    if i==1:
        c=f.join;l=f.left;dx=f.rim-l
    else:c=f.bump;l=f.rim;dx=f.right-l
    s=(z-l)/dx
    def bern(c):
        return sum((a*comb(len(c)-1,k)*s**k*(1-s)**(len(c)-1-k) for k,a in enumerate(c)),arb(0))
    # Use restricted Bernstein hull for a non-point box to avoid dependency.
    def get(c):
        return h.restrict_bezier(c,s.lower(),s.upper()) if s.rad()>arb('1e-30') else bern(c)
    v=get(c);d=get(h.deriv(c,dx))
    if i==1:return v/w, f.top*w*d
    return a+f.bulge*dx**2*v/w,p+f.bulge*dx**2*f.top*w*d


def extended_bounds(f,idx,m,d,l,r,C0,Cy,time_limit):
    # A circular complex neighbourhood of the real t interval, radius >=4d.
    R=4*d;T=f.top;v=abs(m)+R;U=1+v*v
    u0=1-abs(m*m)-R*(2*abs(m)+R)
    def pos(q):
        if not q>0:raise ArithmeticError('split analytic disk')
        return q
    if idx==0:
        g=pos(1+(T*m)**2-T**2*R*(2*abs(m)+R))
        w=pos(u0).sqrt()
        a=f.tau*(1+(T*v)**2).sqrt()/w
        p=f.tau*T**2*v*U.sqrt()/g.sqrt()
    elif idx>=2:
        b=pos(abs(f.H+T*m-f.c)-T*R)
        e=pos(1+m-R)
        amin=(T*b/(1+v)).sqrt()/f.lam
        a=(T*(abs(f.H+T*m-f.c)+T*R)/e).sqrt()/f.lam
        p=v*a+U*T*abs(f.c)/(f.lam**2*amin*e**2)
    if idx in (1,2):
        w=pos(u0).sqrt()
        if idx==1:c=f.join;z0=f.left;z1=f.rim
        else:c=f.bump;z0=f.rim;z1=f.right
        dx=z1-z0
        s=(abs(T*m-z0)+T*R+abs(z1-T*m)+T*R)/dx
        s=s.max(arb(1))
        cv=max(h.cert.hi(abs(k)) for k in c);dv=max(h.cert.hi(abs(k)) for k in h.deriv(c,dx))
        v0=A(Q(float(cv)))*s**(len(c)-1)/w
        v1=A(Q(float(dv)))*s**(len(c)-2)*T*U.sqrt()
        if idx==1:a,p=v0,v1
        else:a+=abs(f.bulge)*dx**2*v0;p+=abs(f.bulge)*dx**2*v1
    # Every Bspline patch is a polynomial in y=t^2, extended in t over this disk.
    ds=R*(2*abs(m)+R)
    scale=(abs(m*m-A(l))+abs(A(r)-m*m)+2*ds)/A(r-l)
    scale=scale.max(arb(1))
    v0=A(Q(float(C0)))*time_limit*scale**5
    vy=A(Q(float(Cy)))*time_limit*scale**4
    v1=2*v*vy
    F=(1+v)*v0;Ft=v0+(1+v)*v1
    # Absolute bounds on each complex tangent component, even when its real
    # expression contains w. In each Gram product the vertical w factors pair.
    pdelta=20*(U**8*Ft+13*(1+v)*U**7*F)
    udelta=20*13*U**7*F
    frame=p+a+T*U.sqrt()+pdelta+udelta
    return 12*frame**2


def scalar_controls(K,C,j):
    l,r=K[j:j+2];row=np.stack([h.cert.blossom(K,C,j,[l]*(5-i)+[r]*i) for i in range(6)])
    d=(row[1:]-row[:-1])*A(5/(r-l))
    v=h.from_arb(row);u=h.from_arb(d)
    return v,u,max(abs(v.l).max(),abs(v.h).max()),max(abs(u.l).max(),abs(u.h).max())


def weights_cap(nodes):
    bound=arb(0)
    ns=[A(Q(float(t))) for t in nodes]
    for i,a in enumerate(ns):
        w=1/a**2
        for j,b in enumerate(ns):
            if i!=j:w*=(1+b*b)/abs(a*a-b*b)
        bound+=w
    return bound


def intrinsic_normalizer(f,idx,a,b):
    z=a.union(b)
    s,p=ref_single(f,idx,z)
    # Squaring an interval spanning zero may introduce a negative lower.
    gq=abs(p)**2+(1-z*z)*f.top**2
    gg=abs(s)**2
    return h.cert.lo(gq),h.cert.lo(gg)


def tangent_residual(rows,ds,y,t,gg,rr,trigs):
    """True tensor difference. Subtract the two cross terms before adding the baseline."""
    w2=1-t.sq();w=w2.sqrt();W=[I(np.ones_like(t.l)),w]
    for j in range(2,15):W.append(W[j-2]*w2)
    # Inputs have (radial site,time site,field). Add angle in the last axis.
    def rep(v):return v[:,None,None]
    zshape=(t.l.shape[0],rows.l.shape[1],len(trigs[0][0].l))
    P=[I(np.zeros(zshape)) for _ in range(3)];U=[I(np.zeros(zshape)) for _ in range(3)]
    idx=0
    def field(i):return rows[:,:,i][:,:,None],ds[:,:,i][:,:,None]
    def update(n,order,orientation,src,kind):
        co,si=trigs[n//2]
        m=order
        f,fy=src
        fd=rep(2*t)*fy
        if kind=='height':fd=f+rep(t)*fd;f=rep(t)*f
        p=rep(W[m+1])*fd
        if m:p=p-rep(m*t*W[m-1])*f;u=rep(m*W[m-1])*f
        else:u=I(0)
        if kind=='height':
            P[2]=P[2]+p*co;U[2]=U[2]-u*si
        else:
            P[0]=P[0]+p*co;P[1]=P[1]+orientation*p*si
            U[0]=U[0]-u*si;U[1]=U[1]+orientation*u*co
    for n in cover.MODES:
        if not n:
            update(0,1,1,field(idx),'plane');update(0,0,0,field(idx+1),'height');idx+=2
        else:
            update(n,n-1,-1,field(idx),'plane');update(n,n+1,1,field(idx+1),'plane')
            update(n,n,0,field(idx+2),'height');idx+=3
    radial,tan,vert=[rep(v) for v in gg]
    D11=2*(radial*P[0]+vert*P[2])+cover.norm2(P)
    D22=2*tan*U[1]+cover.norm2(U)
    D12=radial*U[0]+vert*U[2]+tan*P[1]+cover.dot(P,U)
    d,e,f=rr
    x=D11*d;z=D22*e;y0=D12*f
    tr=(x+z)*.5
    gap=(((x-z)*.5).sq()+y0.sq()).sqrt()
    return float(np.max(h.up(np.maximum(abs(tr.l),abs(tr.h))+gap.h)))


def sample(f,idx,a,b,l,r,row,d,weights,Nr,Nphi,norm):
    rho=[a+(b-a)*u for u in cheb(Nr)]
    y=h.from_arb([(t*t-A(l))/A(r-l) for t in rho])
    v=linrows(values(row,y,5),weights);dv=linrows(values(d,y,4),weights)
    g=[ref_single(f,idx,t) for t in rho]
    p=h.from_arb([q[1] for q in g]);s=h.from_arb([q[0] for q in g])
    w=h.arb_interval(f.top)*(1-h.from_arb(rho).sq()).sqrt()
    # The intervals for t=1 have a tiny exterior past one. Intersect the
    # known real t range before evaluating nonnegative square roots.
    return tangent_residual(v,dv,y,h.from_arb(rho),(p,s,w),norm,angles(Nphi))


def normfactor(degree,halfmesh):
    # At an extremum p'=0. Bernstein's second derivative inequality for
    # trigonometric polynomials bounds the drop to the closest sample.
    k=1-(degree*halfmesh)**2/2
    if not k>0:raise ValueError('norming mesh too coarse')
    return 1/k


def main(cfg,out):
    out.mkdir(exist_ok=True);K,C,_,_,_,_,_=cover.read(cfg);f=h.Profile(cfg)
    with np.load(cfg['layer']) as ar:nodes=ar['t']
    timecap=weights_cap(nodes);a0=Q(cfg['time'][0]);a1=Q(cfg['time'][1]);Nt=cfg['Nt'];Nphi=cfg['Nphi']
    weights,_=timeweights(a0,a1,nodes,Nt)
    ft=normfactor(12,arb.pi()/(2*Nt));fa=normfactor(24,arb.pi()/Nphi)
    pieces=[arb(0),f.left/f.top,f.rim/f.top,f.right/f.top,arb(1)]
    paid=cfg.get('paid',{})
    if paid:
        old=Path('previous-job.log').read_text()
        expected='NEW_UNIFORM_METRIC_NORMING_PATCHES '+str(paid['patches'])+' '+str(paid['upper'])
        if expected not in old or paid['original_trigger'] not in old:raise ValueError('missing original completed patch checkpoint')
    bound=paid.get('upper',0.);records=[];new_sites=0;old_sites=0
    for j in range(5,len(K)-6):
        l,r=K[j:j+2]
        if l==r:continue
        row,ds,m0,m1=scalar_controls(K,C,j)
        for idx,(left,right) in enumerate(zip(pieces,pieces[1:])):
            lower=A(l).sqrt();upper=A(r).sqrt()
            if upper<left or right<lower:continue
            a=lower.max(left);b=upper.min(right)
            # Overlap in the roundoff of the inputs is included, including a
            # zero-width intersection. Enlarge to exact dyadic endpoints.
            a=a.lower();b=b.upper()
            if b<a:continue
            stack=[(a,b,0)]
            while stack:
                a,b,level=stack.pop();m=(a+b)/2;half=(b-a)/2
                d1,d2=intrinsic_normalizer(f,idx,a,b)
                if min(d1,d2)<=0:
                    if level>12:raise ValueError('metric normalization remained degenerate')
                    stack.extend([(a,m,level+1),(m,b,level+1)]);continue
                try:raw=extended_bounds(f,idx,m,half,l,r,m0,m1,timecap)
                except ArithmeticError:
                    stack.extend([(a,m,level+1),(m,b,level+1)]);continue
                d1=A(Q(d1));d2=A(Q(d2));cauchy=raw/d1.min(d2)
                degree=46
                while not cauchy/(3*4**degree)<arb('4e-12'):degree+=4
                Nr=cfg['radial_oversampling']*degree
                fr=normfactor(degree,arb.pi()/(2*Nr))
                normal=tuple(h.arb_interval(x) for x in (1/d1,1/d2,1/(d1*d2).sqrt()))
                if len(records)<paid.get('patches',0):
                    records.append([j,idx,level,h.cert.lo(a),h.cert.hi(b),Nr,'original checkpoint'])
                    old_sites+=(Nr+1)*(Nt+1)*(Nphi//4+1)
                    continue
                obs=sample(f,idx,a,b,l,r,row,ds,weights,Nr,Nphi,normal)
                if not np.isfinite(obs):raise ArithmeticError(('nonfinite true node',j,idx,str(a),str(b),d1,d2))
                eta=cauchy/(3*4**degree)
                total=h.cert.hi(fr*(ft*fa*A(Q(obs))+eta)+eta)
                if not np.isfinite(total):raise ValueError(('nonfinite residual',j,idx,level,obs))
                bound=max(bound,total);new_sites+=(Nr+1)*(Nt+1)*(Nphi//4+1)
                records.append([j,idx,level,h.cert.lo(a),h.cert.hi(b),Nr,obs,total,h.cert.hi(eta)])
        if len(records)%8==0:print('NEW_UNIFORM_METRIC_NORMING_PATCHES',len(records),bound,flush=True)
    data=dict(time=cfg['time'],certified_relative_spectrum_error=bound,new_sites=new_sites,carried_sites=old_sites,patch_count=len(records),patches=records)
    (out/'continuous-fixed-metric-bound.json').write_text(json.dumps(data)+'\n')
    print('SINGLE_REAL_INTERVAL_FIXED_METRIC',json.dumps({k:v for k,v in data.items() if k!='patches'}),flush=True)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_bytes()),Path(sys.argv[2]))
