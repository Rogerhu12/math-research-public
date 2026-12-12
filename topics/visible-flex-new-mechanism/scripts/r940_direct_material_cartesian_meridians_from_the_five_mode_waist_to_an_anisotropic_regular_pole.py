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
    g=[dots(U,U),dots(U,V),dots(V,V)]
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
def local_coefficients(cfg,scale):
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
        knots=sorted(set(cfg["knots"]+st["add"]))
        m=st["angular"]
        assert cfg["quadrant"]%m==0
        v=u['level'+str(j)]
        R=weights(knots)
        p=0;objects=[]
        for disk in [18,0,9]:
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
        layers.append((m,[objects[1],objects[2],objects[0]]))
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
import ctypes,subprocess
def scan(cfg,parent,patch):
    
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
        if not np.iscomplexobj(w) and np.min(C/rho)<.011:raise ValueError("waist turn")
        N=np.array([np.cos(a),np.sin(a)]);T=np.array([-np.sin(a),np.cos(a)])
        O=[oval_points(c,t,p)[:,:2].T,C*T,-C*C*N/rho]
        jet=[rho*N,rp*N+C*T,(rpp-C*C/rho)*N+C*rp/rho*T]
        return np.stack([O,jet])
    
    def drift(cfg,t,w):
        n=len(cfg["arclength_modes"])
        start=np.array(cfg["arclength_modes"])+w[:n]
        if len(w)==n:return start
        # Physical and material longitudes now agree. The opposite
        # endpoint has been rotated back in space. Its signed body
        # coefficients carry the exact quarter-period Fourier factors.
        end=(start+np.r_[cfg["first_motion"],w[n:2*n-1]])*((-1.)**np.arange(1,n+1))
        mid=w[2*n-1:]
        out=(1-t)*start+t*end+(4*t*(1-t))*mid
        out[0]-=t*cfg["first_motion"]
        return out
    
    def dot(X,Y):
        return np.sum(X*Y,axis=0)
    def cross(X,Y):
        return np.cross(X,Y,axis=0)
    def gram(Y):
        F,V,W=Y[:3]
        return np.stack([dot(V,V),dot(V,W),dot(W,W)])
    def pencil(X,P):
        a,b,c=X
        p,q,r=P
        D=a*c-b*b
        e=p/a;f=(q-e*b)/np.sqrt(D)
        m=(r*a-2*q*b+p*c)/(2*D)
        gap=np.sqrt((m-e)**2+f*f+1.e-28)
        return e,np.sqrt(2.)*f,2*m-e,m+gap,m-gap
    
    # The material coordinates and the physical maps are carried over.
    # The shared waist Gauss curvature is now a trigonometric polynomial.
    # The pole determinant is also a joint variable.  The first half consists
    # of independent physical positions coupled by an actual reference map.
    class Nodes:
        def __init__(self,cfg,st,M):
            self.cfg=cfg;self.st=st;self.M=M
            self.nk=cfg["seam_order"]+1
            self.ns=self.nk+2
            self.nw=cfg["waist"];self.nh=self.ns+self.nw+2
            self.L=L=cfg["length"];self.C=C=cfg["perimeter_scale"]
            a=np.array(cfg["knots"]);self.nseg=len(a)-1
            self.p=len(a)-2
            t=np.r_[[0.]*5,a,[1.]*5]
            B=BSpline(t,np.eye(len(t)-6),5)
            self.nv=len(st["off"])
            sites=st.get("sites",a);self.nseg=len(sites)-1
            self.v=v=(sites[:-1,None]+np.outer(np.diff(sites),st["off"])).ravel()
            self.radial=1.-v[:,None]
            base=(np.arange(st["az"])+st["shift"])/st["az"]
            extra=np.r_[0.,np.asarray(st.get("witness",[.031,.082,.145,.197,.251,.345,.402]))]
            self.phi=phi=np.linspace(0.,np.pi/2,st["az"]+1)
            self.mark_count=1
            q=np.polynomial.Polynomial
            e=q([1.,0.,0.,-10.,15.,-6.]);f=q([0.,1.,0.,-6.,8.,-3.])
            self.basis=[];self.seam=[];self.tail=[]
            self.pairs=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
            self.freq=4*np.arange(self.nk)
            self.kwaves=np.stack([np.cos(np.outer(self.freq,phi)+j*np.pi/2)*self.freq[:,None]**j for j in range(3)])
            self.turn=np.cos(np.outer(2*np.arange(1,self.nw+1),np.linspace(0.,np.pi/2,401)))
            self.rim=np.cos(np.outer(self.freq,np.linspace(0.,np.pi/2,401)))
            for i,j in self.pairs:
                scale=L**(-i)*(C*(1.-v))**(-j)
                bs=B(v,i)
                self.basis.append(scale[:,None]*bs[:,3:-3])
                self.seam.append(np.stack([e.deriv(i)(v),L*f.deriv(i)(v),
                    -L*L*bs[:,2]*a[1]*a[2]/20])*scale)
                c0=(-1)**i*e.deriv(i)(1.-v)*scale
                c1=(-1)**i*L*f.deriv(i)(1.-v)*scale
                c2=-L*L*bs[:,-3]*(1.-a[-2])*(1.-a[-3])*scale/20.
                poles=np.zeros((4,3,len(v),len(phi)))
                poles[0,0]=c1[:,None]*np.cos(phi+j*np.pi/2)
                poles[0,1]=c1[:,None]*np.sin(phi+j*np.pi/2)
                poles[1,2]=c0[:,None]*int(j==0)
                poles[2,2]=c2[:,None]*int(j==0)
                poles[3,2]=c2[:,None]*(2**j)*np.cos(2*phi+j*np.pi/2)
                self.tail.append(poles)
        def seamjet(self,z):
            S=z[1:self.ns];w=z[self.ns:self.ns+self.nw];H,b=z[self.ns+self.nw:self.nh]
            c=dict(self.cfg,arclength_modes=w)
            O,W=waist_angles(c,0.,self.phi,np.zeros(self.nw,dtype=z.dtype))
            D=np.einsum("k,jkp->jp",S[:-1],self.kwaves)
            X=np.zeros((3,3,3,len(self.phi)),dtype=z.dtype)
            X[0,:,:2]=O
            X[1,0,2]=1.
            for j in range(3):
                X[2,j,:2]=sum(comb(j,i)*W[i]*D[j-i] for i in range(j+1))
            h=np.exp(S[-1])
            return X,np.array([1.,H,h*np.cosh(b),h*np.sinh(b)]),O[0,0,0]-O[0,1,-1]
        def residual(self,A,Y,initial,center=False,detail=False):
            # A is the central reference, Y is a moving position.
            F,V,W,B,C,D=Y
            a,b,c=dot(V,V),dot(V,W),dot(W,W)
            det=a*c-b*b
            if not np.iscomplexobj(Y) and np.min(det)<.01:raise ValueError("immersion")
            N=cross(W,V)/np.sqrt(det);R=self.cfg["R"]
            L=[-R*dot(N,S) for S in [B,C,D]]
            _,_,_,kh,kl=pencil((a,b,c),L)
            vert=V[2]/self.radial;rad=np.sqrt(dot(F,F))
            e,f,g,hi,lo=pencil(gram(A),(a,b,c))
            if detail:
                def worst(v):
                    i,j=np.unravel_index(np.argmax(v),v.shape)
                    return [float(v[i,j]),float(self.v[i]),float(self.phi[j])]
                d=np.maximum(hi-1.,1.-lo)
                cyl=(dot(F[:2],N[:2])-R*dot(N[:2],N[:2]))/self.radial**2
                return dict(peak=worst(d),rms=float(np.sqrt(np.mean(d**2))),focus=worst(np.maximum(kh,-kl)),
                    height=worst(-vert),cylinder=worst(-cyl),radius=worst(rad),area=float(np.min(np.sqrt(det))))
            def pos(z,h=None):
                if h is None:h=self.smoothing
                d=.5*(z+np.sqrt(z*z+h*h))
                return d
            t=self.threshold;spec=self.spec
            def tail(z):
                y=pos(z,.038*t)
                return (1.+2.*np.exp(-self.v[:,None]/.022))*spec*y*(.09+(y/t)**2)
            r=[e-1.,f,g-1.,tail(hi-1.-t),tail(1.-lo-t)] if not center else []
            r.extend([self.guard_w*pos(kh-self.guard),self.guard_w*pos(-kl-self.guard),.7*pos(.041-vert),.2*pos(.085-(dot(F[:2],N[:2])-R*dot(N[:2],N[:2]))/self.radial**2)])
            if initial:r.append(9.*pos(rad-self.cfg["outer"],.000002))
            return np.stack(r)
        def deriv(self,A,Y,initial,center=False):
            r=self.residual(A,Y,initial,center)
            d=np.zeros((len(r),*Y.shape))
            h=np.zeros((len(r),*Y.shape))
            y=Y.astype(complex);a=A.astype(complex)
            for j in range(6):
                for k in range(3):
                    y[j,k]+=1.e-21j
                    d[:,j,k]=self.residual(A,y,initial,center).imag*1.e21
                    y[j,k]=Y[j,k]
                    if not center and j in (1,2):
                        a[j,k]+=1.e-21j
                        h[:,j,k]=self.residual(a,Y,initial,center).imag*1.e21
                        a[j,k]=A[j,k]
            return r,d,h
    
    class Image:
        def __init__(self,N,id):
            self.N=N;self.id=id
            self.center=id==18;self.end=id==0
            M=N.M
            self.nm=M+1+(M//2+1) if self.center else 3*(M+1)
            self.h=np.r_[np.arange(N.ns),N.ns+np.r_[np.arange(1,N.nw,2),N.nw]] if self.center else np.arange(N.nh)
            if not self.center and not self.end:self.h=self.h[self.h!=N.ns]
            self.nh=len(self.h);self.dim=self.nh+self.nm*N.p
            self.waves=np.zeros((6,3,self.nm,len(N.phi)))
            for k,(_,j) in enumerate(N.pairs):
                for i in range(3):
                    u=np.arange(M+1)
                    if self.center and i==2:u=u[::2]
                    f=2*u+int(i!=2)
                    W=np.cos(np.outer(f,N.phi)+(j-int(i==1))*np.pi/2)*f[:,None]**j
                    if self.center:
                        if i==1:W*=(-1.)**u[:,None]
                        if i==2:self.waves[k,i,M+1:]=W
                        else:self.waves[k,i,:M+1]=W
                    else:self.waves[k,i,i*(M+1):(i+1)*(M+1)]=W
            self.blocks=[]
            for s in range(N.nseg):
                rr=slice(s*N.nv,(s+1)*N.nv)
                active=np.flatnonzero(np.any(N.basis[0][rr]!=0.,axis=0))
                ids=np.r_[np.arange(self.nh),self.nh+(active[:,None]*self.nm+np.arange(self.nm)).ravel()]
                self.blocks.append((rr,ids,[P[rr][:,active] for P in N.basis]))
        def pack(self,row,K):
            N=self.N;M=N.M+1
            D=row[N.nw+3:].reshape(3,-1)
            assert row[N.nw+2]==0. and not D[:,N.p*M:].any()
            X,Y,Z=D[:,:N.p*M].reshape(3,N.p,M)
            if self.center:
                assert np.max(abs(X-Y*(-1.)**np.arange(M)))<1.e-11 and np.max(abs(Z[:,1::2]))<1.e-11
                assert np.max(abs(row[0:N.nw:2]))<1.e-11
                U=np.column_stack([X,Z[:,::2]])
            else:U=np.column_stack([X,Y,Z])
            self.init=np.r_[0.,N.cfg['start_K'],np.zeros(N.nk-1),.5*np.log(K),row[:N.nw+1],row[N.nw+1]-.5*np.log(K)]
            if self.center:self.init[-1]=0.
            return np.r_[self.init[self.h],U.ravel()]
        def header(self,x):
            z=self.init.copy()
            z[self.h]=x[:self.nh]
            return z
        def map(self,x,der=False):
            N=self.N;z=self.header(x)
            if abs(z[-1])>4. or abs(z[N.ns-1])>3.:raise ValueError("pole")
            w=z[N.ns:N.ns+N.nw]
            turn=1.+w@N.turn
            if turn.min()<.012 or turn.max()>4.:raise ValueError("waist")
            if abs(z[0])>.38:raise ValueError('scale')
            scale=self.scale=np.exp(z[0])
            J,T,gap=N.seamjet(z)
            gap*=scale
            dJ=[];dT=[];dg=[]
            if der:
                for j in self.h:
                    v=z.astype(complex);v[j]+=1.e-22j
                    a,b,c=N.seamjet(v)
                    dJ.append(a.imag*1.e22);dT.append(b.imag*1.e22);dg.append(c.imag*1.e22)
                dJ=np.stack(dJ);dT=np.stack(dT)
                dg=np.array(dg)*scale;dg[0]=gap
            body=x[self.nh:].reshape(N.p,-1)
            Y=[];Z=[]
            for j,(_,order) in enumerate(N.pairs):
                a=np.einsum("sr,scp->crp",N.seam[j],J[:,order])
                a+=np.einsum("i,icrp->crp",T,N.tail[j])
                for axis in range(3):a[axis]+=N.basis[j]@body@self.waves[j,axis]
                Y.append(scale*a)
                if der:
                    b=np.einsum("sr,hscp->crph",N.seam[j],dJ[:,:,order])
                    b+=np.einsum("hi,icrp->crph",dT,N.tail[j])
                    b[...,0]=a
                    Z.append(scale*b)
            self.aux=dict(scale=float(scale),gap=float(gap),waist=float(gap),mark=[0.,0.],turn=[float(turn.min()),float(turn.max())],w=w.tolist())
            ruler=.986*N.C*scale/N.cfg['R']
            lo=turn<.028;hi=turn>ruler
            r=np.r_[turn[lo]-.028,turn[hi]-ruler]
            G=np.zeros((len(r),N.nh))
            G[:,N.ns:N.ns+N.nw]=np.column_stack([N.turn[:,lo],N.turn[:,hi]]).T
            G[np.count_nonzero(lo):,0]=-ruler
            if str(self.id) in N.st.get("goals",{}):
                target=N.st["goals"][str(self.id)]
                U=np.zeros((1,N.nh))
                weight=N.st.get("load",3.)
                U[0,N.ns]=weight
                G=np.vstack([G,U])
                r=np.r_[r,(w[0]-target)*weight]
                self.aux["wanted"]=target
            # Control the second waist entry between the regular spatial sites.
            # Its singular factor C/q is large at a flat part of the oval.
            C=N.C;R=N.cfg["R"]
            P=N.rim
            J=z[1:1+N.nk]@P
            l=(R*C/scale)*J/turn
            self.aux["seamfocal"]=float(np.max(np.abs(l)))
            cutoff=N.st.get("rim_guard",.978)
            for side in [-1.,1.]:
                mask=side*l>cutoff
                if mask.any():
                    h0=side*l[mask]
                    D=np.zeros((len(h0),N.nh))
                    D[:,0]=-h0
                    D[:,1:1+N.nk]=(side*R*C/scale)*P[:,mask].T/turn[mask,None]
                    D[:,N.ns:N.ns+N.nw]=-(h0/turn[mask])[:,None]*N.turn[:,mask].T
                    gm=N.st.get("rim_mu",.14)
                    G=np.vstack([G,gm*D])
                    r=np.r_[r,gm*(h0-cutoff)]
    
            G=G[:,self.h]
            self.dg=G;self.extra=None
            if self.end:
                # Quarter shift in the material, -pi/2 rotation in the world.
                # For each marked label p apply all eight coordinate signs.
                # The average over this orbit is a true lower bound.
                cut=N.mark_count
                X=Y[0][:,:,:cut]
                L=Y[0][[1,0,2],:,-cut:][:,:,::-1]
                X=X.copy();L=L.copy();X[1,:,0]=0.;L[1,:,0]=0.
                delta=X-L
                dist=np.sqrt(dot(delta,delta))
                keep=np.all(X*L>=-1.e-18,axis=0)
                dist=np.where(keep,dist,0.)
                iv,jp=np.unravel_index(np.argmax(dist),dist.shape)
                self.aux["inside"]=float(dist[iv,jp])
                gradbody=np.zeros(x.size-self.nh)
                if dist[iv,jp]>gap:
                    gap=dist[iv,jp]
                    self.aux["gap"]=float(gap)
                    self.aux["mark"]=[float(N.v[iv]),float(N.phi[jp])]
                    if der:
                        u=delta[:,iv,jp]/gap
                        z=Z[0][:,iv,jp,:]-Z[0][[1,0,2],iv,-1-jp,:]
                        dg=u@z
                        r0=self.waves[0,:,:,jp]-self.waves[0,[1,0,2],:,-1-jp]
                        gradbody=scale*np.outer(N.basis[0][iv],u@r0).ravel()
                if gap<N.cfg["gap"]:
                    wg=N.cfg.get("point_pressure",85.)
                    r=np.r_[r,wg*(gap-N.cfg["gap"])]
                    if der:self.extra=wg*np.r_[np.array(dg),gradbody]
            self.r=r
            self.Y=np.stack(Y)
            if der:self.Z=np.stack(Z)
            return self.Y
    
    class Joint:
        def __init__(self,cfg,stage,rows,K):
            self.cfg=cfg
            N=self.N=Nodes(cfg,stage,cfg["modes"])
            self.ims=[Image(N,i) for i in cfg["ids"]]
            c=self.ims[0];assert c.center
            self.x=np.concatenate([im.pack(rows[im.id],K)[0 if im.center else N.ns:] for im in self.ims])
            self.pivot=c.dim
        def unpack(self,x):
            i=self.pivot
            yield x[:i]
            for o in self.ims[1:]:
                n=o.dim-self.N.ns
                yield np.r_[x[:self.N.ns],x[i:i+n]]
                i+=n
            assert i==len(x)
    
    
    import resource
    def memory():
        return int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
    def reflected(nodes):
        return np.r_[2*nodes[0]-nodes[3:0:-1],nodes,2*nodes[-1]-nodes[-2:-5:-1]]
    def matrix_basis(points,samples,order):
        a=reflected(np.array(points))
        return BSpline(a,np.eye(len(a)-4),3)(samples,order)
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
    def factor(H):
        A=sp.tril(H,format="coo");n=H.shape[0]
        S=spmatrix(matrix(A.data),matrix(A.row.astype(np.int64),tc="i"),matrix(A.col.astype(np.int64),tc="i"),(n,n))
        C=cholmod.symbolic(S)
        cholmod.numeric(S,C)
        def solve(rhs):
            b=matrix(rhs)
            cholmod.solve(C,b)
            return np.array(b).ravel()
        return solve
    class Sheet:
        def __init__(self,cfg,parent,grid,st,history,keep=True):
            self.cfg=cfg;self.ids=cfg["ids"]
            st=dict(st,sites=np.array(st["sites"]),shift=.5)
            obj=Joint(cfg,st,parent["rows"],float(parent["K"]))
            self.N=N=obj.N
            self.base=[o.map(z) for o,z in zip(obj.ims,obj.unpack(parent["x"]))]
            self.geometry=self.base[0].shape[2:]
            for g,x in history:
                moved=self.jets(x,self.basis(g,False))
                for y,v in zip(self.base,moved):y+=v
                del moved
            self.maps=self.basis(grid,keep)
            self.dims=[(a[0][0] if keep else a[0][0][2]).shape[1] for a in self.maps]
            self.sizes=np.r_[0,np.cumsum(self.dims)]
            self.count=sum(self.dims)
            self.keep=keep
            self.locked=cfg.get('frozen',False)
            if not keep:return
            self.reg=[]
            for B in self.maps:
                Z=0.
                for j,a in enumerate([.001,1.,1.,.000004,.000008,.000004]):
                    for D in B[j]:Z=Z+a*(D.T@D)
                self.reg.append(Z)
            self.regular=sp.block_diag(self.reg,format="csr")
            self.reg=[]
            self.mark=self.maps[1][0][0][0]-self.maps[1][0][1][len(N.phi)-1]
            self.mark=sp.hstack([sp.csr_matrix((1,self.sizes[1])),self.mark,
                sp.csr_matrix((1,self.count-self.sizes[2]))],format='csr')
        def basis(self,g,keep):
            N=self.N;m=g['angular']
            knots=g['knots'];angles=np.linspace(0.,np.pi/2,m+1)
            H=[operators(knots,m,d==18) for d in self.ids]
            maps=[[] for _ in self.ids]
            for a,b in N.pairs:
                U=matrix_basis(knots,N.v,a)*N.L**(-a)/(N.radial*N.C)**b
                V=matrix_basis(angles,N.phi,b)
                J=sp.kron(sp.csr_matrix(U),sp.csr_matrix(V),format='csr')
                for i,blocks in enumerate(H):
                    maps[i].append([J@q if keep else (U,V,q) for q in blocks])
            if keep:
                for A in maps:
                    for jets in A:
                        for q in jets:q.eliminate_zeros();q.sort_indices()
            return maps
        def jets(self,x,maps=None):
            if maps is None:maps=self.maps
            r=[];off=0
            for M in maps:
                sparse=sp.issparse(M[0][0])
                n=(M[0][0] if sparse else M[0][0][2]).shape[1]
                y=x[off:off+n];off+=n
                if sparse:A=[[(P@y).reshape(self.geometry) for P in W] for W in M]
                else:A=[[U@(P@y).reshape(U.shape[1],V.shape[1])@V.T for U,V,P in W] for W in M]
                r.append(np.asarray(A))
            assert off==len(x)
            return r
        def positions(self,x):
            V=self.jets(x)
            for G,B in zip(V,self.base):G+=B
            return V
        def gap(self,Y):return float(Y[1][0,0,0,0]-Y[1][0,1,0,-1])
        def audit(self,x):
            Y=self.positions(x)
            return dict(gap=self.gap(Y),sites=int(np.prod(self.geometry)),poses=[
                self.N.residual(Y[0],w,i==1,i==0,True) for i,w in enumerate(Y)])
    
    # R940 scalewise splitting on a fixed middle surface.
    def whiten(Y,w):
        a,b,c=w
        R,S=Y[1],Y[2]
        return a*R,b*R+c*S
    
    def err(U,V):
        return np.stack((dot(U,U)-1.,np.sqrt(2.)*dot(U,V),dot(V,V)-1.))
    def quad(U,V):
        return np.stack((dot(U,U),np.sqrt(2.)*dot(U,V),dot(V,V)))
    
    def project(E,goal):
        a,y,c=E
        m=.5*(a+c);x=a-m
        r=np.sqrt(x*x+.5*y*y+1.e-32)
        h=np.clip(m+r,-goal,goal);l=np.clip(m-r,-goal,goal)
        p=(h-l)*.5/r
        b=(h+l)*.5
        return np.stack([b+x*p,p*y,b-x*p])
    
    def create(N,X):
        A,B,C=gram(X)
        d=A*C-B**2
        return 1./np.sqrt(A),-B/np.sqrt(A*d),np.sqrt(A/d)
    
    def one_apply(maps,x,shape):
        if sp.issparse(maps[0][0]):return np.asarray([[(P@x).reshape(shape) for P in W] for W in maps])
        return np.asarray([[U@(P@x).reshape(U.shape[1],V.shape[1])@V.T for U,V,P in W] for W in maps])
    
    
    mod=locals()
    history=[(dict(knots=sorted(set(cfg['knots']+w["add"])),angular=w["angular"]),patch["level"+str(i)]) for i,w in enumerate(cfg["corrections"])]
    grid=history[-1][0]
    sites=sorted(set(v for g,x in history for v in g['knots']))
    obj=mod["Sheet"](cfg,parent,grid,dict(sites=sites,az=cfg["scan"],off=cfg["off"]),history,False)
    cm,u,v=obj.base
    w=mod["create"](obj.N,cm)
    x,y=[mod["err"](*mod["whiten"](f,w))*1.e6 for f in [u,v]]
    def ref(x):
        p=x[:,:,::-1].copy()
        p[1]*=-1.
        return p
    e=np.stack([x,y,0.*x,ref(y),ref(x)])
    e[:,1]/=np.sqrt(2.)
    P=np.ascontiguousarray(e.transpose(2,3,0,1))
    n=P.size//15
    out=np.zeros((n,2))
    Path("prices.cpp").write_text(r'''
#include <algorithm>
#include <cmath>
using namespace std;
struct H {double a,b,c;};
static inline H operator-(H a,H b){return {a.a-b.a,a.b-b.b,a.c-b.c};}
static inline H operator+(H a,H b){return {a.a+b.a,a.b+b.b,a.c+b.c};}
static inline H operator*(double s,H p){return {s*p.a,s*p.b,s*p.c};}
static inline double det(H h){return h.a*h.c-h.b*h.b;}
static inline bool ok(H *h,double e){
  double d[5][5],a[5][5];
  for(int i=0;i<5;i++)for(int j=0;j<5;j++){
    H t=h[j]-h[i];
    H r=t+e*(H{2.,0.,2.}+1.e-6*(h[i]+h[j]));
    if(r.a<=0||r.c<=0||det(r)<=0)return false;
    d[i][j]=sqrt(det(r));a[i][j]=sqrt(max(0.,-det(t)));
  }
  for(int i=0;i<5;i++)for(int j=0;j<i;j++)if(a[i][j]>0)
    for(int k=0;k<5;k++)for(int l=0;l<k;l++)if(a[k][l]>0)
      if((1.-e*e*1.e-12)*a[i][j]*a[k][l]>d[i][k]*d[j][l]+d[i][l]*d[j][k])return false;
  return true;
}
extern "C" void scan(const double* input,int count,double *output){
  for(int p=0;p<count;p++){
    H h[5];double lo=0.;
    for(int i=0;i<5;i++){
      h[i]={input[0],input[1],input[2]};input+=3;
      for(int j=0;j<i;j++){
        H v=h[i]-h[j],w=H{2.,0.,2.}+1.e-6*(h[i]+h[j]);
        double m=(v.a*w.c+v.c*w.a-2.*v.b*w.b)/(2.*det(w));
        lo=max(lo,abs(m)+sqrt(max(0.,m*m-det(v)/det(w))));
      }
    }
    output[0]=lo;
    double hi=lo+1.e-8;
    if(!ok(h,hi)){
      hi=2.*lo+1.e-6;
      for(int z=0;z<27;z++){
        double u=.5*(hi+lo);
        if(ok(h,u)) hi=u;else lo=u;
      }
    }
    output[1]=hi;output+=2;
  }
}
''')
    subprocess.run(['g++','-O3','-shared','-fPIC','prices.cpp','-o','prices.so'],check=True)
    func=ctypes.CDLL("./prices.so").scan
    func.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];func.restype=None
    func(P.ctypes.data,n,out.ctypes.data)
    res=[]
    for item,z in zip(["pair","best","extra"],[out[:,0],out[:,1],out[:,1]-out[:,0]]):
        m=int(z.argmax());i,j=np.unravel_index(m,obj.geometry)
        v0=float(obj.N.v[i]);ang=float(obj.N.phi[j])
        # Move off all finite knot boundaries before exact repricing.
        t=min(max(1.e-8,ang+1.417e-9),np.pi/2-1.e-8)
        r=min(v0+7.77e-11,1.-1.e-8)
        log("SCAN_POINT",sites=n,reason=item,r=r,t=t,estimates=out[m].tolist())
        res.append((r,t))
    return list(dict.fromkeys(res))

