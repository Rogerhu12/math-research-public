# Spatial and temporal proof pass in a fresh Python process.
"""Certify all real affine and cubic time parameters at once on the closed control spheres."""
from flint import arb as A,arb_mat as Matrix,arb_poly as Poly,ctx
from pathlib import Path
from math import comb
from collections import Counter
import sys,json,hashlib,time
import numpy as np
ctx.prec=184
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

def slope(x,w,T,d,h,C,center=None):
    # a is normal angle, a' positive turning rate.
    alpha=x+sum(r*T[j*2][1][0]/(2*j) for j,r in enumerate(w,1))
    turn=[(one if i==0 else zero)+sum(r*T[j*2][0][i] for j,r in enumerate(w,1)) for i in range(d+1)]
    if center is not None:
        a=[(one if i==0 else zero)+sum(r*center[j*2][0][i] for j,r in enumerate(w,1)) for i in range(d)]
        for i in range(d):
            top=min(i+5,d)
            turn[i]=a[i]+unit*(sum(abs(a[l])*comb(l,i) for l in range(i+1,top))+abs(turn[top])*comb(top,i))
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
        g=slope(x,w,T,d,h,C);r=slope(x+unit*h,w,S,d,h,C,T)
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
    knots=[A(str(y)) for y in cfg["knots"]];m=len(knots)-2
    # Exact Cox-de Boor evaluations strictly inside the element.
    t=[zero]*5+knots+[one]*5
    x=[A(2*i+1)/12 for i in range(6)]
    mat=Matrix([[comb(5,j)*u**j*(1-u)**(5-j) for j in range(6)] for u in x]).inv()
    def segment(i):
        body=[]
        for u in x:
            v=cfg['mesh'][i]+(cfg['mesh'][i+1]-cfg['mesh'][i])*u
            k0span=max(j for j,z in enumerate(cfg["knots"]) if z<=cfg['fine'][i])
            assert cfg["knots"][k0span+1]>=cfg['fine'][i+1]
            B={k0span+5:one}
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
    for i in range(len(cfg['mesh'])-1):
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
def make_field(M,k,cfg,last,compute=True):
    a=1-cfg["mesh"][k];b=1-cfg["mesh"][k+1]
    dv=a-b;h=cfg["h"];L=cfg["L"];C=cfg["C"]
    F=[[Poly(r) for r in M[18*k+6*j:18*k+6*(j+1)]] for j in range(3)]
    dphi=lambda X:[p.derivative()*(one/h) for p in X]
    U=[[p*(one/L) for p in grad(x,dv)] for x in F]
    V=[dphi(x) for x in F]
    if last:V=[down(v,dv) for v in V]
    V=[[p*(one/C) for p in v] for v in V]
    return F+U+V,None
def bycontrol(cfg,raw):
    a=raw["x"][1:]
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
        if at!=9:
            angle=a[key:key+m];pos=key+m
        else:
            angle=np.r_[raw["rows"][at,0],a[key:key+m-1]];pos=key+m-1
        H,b=a[pos:pos+2];pos+=2
        return form(angle,H,b,a[pos:pos+p*3*M].reshape(p,3,M)),pos+p*3*M
    assert cfg["ids"][:3]==[18,0,9]
    forms=[]
    for k in cfg["ids"][1:]:
        f,key=read(k)
        forms.append(f)
    assert key==len(a)
    return forms+[center],shared,K,m


from scipy import sparse as sp
def eliminate(x,n,odd,tail=False):
    if tail and x>=n-1:return None
    if x==0 and odd:return None
    if x==n and not tail and not odd:return None
    if x<0:return (1,(-1)**odd)
    if x>n:return (n-1,(-1)**(1-odd))
    return (x,1)
