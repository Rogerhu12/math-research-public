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
    g=[dots(U,U),dots(U,V),dots(V,V)] if compute else None
    all_fields=X+U+V+P+Q+D
    if last:
        all_fields+=[down(t,dv) for t in [X[0],X[1],U[2],V[2]]]
    return all_fields,g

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
                    data=read("short-%d.npz"%l,cfg["shortfiles"][l])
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
def panels(j,p,which,n):
    m,C=which
    nt=cfg['quadrant'];q=j*m//nt
    t=[A(k)/m for k in range(-3,m+4)]
    v=Poly([A(2*j+1)/(2*nt),one/(2*nt)])
    W=basis3(v,t,q)
    H=Matrix([[W[q+r][k] for k in range(4)] for r in range(4)])
    return [(C[i][q]*H).tolist() for i in range(n*p,n*p+n)]
def measure(coeff,cfg,other=None):
    angles=cfg["quadrant"];count=cfg["order"]
    L=cfg["length"]
    n=cfg["mesh"]=list(cfg["mesh"])
    cells=len(n)-1
    h=cfg["h"]
    def integ(B):
        # The true value of a Taylor coefficient within its enclosure
        # may depend on angle. Odd interval coefficients do not cancel.
        f=sum(B)
        return sum((f[j]+(-1)**j*f[j])/(j+1) for j in range(len(f)))*(h/len(B))
    volume=zero;moment=zero;upper=zero;sums=zero
    for beta in range(angles):
        M=coeff(beta)
        if other is not None:Q=other(beta)
        for k in range(cells):
            dv=n[k+1]-n[k]
            Z=[[Poly(r) for r in M[18*k+6*j:18*k+6*(j+1)]] for j in range(3)]
            U=[grad(q,dv) for q in Z]
            V=[[p.derivative()*(one/h) for p in row] for row in Z]
            T=[zipsub(times(V[j-2],U[j-1]),times(V[j-1],U[j-2])) for j in range(3)]
            volume+=dv*integ(dots(Z,T))
            if other is not None:
                D=[[Poly(r) for r in Q[18*k+6*j:18*k+6*(j+1)]] for j in range(3)]
                moment+=dv*integ(dots(D,T))
            # Cauchy Schwarz applied separately on the physical chart cells.
            first=dv*integ(dots(U,U))
            second=dv*integ(dots(V,V))
            upper+=(first*second).sqrt()
            sums+=dv*2*h
    assert abs(sums-pi/2)<A('1e-30')
    return volume*(A(8)/3),upper*8,moment*8
def mesh(name,cart,cfg,out,turn=False):
    # The full longitude order is the material order even for the
    # reflected last arc. Use matched vertices on both sides of the waist.
    n=cfg["samples"];m=cfg["latitude"]
    assert n%4==0 and 4*cfg["quadrant"]%n==0
    az=n//4;step=cfg["quadrant"]//az
    knots=np.array(cfg["fine"])
    half=np.empty((m+1,az+1,3))
    for b in range(az+1):
        j=min(b*step,cfg["quadrant"]-1)
        t=1. if b==az else -1.
        P=np.array([[float(v) for v in row] for row in cart(j)]).reshape(len(knots)-1,3,6,-1)
        P=P@np.power(t,np.arange(P.shape[-1]))
        for i in range(m+1):
            x=i/m
            r=min(np.searchsorted(knots,x,side="right")-1,len(knots)-2)
            u=(x-knots[r])/(knots[r+1]-knots[r])
            a=np.array([comb(5,l)*u**l*(1.-u)**(5-l) for l in range(6)])
            half[i,b]=P[r]@a
    half[:,0,1]=0.;half[:,-1,0]=0.;half[0,:,2]=0.;half[m,:,:2]=0.
    def point(k,j):
        if abs(k)==m:return np.array([0.,0.,np.sign(k)*half[m,0,2]])
        a=(j+(az if turn else 0))%n
        b,r=divmod(a,az)
        x,y,z=half[abs(k),az-r if b%2 else r]
        if b in (1,2):x=-x
        if b>1:y=-y
        if turn:x,y=y,-x
        return np.array([x,y,-z if k<0 else z])
    V=np.vstack([point(-m,0)]+[point(i,j) for i in range(1-m,m) for j in range(n)]+[point(m,0)])
    def key(i,j):
        if i==-m:return 0
        if i==m:return len(V)-1
        return 1+(i+m-1)*n+(j%n)
    faces=[]
    for i in range(-m,m):
        for j in range(n):
            a,b,c,d=key(i,j),key(i,j+1),key(i+1,j),key(i+1,j+1)
            if i!=-m:faces.append([a,b,c])
            if i+1!=m:faces.append([b,d,c])
    F=np.array(faces,dtype=np.int32)
    edges=Counter((int(a),int(b)) for f in faces for a,b in zip(f,f[1:]+f[:1]))
    assert all(x==1 and edges[b,a]==1 for (a,b),x in edges.items())
    assert len(V)-len(edges)//2+len(F)==2
    A0,B0,C0=V[F].transpose(1,0,2)
    normal=np.cross(B0-A0,C0-A0)
    ar=np.linalg.norm(normal,axis=1)
    vol=float(np.sum(normal*A0)/6.)
    assert ar.min()>1.e-10 and vol>0
    file=out/(name+".ply")
    with file.open('wb') as fp:
        fp.write((f"ply\nformat binary_little_endian 1.0\nelement vertex {len(V)}\nproperty double x\nproperty double y\nproperty double z\nelement face {len(F)}\nproperty list uchar int vertex_indices\nend_header\n").encode("ascii"))
        V.astype('<f8').tofile(fp)
        data=np.empty(len(F),dtype=[("count","u1"),("ids","<i4",3)])
        data["count"]=3;data["ids"]=F;data.tofile(fp)
    assert file.stat().st_size<5000000
    log("PLY",name=name,points=len(V),faces=len(F),area=float(ar.sum()/2),volume=vol,
        bytes=file.stat().st_size,sha=hashlib.sha256(file.read_bytes()).hexdigest())
