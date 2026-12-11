"""Cartesian fourth jets and the intrinsic maximum-principal-curvature criterion."""
import json,os,math
from pathlib import Path
import directed_interior_ring as b
import actual_endpoints as a
from directed_interior_ring import g,A,one,zero,sq,cross,dot,norm2,minus,plus,times
ar=g.ar
def without_constant(poly):
    # poly(1-u)-poly(1) divided by u
    return g.table([sum(v*math.comb(j,i)*(-1)**i for j,v in enumerate(poly) if j>=i)
                    for i in range(1,len(poly))])
trp=g.table(g.deriv(g.phi))[1]
ptab=without_constant(g.scale(g.phi,g.Bf))
vtab=without_constant(a.V)
def vals(c,z):
    y=zero
    for v in c[0][::-1]:y=z*y+v
    return y
def kinematics(r,k,t,u,v,T):
    # Formal jets in relative squared radius (1+s)*R.
    # v=(u^2-B^2)/R and T=(1-t)/R retain the turning terms at the pole.
    R=sq(r)
    def series(x):return [x,zero,zero,zero]
    def plus(x,y):return [p+q for p,q in zip(x,y)]
    def scale(x,p):return [v*p for v in x]
    def sub(x,y):return [p-q for p,q in zip(x,y)]
    def mul(x,y):return [sum((x[j]*y[i-j] for j in range(i+1)),zero) for i in range(4)]
    def div(x,y):
        z=[]
        for i in range(4):z.append((x[i]-sum((z[j]*y[i-j] for j in range(i)),zero))/y[0])
        return z
    def val(tab,y):
        z=series(zero)
        for co in tab[0][::-1]:
            z=mul(z,y);z[0]+=co
        return z
    def extend(f,y,i):f[i+1]=(y[i]-i*f[i])/(i+1)
    r0=[R,R,zero,zero];t0=series(T);v0=series(v);k0=series(k);u0=series(u)
    for i in range(4):
        h=mul(r0,t0);h[0]=1-t
        t1=series(2*one);t1=sub(t1,h)
        p0=mul(t0,val(ptab,h));w0=mul(t0,val(vtab,h))
        du=scale(div(sub(v0,w0),u0),one/2)
        dk=mul(k0,div(sub(p0,div(v0,plus(u0,series(g.B)))),u0))
        if i==3:break
        extend(v0,scale(w0,-1),i)
        extend(t0,mul(t0,sub(scale(div(t1,u0),one/2),series(one))),i)
        extend(u0,mul(r0,du),i)
        extend(k0,mul(r0,dk),i)
    # Values of H, R H', ... are combined after the angular multiplication.
    pp=plus(series(g.B),mul(r0,p0));pp[0]=g.B*g.phi_val(0,t)

    # Evaluate phi_t in the translated (1-t) chart when t is very near one.
    tr=trp
    dp=scale(div(mul(t0,mul(t1,val((tr,),h))),u0),-g.B/2)
    w=plus(u0,scale(pp,one/2))
    aa=scale(k0,g.e);ap=scale(dk,g.e)
    cx=scale(mul(k0,w),g.e/g.L)
    cp=scale(plus(mul(dk,w),mul(k0,plus(du,scale(dp,one/2)))),g.e/g.L)
    dzz=scale(div(du,mul(u0,u0)),g.L/2)
    return ((aa[0],*[ap[i-1]/i for i in range(1,5)]),
            (cx[0],*[cp[i-1]/i for i in range(1,5)]),
            (zero,-g.L/(2*u),*[dzz[i-2]/(i*(i-1)) for i in range(2,5)]))
# Homogeneous coordinates of a Cartesian Taylor polynomial.
indices=[(d-j,j) for d in range(5) for j in range(d+1)]
def poly_add(x,y):return {ij:x.get(ij,zero)+y.get(ij,zero) for ij in set(x)|set(y)}
def prod(x,y,n=4):
    out={}
    for (i,j),u in x.items():
        for (k,l),v in y.items():
            if i+j+k+l>n:continue
            loc=(i+k,j+l);out[loc]=out.get(loc,zero)+u*v
    return out
def poly_times(x,a):return {ij:a*v for ij,v in x.items()}
def eval4(f,y,off=1):
    z={}
    for i in range(4,off-1,-1):
        z=prod(z,y);z[0,0]=f[i]
    for i in range(off):z=prod(z,y)
    return z
