"""Ball enclosures on every angle and radius through the whole straight physical interpolation.
Use exact binary64 geometry controls. The profile constants and knots are
the decimals in the input. Angle handled by Taylor with last derivative
over the entire interval. Quintic radial splines in Bernstein form.
"""
from flint import arb as A,arb_mat as Matrix,arb_poly as Poly,ctx
from pathlib import Path
from math import comb
from collections import Counter
import sys,json,hashlib,time
import numpy as np
ctx.prec=154
pi=A.pi()
zero=A(0);one=A(1)
unit=A(0,1)
def log(tag,**kw):print(tag,json.dumps(kw),flush=True)
def exact(v):
    a,b=float(v).as_integer_ratio()
    return A(a)/b

def waves(x,n,d,h):
    # Scaled derivative j / j! of cos(m theta), sin(m theta).
    out=[]
    for m in range(n+1):
        u=(m*x).cos();v=(m*x).sin()
        U=[u];V=[v]
        for i in range(1,d+1):
            a=m*h/i
            U.append(-a*V[-1]);V.append(a*U[-2])
        out.append((U,V))
    return out

def slope(x,w,T,d,h,C):
    # a is normal angle, a' positive turning rate.
    alpha=x+sum(r*T[j*2][1][0]/(2*j) for j,r in enumerate(w,1))
    turn=[(one if i==0 else zero)+sum(r*T[j*2][0][i] for j,r in enumerate(w,1)) for i in range(d+1)]
    if not turn[0]>0:raise ValueError("turn enclosure")
    c=[alpha.cos()];s=[alpha.sin()];rho=[C/turn[0]]
    for i in range(1,d+1):
        c.append((-h/i)*sum(turn[k]*s[i-1-k] for k in range(i)))
        s.append((h/i)*sum(turn[k]*c[i-1-k] for k in range(i)))
        rho.append(-sum(turn[k]*rho[i-k] for k in range(1,i+1))/turn[0])
    def product(u,v):return [sum(u[k]*v[i-k] for k in range(i+1)) for i in range(d+1)]
    return [[-C*v for v in s],[C*v for v in c],product(c,rho),product(s,rho)]

def angles(offset,w,n,number,d,C):
    h=pi/(2*number)
    records=[]
    for i in range(number):
        x=offset+(2*i+1)*h
        T=waves(x,n,d,h)
        S=waves(x+unit*h,n,d,h)
        g=slope(x,w,T,d,h,C);r=slope(x+unit*h,w,S,d,h,C)
        def osc(m,j):return T[m][j][:d]+S[m][j][d:]
        terms=[g[j][:d]+r[j][d:] for j in (2,3)]+[osc(0,0)]
        terms.extend(osc(m,j) for m in range(1,n+1) for j in range(2))
        # Integrate the tangent polynomial from the center. Its last
        # coefficient is an interval, valid for either integration side.
        curves=[[zero]+[h*(g[j][k] if k<d-1 else r[j][k])/(k+1) for k in range(d)] for j in [0,1]]
        records.append((curves,terms))
    # Half turn gives the initial point without a quadrature constant.
    Z=[-sum(sum(X[j][1::2]) for X,_ in records) for j in range(2)]
    mark=Z.copy()
    for X,terms in records:
        for j in range(2):
            X[j][0]=Z[j]-sum(v*(-1)**k for k,v in enumerate(X[j]) if k)
            Z[j]=sum(X[j])
    return mark,[Matrix(X+terms) for X,terms in records]

