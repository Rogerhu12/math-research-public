"""Nonlinear two-control BVPs on the physical R1585 domains.
Each solution is static; no previously completed optimization is called."""
import io,json,os,zipfile,hashlib,pathlib
import numpy as np
from scipy.fft import dct
from scipy.linalg import solve
from scipy.sparse import csc_matrix
from scipy.sparse.linalg import splu
word=int(os.environ['INVERSE_BVP'])
receipts=[[16400022306,11675,"b730df33d74a69e8453ff04cbb47d0ecacde1798e3b6da160c375abfbf965d60"],[16400112203,12047,"54988aea019a426ba94dc4bdfb7d680101322ae44babd9ebf29aa8047f096f2a"],[16400502191,12325,"839046a10a1c8b042a032a1fb9ba3e936c8951e2f9e5e48a4639bbdedabfff53"],[16400930399,12883,"90c54cacf4152ce04e8c4a81ec28ec0f5f197eb6f68b0ccd8eae9675ae7d16a0"],[16400062203,12830,"96e52e60ce5f08c6b3e54d825296dc5a11dee2c2993b5c64d38cf3165cb513a4"],[16400102336,13275,"ed9323c2ae0bf36468683bfb86cbe0f44c350456648a559cce1440871588cfae"]]
aid,sz,sha=receipts[word]
data=pathlib.Path('control.zip').read_bytes()
assert len(data)==sz and hashlib.sha256(data).hexdigest()==sha
with zipfile.ZipFile(io.BytesIO(data)) as z:
    key,=[k for k in z.namelist() if k.split('/')[-1]=='proof.json']
    rec=json.loads(z.read(key))
assert rec['record']['root'] and rec['record']['512'][1]
base=np.array(rec['center'])/1.e13
L,b=base[:2];ctrl0,ctrl1=rec['record']['knots']
K=len(base)-2
extra=0.
class Charts:
    def __init__(self,ns):
        self.ns=ns;self.points=[];self.mats=[]
        for n in ns:
            t=np.arange(n+1)*np.pi/n;x=.5-.5*np.cos(t)
            self.points.append(x)
            self.mats.append(np.vander(x,32,increasing=True))
        x=self.points[0]
        self.M=self.mats[0]
        self.Md=self.M[:,0:31]*np.arange(1,32)
        self.I=np.polynomial.chebyshev.chebvander(2*x-1,len(x)-1)
        c=np.polynomial.chebyshev.chebint(np.linalg.inv(self.I),axis=0)*.5
        self.I=np.polynomial.chebyshev.chebvander(2*x-1,len(x))@c
        self.I-=self.I[0].copy()
    def geom(self,a,direct=False,seed=False):
        par=base.astype(np.result_type(a,extra,float))
        par[ctrl0]+=a;par[ctrl1]+=extra
        knots=np.r_[par[2:],-b*b]
        x=self.points[0];t=x*x*(3-2*x)
        u=np.array([1.,2.,4.]) if seed else np.ones(1)
        ratio=(u/K)**2
        c=np.zeros((32,len(u)),dtype=par.dtype);c[0]=1
        lines=[];fields=[];z0=0.
        for A,C in zip(knots,knots[1:]):
            for i in range(30):
                y=A*c[i]
                if i>1:y+=3*(C-A)*c[i-2]
                if i>2:y-=2*(C-A)*c[i-3]
                c[i+2]=-ratio*y/((i+1)*(i+2))
            h=self.M@c;d=K*(self.Md@c[1:])
            c[0]=h[-1];c[1]=d[-1]/K
            g=h[:,0];gp=d[:,0]
            V=np.sqrt(1+(gp/L)**2);ch=g/V
            q=A+(C-A)*t
            Z=z0+self.I@(L/(K*g*g));z0=Z[-1]
            lines.append(np.column_stack((K*ch/L,gp/(L*V),-q*(ch/L)**2,ch,1/g,Z)))
            if seed:fields.append(np.c_[V[:,None]**2*h[:,1:],(g*V/L)[:,None]*d[:,1:]/u[1:]])
        x=self.points[-1];w=1-x
        plus=g[-1]+gp[-1]/b;minus=g[-1]-gp[-1]/b
        G=(plus+minus*w)/2;T=(plus-minus*w)/2
        V=np.sqrt(w+(b*T/L)**2);ch=G/V
        Z=z0+L*x/(2*b*g[-1]*G)
        lines.append(np.c_[2*b*w*ch/L,b*T/(L*V),(b*ch/L)**2,ch,np.sqrt(w)/G,Z])
        def merge(C):return np.vstack([v[:-1] for v in C]+[C[-1][-1:]])
        if seed:
            D=h[-1,1:]*np.column_stack((np.ones_like(w),w))
            fields.append(np.c_[V[:,None]**2*D,(-b*G*V/L)[:,None]*D])
            return merge(fields)
        if direct:return lines
        return merge(lines).T[:5]
