"""Meridian and latitude fourth jets and the intrinsic maximum-principal-curvature criterion."""
import json,os,math
from pathlib import Path
import directed_interior_ring as b
import actual_endpoints as a
from directed_interior_ring import g,A,one,zero,sq,cross,dot,norm2,minus,plus,times
ar=g.ar
indices=[(d-j,j) for d in range(5) for j in range(d+1)]
def transform(p,m,C,S):
    # Same moving orthonormal basis at both endpoints. Apply only the correction to the identity.
    xp=p[0]*C-p[1]*S;xm=m[0]*C-m[1]*S
    ap=b.cx*xp+b.delta*xm
    dp=((b.cx-b.sx)*xp+b.delta*xm+b.shear*(m[2]-p[2]))/b.sx
    dm=((b.cx-b.sx)*xm+b.delta*xp)/b.sx
    return ((p[0]+C*dp,p[1]-S*dp,(b.shear*ap+sq(b.shear)*m[2]+p[2])/b.sx),
            (m[0]+C*dm,m[1]-S*dm,b.sx*m[2]+b.shear*ap/b.sx))
from math import factorial,comb
def seq(x,y):
    return [sum((comb(n,j)*x[j]*y[n-j] for j in range(n+1)),zero) for n in range(min(len(x),len(y)))]
def timesjet(x,y):return [v*y for v in x]
def exponential(x,d):
    r=[x]
    for k in range(4):r.append(sum((comb(k,i)*r[i]*d[k-i] for i in range(k+1)),zero))
    return r
def tables(f,n):
    out=[]
    for i in range(n):
        out.append(g.table(f))
        f=g.spatial(f)
    return out
tabp=tables(g.scale(g.phi,g.Bf),5)
tabv=tables(a.V,4)
def build(r,u,k,t):
    p=[g.val(z,t) for z in tabp]
    v=[g.val(z,t) for z in tabv]
    U=[u]
    for i in range(4):U.append(v[i]-seq(U,U)[i])
    rad=exponential(r,timesjet(U,-1))
    Z=[zero]+timesjet(seq(rad,rad)[:4],g.L)
    w=[x+y/2 for x,y in zip(U,p)]
    hh=exponential(k*sq(r)*g.e,timesjet(p,-2))
    return rad,Z,seq(rad,hh),timesjet(seq(hh,w),one/g.L)
def actual(data,q):
    rad,Z,h,e=data
    c=q.cos();s=q.sin();C=(2*q).cos();S=(2*q).sin()
    r0=[one,zero,-one,zero,one];r1=[zero,one,zero,-one,zero]
    # d/dq acts in the moving frame by (a'-b,b'+a).
    y=[(C,-S/2),(-3*S/2,zero),(-3*C,-3*S/2),(15*S/2,-6*C),(21*C,39*S/2)]
    z=[C,-2*S,-4*C,8*S,16*C]
    out={}
    for i,j in indices[1:]:
        k=one/(factorial(i)*factorial(j))
        X=(rad[i]*r0[j]*k,rad[i]*r1[j]*k,Z[i]*k if j==0 else zero)
        Y=(h[i]*y[j][0]*k,h[i]*y[j][1]*k,e[i]*z[j]*k)
        out[i,j]=transform(plus(X,Y),minus(X,Y),c,s)[0]
    return out
def jet(P,a,b):
    return [tuple(v*math.factorial(a)*math.factorial(b)*math.comb(a+i,i)*math.comb(b+j,j) for v in P[a+i,b+j]) for i,j in indices[:6]]
pairs=[[(i,j) for i,(r,s) in enumerate(indices[:6]) for j,(u,v) in enumerate(indices[:6]) if r+u==m and s+v==n] for m,n in indices[:6]]
def cv(X,Y):
    out=[]
    for P in pairs:
        K=(zero,zero,zero)
        for i,j in P:K=plus(K,cross(X[i],Y[j]))
        out.append(K)
    return out
def dt(X,Y):return [sum((dot(X[i],Y[j]) for i,j in P),zero) for P in pairs]
def mm(x,y):return [sum((x[i]*y[j] for i,j in P),zero) for P in pairs]
def dd(x,y):
    z=[]
    for d,P in enumerate(pairs):z.append((x[d]-sum((z[i]*y[j] for i,j in P if i<d),zero))/y[0])
    return z
