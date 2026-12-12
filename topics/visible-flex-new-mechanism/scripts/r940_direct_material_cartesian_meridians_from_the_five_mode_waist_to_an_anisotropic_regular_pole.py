"""Ball enclosures on all three independent positions of five marked disks.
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
ctx.prec=210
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
    K=[sum(a*T[4*j][0][i] for j,a in enumerate(waist_k)) for i in range(d+1)]
    J=product(rho,K)
    return [[-C*v for v in s],[C*v for v in c],product(c,J),product(s,J)]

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
    Z=[-sum(sum(X[j][1::2])+(X[j][-1]-X[j][-1])/2*(1-d%2) for X,_ in records) for j in range(2)]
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
            first=B.get(2,zero)*knots[1]*knots[2]/20
            last=B.get(m+3,zero)*(1-knots[-2])*(1-knots[-3])/20
            if i==0:
                first-=A(str(cfg['relief']))*knots[1]**2*g(u)
            body.append([e(v),-k0*L**2*first,L*a(1-v),L*a(v),e(1-v),-L**2*last]+[B.get(j+3,zero) for j in range(m)])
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

def bycontrol(cfg,raw):
    a=raw["x"]
    p=len(cfg["knots"])-2
    M=cfg["modes"]+1
    m=cfg.get("waist",8)
    assert m%2==0
    k=cfg["seam_order"]+1
    shared=[exact(x) for x in a[:k]]
    u=exact(a[k]);K=(2*u).exp()
    key=k+1
    nr=M+(M+1)//2
    w=np.zeros(m)
    w[1::2]=a[key:key+m//2];key+=m//2
    H=a[key];key+=1
    B=a[key:key+nr*p].reshape(p,nr);key+=nr*p
    X=B[:,:M];Y=X*(-1.)**np.arange(M)
    Z=np.zeros((p,M));Z[:,::2]=B[:,M:]
    def form(w,H,b,D):
        return [exact(z) for z in w]+[exact(H),u+exact(b),zero]+[exact(z) for z in D.transpose(1,0,2).ravel()]
    center=form(w,H,0.,np.stack([X,Y,Z],axis=1))
    def read(at):
        if at==0:
            angle=a[key:key+m];pos=key+m
        else:
            angle=np.r_[raw["rows"][at,0],a[key:key+m-1]];pos=key+m-1
        H,b=a[pos:pos+2];pos+=2
        return form(angle,H,b,a[pos:pos+p*3*M].reshape(p,3,M)),pos+p*3*M
    first,key=read(0)
    inner,key=read(9)
    assert key==len(a)
    return [first,inner,center],shared,K,m

def jets(x):
    out=[[] for _ in range(6)]
    for i in range(3):
        y=[Poly(t) for t in x[6*i:6*i+6]]
        for k in range(6):
            out[k].append(sum(y[t]*int((-1)**(k-t)*comb(5,k)*comb(k,t)) for t in range(k+1)))
    return out

def val(p,k):return p[k] if k<len(p) else zero
def cut(q):return Poly([q[i] for i in range(min(tail+1,len(q)))])
def dot(x,y):return cut(sum(a*b for a,b in zip(x,y)))
def prime(q):return cut(q.derivative()*(one/cfg["h"]))
def ds(x):return [prime(q) for q in x]
def inverse(q):
    a=[one/q[0]]
    for i in range(1,tail+1):
        a.append(-a[0]*sum(a[i-k]*val(q,k) for k in range(1,i+1)))
    return Poly(a)

def product(y,k,l):
    # Order l in the indicated metric coefficient.
    if k==0:return sum((i*(l+2-i))*dot(y[i],y[l+2-i]) for i in range(1,l+2) if max(i,l+2-i)<len(y))
    if k==1:return sum(i*dot(y[i],ds(y[l+1-i])) for i in range(1,l+2) if max(i,l+1-i)<len(y))
    return sum(dot(ds(y[i]),ds(y[l-i])) for i in range(l+1) if max(i,l-i)<len(y))

def powers(k):
    return [(0,k-1),(1,k-1),(2,k)]

def snapshot(X):
    h=cfg["h"]
    return np.array([[[float(val(p,k)*([one,one/h,2/h**2][k])) for p in row] for k in range(3)] for row in X])

def observe(X,u):
    k=np.arange(len(X))
    b=[np.column_stack([comb(int(l),j)*[1,1,2][j]*u**(l-j) if l>=j else 0.*u for l in k]) for j in range(3)]
    # Return true derivatives in u and phi, separately.
    return np.array([b[i]@X[:,j] for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]])

def dotf(x,y):return np.sum(x*y,axis=-1)
def gram(Y):return np.array([dotf(Y[1],Y[1]),dotf(Y[1],Y[2]),dotf(Y[2],Y[2])])
def ratio(g,h):
    a,b,c=g;x,y,z=h
    d=a*c-b*b
    p=x/a
    q=(y-p*b)/np.sqrt(d)
    r=(c*x+a*z-2*b*y)/(2*d)
    return r,np.hypot(p-r,q)
def measures(U,W):
    g=gram(U)
    m,h=ratio(gram(W),g)
    err=np.abs(m-1.)+h
    N=np.cross(U[2],U[1])
    z=np.sqrt(dotf(N,N))
    II=[float(cfg["R"])*dotf(N,a)/z for a in U[3:]]
    m,h=ratio(g,II)
    return np.array([err,np.abs(m)+h,np.sqrt(dotf(U[0]-W[0],U[0]-W[0]))])

def reflected(v,n,m):
    s=[one*(-1)**j for j in range(m+1)]
    D=v[n+3:];p=len(cfg["mesh"])-2
    w=p*(m+1)
    assert len(D)==3*w
    u=[a*(-1)**(j+1) for j,a in enumerate(v[:n])]
    return u+[v[n],2*waist_log-v[n+1],zero]+[D[t*w+j]*s[j%(m+1)] for t in (1,0,2) for j in range(w)]

def meanseries(Y,limit):
    c=cfg["C"];ell=cfg["L"]*cfg["mesh"][1]
    F=[y[:3].copy() for y in Y]
    frames=[]
    for y in Y:
        t=[p*(one/c) for p in ds(y[0])]
        n=[t[1],-t[0],Poly([zero])]
        frames.append((t,n,inverse(dot(t,ds(n)))))
    M=len(Y)
    div=inverse(sum(cut(r*r) for _,_,r in frames))
    for k in range(3,limit+1):
        # Particular solution relative to the middle with zero kth term.
        target=[product(F[2],i,j) for i,j in powers(k)]
        known=[];zz=Poly([zero]);pp=Poly([zero]);rr=Poly([zero])
        for i,(x,(t,n,r)) in enumerate(zip(F,frames)):
            a,b,g=[T-product(x,d,l) for T,(d,l) in zip(target,powers(k))]
            h=a*(one/(2*k*ell));p=b*(one/(k*c))
            q=cut((g*(one/(2*c))-prime(p))*r)
            v=[cut(p*t[j]+q*n[j]) for j in (0,1)]+[h]
            known.append(v)
            d=[o-u for o,u in zip(Y[i][k],v)] if k<len(Y[i]) else [-u for u in v]
            zz+=d[2];pp+=dot(d,t);rr+=cut(dot(d,n)*r)
        z=zz*(one/M);p=pp*(one/M);q=cut(div*rr)
        for x,v,(t,n,r) in zip(F,known,frames):
            x.append([cut(v[j]+p*t[j]+q*r*n[j]) for j in (0,1)]+[v[2]+z])
        for i,j in powers(k):
            G=product(F[2],i,j)
            for x in F:
                r=product(x,i,j)-G
                for u in (0,1,2):
                    assert val(r,u).contains(0), (k,i,j,u,str(val(r,u)))
    return F

def eased(A,B,w):
    # Match B through order two at the transition start u=w and return
    # to A through order two at u=1 with a quadratic Hermite data set.
    # Evaluate derivatives in each angular order in the scaled variable r.
    z=1.-w
    delta=np.zeros((3,3,3))
    for sign,E in ((1,B),(-1,A)):
        for i in range(3):
            for k in range(i,len(E)):
                delta[i]+=sign*comb(k,i)*z**i*w**(k-i)*E[k]
    # delta[2] is a Taylor coefficient, not the full derivative
    c=np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,1,-3,3,-1]])
    return np.einsum("ik,iab->kab",c,delta)
def fdot(u,v):
    return np.sum(u*v,axis=0)
def outer(u,v):
    return np.cross(u,v,axis=0)

def pencil(Y,Z):
    # Eigenvalues of Z relative to Y and their differential with
    # respect to Z. Return gradients with the cross term doubled.
    a,b,c=Y;l,m,n=Z
    D=a*c-b*b
    u=1./np.sqrt(a);v=-b/np.sqrt(a*D);w=np.sqrt(a/D)
    x=l*u*u;y=u*(l*v+m*w);z=l*v*v+2*m*v*w+n*w*w
    h=.5*(x+z);p=.5*(x-z)
    r=np.sqrt(p*p+y*y+1.e-28)
    def pull(f,g):
        i=.5*(f+g);j=.5*(f-g)/r
        d=i+j*p;e=j*y;k=i-j*p
        return d*u*u+2*e*u*v+k*v*v,2*(e*u*w+k*v*w),k*w*w
    return h+r,h-r,pull

def polyfields(M,u):
    # M[pose,phi,power,angular-order,axis]. Return scaled radial slots
    # separately from the three actual position coordinates.
    n=M.shape[2];ans=[]
    for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
        H=np.stack([comb(k,i)*[1,1,2][i]*u**(k-i) if k>=i else np.zeros_like(u) for k in range(n)],axis=1)
        ans.append(np.einsum("uk,apkc->caup",H,M[:,:,:,j],optimize=True))
    return np.stack(ans)
def hermite_part(A,B,w,u):
    X=np.array([[eased(a,b,w) for a,b in zip(v,z)] for v,z in zip(A,B)])
    Y=polyfields(X,u)
    for i,j in enumerate([0,1,0,2,1,0]):Y[i]/=(1.-w)**j
    return polyfields(A,w+(1.-w)*u)+Y

class ClosedReturn:
    def __init__(self,A,B,phi,params,w,points,inside=False):
        from scipy.interpolate import BPoly
        self.R=cfg['R'];self.width=w;self.phi=phi
        u=points
        self.u=u*w if inside else w+(1.-w)*u
        self.initial=polyfields(B,self.u) if inside else hermite_part(A,B,w,u)
        self.gap=1.-cfg["knots"][1]*self.u[:,None]
        self.ell=cfg["length"]*cfg["knots"][1]
        if inside:return
        d=cfg["radial_degree"];m=cfg["angular_order"]
        spline=BPoly(np.eye(d+1)[:,None,3:-3],[0.,1.])
        self.shape=(3,d-5,m+1)
        f=2*np.arange(1,params.shape[-1]+1)
        S=np.outer(f,phi)
        a=phi+(params/f)@np.sin(S);q=1.+params@np.cos(S);dq=-(params*f)@np.sin(S)
        n=np.stack([np.cos(a),np.sin(a),np.zeros_like(a)])
        t=np.stack([-n[1],n[0],n[2]])
        W=[n,q*t,dq*t-q*q*n]
        modes=2*np.arange(m+1)
        V=[np.cos(np.outer(modes,phi)+j*np.pi/2)*modes[:,None]**j for j in range(3)]
        angular=[sum(comb(j,l)*W[l][:,:,None,:]*V[j-l][None,None,:,:] for l in range(j+1)) for j in range(3)]
        for field in angular:field[:,2,1::2]=0.
        scale=((1.-w)*self.ell)**2/(d*(d-1))
        D=[scale*spline(u,nu=i)/(1.-w)**i for i in range(3)]
        inv=np.linalg.inv(np.linalg.cholesky(D[2].T@D[2]/len(u)/self.ell**4+1.e-6*np.eye(d-5)).T)
        self.bases=[(D[i]@inv,angular[j]) for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]]
        self.L=inv
    def field(self,x):
        Z=x.reshape(self.shape)
        P=self.initial.copy()
        for j,(U,V) in enumerate(self.bases):
            H=np.einsum('adm,camp->cadp',Z,V,optimize=True)
            P[j]+=U@H
        return P
    def gradient(self,H):
        A=sum(np.einsum('cadp,camp->adm',U.T@H[j],V,optimize=True) for j,(U,V) in enumerate(self.bases))
        return A.ravel()
    def assess(self,x=None,detail=False,order=4,margin=.991,target=.000563):
        F,U,V,B,C,D=self.initial if x is None else self.field(x)
        a,b,c=fdot(U,U),fdot(U,V),fdot(V,V)
        G=a,b,c
        hi,lo,proj=pencil((a[2:],b[2:],c[2:]),G)
        T=outer(V,U)
        ar=np.sqrt(fdot(T,T));N=T/ar
        L=[self.R*fdot(N,Z) for Z in [B,C,D]]
        kh,kl,curve=pencil(G,L)
        if detail:
            def worst(z):
                i,j,k=np.unravel_index(z.argmax(),z.shape)
                return [float(z[i,j,k]),int(i),float(self.u[j]),float(self.phi[k])]
            cyl=(fdot(N[:2],F[:2])-self.R*fdot(N[:2],N[:2]))/self.gap**2
            return dict(metric=worst(np.maximum(hi-1.,1.-lo)),focus=worst(np.maximum(kh,-kl)),
                radius=worst(np.sqrt(fdot(F,F))[:1]),height=worst(-U[2]/self.ell/self.gap),cylinder=worst(-cyl))
        data=0.
        def hinge(z,scale):
            nonlocal data
            r=np.maximum(z/scale,0.)
            p=r**(order-1)
            data+=np.sum(p*r)/order
            return p/scale
        f=hinge(hi-1.-target,.0003)
        g=-hinge(1.-target-lo,.0003)
        H=list(proj(f,g));ref=proj(-hi*f,-lo*g)
        for i in range(3):H[i][2]+=np.sum(ref[i],axis=0)
        p=hinge(kh-margin,.05)
        s=-hinge(-kl-margin,.05)
        E=curve(-p*kh,-s*kl)
        d,e,f=[r+t for r,t in zip(H,E)]
        D1=2*d*U+e*V;D2=2*f*V+e*U
        l,m,r=curve(p,s)
        dN=self.R*(l*B+m*C+r*D)
        dt=(dN-N*fdot(dN,N))/ar
        D1+=outer(dt,V);D2+=outer(U,dt)
        H=np.stack([np.zeros_like(D1),D1,D2,self.R*l*N,self.R*m*N,self.R*r*N])
        grad=self.gradient(H)
        v=(order*data+1.e-27)**(1./order)
        return v+2.e-5*(x@x),grad/(v**(order-1))+4.e-5*x

def main():
    global cfg,coeff,models,waist_k,jobs_out,begin
    import multiprocessing as mp
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    p=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    raw=np.load(p,allow_pickle=False)
    V,waist_k,K,n=bycontrol(cfg,raw)
    L=cfg["L"]=A(str(cfg["length"]));C=cfg["C"]=A(str(cfg["perimeter_scale"]))
    cfg["mesh"]=[A(str(z)) for z in cfg["knots"]]
    cfg["k0"]=one
    cfg["R1"]=A(str(cfg["R"]))
    cfg["eps"]=A(str(cfg["limit"]))
    cfg["radius"]=A(str(cfg["outer"]))
    cfg["top"]=max(2*cfg["modes"]+1,4*cfg["seam_order"],2*n)
    assert cfg["R1"]*5>cfg["radius"] and cfg["odd_terms"]==0
    assert all(row[n]>cfg["R1"] for row in V)
    begin=time.monotonic()
    global waist_log
    waist_log=K.log()/2
    V=V+[reflected(v,n,cfg["modes"]) for v in V[:2]]
    coeff=[bernstein(cfg,v[n:],K) for v in V]
    nt=cfg["quadrant"];D=cfg["order"]
    cfg["h"]=pi/(4*nt)
    models=[angles(-cfg['h'],v[:n],cfg["top"],2*nt,D,C) for v in V]
    C0=[Matrix(Q.tolist()[:18]) for Q in coeff]
    global tail
    tail=2*cfg["through"]+4
    assert cfg["order"]>tail
    from scipy.optimize import minimize
    outer_rows=[];inner_rows=[]
    for j in range(nt+1):
        Y=[jets((m*model[1][j]).tolist()) for m,model in zip(C0,models)]
        Z=meanseries(Y,cfg["through"])
        outer_rows.append([snapshot(y) for y in Y[:3]])
        inner_rows.append([snapshot(y) for y in Z[:3]])
        if j%64==0:log("FRONT",covered=j,seconds=time.monotonic()-begin)
    A0=np.swapaxes(np.array(outer_rows),0,1)
    B0=np.swapaxes(np.array(inner_rows),0,1)
    phi=np.arange(nt+1)*np.pi/(2*nt)
    params=np.array([[float(x) for x in v[:n]] for v in V[:3]])
    for i,w in enumerate(cfg["widths"]):
        sites=np.arange(0,nt+1,3)
        u=np.linspace(0.,1.,cfg["samples"])
        obj=ClosedReturn(A0[:,sites],B0[:,sites],phi[sites],params,w,u)
        check=ClosedReturn(A0,B0,phi,params,w,np.linspace(0.,1.,251))
        # Re-express the identical Bernstein controls in the checking frame.
        def price(x):
            d=np.einsum('ij,ajm->aim',np.linalg.solve(check.L,obj.L),x.reshape(obj.shape))
            return check.assess(d.ravel(),True)
        core=ClosedReturn(A0,B0,phi,params,w,np.linspace(0.,1.,131),True)
        log("INNER_BAND",width=w,core=core.assess(detail=True),outer=check.assess(detail=True))
        x=np.zeros(np.prod(obj.shape))
        for p,b,t,count in cfg["solve"]:
            fun=lambda z:obj.assess(z,False,p,b,t)
            f,g=fun(x)
            if np.linalg.norm(g)<1.e-12:break
            direction=g/np.linalg.norm(g)
            err=[]
            for h in [1.e-4,1.e-6,1.e-8]:
                d=(fun(x+h*direction)[0]-fun(x-h*direction)[0])/(2*h)
                err.append(float(abs(d-g@direction)/max(1.e-9,np.linalg.norm(g))))
            log("SLEEVE_DER",width=w,errors=err)
            assert min(err)<.004
            r=minimize(fun,x,method="L-BFGS-B",jac=True,options=dict(maxcor=16,maxiter=count,gtol=1.e-10,ftol=1.e-12))
            x=r.x
            log("SLEEVE_OPT",width=w,steps=r.nit,result=str(r.message),f=float(r.fun),work=obj.assess(x,True),check=price(x),seconds=time.monotonic()-begin)
        control=np.einsum('ij,ajm->aim',obj.L,x.reshape(obj.shape))
        control[2,:,1::2]=0.
        dest=out/f"joint-{i}.npz"
        np.savez_compressed(dest,amplitude=control,width=w,waists=params)
        log("SLEEVE_END",width=w,check=price(x),norm=float(np.linalg.norm(control)),sha=hashlib.sha256(dest.read_bytes()).hexdigest(),seconds=time.monotonic()-begin)
if __name__=="__main__":main()
