"""Test height comparison against the actual R1836 ring and actual fixed polynomial metric."""
import json,os
from pathlib import Path
import directed_interior_ring as b
from directed_interior_ring import g,A,one,zero,sq,cross,dot,norm2,minus,plus,times
from actual_endpoints import V as Vpoly
ar=g.ar
def det(B):return B[0]*B[2]-sq(B[1])
def transform(p,m,C,S):
    # Same moving orthonormal basis at both endpoints. Apply only the correction to the identity.
    xp=p[0]*C-p[1]*S;xm=m[0]*C-m[1]*S
    ap=b.cx*xp+b.delta*xm
    dp=((b.cx-b.sx)*xp+b.delta*xm+b.shear*(m[2]-p[2]))/b.sx
    dm=((b.cx-b.sx)*xm+b.delta*xp)/b.sx
    return ((p[0]+C*dp,p[1]-S*dp,(b.shear*ap+sq(b.shear)*m[2]+p[2])/b.sx),
            (m[0]+C*dm,m[1]-S*dm,b.sx*m[2]+b.shear*ap/b.sx))
def jets(pol,q):
    r,k,z,u,w,a,a2,j,j2,up=pol
    h=sq(r)*k;ev=g.e*r*k;ek=g.e*k;eh=g.e*h
    co=(2*q).cos();si=(2*q).sin()
    c=q.cos();s=q.sin()
    def pair(X,Y):return transform(plus(X,Y),minus(X,Y),c,s)
    U=pair((one,zero,-r*g.L/u),(eh*a*co,-eh*a*si/2,ev*j*co))
    V=pair((zero,one,zero),(-3*eh*si/2,zero,-2*ev*w*si/g.L))
    UU=pair((zero,zero,-g.L/u-g.L*up/u**3),(ev*a2*co,-ev*a2*si/2,ek*j2*co))
    UV=pair((zero,zero,zero),(-3*ev*(a-1)*si/2,zero,-2*ek*(j-w/g.L)*si))
    VV=pair((zero,zero,-g.L/u),(ev*(a-3)*co,-ev*(a+3)*si/2,ek*(j-4*w/g.L)*co))
    return U,V,UU,UV,VV
def test(pol,q):
    U,V,UU,UV,VV=jets(pol,q)
    N=[cross(u,v) for u,v in zip(U,V)]
    E=norm2(U[0]);F=dot(U[0],V[0]);G=norm2(V[0]);D=norm2(N[0])
    forms=[tuple(dot(n,X[i]) for X in (UU,UV,VV)) for i,n in enumerate(N)]
    # N_0 and N_1 both have squared length D.
    h=[times(n[2]/D,forms[i]) for i,n in enumerate(N)]
    Hu=times(one/2,plus(*h));Hw=times(one/2,minus(*h))
    wx=(U[0][2]-U[1][2])/2;wy=(V[0][2]-V[1][2])/2
    dw2=(G*sq(wx)-2*F*wx*wy+E*sq(wy))/D
    KD=det(forms[0])/D
    M=-det(Hw)-KD*dw2
    ux=(U[0][2]+U[1][2])/2;uy=(V[0][2]+V[1][2])/2
    C=-Hu[2]*sq(ux)+2*Hu[1]*ux*uy-Hu[0]*sq(uy)
    return KD/D,-Hu[0],det(Hu),M,KD,C
def polar(cell):
    G,Gp,I,t,x=cell
    return g.polar_data(1/G,g.h_at(x,t)*sq(G),g.L*I,t,Gp/G)
def end_ray(state):
    G,Gp,I=state;X=A(16);t=X.tanh();whole=g.hull(t,one)
    u0=Gp/G;ll=ar('.5703');uu=ar('.5705')
    Vb=g.val(g.tabV,whole)
    assert u0>ll and u0<uu and Vb>ll**2 and Vb<uu**2
    mp=g.absolute(g.B*g.val(g.table(g.deriv(g.phi)),whole))
    mv=g.absolute(g.val(g.table(g.deriv(Vpoly)),whole))
    tau=(-2*X).exp()
    rad=2*((g.absolute(u0-g.B)+mv*tau)/(ll+g.B)+mp*tau)
    k=g.h_at(X,t)*sq(G)*g.hull(-rad,rad).exp()
    return g.polar_data(g.hull(zero,g.hi(1/G)),k,g.hull(g.lo(g.L*I),g.hi(g.L*(I+1/(2*ll*sq(G))))),whole,g.hull(ll,uu))
def boundary(data,q,B):
    # Return the vertical derivative of the trace correction, the true inward Cauchy derivative,
    # affine average derivative, and height relative to s*z.
    h=b.harmonics(q)
    U,W=b.point(data,h,1,0)
    V,Z=b.point(data,h,0,1)
    Y,Y1=b.point(data,h,0,2)
    v=b.length(V);v1=dot(V,Y)/v
    H=times(1/(2*v),plus(V,Z))
    Hq=times(1/v,minus(times(one/2,plus(Y,Y1)),times(v1,H)))
    e2=norm2(minus(V,Z))/(4*sq(v))-2*B*H[1]-sq(B)
    n=(1-e2).sqrt();T=times(1/n,plus(H,(zero,B,zero)))
    cur=times(1/(v*n),minus(Hq,times(dot(Hq,T),T)))
    T0=times(1/v,V);w=dot(U,T0);A0=minus(U,times(w,T0))
    length=b.length(A0);D0=times(1/length,A0)
    kg=dot(Y,D0)/sq(v);kn0=dot(Y,cross(T0,D0))/sq(v)
    k2=norm2(cur);rad=k2-sq(kg)
    assert rad>0 and (kn0>0 or kn0<0)
    kn=rad.sqrt() if kn0>0 else -rad.sqrt()
    Dz=(kg*cur[2]-kn*cross(T,cur)[2])/k2
    real=w*T[2]+length*Dz
    avg=(U[2]+W[2])/2
    de=(V[2]+Z[2])/2*e2/(n*(1+n))
    P,M=b.point(data,h,0,0)
    return de,real,avg,(P[2]+M[2])/2-b.sx*data[9]