def geom(x,k):return charts.geom(k)
class Base:
    def __init__(self,N,J):
        self.N=N;self.J=J
        t=np.arange(N+1)*np.pi/N
        x=self.x=(1-np.cos(t))*.5
        w=(-1.)**np.arange(N+1);w[[0,-1]]*=.5
        D=w[None,:]/w[:,None]/(x[:,None]-x[None,:]+np.eye(N+1))
        D-=np.diag(D.sum(1))
        self.D=D
        # Independent values: n,m excluding pole, except fixed waist
        # n_2 and all waist m. Pole anisotropy and meridian are free.
        self.free=np.ones((N+1,2*J+1),bool)
        self.free[-1]=False;self.free[0,1]=False;self.free[0,J+1:]=False
        self.rows=self.free.copy();self.rows[0,1]=True
        self.rows[-1,0]=True
        self.k=2*np.arange(J+1)
        self.q=(np.arange(6*J+3)+.5)*np.pi/(6*J+3)
        self.C=np.cos(np.outer(self.k,self.q));self.S=np.sin(np.outer(self.k[1:],self.q))
        self.PC=2*self.C.T/len(self.q);self.PC[:,0]*=.5
def project(x,z):
    c=dct(z,type=1,axis=0)/(len(z)-1)
    c[[0,-1]]*=.5
    return np.polynomial.chebyshev.chebval(1-2*x,c).T