def bernstein(cfg,vec,K):
    n=cfg["modes"];r=cfg["odd_terms"]
    f=cfg["top"];L=cfg["L"];k0=cfg["k0"]
    elev=vec[0];ell=vec[1].exp();b=vec[2]
    h=(ell+K/ell)/2;d=(ell-K/ell)/2
    co=(2*b).cos();si=(2*b).sin()
    knots=cfg["mesh"];m=len(knots)-2
    # Exact Cox-de Boor evaluations strictly inside the element.
    t=[zero]*5+knots+[one]*5
    x=[A(2*i+1)/12 for i in range(6)]
    mat=Matrix([[comb(5,j)*u**j*(1-u)**(5-j) for j in range(6)] for u in x]).inv()
    def segment(i):
        body=[]
        for u in x:
            v=knots[i]+(knots[i+1]-knots[i])*u
            B={i+5:one}
            for k in range(1,6):
                R={}
                for j,val in B.items():
                    den=t[j+k]-t[j]
                    R[j]=R.get(j,zero)+val*(v-t[j])/den
                    R[j-1]=R.get(j-1,zero)+val*(t[j+k]-v)/den
                B=R
            e=lambda y:1-10*y**3+15*y**4-6*y**5
            a=lambda y:y-6*y**3+8*y**4-3*y**5
            g=lambda y:y*y*(1-y)**3/2
            body.append([e(v),-k0*L**2*g(v),L*a(1-v),L*a(v),e(1-v),-L**2*g(1-v)]+[B.get(j+3,zero) for j in range(m)])
        return mat*Matrix(body)
    coeff=[]
    for axis in range(3):
        B=[[zero]*(2*f+5) for i in range(m+6)]
        def trig(j,sin):return 4+2*j-int(not sin)
        if axis<2:
            B[0][axis]=one;B[1][2+axis]=one
            B[2][trig(1,axis==1)]=one
        else:
            B[3][4]=one;B[4][4]=elev
            B[5][4]=h;B[5][trig(2,False)]=d*co;B[5][trig(2,True)]=d*si
        start=3+axis*m*(n+1+r)
        for i in range(m):
            for j in range(n+1):
                freq=2*j+int(axis<2)
                B[i+6][trig(freq,axis==1) if freq else 4]=vec[start+i*(n+1)+j]
            for j in range(r):
                freq=2*j+(1 if axis<2 else 2)
                B[i+6][trig(freq,axis!=1)]=vec[start+m*(n+1)+i*r+j]
        coeff.append(Matrix(B))
    result=[]
    for i in range(len(knots)-1):
        D=segment(i)
        for H in coeff:result.extend((D*H).tolist())
    return Matrix(result)

def grad(v,h):return [(b-a)*((len(v)-1)/h) for a,b in zip(v,v[1:])]
def down(v,dv):
    # v as Bernstein of degree d with value zero at the right end.
    # Divide by 1-y on a final span of length dv.
    n=len(v)-1
    return [u*(n/((n-j)*dv)) for j,u in enumerate(v[:-1])]
def elevate(v):
    n=len(v)
    return [v[0]]+[(v[i]*(n-i)+v[i-1]*i)*(one/n) for i in range(1,n)]+[v[-1]]
def mulh(v,a,b):
    n=len(v)
    return [v[0]*a]+[(v[i]*(a*(n-i))+v[i-1]*(b*i))*(one/n) for i in range(1,n)]+[v[-1]*b]
def times(p,q):
    a=len(p)-1;b=len(q)-1
    return [sum((p[i]*q[j-i])*(comb(a,i)*comb(b,j-i)) for i in range(max(0,j-b),min(j,a)+1))*(one/comb(a+b,j)) for j in range(a+b+1)]
def zipadd(a,b):return [u+v for u,v in zip(a,b)]
def zipsub(a,b):return [u-v for u,v in zip(a,b)]
def dots(X,Y):
    t=[times(x,y) for x,y in zip(X,Y)]
    return zipadd(zipadd(*t[:2]),t[2])
def make_field(M,k,cfg,last):
    a=1-cfg["mesh"][k];b=1-cfg["mesh"][k+1]
    dv=a-b;h=cfg["h"];L=cfg["L"];C=cfg["C"]
    F=[[Poly(r) for r in M[18*k+6*j:18*k+6*(j+1)]] for j in range(3)]
    dphi=lambda X:[p.derivative()*(one/h) for p in X]
    out=[]
    for x in F:
        u=grad(x,dv)
        v=dphi(x);p=grad(u,dv)
        q=zipadd(mulh(grad(v,dv),a,b),v)
        z=zipsub(dphi(v),mulh(u,a,b))
        # Remove the angular connection terms before the polar
        # factors. These identities use the exact prescribed polar jet.
        if last:
            v=down(v,dv)
            q=down(down(q,dv),dv)
            z=down(down(z,dv),dv)
        out.append([x,[w*(one/L) for w in u],[w*(one/C) for w in v],[w*(one/L**2) for w in p],
                    [w*(one/(L*C)) for w in q],[w*(one/C**2) for w in z]])
    X,U,V,P,Q,D=[list(z) for z in zip(*out)]
    g=[]
    all_fields=X+U+V+P+Q+D
    if last:
        all_fields+=[down(t,dv) for t in [X[0],X[1],U[2],V[2]]]
    return all_fields,g