def operators(knots,waves,center):
    h=len(knots)-1;m=waves
    index={};traces=[]
    for axis in range(3):
        r=[];c=[];w=[]
        for i in range(-1,h+2):
            v=eliminate(i,h,axis==2,True)
            if v is None:continue
            for j in range(-1,m+2):
                if axis==2:
                    f=(abs(j) if j<=m else m-1,1)
                else:f=eliminate(j,m,axis==1)
                if f is None:continue
                k=f[0];a=axis
                if center:
                    if axis==1:a=0;k=m-k
                    if axis==2:k=min(k,m-k)
                col=index.setdefault((v[0],a,k),len(index))
                c.append(col);r.append((i+1)*(m+3)+j+1);w.append(v[1]*f[1])
        traces.append((w,r,c))
    return [sp.csr_matrix((np.asarray(w,dtype=float),(r,c)),shape=((h+3)*(m+3),len(index))) for w,r,c in traces]

def basis3(v,t,i):
    # Local cubic weights for either a radial point or a whole angle
    # panel with affine polynomial coordinate v.
    B={i+3:one}
    for k in range(1,4):
        G={}
        for j,u in B.items():
            d=one/(t[j+k]-t[j])
            G[j]=G.get(j,zero)+u*(v-t[j])*d
            G[j-1]=G.get(j-1,zero)+u*(-v+t[j+k])*d
        B=G
    return B
def local_coefficients(cfg,scale,extra=False):
    item=cfg["sources"][1];file=Path(item['input'])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==item['sha']
    u=np.load(file,allow_pickle=False)
    def weights(points):
        x=[A(str(v)) for v in points]
        t=[-v for v in x[3:0:-1]]+x+[2-v for v in x[-2:-5:-1]]
        grid=cfg['mesh']
        U=[A(2*i+1)/12 for i in range(6)]
        L=Matrix([[comb(5,j)*v**j*(1-v)**(5-j) for j in range(6)] for v in U]).inv()
        out=[]
        for i in range(len(grid)-1):
            z=cfg['fine'][i]
            k=points.index(z) if z in points else max(c for c,e in enumerate(points) if e<z)
            assert points[k]<=z and points[k+1]>=cfg['fine'][i+1]
            S=[]
            for v in U:
                w=basis3(grid[i]+(grid[i+1]-grid[i])*v,t,k)
                S.append([w.get(j,zero) for j in range(len(t)-4)])
            out.extend((L*Matrix(S)).tolist())
        return Matrix(out)
    layers=[]
    for j,st in enumerate(cfg["corrections"]):
        if extra and j!=extra:continue
        knots=sorted(set(cfg["knots"]+st["add"]))
        m=st["angular"]
        assert cfg["quadrant"]%m==0
        if extra:
            L=[]
            def read(file,sha):
                path=Path(file)
                assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
                d=np.load(path,allow_pickle=False)
                if 'pair' in d:assert list(d['pair'])==row
                return d['x']
            for l in range(cfg["first"],cfg["last"]):
                row=cfg['pairs'][l]
                a=cfg["original"].index(row)
                if extra==1:
                    x=read("port-%d.npz"%a,cfg["arcfiles"][a])
                    L.extend(np.split(x,2))
                else:
                    z=read("quarters-%d.npz"%l,cfg["subfiles"][l])
                    data=read("ports-repaired.npz" if l==0 else "short-%d.npz"%l,cfg["shortfiles"][l])
                    assert len(z)==5 and not z[0].any() and not z[4].any()
                    assert len(data)==4
                    if not l and "replace" in cfg:
                        data[3,1:]=read("fourth-0.npz",cfg["replace"])
                    L.extend(z[1:4])
                    for vector in data:
                        L.extend(vector[1:])
            v=np.concatenate(L)
        else:
            v=u['level'+str(j)]
            if j>=2:assert not v[:operators(knots,m,True)[0].shape[1]].any()
        R=weights(knots)
        p=0;objects=[]
        for disk in ([0]*len(L) if extra else cfg['ids']):
            C=operators(knots,m,disk==18)
            size=C[0].shape[1]
            coords=[]
            for B in C:
                # Each row selects at most one signed binary64 entry.
                assert np.max(np.diff(B.indptr))<=1 and np.all(abs(B.data)==1.)
                M=(B@v[p:p+size]).reshape(len(knots)+2,m+3)
                coords.append((R*Matrix([[exact(a)/scale for a in row] for row in M])).tolist())
            p+=size
            flat=[coords[a][i*6+r] for i in range(len(cfg['mesh'])-1) for a in range(3) for r in range(6)]
            objects.append([Matrix([row[q:q+4] for row in flat]) for q in range(m)])
        assert len(v)==p
        if extra:return m,objects
        layers.append((m,objects[1:]+objects[:1]))
    return layers