def cone(J,e,pairs=False):
    d={}
    for i,u in enumerate(J):
        for k,v in enumerate(J):
            a,b,c=[(one+e)*t-(one-e)*r for t,r in zip(v,u)]
            D=a*c-b*b
            if a<0 or c<0 or D<0:return [i,k]
            if not (a>0 and c>0 and D>0):return None
            d[i,k]=D.sqrt()
    if pairs:return []
    table=[]
    for i,u in enumerate(J):
        for j,v in enumerate(J[:i]):
            a,b,c=[s-t for s,t in zip(u,v)]
            det=a*c-b*b
            if not det>0:table.append((i,j,det))
    for i,j,x in table:
        for k,l,y in table:
            rhs=(d[i,k]*d[j,l]+d[i,l]*d[j,k])**2
            lhs=(1-e**2)**2*x*y
            if lhs<rhs:continue
            if x<0 and y<0 and lhs>rhs:return [i,j,k,l]
            return None
    return []
def enclose_center(J,pairs):
    # Units of 10^(-8) ppm. An undecided ball is never used as a comparison.
    lo=0;hi=2000000000
    def check(v):return cone(J,A(v)/10**14,pairs)
    assert check(hi)==[]
    for it in range(55):
        if hi-lo<=2:break
        m=(lo+hi)//2
        for v in [m,m-1,m+1]:
            if not lo<v<hi:continue
            p=check(v)
            if p is not None:
                if p:lo=v
                else:hi=v
                break
        else:break
    assert lo>0 and check(lo) and check(hi)==[]
    return [lo,hi,check(lo)]