def transform(p,m,C,S):
    # Same moving orthonormal basis at both endpoints. Apply only the correction to the identity.
    xp=p[0]*C-p[1]*S;xm=m[0]*C-m[1]*S
    ap=b.cx*xp+b.delta*xm
    dp=((b.cx-b.sx)*xp+b.delta*xm+b.shear*(m[2]-p[2]))/b.sx
    dm=((b.cx-b.sx)*xm+b.delta*xp)/b.sx
    return ((p[0]+C*dp,p[1]-S*dp,(b.shear*ap+sq(b.shear)*m[2]+p[2])/b.sx),
            (m[0]+C*dm,m[1]-S*dm,b.sx*m[2]+b.shear*ap/b.sx))
def expand(r,kk):
    A0,C0,Z=kk
    X={(0,0):one,(1,0):one};Y={(0,1):one}
    xx=prod(X,X);yy=prod(Y,Y)
    H=poly_add(xx,yy);del H[0,0]
    RZ=eval4(Z,H,2)
    def build(angular,n,F):
        raw=prod(angular,eval4(F,H))
        out={}
        for ij in indices[1:]:
            deg=sum(ij)
            out[ij]=raw.get(ij,zero)*r**(n+2-deg)
            if deg<=n:out[ij]+=F[0]*angular.get(ij,zero)*r**(n-deg)
        return out
    # Local radial and azimuthal axes at the given point. Cubic harmonics.
    xc=build(prod(X,xx),3,A0);yc=build(prod(Y,yy),3,A0)
    xs=build(poly_times(prod(Y,poly_add(poly_times(xx,3),yy)),-one/2),3,A0)
    ys=build(poly_times(prod(X,poly_add(xx,poly_times(yy,3))),-one/2),3,A0)
    zc=build(poly_add(xx,poly_times(yy,-1)),2,C0)
    zs=build(poly_times(prod(X,Y),-2),2,C0)
    out={}
    for ij in indices[1:]:
        deg=sum(ij)
        z=RZ.get(ij,zero)*r**(4-deg)
        if deg<=2:z+=Z[1]*H.get(ij,zero)*r**(2-deg)
        u=(one if ij==(1,0) else zero,one if ij==(0,1) else zero,z)
        out[ij]=(u,(xc[ij],-yc[ij],zc[ij]),(xs[ij],ys[ij],zs[ij]))
    return out
def actual(data,q):
    c=q.cos();s=q.sin();C=(2*q).cos();S=(2*q).sin()
    out={}
    for ij,(u,p,m) in data.items():
        v=plus(times(C,p),times(S,m))
        out[ij]=transform(plus(u,v),minus(u,v),c,s)[0]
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
def power(P):
    G,Gp,I=P;u=Gp/G;r=1/G
    return r,u,(sq(u)-sq(g.B))/sq(r)
def station(st,x):
    r,u,v=power(st);t=x.tanh()
    k=g.h_at(x,t)/sq(r);T=(1-t)/sq(r)
    return r,kinematics(r,k,t,u,v,T)
def tail(st):
    r,u,v=power(st);t=A(16).tanh()
    lo=ar('.5703');hi=ar('.5705');tt=g.hull(t,one)
    Vb=g.val(g.tabV,tt)
    assert u>lo and u<hi and Vb>sq(lo) and Vb<sq(hi)
    U=g.hull(lo,hi);gamma=(1+t)/(2*hi)-1
    assert gamma>ar('.75')
    T0=(1-t)/sq(r);T=g.hull(zero,g.hi(T0))
    rad=g.hi(abs(vals(vtab,1-tt))*T0/gamma)
    vv=v+g.hull(-rad,rad)
    R=g.hull(zero,g.hi(r))
    U=(sq(g.B)+sq(R)*vv).sqrt()
    dk=g.hi(abs((vals(ptab,1-tt)*T-vv/(U+g.B))/U)*sq(r))
    k=g.h_at(A(16),t)/sq(r)*g.hull(-dk,dk).exp()
    print('UNSCALED_TAIL',str(vv),str(T),str(k),str(U))
    return R,kinematics(R,k,tt,U,vv,T)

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
    T=g.hull((1-t1)*sq(en[0]),(1-t0)*sq(G))
    V1=T*vals(vtab,1-t)
    v=(sq(u0)-sq(g.B))*sq(G)+2*dt*U*V1
    u=(sq(g.B)+sq(r)*v).sqrt()
    data=expand(r,kinematics(r,k,t,u,v,T))
    if not collar:return data,None
    xr=-1/(r*u);xrr=(1+sq(r)*(v-V1)/sq(u))/(sq(r)*u)
    return data,(xr,xrr,xr/r,g.hull(ar('3.25')-x-dx,ar('3.25')-x))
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
        if dep>=7:return False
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
    if part==5:
        if not visit(expand(*tail(states[-1])),None,zero,A.pi(),0):bad.append('tail')
    report('pole' if part==5 else a1)
if __name__=='__main__':main()