def full_panel(p,j):
    B=(coeff[p]*models[p][1][j]).tolist()
    nt=cfg['quadrant']
    v=Poly([A(2*j+1)/(2*nt),one/(2*nt)])
    for m,C in layers:
        q=j*m//nt
        t=[A(k)/m for k in range(-3,m+4)]
        W=basis3(v,t,q)
        H=Matrix([[W[q+r][k] for k in range(4)] for r in range(4)])
        D=C[p][q]*H
        for b,e in zip(B,D.tolist()):
            for i,z in enumerate(e):b[i]+=z
    return B
def axis_increment(p,s):
    x=zero
    nt=cfg['quadrant']
    for m,C in layers:
        k=s*(m-1)
        v=A(s)
        t=[A(q)/m for q in range(-3,m+4)]
        W=basis3(v,t,k)
        x+=sum(W[k+q]*C[p][k][6*s,q] for q in range(4))
    return x
def link_coefficients(cfg,scale,extra=False):
    item=cfg["sources"][1];file=Path(item['input'])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==item['sha']
    u=np.load(file,allow_pickle=False)
    def weights(points):
        x=[A(str(v)) for v in points]
        t=[-v for v in x[3:0:-1]]+x+[2-v for v in x[-2:-5:-1]]
        grid=cfg['mesh']
        U=[A(2*i+1)/12 for i in range(6)]
        L=Matrix([[comb(5,j)*v**j*(1-v)**(5-j) for j in range(6)] for v in U]).inv()
        out=[]
        for i in range(len(grid)-1):
            z=cfg['fine'][i]
            k=points.index(z) if z in points else max(c for c,e in enumerate(points) if e<z)
            assert points[k]<=z and points[k+1]>=cfg['fine'][i+1]
            S=[]
            for v in U:
                w=basis3(grid[i]+(grid[i+1]-grid[i])*v,t,k)
                S.append([w.get(j,zero) for j in range(len(t)-4)])
            out.extend((L*Matrix(S)).tolist())
        return Matrix(out)
    layers=[]
    for j,st in enumerate(cfg["corrections"]):
        if extra and j!=extra:continue
        if not extra and j==3:continue
        knots=sorted(set(cfg["knots"]+st["add"]))
        m=st["angular"]
        assert cfg["quadrant"]%m==0
        if extra:
            L=[]
            def read(file,sha):
                path=Path(file)
                assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
                d=np.load(path,allow_pickle=False)
                if 'pair' in d:assert list(d['pair'])==row
                return d['x']
            for l in range(cfg["first"],cfg["last"]):
                row=cfg['pairs'][l]
                a=cfg["original"].index(row)
                if extra==1:
                    x=read("port-%d.npz"%a,cfg["arcfiles"][a])
                    L.extend(np.split(x,2))
                elif extra==2:
                    z=read("quarters-%d.npz"%l,cfg["subfiles"][l])
                    assert len(z)==5 and not z[0].any() and not z[4].any()
                    L.extend(z[1:4])
                else:
                    cfg["gridtime"]=[]
                    for w in range(4):
                        f=Path("link-%d.npz"%w)
                        co=read(f,cfg["linkfiles"][w])
                        with np.load(f,allow_pickle=False) as dat:
                            assert int(dat["w"])==w
                            t=dat["t"]
                            assert t[0]==0 and t[-1]==1 and np.min(np.diff(t))>0.
                            assert len(t)==len(co)
                            cfg["gridtime"].append([exact(x) for x in t])
                        if w:
                            assert np.array_equal(L[-1],co[0])
                            L.extend(co[1:])
                        else:
                            size=operators(knots,m,True)[0].shape[1]
                            assert np.array_equal(u["level3"][size:size+len(co[0])],co[0])
                            L.extend(co)
                    assert not L[-1].any()
            v=np.concatenate(L)
        else:
            v=u['level'+str(j)]
            if j>=2:assert not v[:operators(knots,m,True)[0].shape[1]].any()
        R=weights(knots)
        p=0;objects=[]
        for disk in ([0]*len(L) if extra else cfg['ids']):
            C=operators(knots,m,disk==18)
            size=C[0].shape[1]
            coords=[]
            for B in C:
                # Each row selects at most one signed binary64 entry.
                assert np.max(np.diff(B.indptr))<=1 and np.all(abs(B.data)==1.)
                M=(B@v[p:p+size]).reshape(len(knots)+2,m+3)
                coords.append((R*Matrix([[exact(a)/scale for a in row] for row in M])).tolist())
            p+=size
            flat=[coords[a][i*6+r] for i in range(len(cfg['mesh'])-1) for a in range(3) for r in range(6)]
            objects.append([Matrix([row[q:q+4] for row in flat]) for q in range(m)])
        assert len(v)==p
        if extra:return m,objects
        layers.append((m,objects[1:]+objects[:1]))
    return layers