def directed(v0,w0):
    nt=cfg['quadrant']
    k=max(l for l,r in enumerate(cfg["fine"]) if r<=v0)
    u=(A(str(v0))-cfg["mesh"][k])/(cfg["mesh"][k+1]-cfg["mesh"][k])
    assert u>0 and u<1
    def tensor(p,flip):
        t=pi/2-A(str(w0)) if flip else A(str(w0))
        j=int(float(t/(2*cfg["h"])))
        y=t/cfg["h"]-(2*j+1)
        assert y>-1 and y<1
        def value(P):
            d=len(P)-1
            return sum(c(y)*comb(d,h)*u**h*(1-u)**(d-h) for h,c in enumerate(P))
        X,G=make_field(full_panel(p,j),k,cfg,False)
        a,b,c=[value(row) for row in G]
        assert a>0 and a*c-b*b>0
        return a,(-b if flip else b),c
    J=[tensor(p,w) for p,w in [(0,False),(1,False),(2,False),(1,True),(0,True)]]
    return dict(r=v0,t=w0,pair=enclose_center(J,True),all=enclose_center(J,False))

def main():
    global cfg,coeff,models,waist_k,jobs_out,begin,layers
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
    allfields=local_coefficients(cfg,scale)
    layers=allfields
    parent=np.load(cfg["sources"][1]["input"],allow_pickle=False)
    records=[]
    for v0,w0 in scan(cfg,raw,parent):
        result=directed(v0,w0)
        records.append(result)
        log("DET_POINT",**result)
    dst=out/"cone.json"
    dst.write_text(json.dumps(records))
    log("DET_END",seconds=time.monotonic()-begin,sha=hashlib.sha256(dst.read_bytes()).hexdigest())
if __name__=="__main__":main()