def project(T):
    return [[p(unit) for p in row] for row in T]

def split(a):
    L=[];R=[]
    while a:
        L.append(a[0]);R.append(a[-1]);a=[(x+y)/2 for x,y in zip(a,a[1:])]
    return L,R[::-1]
def bounds(T):
    def interval(r):
        v=r[0]
        for q in r[1:]:v=v.union(q)
        return v
    return [interval(r) for r in T]

def cross(x,y):
    return [x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def pos(a,b,c):return a>0 and c>0 and a*c>b*b
def tube(cfg,L,a,b,last,first):
    X,U,V,P,Q,D=[L[i:i+3] for i in range(0,18,3)]
    R=cfg["R1"]
    if first and not dot(X,X)<cfg["radius"]**2:return "radius"
    aa=dot(U,U);bb=dot(U,V);cc=dot(V,V)
    T=cross(V,U);Z=dot(T,T)
    if not Z>0:return "area"
    A0=Z.sqrt()
    if last:
        Xh=L[18:20];uz,vz=L[20:]
        Nh=[V[1]*uz-vz*U[1],vz*U[0]-V[0]*uz]
    else:
        Xh=X[:2];Nh=T[:2];uz=U[2]
        Q=[q/b.union(a) for q in Q]
    if not uz>0:return "height"
    if not A0*dot(Nh,Xh)>R*dot(Nh,Nh):return "cylinder"
    h,k,l=[dot(T,z)*R for z in [P,Q,D]]
    for s in [-1,1]:
        if not pos(A0*aa+s*h,A0*bb+s*k,A0*cc+s*l):return "focal"
    return "pass"
def prove(cfg,geo,a,b,last,depth,counter,why,s=0.,t=1.):
    box=[x.union(y) for x,y in zip(*map(bounds,geo))]
    state=tube(cfg,box,a,b,last,False)
    if state=="pass":
        counter["ok"]+=1
        counter["depth"]=max(counter["depth"],depth)
        return
    if depth>=cfg["depth"]:
        counter[state]+=1
        if not why:why.extend([float(a),float(b),s,t,state])
        return
    if depth>=2 and depth%2==0:
        c=(s+t)/2
        u,v=geo
        mid=[[(x+y)/2 for x,y in zip(xr,yr)] for xr,yr in zip(u,v)]
        prove(cfg,[u,mid],a,b,last,depth+1,counter,why,s,c)
        prove(cfg,[mid,v],a,b,last,depth+1,counter,why,c,t)
    else:
        mid=(a+b)/2
        arrays=[list(zip(*(split(q) for q in row))) for row in geo]
        for i,(v,w) in enumerate([(a,mid),(mid,b)]):
            prove(cfg,[z[i] for z in arrays],v,w,last,depth+1,counter,why,s,t)

import numpy as np
from scipy.interpolate import BSpline,CubicSpline
from scipy import sparse as sp
from scipy.linalg import cho_factor,cho_solve
from math import comb
from pathlib import Path
import hashlib,sys,json,time

def log(tag,**kw):print(tag,json.dumps(kw),flush=True)
def spline(cfg,name,left,right):
    x=cfg[name]
    return BSpline(np.r_[[0.]*5,x,[1.]*5],np.eye(len(x)+4)[:,left:-right],5)
def C0(cfg):return cfg["perimeter_scale"]

def waist(cfg,t,p):
    coeff=np.array(cfg["arclength_modes"])
    coeff[0]+=t*cfg["first_motion"]
    f=2*np.arange(1,len(coeff)+1)
    U=np.outer(p,f)
    g=1+np.cos(U)@coeff
    a=p+np.sin(U)@(coeff/f)
    gp=-np.sin(U)@(coeff*f)
    gpp=-np.cos(U)@(coeff*f*f)
    rho=C0(cfg)/g
    return a,rho,-rho*gp/g,rho*(2*(gp/g)**2-gpp/g)

def oval_points(cfg,t,p):
    q,w=np.polynomial.legendre.leggauss(66)
    def primitive(p):
        x=p[:,None]*(1+q)/2
        a=waist(cfg,t,x.ravel())[0].reshape(x.shape)
        return (C0(cfg)*p/2)[:,None]*np.column_stack([-np.sin(a)@w,np.cos(a)@w])
    anchor=-primitive(np.array([np.pi/2]))[0,0]
    phase=np.asarray(p)%(2*np.pi)
    m=phase%np.pi
    z=primitive(np.minimum(m,np.pi-m))+np.array([anchor,0])
    z[m>np.pi/2,0]*=-1
    z[phase>=np.pi]*=-1
    return np.column_stack([z,np.zeros(len(p))])


def waist_angles(cfg,t,p,w):
    c=dict(cfg,arclength_modes=drift(cfg,t,w))
    C=C0(cfg)
    a,rho,rp,rpp=waist(c,t,p)
    if not np.iscomplexobj(w) and np.min(C/rho)<.04:raise ValueError("waist turn")
    N=np.array([np.cos(a),np.sin(a)]);T=np.array([-np.sin(a),np.cos(a)])
    O=[oval_points(c,t,p)[:,:2].T,C*T,-C*C*N/rho]
    jet=[rho*N,rp*N+C*T,(rpp-C*C/rho)*N+C*rp/rho*T]
    return np.stack([O,jet])

def drift(cfg,t,w):
    n=len(cfg["arclength_modes"])
    base=np.array(cfg["arclength_modes"])+w[:n]
    if len(w)==n:return base
    if len(w)==2*n-1:
        base[1:]+=t*w[n:]
        return base
    assert len(w)==3*n-2
    # Leave the first arclength harmonic affine with fixed positive
    # slope. Release the other harmonics independently at 1/2 and 1.
    base[1:]+=t*w[n:2*n-1]+(4*t*(1-t))*w[2*n-1:]
    return base

def measured(cfg,w,info=False):
    phi=np.linspace(0,np.pi/2,201)
    def c(t):return dict(cfg,arclength_modes=drift(cfg,t,w))
    clocks=np.linspace(0,1,17)
    turns=np.concatenate([C0(cfg)/waist(c(t),t,phi)[1] for t in clocks])
    P=oval_points(c(0.),0.,np.array([0.]))[0,0]
    Q=oval_points(c(1.),1.,np.array([np.pi/2]))[0,1]
    high=turns*cfg["R"]/C0(cfg)
    if info:
        return dict(p=float(P),q=float(Q),gap=float(P-Q),min_turn=float(turns.min()),
            max_focus=float(high.max()),maxima=high.reshape(len(clocks),-1).max(axis=1).tolist(),
            amplitudes=[drift(cfg,t,w).tolist() for t in (0.,.5,1.)])
    def hinge(z,h):return .5*(z+np.sqrt(z*z+(.037*h)**2))
    return np.r_[cfg["gap_weight"]*hinge(cfg["gap"]-P+Q,.0002),
        cfg["turn_weight"]*hinge(.128-turns,.003),
        cfg["turn_weight"]*hinge(high-.978,.0018)]

def jacobian(fun,w):
    return np.stack([fun(w+1.e-22j*z).imag*1.e22 for z in np.eye(len(w))],axis=-1)

class Profile:
    def __init__(self,cfg,v):
        L=self.L=cfg["length"];C=C0(cfg)
        K0=cfg["start_K"];kp=cfg["pole_curvature"];q=np.pi/(2*L)
        a=1/(q*C)-1
        b=.5*(1-K0/q**2)-a
        d=a-b+(1+a)*(1-kp/q**2)/6
        Z=np.polynomial.Polynomial([0,1])
        F=C*Z*(1+a*(1-Z*Z)+b*(1-Z*Z)*Z**2+d*(1-Z*Z)**2*Z**2)
        c=np.sin(np.pi/2*(1-v));u=-q*np.sin(np.pi*v/2)
        self.B=np.stack([F(c),F.deriv()(c)*u,F.deriv(2)(c)*u*u-F.deriv()(c)*q*q*c])
        P=spline(cfg,"profile_knots",4,5)
        self.D=np.stack([P(v,i)/L**i for i in range(3)])
        self.k0=self.D.shape[-1]
        self.speeds=spline(cfg,"speed_knots",3,3)(v)
        self.k1=self.k0+self.speeds.shape[1]
        self.k=self.k1+3*len(cfg["arclength_modes"])-2
        self.metric_cols=2*cfg["tensor_terms"]*(len(cfg["tensor_knots"])-2)
    def fields(self,x):
        J,Jp,Jpp=self.B+self.D@x[:self.k0]
        if np.min(J)<=0:raise ValueError("radial collapse")
        K=-Jpp/J
        DK=-(self.D[2]+K[:,None]*self.D[0])/J[:,None]
        return J,Jp,K,DK

def weight(A,w):return A.multiply(w[:,None]).tocsr()
def embed(O,n,right):
    Z=sp.csr_matrix((O.shape[0],n))
    return sp.hstack([O,Z] if right else [Z,O],format="csr")

class Surface:
    def __init__(self,cfg,v,phi,t):
        self.cfg=cfg;self.v=v;self.phi=phi;self.t=t
        C=C0(cfg);L=cfg["length"];K=cfg["start_K"]
        self.V=np.repeat(v,len(phi));self.nodes=len(self.V)
        self.q=Profile(cfg,v)
        P=np.polynomial.Polynomial
        e=P([1,0,0,-10,15,-6]);f=P([0,1,0,-6,8,-3]);g=P([0,0,.5,-1.5,1.5,-.5])
        self.sigma=np.sqrt(cfg["pole_curvature"])
        spl=spline(cfg,"knots",3,3)
        n=cfg["modes"];self.d=spl.c.shape[1]*(n+1)
        self.p=3*self.d+2
        self.bases=[];self.operators=[];self.pole=[]
        # Exact angular derivatives of the prescribed waist, the moving normal
        # acceleration and the smooth tangent plane with a free polar Hessian.
        a,rho,rp,rpp=waist(cfg,t,phi)
        N=np.array([np.cos(a),np.sin(a)]);T=np.array([-np.sin(a),np.cos(a)])
        circle=np.array([np.cos(phi),np.sin(phi)])
        point=oval_points(cfg,t,phi)[:,:2].T
        O=[point,C*T,-C*C*N/rho]
        jet=[rho*N,rp*N+C*T,(rpp-C*C/rho)*N+C*rp/rho*T]
        self.inputs=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        freq=2*np.arange(n+1)
        for i,j in self.inputs:
            ops=[];base=[]
            # V and W use a fixed auxiliary angular scale C(1-v).
            def tensor(b,A):return np.outer(b,A).ravel()
            def left(p):return p.deriv(i)(v)/L**i
            def right(p):return (-1)**i*p.deriv(i)(1-v)/L**i
            scale=(C*(1-self.V))**(-j)
            for axis in range(3):
                odd=int(axis<2)
                w=freq+odd
                M=np.cos(np.outer(phi,w)+(j-int(axis==1))*np.pi/2)*w**j
                op=sp.kron(sp.csr_matrix(spl(v,i)/L**i),sp.csr_matrix(M),format="csr")
                if axis<2:
                    E=tensor(left(e),O[j][axis])-K*L*L*tensor(left(g),jet[j][axis])
                    E+=L*tensor(right(f),np.cos(phi+(j-axis)*np.pi/2))
                else:
                    E=L*tensor(left(f),np.full(len(phi),float(j==0)))
                base.append(E*scale);ops.append(weight(op,scale))
            self.bases.append(np.stack(base))
            self.operators.append(ops)
            C2=2**j*np.cos(2*phi+j*np.pi/2)
            unit=np.full(len(phi),float(j==0))
            self.pole.append(np.stack([scale*tensor(right(e),unit),
                -scale*L**2*tensor(right(g),unit),-scale*L**2*tensor(right(g),C2)]))
        self.pole=np.stack(self.pole)
        self.bases=np.stack(self.bases)
        self.orig=waist_angles(cfg,t,phi,np.zeros(len(cfg["arclength_modes"])))
        self.active=[]
        r=P([0.,0.,0.,10.,-15.,6.])
        for i,j in self.inputs:
            # Quintic Hermite data at the waist. Use powers of the distance
            # to the pole and scale angular derivatives before contraction.
            d=(C*(1-v))**(-j)*(-1.)**i/L**i
            self.active.append(np.stack([r.deriv(i)(1-v)*d,-K*L*L*g.deriv(i)(v)*d*(-1.)**i]))
        # Add the missing parity of the three Cartesian coordinates.
        # These are physical fields in the moving longitude. The comparison
        # tensor, in contrast, is stationary in material longitude.
        self.npre=self.d
        rr=cfg["odd_terms"]
        self.d+=spl.c.shape[1]*rr
        self.p=3*self.d+3
        self.phase=phi-t*np.pi/2
        self.k=self.q.k+3*self.q.metric_cols
        G=spline(cfg,"tensor_knots",3,3)(v)
        A0=np.outer(self.phase,2*np.arange(1,cfg["tensor_terms"]+1))
        self.target=sp.kron(sp.csr_matrix(G),sp.csr_matrix(np.column_stack([np.cos(A0),np.sin(A0)])),format="csr")
        self.mixed=[]
        for r,(i,j) in enumerate(self.inputs):
            scale=(C*(1-self.V))**(-j)
            for col in range(3):
                shift=1 if col<2 else 2
                freq=2*np.arange(rr)+shift
                b=np.cos(np.outer(phi,freq)+(j-int(col!=1))*np.pi/2)*freq**j
                extra=sp.kron(sp.csr_matrix(spl(v,i)/L**i),sp.csr_matrix(b),format="csr")
                self.operators[r][col]=sp.hstack([self.operators[r][col],weight(extra,scale)],format="csr")
            h=(-1)**i*g.deriv(i)(1-v)/L**i
            self.mixed.append(-scale*L**2*np.outer(h,2**j*np.sin(2*phi+j*np.pi/2)).ravel())
        self.mixed=np.stack(self.mixed)
    def correction(self,w,jac):
        def angles(z):return waist_angles(self.cfg,self.t,self.phi,z)
        b=angles(w)-self.orig
        a=np.stack([np.einsum("iv,ica->cva",l,b[:,j]).reshape(2,-1) for l,(_,j) in zip(self.active,self.inputs)])
        if jac:
            u=jacobian(angles,w)
            self.angle_der=np.stack([np.einsum("iv,icad->cvad",l,u[:,j]).reshape(2,-1,len(w)) for l,(_,j) in zip(self.active,self.inputs)])
        return a
    def direct(self,x,w,jac):
        # x=(K,height,log principal value, angle, Cartesian fields).
        eta=x[2];K=x[0]
        if abs(eta)>4 or abs(K)>18:raise ValueError("polar range")
        l=np.exp(eta);r=K/l
        h=.5*(l+r);d=.5*(l-r)
        angle=2*x[3];p=np.cos(angle);q=np.sin(angle)
        z=self.bases+np.stack([np.stack([a@b for a,b in zip(row,x[4:].reshape(3,-1))]) for row in self.operators])
        z[:,:2]+=self.correction(w,jac)
        rotated=self.pole[:,2]*p+self.mixed*q
        z[:,2]+=self.pole[:,0]*x[1]+self.pole[:,1]*h+rotated*d
        if jac:self.tail=np.stack([.5*(self.pole[:,1]-rotated)/l,self.pole[:,0],d*self.pole[:,1]+h*rotated,
            2*d*(self.mixed*p-self.pole[:,2]*q)],axis=-1)
        return z
    def columns(self,D):
        w=np.einsum('icn,icnk->nk',D[:,:2],self.angle_der)
        tail=np.einsum("ij,ijk->jk",D[:,2],self.tail)
        O=[sp.csr_matrix(w),sp.csr_matrix(tail)]
        for col in range(3):
            Q=sum(weight(self.operators[i][col],D[i,col]) for i in range(6) if np.any(D[i,col]))
            if not sp.issparse(Q):Q=sp.csr_matrix((self.nodes,self.d))
            O.append(Q)
        return sp.hstack(O,format="csr")

    def local(self,X,r,speed,target,info=False):
        cfg=self.cfg
        dot=lambda a,b:(a*b).sum(axis=0)
        F,V,W,A,B,D=X
        q=1.-self.V
        a=dot(V,V);b=dot(V,W);c=dot(W,W)
        det=a*c-b*b
        area=np.sqrt(det)
        N=np.cross(W.T,V.T).T/area
        l=-dot(N,A);m=-dot(N,B);n=-dot(N,D)
        mean=(c*l+a*n-2*b*m)/(2*det)
        k=(l*n-m*m)/det
        # Use a nonnegative sum of squares for the principal half-gap.
        e=l/a
        f=(m-b*e)/area
        split=np.sqrt((mean-e)**2+f*f+1.e-24)
        z=V[2];u=W[2]
        hor=(l*u*u-2*m*u*z+n*z*z)/(a*u*u-2*b*u*z+c*z*z+1.e-30)
        p=dot(F[:2],N[:2])/q**2
        R=cfg["R"];hi=R*(mean+split);lo=R*(split-mean)
        cylinder=p-R*dot(N[:2],N[:2])/q**2
        radius=np.sqrt(dot(F,F))
        if not np.iscomplexobj(X) and (np.min(det)<.005 or not np.all(np.isfinite(hor))):raise ValueError("immersion range")
        u,v,w=target
        E=a/speed**2-1.-u;G=c/r**2-1.-w;B=b/(r*speed)-v
        x=1+u;y=1+w
        det0=x*y-v*v
        if not np.iscomplexobj(target) and (min(x)<.5 or min(det0)<.48):raise ValueError("tensor cone")
        d11=E/x;d12=(B-v*d11)/np.sqrt(det0)
        d22=(G*x-2*v*B+v*v*d11)/det0
        half=.5*(d11+d22)
        gap=np.sqrt((.5*(d11-d22))**2+d12*d12+1.e-24)
        if info:
            def peak(w):
                h=int(np.argmax(w));i,j=divmod(h,len(self.phi))
                return [float(w[h]),float(self.v[i]),float(self.phi[j])]
            return dict(time=float(self.t),relative=peak(abs(half)+gap),radius=peak(radius),
                focus=peak(np.maximum(hi,lo)),nest=peak(abs(R*k)/np.maximum(abs(hor),1.e-16)),
                cylindrical=peak(-cylinder),min_z=float(np.min(z/q)),min_p=float(np.min(p)),min_h=float(np.min(hor)),area=float(np.min(area)),
                metric_determinant=float(det0.min()),rms=float(np.sqrt(np.mean(d11*d11+2*d12*d12+d22*d22))))
        def plus(w,s,f):return .5*s*(w+np.sqrt(w*w+(.047*f)**2))
        rows=[d11,np.sqrt(2)*d12,d22]
        if cfg["spec"]>0:
            for w in [half+gap,gap-half]:rows.append(plus(w-cfg["threshold"],cfg["spec"],.08*cfg["threshold"]))
        for w in [hi,lo]:rows.append(plus(w-cfg["focus"],cfg["bend"],cfg["hinge"]))
        # Every offset is a radial graph in the cylindrical chart. No K/c price.
        for w in [.123-z/q,.041-cylinder]:rows.append(plus(w,cfg["orient"],.006))
        if self.t==0.:rows.append(plus(radius-cfg["outer"],cfg["price"],.00017))
        return np.stack(rows)

def gram(X):
    _,V,W=X[:3]
    dot=lambda a,b:(a*b).sum(axis=0)
    return np.stack([dot(V,V),dot(V,W),dot(W,W)])

def marks(cfg,off):
    v=np.array(cfg["knots"])
    return (v[:-1,None]+np.outer(np.diff(v),off)).ravel()

def price_field(H,V):
    # Eigenvalue interval of V relative to H.
    u,v,w=np.moveaxis(H,-1,0)
    l,m,n=np.moveaxis(V,-1,0)
    det=u*w-v*v
    x=l/u
    y=(m-v*x)/np.sqrt(det)
    z=(n*u-2*m*v+v*v*x)/det
    half=.5*(x+z);gap=np.hypot(.5*(x-z),y)
    return half-gap,half+gap


def diagnostic(cfg,raw):
    x=raw['X'];k=2*len(cfg['arclength_modes'])
    w=x[:k-1];K=x[k-1]
    states=x[k:].reshape(2,-1)
    for test in cfg["checks"]:
        phi=np.unique(np.r_[0.,np.pi/2,(np.arange(test["angles"])+test["shift"])*np.pi/test["angles"]])
        y=np.unique(np.r_[marks(cfg,test["off"]),.000031,.99995])
        times=np.linspace(0.,1.,test["clocks"])
        best=[-1.];edge=0.;geo=[]
        for v in np.array_split(y,7):
            def sample(i,t):
                o=Surface(cfg,v,phi+t*np.pi/2,float(i))
                X=o.direct(np.r_[K,states[i]],w,False)
                return X
            G=sum(gram(sample(i,i)).T for i in [0,1])/2
            for t in times:
                X=(1-t)*sample(0,t)+t*sample(1,t)
                lo,hi=price_field(G,gram(X).T)
                price=np.maximum(1-lo,hi-1);j=price.argmax()
                if t==0. or t==1.:edge=max(edge,float(price[j]))
                if price[j]>best[0]:
                    best=[float(price[j]),float(v[j//len(phi)]),float(phi[j%len(phi)]),float(t)]
                o=Surface(cfg,v,phi,t);unit0=np.ones(o.nodes)
                geo.append(o.local(X,unit0,unit0,np.zeros((3,o.nodes)),True))
                del o
        def worst(k):return max((r[k]+[r["time"]] for r in geo),key=lambda r:r[0])
        log("BRIDGE_CHECK",error=best,end=edge,cylinder=worst("cylindrical"),focus=worst("focus"),
            min_z=min(r["min_z"] for r in geo),clocks=len(times))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    p=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    raw=np.load(p,allow_pickle=False)
    assert raw["end_pair"]
    diagnostic(cfg,raw)
    x=[exact(v) for v in raw["X"]]
    n=len(cfg["arclength_modes"]);K=x[2*n-1]
    T=x[2*n:]
    assert len(T)==2*(3+3*(len(cfg["knots"])-2)*(cfg["modes"]+1+cfg["odd_terms"]))
    L=cfg["L"]=A(str(cfg["length"]));C=cfg["C"]=A(str(cfg["perimeter_scale"]))
    cfg["mesh"]=[A(str(z)) for z in cfg["knots"]]
    cfg["k0"]=A(str(cfg["start_K"]))
    cfg["R1"]=A(str(cfg["R"]))
    cfg["price"]=A(str(cfg["limit"]))
    cfg["radius"]=A(str(cfg["outer"]))
    cfg["top"]=max(2*cfg["modes"]+1,2*cfg["odd_terms"],2*n)
    assert cfg["R1"]*5>cfg["radius"]
    coeff=[];w=[]
    for t in range(2):
        v=T[t*(len(T)//2):(t+1)*(len(T)//2)]
        assert v[0]>cfg["R1"]
        coeff.append(bernstein(cfg,v,K))
        drift0=[A(str(cfg["first_motion"]))]+x[n:2*n-1]
        w.append([A(str(a))+b+t*c for a,b,c in zip(cfg["arclength_modes"],x[:n],drift0)])
    assert w[1][0]>w[0][0]>0 and cfg["k0"]<0
    begin=time.monotonic()
    for trial in cfg["passes"]:
        ntheta=trial["panels"]
        cfg["h"]=pi/(2*ntheta);cfg["depth"]=trial["depth"]
        models=[angles(zero,w[t],cfg["top"],ntheta,trial["order"],C) for t in range(2)]
        counter=Counter();first=[];examples=[]
        for j in range(ntheta):
            mats=[(coeff[i]*models[i][1][j]).tolist() for i in range(2)]
            for k in range(len(cfg["mesh"])-1):
                last=k+2==len(cfg["mesh"])
                (X,g),(Y,h)=[make_field(M,k,cfg,last) for M in mats]
                why=[]
                prove(cfg,[project(X),project(Y)],1-cfg["mesh"][k],1-cfg["mesh"][k+1],last,0,counter,why)
                if why and len(examples)<9:examples.append([j,k]+why)
            if sum(v for key,v in counter.items() if key not in ("ok","depth"))>1000:break
            if j in (0,16,128) or (j+1)%256==0:
                log("SPAN_SCAN",angle=j,counts=dict(counter),seconds=time.monotonic()-begin)
        result=dict(counts=dict(counter),bad=examples,panels=ntheta,degree=trial["order"])
        dest=out/("tube-"+str(ntheta)+".json")
        dest.write_text(json.dumps(result))
        log("WHOLE_BRIDGE",**result,sha=hashlib.sha256(dest.read_bytes()).hexdigest(),seconds=time.monotonic()-begin)
        del models
        if not examples:break
if __name__=="__main__":main()