def controls(X,Y,U,V):
    def curve(f,g,a,b,sgn):
        return [[(2*p+q+4*(w+sgn*z))*(one/3) for p,q,w,z in zip(r,s,u,v)] for r,s,u,v in zip(f,g,a,b)]
    return [X,curve(X,Y,U,V,-1),curve(Y,X,U,V,1),Y]
def panels(j,p,which,n):
    m,C=which
    nt=cfg['quadrant'];q=j*m//nt
    t=[A(k)/m for k in range(-3,m+4)]
    v=Poly([A(2*j+1)/(2*nt),one/(2*nt)])
    W=basis3(v,t,q)
    H=Matrix([[W[q+r][k] for k in range(4)] for r in range(4)])
    return [(C[i][q]*H).tolist() for i in range(n*p,n*p+n)]
def combine(X,Y,A0,B0,D,t):
    U=4*t*(1-t);V=U*(2*t-1)
    return [[(1-t)*x+t*y+U*a+V*b+d for x,y,a,b,d in zip(r,s,g,h,w)]
            for r,s,g,h,w in zip(X,Y,A0,B0,D)]
def push_vertex(j,k,node,end,choice):
    # Unitless spatial controls, before the common scale.
    i=[32,41].index(node)
    mid=[4,12][i]
    assert mid-2<=j<mid+2
    w=cfg["bumps"][choice]
    r=w["knots"]
    assert r[0]<=k<r[-1]
    l=max(a for a in range(4) if r[a]<=k)
    times=[A(-3),A(-2),A(-1)]+[cfg["mesh"][h] for h in r]+[one,2*one,3*one]
    d=cfg["mesh"][k];b=cfg["mesh"][k+1]
    U=[A(2*a+1)/12 for a in range(6)]
    L=Matrix([[comb(5,j)*v**j*(1-v)**(5-j) for j in range(6)] for v in U]).inv()
    Y=L*Matrix([[basis3(d+(b-d)*v,times,l)[3]] for v in U])
    s=Poly([A(j-mid)+one/2,one/2])
    if j<mid:s=-s
    weight=(Poly([A(2)])-s)**3
    if j in (mid-1,mid):weight=weight-4*(Poly([one])-s)**3
    weight=weight*(A(str(w["amp"][i]))/6)
    field={}
    for a,n in enumerate(cfg["directions"][i]):
        for p in range(6):
            q=weight*(Y[p,0]*A(str(n)))
            field[k*18+6*a+p]=[q[m] for m in range(4)]
    m=make_field(field_rows(field,k),k,cfg,False,False)[0]
    return [zipadd(r,x) for r,x in zip(end,m)]
