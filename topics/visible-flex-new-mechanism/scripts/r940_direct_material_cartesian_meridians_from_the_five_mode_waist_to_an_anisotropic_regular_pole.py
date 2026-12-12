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

def continue_series(y,base):
    # s = phi in this recurrence. u=v/knots[1].
    c=cfg["C"];ell=cfg["L"]*cfg["mesh"][1]
    t=[p*(one/c) for p in ds(y[0])]
    n=[t[1],-t[0],Poly([zero])]
    inv=inverse(dot(t,ds(n)))
    X=y[:3].copy()
    for k in range(3,cfg["through"]+1):
        a,b,g=[product(base,i,j)-product(X,i,j) for i,j in powers(k)]
        h=a*(one/(2*k*ell));p=b*(one/(k*c))
        q=cut((g*(one/(2*c))-prime(p))*inv)
        X.append([cut(p*t[j]+q*n[j]) for j in (0,1)]+[h])
        # Exact equalities of the three new coefficient functions.
        for i,j in powers(k):
            r=product(base,i,j)-product(X,i,j)
            for u in (0,1,2):
                assert val(r,u).contains(0), (k,i,j,u,str(val(r,u)))
    return X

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

def patch(A,X,degree,width):
    # Add the difference jets times the inverse cutoff series,
    # closing the value and both derivatives at u=width.
    out=np.zeros((degree+4,3,3))
    out[:len(A)]=A
    for i in range(3,degree+1):
        e=X[i]-out[i]
        for j in range(4):out[i+j]+=e*(comb(3,j)*(-1./width)**j)
    assert np.max(np.abs(out[:degree+1]-X[:degree+1]))<1.e-6*max(1,np.max(np.abs(X)))
    return out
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
    coeff=[bernstein(cfg,v[n:],K) for v in V]
    nt=cfg["quadrant"];D=cfg["order"]
    cfg["h"]=pi/(4*nt)
    models=[angles(zero,v[:n],cfg["top"],2*nt,D,C) for v in V]
    C0=[Matrix(Q.tolist()[:18]) for Q in coeff]
    global tail
    tail=2*cfg["through"]+4
    assert cfg["order"]>tail
    peaks={}
    def keep(k,val,j,u,a):
        ix=np.argmax(val)
        v=float(val[ix])
        if k not in peaks or peaks[k][0]<v:peaks[k]=[v,j,float(u[ix]),float(a)]
    u=np.linspace(0.,1.,121)
    for j in range(nt):
        phi=(2*j+1)*cfg['h']
        Y=[jets((m*model[1][j]).tolist()) for m,model in zip(C0,models)]
        ref=Y[2]
        B=snapshot(ref);W=observe(B,u)
        for pos in [0,1]:
            y=Y[pos]
            A0=snapshot(y)
            X=snapshot(continue_series(y,ref))
            code=str(pos)+"_"
            def score(s,A,w=1.):
                Z=observe(A,u*w)
                V=observe(B,u*w)
                T=measures(Z,V)
                for i,name in enumerate(["g","f"]):keep(code+s+name,T[i],j,u*w,phi)
                O=observe(A0,u*w)
                for i,name in enumerate(["position","du","angle"]):
                    delta=Z[i]-O[i]
                    keep(code+s+name,np.sqrt(dotf(delta,delta)),j,u*w,phi)
            score("base_",A0)
            for order in cfg["orders"]:
                for width in cfg["widths"]:
                    name=f"j{order}_w{width}_"
                    score(name,patch(A0,X,order,width),width)
                    score("raw_"+name,X[:order+1],width)
            for i in range(3,len(X)):
                keep(code+f"term{i}",np.array([np.linalg.norm(X[i,0])]),j,u,phi)
        if (j+1)%32==0:log("FRONT",covered=j+1,seconds=time.monotonic()-begin)
    dest=out/"front.json";dest.write_text(json.dumps(peaks))
    log("COLLAR_JETS",panels=nt,seconds=time.monotonic()-begin,sha=hashlib.sha256(dest.read_bytes()).hexdigest())
    for p in [0,1]:
        lead=str(p)+"_"
        log("DISK_JETS",position=p,results={k[2:]:v for k,v in peaks.items() if k.startswith(lead)})
if __name__=="__main__":main()