def desc(r):
    return [[float(min(g.lo(x) for x in w)),float(max(g.hi(x) for x in w))] for w in zip(*r)]

def slab(st,x,dx):
    nxt,cell=g.march(*st,x,dx)
    G,Gp,I,t,X=cell;u=Gp/G
    assert u>0
    a,b0,c=st
    dx0=g.hull(zero,dx)
    u=b0/a+dx0*(g.val(g.tabV,t)-sq(u))
    r=g.hull(g.lo(1/nxt[0]),g.hi(1/a))
    k=g.h_at(x,x.tanh())*sq(a)*(2*dx0*(u-g.B*g.phi_val(0,t))).exp()
    return nxt,g.polar_data(r,k,g.L*g.hull(g.lo(c),g.hi(nxt[2])),t,u)
def distance(pol,q):
    r,k,z,u,w,*_=pol
    Yx=g.e*r**3*k*(3*q.cos()+(3*q).cos())/4
    Yz=g.e*sq(r)*k*w*(2*q).cos()/g.L
    base=(b.cx+b.delta)*r*q.cos()+(b.cx-b.delta)*Yx
    return b.sx*(Z16-z)+(sq(b.shear)*Yz-b.shear*base)/b.sx
a=ar('.0155');c=ar('.0545')
def measure(pol,q):
    K,H,detH,M,KD,C=test(pol,q)
    d=distance(pol,q)
    w=-a+c*d
    R=sq(1+w)*M+w*(2+w)*KD+c*(1+w)*C
    return K,H,detH,1+w,R, R/KD if KD>0 else -one
def margins(rows):
    return [min(g.lo(v) for v in col) for col in zip(*rows)]
def save(out):
    print('POLAR_ENCLOSURE',json.dumps(out),flush=True)
    Path('polar.json').write_text(json.dumps(out)+'\n')
def main():
    global Z16
    part=int(os.environ['SECTION'])
    st=(one,zero,zero);states=[st];dx=one/640
    for i in range(10240):
        st,_=g.march(*st,i*dx,dx)
        states.append(st)
    Z16=g.L*st[2]
    if part==4:
        data=b.field_at(states[2048],ar('3.2'))
        n=4096;dq=A.pi()/n
        beta=g.hull(ar('-.000259460'),ar('.000259460'))
        def derivative(q):
            U,W=b.point(data,b.harmonics(q),0,1)
            v=b.length(U)
            H=times(1/(2*v),plus(U,W))
            e2=norm2(minus(U,W))/(4*sq(v))-2*beta*H[1]-sq(beta)
            N=(1-e2).sqrt()
            return (U[2]+W[2])/2*e2/(N*(1+N))
        rim=polar((*states[2048],ar('3.2').tanh(),ar('3.2')))
        boxes=[g.hull(j*dq,(j+1)*dq) for j in range(n)]
        sup=max(g.absolute(derivative(q)) for q in boxes);err=g.hi(A.pi()*sup/2)
        dr=[distance(rim,q) for q in boxes]
        d=g.hull(min(g.lo(x) for x in dr),max(g.hi(x) for x in dr))
        gain=d*(a-c*d/2)
        tip=g.hull(-b.sx*g.L/(2*ar('.5703')*sq(st[0])),zero)
        ft=tip*(a-c*tip/2)
        save(dict(part=part,boxes=n,distance=str(d),tip=str(tip),supDerivative=str(sup),error=str(err),
                  gain=str(gain),lossTip=str(ft),net=str(g.lo(gain+ft-err)),passed=gain+ft>err));return
    refs=[2048,2272,2592,3456,10240]
    start,end=refs[part:part+2];lo=[A(100)]*6;ct=0;bad=[];depthMax=0
    def check(pol,qa,qb,dp):
        nonlocal ct,lo,depthMax
        y=measure(pol,g.hull(qa,qb))
        if all(v>0 for v in y):
            ct+=1;lo=[min(u,g.lo(v)) for u,v in zip(lo,y)];depthMax=max(depthMax,dp);return True
        if dp<9:
            qm=(qa+qb)/2
            return check(pol,qa,qm,dp+1) and check(pol,qm,qb,dp+1)
        return False
    def cover(st,x,size,i,d):
        nxt,pol=slab(st,x,size)
        if check(pol,zero,A.pi(),0):return nxt
        if d<3:
            sm=cover(st,x,size/2,i,d+1)
            return cover(sm,x+size/2,size/2,i,d+1)
        if len(bad)<8:
            bad.append([i,str(x)])
            print('MARGIN_UNRESOLVED',i,x,desc([measure(pol,A.pi()*j/64) for j in range(65)]),flush=True)
        return nxt
    for i in range(start,end):
        if (i-start)%400==0:print('COVER',part,i,ct,[str(x) for x in lo],flush=True)
        cover(states[i],i*dx,dx,i,0)
        if len(bad)>=8:break
    if part==3:
        ray=end_ray(states[-1])
        if not check(ray,zero,A.pi(),0):bad.append(['infinity'])
    save(dict(part=part,leaves=ct,maximumAngleDepth=depthMax,range=[start,end],lastAttempt=i,examples=bad,
              minima=list(map(str,lo)),passed=not bad))
if __name__=='__main__':main()