def field_rows(field,k):
    data=[None]*(k*18)
    return data+[field[k*18+a] for a in range(18)]
def lincomb(X,Y,D,t):
    return [[(1-t)*x+t*y+d for x,y,d in zip(r,s,w)] for r,s,w in zip(X,Y,D)]

def halve(row):
    a=[];b=[]
    while row:
        a.append(row[0]);b.insert(0,row[-1])
        row=[(u+v)/2 for u,v in zip(row,row[1:])]
    return a,b
def split_time(P):
    out=[[[] for j in P] for i in range(2)]
    for group in zip(*P):
        v=[halve(q) for q in zip(*group)]
        for side in (0,1):
            for vec,row in zip(out[side],zip(*(z[side] for z in v))):vec.append(row)
    return out
def split_rad(P):
    q=[[halve(x) for x in B] for B in P]
    return [[[x[k] for x in row] for row in q] for k in (0,1)]
def enclosure(p):
    a=p[0]
    for z in p[1:]:a=a.union(z)
    return a
def support(P,stats):
    def spatial(Q,n):
        F=[enclosure(sum([list(v) for v in A],[])) for A in zip(*Q)]
        X,U,V=F[:3],F[3:6],F[6:9]
        W=[V[i-2]*U[i-1]-V[i-1]*U[i-2] for i in range(3)]
        h=sum(x*z for x,z in zip(X,W))-A(cfg['shift'])*W[2]/actual
        upper=sum(abs(x).upper()**2 for x in W).sqrt()
        if h>0 and h*actual>cut*upper:
            stats["verified"]+=1
            stats["depth"]=max(stats["depth"],n)
            return True
        if n>=11:return False
        sub=split_rad if n%3!=1 else split_time
        return all(spatial(y,n+1) for y in sub(Q))
    def test(a,b,k):
        v=a.union(b)
        Q=[[[p(v) for p in z] for z in F] for F in P]
        if spatial(Q,0):
            stats["angular"]=max(stats["angular"],k)
            return True
        if k>=5:return False
        c=(a+b)/2
        return test(a,c,k+1) and test(c,b,k+1)
    return test(-one,one,0)
def process(section):
    stats=Counter()
    fails=[]
    d=cfg["mesh"];ids=cfg['ids'][1:]+[18]
    for j in range(section,cfg["quadrant"],4):
        def run(k,i,w,F):
            stats['cells']+=1
            if not support(F,stats):
                fails.append([j,k,i,w])
                if len(fails)<5:log('MISS',last=fails[-1])
        def fields(M):
            return [make_field(M,k,cfg,k+2==len(d),False)[0] for k in range(len(d)-1)]
        if cfg["links"]:
            X=fields(full_panel(ids.index(0),j));Y=fields(full_panel(ids.index(2),j))
            U,V=[fields(M) for M in panels(j,0,ports,2)]
            aux=[fields(M) for M in panels(j,0,shorts,3)]
            verts=[fields(M) for M in panels(j,0,lines,len(lines[1]))]
            assert len(verts)==44
            for k in range(len(d)-1):
                first=X[k];counter=0
                start=lincomb(X[k],Y[k],verts[0][k],zero)
                for w in range(4):
                    finish=Y[k] if w==3 else combine(X[k],Y[k],U[k],V[k],aux[w][k],A(w+1)/4)
                    for t in cfg["gridtime"][w][1:]:
                        counter+=1
                        end=lincomb(first,finish,verts[counter][k],t)
                        if counter in (32,41) and 13<=k<17:
                            v=4 if counter==32 else 12
                            if v-2<=j<v+2:end=push_vertex(j,k,counter,end,0)
                        run(k,0,counter-1,[start,end])
                        start=end
                    first=finish
                assert counter==43
            del verts
        else:
            poses={label:fields(full_panel(p,j)) for p,label in enumerate(ids)}
            for key in range(7):
                i,r=cfg['pairs'][key+1]
                X=poses[i];Y=poses[r]
                U,V=[fields(M) for M in panels(j,key,ports,2)]
                aux=[fields(M) for M in panels(j,key,shorts,11)]
                for k in range(len(d)-1):
                    first=X[k]
                    for w in range(4):
                        finish=Y[k] if w==3 else combine(X[k],Y[k],U[k],V[k],aux[w][k],A(w+1)/4)
                        F=controls(first,finish,aux[3+2*w][k],aux[4+2*w][k])
                        run(k,key+1,w,F)
                        first=finish
            del poses
        stats["angles"]+=1
        if j%32==section:log("SWEEP",j=j,count=stats,seconds=time.monotonic()-begin)
        if len(fails)>30:break
    jobs_out.put((section,stats,fails))