class Grid(Base):
    def __init__(self,N,J,wide=0):
        super().__init__(N,J)
        self.M=4*J+5+wide
        self.q=(np.arange(self.M)+.5)*np.pi/self.M
        self.C=np.cos(self.k[:,None]*self.q)
        self.S=np.sin(self.k[1:,None]*self.q)
        self.PC=2*self.C.T/self.M;self.PC[:,0]*=.5
        self.PS=2*self.S.T/self.M
        k=2*np.arange(1,2*J+1)[:,None]
        self.prim=(np.cos(k*self.q).T*(2/self.M))@(np.sin(k*self.q)/k)
        self.Cq=-self.S*self.k[1:,None]
        self.Sq=self.C[1:]*self.k[1:,None]
    def pole(self,sigma):
        t=self.q.astype(np.result_type(sigma,float));m=np.sqrt(1+sigma**2)
        for _ in range(11):t-=(t+.5*sigma/m*np.sin(2*t)-self.q)/(1+sigma/m*np.cos(2*t))
        p=1/(m+sigma*np.cos(2*t))
        return np.r_[p@self.PC,(p*sigma*np.sin(2*t))@self.PS]
    def full(self,v,W):
        u=np.zeros(self.free.shape,dtype=v.dtype)
        u[self.free]=v[:-2];u[-1]=self.pole(v[-2]);u[0,1]=-W
        return u
    def vec(self,u,sg,a):return np.r_[u[self.free],sg,a]
    def field(self,u,B,c,la):
        J=self.J
        p=u[:,:J+1]@self.C;y=u[:,J+1:]@self.S
        h=p*p*la[:,None]+y*y-la[:,None];T=h@self.prim
        pt=u[:,1:J+1]@self.Cq;yt=u[:,J+1:]@self.Sq
        a=u[:,0:1]
        P=a*yt+c[:,None]*(h*p+T*pt)
        Y=-la[:,None]*a*pt+c[:,None]*((1+la[:,None]+h)*y+T*yt)
        return p,y,h,T,pt,yt,P,Y
    def fun(self,v,W,jac=False):
        u=self.full(v,W)
        B,c,l,chi,U=geom(self.x,v[-1])
        p,y,h,T,pt,yt,P,Y=self.field(u,B,c,l)
        F=B[:,None]*(self.D@u)-np.c_[P@self.PC,Y@self.PS]
        J,N=self.J,self.N
        F[-1,0]=F[self.redundant,J+1]
        f=F[self.rows]
        if not jac:return f
        bsize=2*J+1
        # Differentiate each angular block separately, then insert radial D.
        M=np.kron(B[:,None]*self.D,np.eye(bsize)).reshape(N+1,bsize,N+1,bsize)
        dp=np.vstack((self.C,0*self.S));dy=np.vstack((0*self.C,self.S))
        dpt=np.vstack((self.C[0]*0,self.Cq,self.S*0))
        dyt=np.vstack((0*self.C,self.Sq))
        for i in range(N):
            dh=2*(l[i]*p[i]*dp+y[i]*dy);dt=dh@self.prim
            dP=u[i,0]*dyt+c[i]*(h[i]*dp+dh*p[i]+T[i]*dpt+dt*pt[i])
            dY=-l[i]*u[i,0]*dpt+c[i]*((1+l[i]+h[i])*dy+y[i]*dh+T[i]*dyt+dt*yt[i])
            dP[0]+=yt[i];dY[0]-=l[i]*pt[i]
            M[i,:,i,:]-=np.c_[dP@self.PC,dY@self.PS].T
        M[-1,0]=M[self.redundant,J+1]
        G=M[self.rows]
        vp=v.astype(complex);vp[-2]+=1j*1e-19
        va=v.astype(complex);va[-1]+=1j*1e-19
        return f,np.c_[G[:,self.free],self.fun(vp,W).imag*1e19,self.fun(va,W).imag*1e19]
    def mesh(self):
        # The terminal regular-singular element bears the redundant rows.
        a=sum(charts.ns[:-1])
        self.rows[0,self.J+1:]=True
        self.rows[a,self.J+1:]=False
        self.redundant=a
        self.D[:]=0
        n0=0
        for n in charts.ns:
            self.D[n0:n0+n,n0:n0+n+1]=Base(n,1).D[:-1]
            n0+=n
    def audit(self,v,W):
        global charts
        J=self.J;k=v[-1]
        U=self.full(v,W);waist=U[0,:J+1]
        fine=Charts([2*n+3 for n in charts.ns])
        gg=Grid(4,J,wide=4*J+4)
        t=self.k
        a=sum(waist/(1-t*t));b=sum(waist*(-1.)**np.arange(len(t))/(1-t*t))
        i=0;rows=[]
        for n,x,d in zip(charts.ns,fine.points,fine.geom(k,True)):
            z=U[i:i+n+1]
            w=project(x,z);dw=project(x,Base(n,1).D@z)
            B,c,la,ch,r,Z=d.T
            p,y,h,T,pt,yt,P,Y=gg.field(w,B,c,la)
            err1=B[:,None]*(dw[:,:J+1]@gg.C)-P
            err2=B[:,None]*(dw[:,J+1:]@gg.S)-Y
            m=y/p;nu=1/p;l=(h+la[:,None])/p
            C=.5*ch[:,None]*(abs(nu+l)+np.hypot(nu-l,2*m))
            rows.append([max(abs(err1).max(),abs(err2).max()),C.max(),p.min(),p.max(),
                2*np.hypot(r,Z).max(),(ch*np.maximum(1,abs(la))).max()])
            i+=n
        R=np.array(rows)
        return dict(acontrol=k,bcontrol=extra,sg=v[-2],gap=abs(a-b),a=a,b=b,p4=waist[2],p6=waist[3],
            mean=waist[0]-1,E=R[:,0].max(),C=R[:,1].max(),pmin=R[:,2].min(), 
            pmax=R[:,3].max(),Dround=R[:,4].max(),Cround=R[:,5].max(),worst=int(np.argmax(R[:,0])))
