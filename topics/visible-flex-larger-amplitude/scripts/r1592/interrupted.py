"""Cubic compatibility of the entire phase space after the exact
quadratic return. Paired physical meridians from their own proof sources.
Numerical design only: no certified bound inferred from collocation."""
import numpy as np,os,json,pathlib,hashlib,io,zipfile
from numpy.polynomial.legendre import leggauss,legvander,legint
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
word=int(os.environ['CUBIC_SCALE'])
receipts=[[16403199466,30779,"b6ea2c46194c1f490a06f60cfca2f16036cf9d4a0567aaa1fb242de87e52d731"],[16401988548,31133,"7411aad2a35b36f31ddc1f1c7dee5f5003f42f0dcc5a94c5c4ef8836ee08afd7"],[16402238640,31378,"91d0b713fa3dc74422aad7d1ad95a9d52893ce8cc6b195b54657a29d4b3209ad"],[16403134719,32435,"57041a15539cf975058da792183ad01146a3045e7dbb3b6d7fd96f10ce7ef517"],[16402453382,32392,"a2508556bcf1a605a71a1d7dc741828cc958d8e86375b716761483636dfb228a"],[16403309353,33165,"52f1c35ceb67770e08a07f61219e2d3d678a8ef9cba9467de6ed4ac89b2e3afe"]]
aid,sz,sha=receipts[word]
data=pathlib.Path('cert.zip').read_bytes()
assert len(data)==sz and hashlib.sha256(data).hexdigest()==sha
with zipfile.ZipFile(io.BytesIO(data)) as z:
    name,=[n for n in z.namelist() if n.split('/')[-1]=='proof.json']
    cert=json.loads(z.read(name))
assert cert['record']['root'] and cert['record']['1024'][1]
v0=np.array(cert['center'])/1.e14
N=len(v0)-2
cols=cert['record']['knots']
jv=np.array([1,2,4])
theta=np.arange(36)*np.pi/36
cos=lambda j:np.cos(j*theta)
sin=lambda j:np.sin(j*theta)
def rule(n):
    x,w=leggauss(n);w=w/2
    M=legvander(x,n-1)
    I=legint(np.linalg.inv(M),axis=0)/2
    A=legvander(x,n)@I-((-1.)**np.arange(n+1))@I
    return (x+1)/2,w,A
def arc(v,x):
    b=v[1];knots=np.r_[v[2:],-b*b]
    T=np.r_[x,1.]
    M=np.vander(T,39,increasing=True);Md=M[:,:-1]*np.arange(1,39)
    c=np.zeros((39,3),dtype=v.dtype);c[0]=1
    out=[]
    for a,f in zip(knots,knots[1:]):
        for i in range(37):
            val=a*c[i]
            if i>=2:val+=3*(f-a)*c[i-2]
            if i>=3:val-=2*(f-a)*c[i-3]
            c[i+2]=-(jv/N)**2*val/((i+1)*(i+2))
        H=M@c;P=N*Md@c[1:]
        c[0]=H[-1];c[1]=P[-1]/N
        out.append(np.c_[a+(f-a)*x*x*(3-2*x),H[:-1],P[:-1]])
    return np.vstack(out).T,H[-1],P[-1]
def exact3(v):
    x,w,_=rule(105)
    (Q,g,h,k,d,hp,kp),e,f=arc(v,x)
    I=-8*np.dot(np.tile(w,N),k*Q*(d*h-.25*g*hp)*(g*hp-d*h))/N
    b=v[1];p=e[0]+f[0]/b;m=e[0]-f[0]/b
    I-=b**3*e[1]**2*e[2]*(1.5*p**2-.1*m**2)
    return np.r_[f[1:]+jv[1:]*b*e[1:],I]
# Only a higher-precision representative of the fixed control box is needed.
v=v0.copy()
for _ in range(2):
    jac=np.array([exact3(v+1.e-18j*e).imag*1.e18 for e in np.eye(len(v))[cols]]).T
    v[cols]-=np.linalg.solve(jac,exact3(v))