def watched(*args):
    try:process(*args)
    except BaseException:
        import traceback
        traceback.print_exc()
        jobs_out.put((args[0],None,None))
        raise
def solve(cfg0):
    global cfg,coeff,models,waist_k,jobs_out,begin,layers,ports,shorts,lines
    global cut,actual
    import multiprocessing as mp
    cfg=cfg0
    p=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    raw=np.load(p,allow_pickle=False)
    V,waist_k,K,n=bycontrol(cfg,raw)
    L=cfg["L"]=A(str(cfg["length"]));C=cfg["C"]=A(str(cfg["perimeter_scale"]))
    cfg["fine"]=sorted(set(cfg["knots"]+sum([s["add"] for s in cfg["corrections"]],[])))
    cfg["mesh"]=[A(str(z)) for z in cfg["fine"]]
    cfg["k0"]=one
    scale=exact(raw["x"][0]).exp()
    cfg["R1"]=A(str(cfg["R"]))/scale
    cfg["eps"]=A(str(cfg["limit"]))
    cfg["radius"]=A(str(cfg["outer"]))/scale
    cfg["top"]=max(2*cfg["modes"]+1,4*cfg["seam_order"],2*n)
    assert cfg["R1"]*5>cfg["radius"] and cfg["odd_terms"]==0
    assert all(row[n]>cfg["R1"] for row in V)
    begin=time.monotonic()
    coeff=[bernstein(cfg,v[n:],K) for v in V]
    nt=cfg["quadrant"];D=cfg["order"]
    cfg["h"]=pi/(4*nt)
    models=[angles(zero,v[:n],cfg["top"],2*nt,D,C) for v in V]
    dx=models[0][0][0]
    dy=angles(pi/2,V[0][:n],cfg["top"],2*nt,D,C)[0][1]
    actual=scale
    cut=A(str(cfg['minimum']))
    data=link_coefficients if cfg['links'] else local_coefficients
    layers=data(cfg,scale)
    ports=data(cfg,scale,1)
    shorts=data(cfg,scale,2)
    if cfg['links']:lines=data(cfg,scale,3)
    jobs_out=mp.get_context('fork').Queue()
    children=[]
    for k in range(4):
        z=mp.get_context('fork').Process(target=watched,args=(k,))
        z.start();children.append(z)
    stats=Counter();bad=[];seen=set()
    for _ in children:
        k,ct,fails=jobs_out.get(timeout=17300)
        if ct is None:
            for p in children:p.terminate()
            raise ValueError('worker')
        assert k not in seen
        seen.add(k)
        for key in ("depth","angular"):stats[key]=max(stats[key],ct.pop(key,0))
        bad.extend(fails);stats.update(ct)
    for p in children:
        p.join()
        assert p.exitcode==0
    return dict(cut=cfg["minimum"],links=cfg["links"],angles=nt,spans=len(cfg["mesh"])-1,
        stats=dict(stats),bad=sorted(bad))
if __name__=="__main__":
    pars=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    for i,cfg0 in enumerate(pars["segments"]):
        result=solve(cfg0)
        f=out/("support%d.json"%i)
        f.write_text(json.dumps(result,sort_keys=True))
        fails=result.pop("bad")
        log("SUPPORT",**result,miss=len(fails),examples=fails[:4],sha=hashlib.sha256(f.read_bytes()).hexdigest(),
            seconds=time.monotonic()-begin)