def main():
    global cfg,coeff,models,waist_k,jobs_out,begin,layers,ports,shorts
    import multiprocessing as mp
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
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
    layers=local_coefficients(cfg,scale)
    ports=local_coefficients(cfg,scale,1)
    shorts=local_coefficients(cfg,scale,2)
    dx+=axis_increment(0,0);dy+=axis_increment(0,1)
    log("PATCH_WAIST",scale=str(scale),x=str(dx*scale),y=str(dy*scale),gap=str((dx-dy)*scale),spans=len(cfg['mesh'])-1)
    assert dx-dy>cfg["radius"]*3/5
    m=cfg['pairs'].index([0,2]);p=cfg['ids'][1:].index(2)
    origin=dx*scale
    denom=cfg["late_grid"]
    from functools import lru_cache
    @lru_cache(maxsize=nt)
    def source(j):
        A0=Matrix(full_panel(0,j))*scale
        B=Matrix(full_panel(p,j))*scale
        def padded(rows):
            return Matrix([row+[zero]*(D+1-len(row)) for row in rows])*scale
        A1,B1=[padded(P) for P in panels(j,m,ports,2)]
        aux=panels(j,m,shorts,11)
        q=one/4
        end=A0*(one-q)+B*q+(A1+B1*(2*q-one))*(4*q*(one-q))+padded(aux[0])
        return A0,end,padded(aux[3]),padded(aux[4])
    def frame(t):
        def evaluate(j):
            a,b,u,v=source(j)
            return (a*(one-t)+b*t+(u+v*(2*t-one))*(4*t*(one-t))).tolist()
        return evaluate
    def quarter(j):return (Matrix(full_panel(cfg["ids"][1:].index(9),j))*scale).tolist()
    def mid(j):return (Matrix(full_panel(len(V)-1,j))*scale).tolist()
    controls=[]
    for row in source(nt-1):
        controls.append(sum(row[6,b] for b in range(row.ncols())))
    x,y,u,v=controls
    assert abs(x-dy*scale)<A("1e-10")
    Q=Poly([x,y-x+4*(u-v),4*(3*v-u),-8*v])
    target=3*A(str(cfg["outer"]))/5
    L=0;H=denom
    while H-L>1:
        midp=(H+L)//2
        if origin-x-sum(abs(Q[j])*(A(midp)/denom)**j for j in range(1,4))>target:L=midp
        else:H=midp
    assert L>50
    loc=A(L)/denom
    late=A(9*L//10)/denom
    coeff_q=sum(abs(Q[j])*loc**j for j in range(1,4))
    log("SPECIFIC",x0=str(origin),coeff=[str(z) for z in Q.coeffs()],maxstep=L,chosen=9*L//10,threshold=str(target),
        gap=str(origin-Q(late)),last=str(origin-Q(loc)),whole=str(origin-x-coeff_q))
    for label,cart,turn in [("first",frame(zero),False),("knot",frame(one),False),("quarter",quarter,False),("earlier",frame(loc),True),
             ("middle",mid,False),("witness",frame(late),True),("last",frame(zero),True)]:
        mesh(label,cart,cfg,out,turn)
    values=[]
    for i in range(10):
        z,area,_=measure(frame(A(i)/9),cfg)
        if not i:area0=area
        values.append(z)
        log("MEASURE",at=i,volume=str(z),area=str(area),seconds=time.monotonic()-begin)
    H=Matrix([[(A(i)/9)**j if j else one for j in range(10)] for i in range(10)])
    pvol=Poly([r[0] for r in (H.inv()*Matrix([[q] for q in values])).tolist()])
    vl=pvol(late);vb=pvol(loc);v0=pvol[0]
    vm,am,_=measure(mid,cfg)
    vq,aq,_=measure(quarter,cfg)
    log("QUARTER64",volume=str(vq),upper=str(aq))
    slope=abs(pvol[1])-sum(abs(pvol[j])*loc**(j-1) for j in range(2,10))
    log("FULL_VOLUME",v0=str(v0),area=str(area0),amp=str(vl-v0),vm=str(vm),vb=str(vb),slope=str(slope),
        coef=[str(t) for t in pvol.coeffs()],seconds=time.monotonic()-begin)
    E=cfg["eps"]
    area=area0*(1+E)/(1-E)
    for label,vol in [('admissible',vb),('witness',vl),('middle',vm),('quarter',vq)]:
        R=A(str(cfg['R']))
        X0=abs(vol-v0)
        low=zero;high=R
        for it in range(55):
            m1=(low+high)/2
            if m1*area*(1+m1/R)+4*pi*m1**3/3<X0:low=m1
            else:high=m1
        log("DISTANCE",pose=label,lower=str(low),relative=str(low/(2*A(str(cfg['outer'])))))
if __name__=="__main__":main()