def evaluate(g,Z,W,R,jac=False):
    global extra
    extra=Z[-1];v=Z[:-1]
    if not jac:
        return np.r_[g.fun(v,W),v[1]-R]
    F,A=g.fun(v,W,True)
    extra=Z[-1]+1j*1.e-19
    col=g.fun(v.astype(complex),W).imag*1.e19
    extra=Z[-1]
    G=np.zeros((len(Z),len(Z)))
    G[:-1,:-1]=A;G[:-1,-1]=col;G[-1,1]=1
    return np.r_[F,v[1]-R],G
def find(g,z,W,R):
    global extra
    for it in range(21):
        F,A=evaluate(g,z,W,R,True)
        err=max(abs(F))
        if err<1.e-10:return z,it,err,True
        dz=splu(csc_matrix(A),permc_spec='NATURAL').solve(-F)
        for i in range(13):
            x=z+2.**-i*dz
            if abs(x[-3])>1.3 or np.max(abs(x[-2:]))>4:continue
            p=g.full(x[:-1],W)[:,:g.J+1]@g.C
            if np.min(p)<.10 or np.max(p)>8:continue
            extra=x[-1]
            if np.min(charts.geom(x[-2])[4][:-1])<=0:continue
            v=evaluate(g,x,W,R)
            if max(abs(v))<err:
                z=x;break
        else:break
    v=evaluate(g,z,W,R)
    return z,it,max(abs(v)),False
def start(g,W,R):
    global extra
    extra=0.
    h=charts.geom(0.,seed=True)
    u=np.zeros(g.free.shape);u[:,0]=1.
    u[:,1]=-W*h[:,0];u[:,2]=R*h[:,1]
    u[:,g.J+1]=-W*h[:,2];u[:,g.J+2]=R*h[:,3]
    return np.r_[g.vec(u,-u[-1,1],0.),0.]
rows=[];states={}
for index,ratio in enumerate([.255,.39,-.16]):
    for n,J,ne in [(6,8,19),(9,13,31)]:
        charts=Charts([n]*K+[ne])
        g=Grid(sum(charts.ns),J);g.mesh()
        z=start(g,.017,.017*ratio);old=None
        for iw,W in enumerate([.017,.029,.049,.076,.11,.15,.20,.25,.30,.35,.40,.45,.50,.55,.60,.65,.70,.75,.80,.85,.90,.95,1.]):
            try:
                init=z if old is None else z+(z-old)*min(1.4,(W-wlast)/(wlast-wprev))
                vt,it,err,ok=find(g,init,W,W*ratio)
                extra=vt[-1]
                row=dict(ratio=ratio,n=n,J=J,W=W,iw=iw,it=it,err=err,ok=ok,**g.audit(vt[:-1],W))
                states['d%d_%d_%d'%(J,index,iw)]=vt
            except (ArithmeticError,RuntimeError,ValueError,np.linalg.LinAlgError) as exc:
                ok=False;row=dict(ratio=ratio,n=n,J=J,W=W,iw=iw,ok=False,guard=str(exc))
            print('DUAL',json.dumps(row),flush=True);rows.append(row)
            pathlib.Path('continuation.json').write_text(json.dumps(rows))
            if not ok:break
            wprev=wlast if iw else 0;wlast=W
            old=z if iw else None;z=vt
        np.savez_compressed('worlds.npz',**states)
for name in ['continuation.json','worlds.npz']:
    data=pathlib.Path(name).read_bytes()
    print('DIGEST',name,len(data),hashlib.sha256(data).hexdigest())