assert max(abs(v-v0))<1.e-9
print('BOX_INPUT',max(abs(v-v0)),exact3(v))
class Domain:
    def __init__(self,n,tail,sub):
        self.n=n
        self.x,self.w,self.A=rule(n)
        self.b=b=v[1];x=self.x
        self.T=K=N+tail*sub
        self.ds=np.r_[np.full(N,1/N),np.full(K-N,1/(b*sub))]
        self.weights=np.outer(self.ds,self.w).ravel()
        Z,e,f=arc(v,x)
        tau=((np.arange(K-N)[:,None]+x)/sub).ravel()
        u=np.exp(-tau)
        g=.5*((e[0]+f[0]/b)/u+(e[0]-f[0]/b)*u)
        gp=.5*b*((e[0]+f[0]/b)/u-(e[0]-f[0]/b)*u)
        arr=np.array([u*0-b*b,g,e[1]*u**2,e[2]*u**4,gp,
                     -2*b*e[1]*u**2,-4*b*e[2]*u**4])
        self.Q,self.g,self.h,self.k,self.d,self.hp,self.kp=np.hstack((Z,arr))
        self.solvers={i:self.band(i) for i in (2,4,6,8)}
    def band(self,j):
        # Unknowns: values and canonical momenta at every interface, then
        # the same two rows at the open Gauss nodes. Use a Dirichlet gauge
        # at the initial end for a resonant cell problem.
        n=self.n;K=self.T;Q=self.Q.reshape(K,n)
        R=[];C=[];D=[]
        def entry(i,k,x):R.append(i);C.append(k);D.append(x)
        # du/dt = w+F, dw/dt = -j*j*Q*u+G
        for i in range(K):
            for a in range(n+1):
                row=2*(i*(n+1)+a)
                k=2*i+2 if a==n else 2*(K+1+i*n+a)
                coeff=self.w if a==n else self.A[a]
                for l in (0,1):
                    entry(row+l,k+l,1.);entry(row+l,2*i+l,-1.)
                for b,h in enumerate(coeff*self.ds[i]):
                    c=2*(K+1+i*n+b)
                    entry(row,c+1,-h);entry(row+1,c,h*j*j*Q[i,b])
        row=2*K*(n+1);size=row+2
        entry(row,0 if j in (2,4) else 1,1.)
        entry(row+1,2*K,j*self.b);entry(row+1,2*K+1,1.)
        return splu(coo_matrix((D,(R,C)),shape=(size,size)).tocsc())
    def solve(self,j,F,G):
        z=np.stack((F,G),axis=1).reshape((self.T,self.n,2))
        A=np.vstack((self.A,self.w))
        rhs=(self.ds[:,None,None]*(A@z)).ravel()
        y=self.solvers[j].solve(np.r_[rhs,0.,0.])
        u,w=y[2*(self.T+1):].reshape(-1,2).T
        return u,w+F,y[1]
def prod(A,B):return np.sum(A*B,axis=0)
def harmonic(V,j,odd=False):
    return (V@(sin(j) if odd else cos(j)))*(2. if j else 1.)/len(theta)
def jet(a,c,f,az,cz,fz,j):
    o=cos(j);s=sin(j)
    def T(x,u):return x[:,None]*u
    z=np.array([T(az,o),T(cz,s),T(fz,o)])
    q=np.array([T(-j*a-c,s),T(a+j*c,o),T(-j*f,s)])
    zq=np.array([T(-j*az-cz,s),T(az+j*cz,o),T(-j*fz,s)])
    return np.stack((z,q,zq))
def source(pair,j):
    P,A,B,Ap=pair
    p=harmonic(P,j);a=harmonic(A,j);b0=harmonic(B,j,True)
    az=harmonic(Ap,j)
    return p,a,b0,az
def force(v,w=None):
    z,q,zq=v
    if w is None:return (-.5*prod(z,z),-.5*prod(q,q),-prod(z,q),-prod(zq,q))
    u,r,uq=w
    return (-prod(z,u),-prod(q,r),-prod(z,r)-prod(q,u),-prod(zq,r)-prod(uq,q))