def test(data,q,collar):
    F=actual(data,q)
    X,Y,R,S,T=(jet(F,i,j) for i,j in indices[1:6])
    N=cv(X,Y);D=dt(N,N);D[0]=norm2(N[0])
    if not D[0]>0:raise ValueError('Gram')
    l,m,n=[dt(H,N) for H in (R,S,T)]
    curvature=dd([u-v for u,v in zip(mm(l,n),mm(m,m))],mm(D,D))
    K,kx,ky,kxx,kxy,kyy=curvature
    E=norm2(X[0]);G=norm2(Y[0]);f=dot(X[0],Y[0])
    grad=plus(times((G*kx-f*ky)/D[0],X[0]),times((E*ky-f*kx)/D[0],Y[0]))
    A0=2*kxx-dot(grad,R[0]);H0=kxy-dot(grad,S[0]);B0=2*kyy-dot(grad,T[0])
    L0=ar("3.014")
    if not collar:
        z=K*(sq(L0)-K)
        a=A0+z*E;b0=H0+z*f;c=B0+z*G
        return K,sq(L0)-K,a,c,a*c-sq(b0),one,one
    xr,xrr,xss,s=collar
    vx=times(xr/D[0],minus(times(G,X[0]),times(f,Y[0])))
    C11=dot(vx,R[0])-xrr;C12=dot(vx,S[0]);C22=dot(vx,T[0])-xss
    m=sq(xr)+s*C11;det=m*C22-s*sq(C12)
    trace=80*(G*m+s*(E*C22-2*f*C12))/D[0]
    w=80*s*xr;L=L0-40*sq(s)
    rs=[K,sq(L)-K,m,det,trace]
    for y in (zero,one/L):
        z=K*(3*sq(L)-2*L**3*y-K+trace*y)
        a=A0+z*E-2*w*kx*y;b0=H0+z*f-w*ky*y;c=B0+z*G
        rs.extend((a,c,a*c-sq(b0)))
    return rs
def slab(st,en,x,dx,collar):
    G,Gp,I=st
    t0=x.tanh();t1=(x+dx).tanh()
    t=g.hull(t0,t1)
    u0=Gp/G;u1=en[1]/en[0]
    rough=g.hull(u0-2*dx,u0+2*dx)
    vtab0=g.val(g.tabV,t)
    assert rough>0 and rough<1 and vtab0>-1 and vtab0<1,(x,rough,vtab0)
    dt=g.hull(zero,dx)
    U=u0+dt*(vtab0-sq(rough))
    assert 2*U<1+t
    r=g.hull(1/en[0],1/G)
    k=g.h_at(x,t0)*sq(G)*(2*dt*(U-g.B*g.phi_val(0,t))).exp()
    U=u0+dt*(vtab0-sq(U))
    data=build(r,U,k,t)
    if not collar:return data,None
    return data,(one,zero,zero,g.hull(ar('3.25')-x-dx,ar('3.25')-x))
def main():
    from time import monotonic
    starttime=monotonic()
    part=int(os.environ['SECTION'])
    a0,a1,jump=[(2048,2080,1),(2080,2176,1),(2176,2432,2),(2432,3072,4),(3072,4096,8),(4096,10240,32)][part]
    dx=one/640;st=(one,zero,zero)
    states=[st]
    for i in range(a1):
        st,_=g.march(*st,i*dx,dx)
        states.append(st)
    leaves=ctr=rad=0;lo=None;bad=[]
    def visit(data,collar,qa,qb,dep):
        nonlocal ctr,leaves,lo
        ctr+=1
        try:
            row=test(data,g.hull(qa,qb),collar)
            ok=all(x>0 for x in row)
        except (ValueError,ZeroDivisionError):
            row=[];ok=False
        if ok:
            leaves+=1
            lo=list(map(g.lo,row)) if lo is None else [min(u,g.lo(v)) for u,v in zip(lo,row)]
            return True
        if dep>=10:return False
        qm=(qa+qb)/2
        return visit(data,collar,qa,qm,dep+1) and visit(data,collar,qm,qb,dep+1)
    def visit_slab(st,en,x,ds,i,dep):
        nonlocal rad
        rad+=1
        cfg=slab(st,en,x,ds,part==0)
        if visit(*cfg,zero,A.pi(),0):return True
        if dep>=7:
            qrows=[test(cfg[0],A.pi()*j/128,cfg[1]) for j in range(129)]
            m=[str(min(map(g.lo,y))) for y in zip(*qrows)]
            bad.append([i,str(x),str(ds),m]);print('UNRESOLVED',bad[-1],flush=True)
            return False
        mid,_=g.march(*st,x,ds/2)
        return visit_slab(st,mid,x,ds/2,i,dep+1) and visit_slab(mid,en,x+ds/2,ds/2,i,dep+1)
    def report(stop):
        result=dict(bounds=[a0,a1],end=stop,calls=ctr,leaves=leaves,slabs=rad,lower=list(map(str,lo or [])),bad=bad,seconds=round(monotonic()-starttime,2))
        print('BARRIER_COVER',json.dumps(result),flush=True)
        Path('polar.json').write_text(json.dumps(result)+'\n')
    for i in range(a0,a1,jump):
        if not visit_slab(states[i],states[i+jump],i*dx,dx*jump,i,0):
            report(i);return
        if i==a0 or ((i-a0)//jump+1)%32==0:report(i+jump)
    report(a1)
if __name__=='__main__':main()