def evaluate(G,L):
    g=G.g;d=G.d;r=1/g;rp=-d/L;Q=G.Q;wt=G.weights
    def first(j,h,hp):
        a=r*h/(j*j-1);az=(g*hp-d*h)/((j*j-1)*L)
        f=(-r*az-(j*j-1)*rp*a)/(j*j)
        return jet(a,-a/j,f,az,-az/j,-rp*az,j)
    def second(v1):
        Y=force(v1);out=0.;miss=0.
        for j in (0,2,4,6,8):
            P,A,B,Az=source(Y,j)
            if j:
                E=Az-2*rp*g*A-j*B
                y,dy,e=G.solve(j,L*E,-j*j*L*L*r*r*P)
                miss=max(miss,abs(e))
                a=y*r;az=(g*dy-d*y)/L
                c=(g*A-a)/j;cz=(g*Az-rp*g*g*A-az)/j
                f=(E-r*az-(j*j-1)*rp*a)/(j*j)
            else:
                a=g*A;az=g*Az-rp*g*g*A
                c=cz=f=0*a
            out=out+jet(a,c,f,az,cz,P-rp*az,j)
        return out,miss
    def integral(Y,j,h,hp):
        P,A,B,Az=source(Y,j)
        E=Az-2*rp*g*A-j*B
        return np.dot(wt,hp*E+j*j*h*L*r*r*P)
    U=first(2,G.h,G.hp);V=first(4,G.k,G.kp)
    ret=[];miss=0.
    for T in (U,V,U+V):
        Z,e=second(T);miss=max(e,miss)
        Y=force(T,Z)
        ret.append([integral(Y,2,G.h,G.hp),integral(Y,4,G.k,G.kp)])
    A=ret[0][0];D=ret[1][1]
    B=ret[2][0]-A;C=ret[2][1]-D
    return np.array([A,B,C,D]),miss
def geometry(G,L):
    g=G.g;d=G.d;r=1/g
    Zg=(L*r*r).reshape((G.T,G.n))
    end=G.ds*(Zg@G.w)
    Z=(np.r_[0.,np.cumsum(end[:-1])][:,None]+G.ds[:,None]*(Zg@G.A.T)).ravel()
    D=2*np.max(np.hypot(r,Z))
    ch=g/np.sqrt(1+(d/L)**2)
    C=max(ch.max(),np.max(abs(G.Q)*ch**3/L**2))
    return dict(L=L,D=D,C=C,CD=C*D)
records=[]
for n,tail,sub in [(7,6,2),(11,9,3),(15,12,4)]:
    G=Domain(n,tail,sub)
    rows=[];err=0.
    for scale in [.72,1.,1.38,1.17]:
        L=v[0]*scale
        F,M=evaluate(G,L)
        rows.append(dict(scale=scale,J=F.tolist(),ratio=float(F[2]-4*F[1]),
                      miss=M,**geometry(G,L)))
        err=max(err,M)
    c=np.array([r['scale'] for r in rows])
    A=np.vstack([r['J'] for r in rows])*c[:,None]
    poly=np.linalg.solve(np.vander(c[:3]**-2,3,increasing=True),A[:3])
    cross=np.r_[1.,c[3]**-2,c[3]**-4]@poly-A[3]
    prod=np.polynomial.polynomial.polymul
    Z=prod(poly[:,0],poly[:,3])-prod(poly[:,1],poly[:,2])
    mixed=[]
    for z in np.roots(Z[::-1]):
        if abs(z.imag)>1.e-6 or not .12<z.real<9:continue
        s=z.real**(-.5);a,b,d,e=np.r_[1.,z.real,z.real**2]@poly
        ratio=-a/b if abs(b)>1.e-14 else -d/e
        F,M=evaluate(G,s*v[0])
        mixed.append(dict(scale=s,b2=ratio,J=F.tolist(),miss=M,
                 direct=[float(F[0]+ratio*F[1]),float(F[2]+ratio*F[3])],
                 **geometry(G,s*v[0])))
    axial=[]
    for i in (0,3):
        for z in np.roots(poly[::-1,i]):
            if abs(z.imag)>1.e-6 or not .12<z.real<9:continue
            s=z.real**(-.5)
            F,M=evaluate(G,s*v[0])
            axial.append(dict(index=i,scale=s,resid=F[i],miss=M,**geometry(G,s*v[0])))
    record=dict(n=n,tail=tail,sub=sub,base=rows,scale=poly.tolist(),fourth=cross.tolist(),
                mixed=mixed,axial=axial)
    print('CUBIC',json.dumps(record),flush=True)
    records.append(record)
    pathlib.Path('cubic.json').write_text(json.dumps(records))
data=pathlib.Path('cubic.json').read_bytes()
print('DIGEST','cubic.json',len(data),hashlib.sha256(data).hexdigest())
