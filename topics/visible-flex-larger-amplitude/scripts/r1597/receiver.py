"""Odd twofold physical disk, nonlinear shared north/south boundary condition.
Develop both mirror meridians to their actual, alternating waist heights."""
import io,json,os,zipfile,hashlib,pathlib
import numpy as np
from scipy.fft import dct
from scipy.sparse import csc_matrix
from scipy.sparse.linalg import splu
word=int(os.environ['ROTATORY_DISK'])
inputs=[[16411426535,7032,"d5cce13d7326d96655859e45bfd9002ee2f319b0a31a2c06ad6ca0027af7eef1"],[16412550289,7162,"de47edacc7476b4ba7a31d0e0d675beef25cce27c34677439a4db3656a04056d"],[16410199810,7360,"eb76502fc7df3a4c6f18e7411143666c0c0037a43d7ac22effac09f7667f8879"],[16412021622,7530,"c4e9ea02befeab0a2e75926a6108d8e910a9a9e18b5a43501d22ad620b761c71"],[16411138398,7665,"b523045c786b1149b9e4f547e59291e35066917a8d7307b8107e5ae1c3c2df2d"],[16410479365,7995,"af72102dca21eb72572036df6def258c408bcc002a460986719ccb440a12fc9e"]]
aid,sz,sha=inputs[word]
zraw=pathlib.Path('parent.zip').read_bytes()
assert len(zraw)==sz and hashlib.sha256(zraw).hexdigest()==sha
with zipfile.ZipFile(io.BytesIO(zraw)) as z:
    key,=[n for n in z.namelist() if n.split('/')[-1]=='selected.npz']
    original=np.load(io.BytesIO(z.read(key)))
seed=[2,0,3,3,3,2][word]
base=original['u%d_11'%seed];K=len(base)-2
L,b=base[:2];extra=0.
def shoot(par):
    L,b=par[:2];c=np.zeros(37,dtype=par.dtype);c[1]=2*L/K
    qs=np.r_[par[2:],-b*b]
    for l,r in zip(qs,qs[1:]):
        for j in range(35):
            v=l*c[j]
            if j>=2:v+=3*(r-l)*c[j-2]
            if j>=3:v-=2*(r-l)*c[j-3]
            c[j+2]=-4*v/(K*K*(j+1)*(j+2))
        c[0],c[1]=sum(c),np.dot(c,np.arange(37))
    return K*c[1]+2*b*c[0]
def grad(par):
    return np.array([shoot(par+1.e-18j*v).imag*1.e18 for v in np.eye(len(par))])
ctrl0=2+np.argmax(abs(grad(base)[2:]))
for _ in range(4):base[ctrl0]-=shoot(base)/grad(base)[ctrl0]
assert abs(shoot(base))<1.e-10
ctrl1=2 if ctrl0!=2 else 3
fixed=np.array([i for i in range(len(base)) if i!=ctrl0])
prototype=base.copy()
print('ODD_PARENT',K,ctrl0,base.tolist())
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
        if seed:c[0,1]=0;c[1,1]=2*L/K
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
        # The spatial gluing fixes odd pressure and even shear slots.
        self.free=np.ones((N+1,2*J+1),bool)
        self.free[-1]=False;self.free[0,1:J+1:2]=False;self.free[0,J+2::2]=False;self.free[0,J+1]=False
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
        u[self.free]=v[:-2];u[-1]=self.pole(v[-2]);u[0,self.J+1]=W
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
        self.rows[0,:]=True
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
        return dict(acontrol=k,bcontrol=extra,sg=v[-2],p4=waist[2],p6=waist[3],
            mean=waist[0]-1,E=R[:,0].max(),C=R[:,1].max(),pmin=R[:,2].min(), 
            pmax=R[:,3].max(),Dround=R[:,4].max(),Cround=R[:,5].max(),worst=int(np.argmax(R[:,0])))
def split(x):
    global L,b,base
    base=prototype.astype(x.dtype)
    base[fixed]=x[-len(fixed):]
    L,b=base[:2]
    return x[:-len(fixed)-1],x[-len(fixed)-1],L
def equality(g,x,jac=False):
    v,W,_=split(x)
    if not jac:return g.fun(v,W)
    f,M=g.fun(v,W,True)
    cols=[]
    for i in range(len(v),len(x)):
        a=x.astype(complex);a[i]+=1.e-19j
        cols.append(equality(g,a).imag*1e19)
    split(x)
    A=splu(csc_matrix(M),permc_spec="COLAMD")
    T=-A.solve(np.column_stack((f,*cols)))
    return f,T
def intmat(n):
    # Integrate including the terminal chart in a square-root coordinate.
    t=.5-.5*np.cos(np.arange(n+1)*np.pi/n)
    c=np.polynomial.chebyshev.chebint(np.linalg.inv(np.polynomial.chebyshev.chebvander(2*t-1,n)),axis=0)*.5
    I=np.polynomial.chebyshev.chebvander(2*t-1,n+1)@c
    return I-I[0],t
def prepare(ns):
    global charts,ints,trans
    charts=Charts(ns)
    ints=[intmat(n)[0] for n in ns]
    nt=ns[-1];t=charts.points[-1];w=1-(1-t)**2
    trans=np.polynomial.chebyshev.chebvander(2*w-1,nt)@np.linalg.inv(np.polynomial.chebyshev.chebvander(2*t-1,nt))
def prices(g,x):
    v,W,R=split(x)
    u=g.full(v,W)
    J=g.J;t=g.k
    axes=np.column_stack((np.ones(J+1),(-1.)**np.arange(J+1)))
    geo=charts.geom(v[-1],direct=True)
    blocks=[]
    allr=[];allc=[];allp=[];end=0
    for i,(n,I,d) in enumerate(zip(charts.ns,ints,geo)):
        Z=u[end:end+n+1];end+=n
        if i==K:
            # w=(1-t)^2. Obtain exact regular meridian values including pole.
            G0=1/d[0,4]
            D0=d[0,1]*G0/d[0,3]*L
            tau=1-charts.points[-1]
            G=.5*(G0+D0/b+(G0-D0/b)*tau*tau)
            H=.5*(G0+D0/b-(G0-D0/b)*tau*tau)
            V=np.sqrt(tau*tau+(b*H/L)**2)
            ch=G/V
            la=(b*ch/L)**2
            ds=L*V/(b*G*G)
            Z=trans@Z
        else:
            B,c,la,ch,r,h=d.T
            ds=r/B
        p=Z[:,:J+1]@g.C;y=Z[:,J+1:]@g.S
        nu=1/p;m=y/p;l=la[:,None]*p+y*m
        h=(nu+l)*.5;w=np.sqrt(.25*(nu-l)**2+m*m+1.e-24)
        allp.extend([p.ravel(),d[:,4].ravel() if i<K else p[0]])
        allc.extend(((ch[:,None]*(h+w)).ravel(),(ch[:,None]*(w-h)).ravel()))
        pp=Z[:,:J+1]@axes
        blocks.append((I,ds,ds[:,None]*ch[:,None]*la[:,None]*pp))
    turn=np.zeros(2);rad=turn.copy();depth=turn.copy()
    P=[]
    for I,ds,curv in blocks[::-1]:
        back=I[-1:]-I
        th=turn+back@curv
        A=rad+back@(ds[:,None]*np.cos(th))
        Z=depth+back@(ds[:,None]*np.sin(th))
        P.append((A,Z))
        rad,depth,turn=A[0],Z[0],th[0]
    mid=depth.mean()
    for a,z in P:
        allr.append(np.sqrt(a*a+(mid-z)**2).ravel())
    gap=depth[1]-depth[0]
    if gap.real<0:gap=-gap
    return np.concatenate(allc),np.concatenate(allr),gap,np.concatenate(allp),np.r_[rad[0]-rad[1],turn.sum()-np.pi,mid,depth,rad]
from scipy.optimize import minimize
def measure(p):
    c,r,h,y,end=p
    return dict(C=c.max(),D=2*r.max(),gap=h,p=y.min(),radgap=end[0],tilt=end[1],pole=end[2],axis=end[5],
                ratio=h/(2*r.max()),CD=c.max()*2*r.max())
def loss(p):
    c,r,h,y,end=p
    return np.log(2*r.max())+max(np.log(c.max()/9.90),np.log(.202/h))
def step(g,x,delta):
    f,T=equality(g,x,True)
    m=T.shape[1]-1
    tang=np.vstack((T[:,1:],np.eye(m)))
    p=prices(g,x)
    c,r,h,y,ep=p
    # Select envelope facets; line search will test the full, uncut grid.
    i=np.flatnonzero(c>.72*c.max());j=np.flatnonzero(r>.79*r.max())
    def bound(q):
        C,R,H,Y,_=q
        return np.r_[np.log(C[i]/9.90),np.log(.202/H),np.log(2*R[j])]
    start=bound(p)
    F=np.column_stack([bound(prices(g,x+1e-19j*z)).imag*1e19 for z in tang.T])
    F=np.c_[F,np.zeros((len(F),2))]
    F[:len(i)+1,-2]=-1;F[len(i)+1:,-1]=-1
    sc=np.r_[.24,.15,.25,np.ones(m-3)*1.20]
    # Trust region also controls all free state coefficients and both dependent knots.
    Z=tang[:-m]/.11
    Z[-2:]/=np.array([2.,10.])[:,None]
    B=(Z.T@Z)/g.N+np.diag(1/sc**2)
    C=np.linalg.inv(np.linalg.cholesky(B)).T
    M=np.zeros((m+2,m+2));M[:m,:m]=C;M[-2:,-2:]=np.eye(2)
    F=F@M
    z0=np.r_[np.zeros(m),max(start[:len(i)+1]),max(start[len(i)+1:])]
    opt=minimize(lambda z:z[-2:].sum()+.015*(z[:-2]@z[:-2]),z0,
        jac=lambda z:np.r_[.03*z[:-2],1.,1.],method='SLSQP',
        bounds=[(-delta,delta)]*m+[(None,None)]*2,
        constraints=[dict(type='ineq',fun=lambda z:-start-F@z,jac=lambda z:-F),
            dict(type='ineq',fun=lambda z:delta*delta-z[:-2]@z[:-2],jac=lambda z:np.r_[-2*z[:-2],0.,0.])],
        options=dict(ftol=3.e-10,maxiter=65))
    t=M@opt.x
    return tang@t[:-2],loss(p)-t[-2:].sum(),p
def retract(g,x):
    for i in range(10):
        f,T=equality(g,x,True)
        if max(abs(f))<3.e-10:return x
        if not np.isfinite(f).all():return None
        for j in range(6):
            d=x.copy();d[:T.shape[0]]+=2.**-j*T[:,0]
            if max(abs(equality(g,d)))<max(abs(f)):
                x=d;break
        else:return None
    return None
def solvepath(g,x,stage,niter,rad):
    for i in range(niter):
        dx,pred,p=step(g,x,rad)
        val=loss(p)
        v,W,R=split(x)
        key='j%d_i%d'%(g.J,i)
        result=dict(iter=i,J=g.J,W=W,rad=rad,pred=pred,b=b,L=L,sg=v[-2],
                score=val,**measure(p))
        print('DESIGN',json.dumps(result),flush=True)
        rows.append(result);states[key]=x.copy()
        if i%4==0:save()
        if val<-.002 or pred<1.e-6 or rad<.00030:break
        for l in range(7):
            try:
                rate=2.**-l
                x1=x+rate*dx
                v1,W1,R1=split(x1)
                if b<.12 or L<.12 or W1<.035 or abs(v1[-2])>1.20:continue
                P=prices(g,x1)
                if P[2]<=0 or P[3].min()<.12 or not np.isfinite(loss(P)):continue
                if loss(P)>val+.002:continue
                x1=retract(g,x1)
                if x1 is None:continue
                P=prices(g,x1)
                if P[2]<=0 or P[3].min()<.12:continue
                gain=val-loss(P)
                if gain>.03*rate*pred:
                    x=x1
                    rad=min(1.8,rad*(1.42 if l==0 and gain>.56*pred else .74 if l>=2 else 1.))
                    break
            except (ArithmeticError,RuntimeError,ValueError,np.linalg.LinAlgError):
                continue
        else:rad*=.36
    return states[key]
rows=[];states={}
def save():
    pathlib.Path('design.json').write_text(json.dumps(rows))
    np.savez_compressed('design.npz',**states)
def run():
    prepare([6]*K+[19])
    g=Grid(sum(charts.ns),8);g.mesh()
    h=charts.geom(0.,seed=True)
    last=None
    for W in [.021,.045,.076,.11,.15,.20,.26,.33,.41,.50,.60,.71,.83]:
        if last is None:
            U=np.zeros(g.free.shape);U[:,0]=1
            U[:,1]=W*h[:,0];U[:,g.J+1]=W*h[:,2]
            x=np.r_[g.vec(U,-U[-1,1],0.),W,prototype[fixed]]
        else:
            v,w0,_=split(last);U=g.full(v,w0)
            U[:,1:]*=W/w0
            x=np.r_[g.vec(U,v[-2]*W/w0,v[-1]),W,last[-len(fixed):]]
        try:new=retract(g,x)
        except (RuntimeError,ArithmeticError,ValueError):new=None
        if new is None:
            print('END_DIRECT',W);break
        res=measure(prices(g,new))
        print('SPATIAL',json.dumps(dict(W=W,**res)),flush=True)
        if res['p']<.125 or res['C']>30:break
        states['pilot%d'%len(states)]=new
        last=new
        if W>=.41:break
    if last is None:
        print('NO_START');return
    x=solvepath(g,last,0,78,.82)
    save()
    for n,J,tail,count in [(8,12,27,44),(10,16,35,18)]:
        v,W,_=split(x)
        old=charts.ns;H=g.J;U=g.full(v,W)
        prepare([n]*K+[tail])
        g=Grid(sum(charts.ns),J);g.mesh()
        V=np.zeros(g.free.shape)
        i=k=0
        for a,c,t in zip(old,charts.ns,charts.points):
            tmp=project(t,U[i:i+a+1])
            V[k:k+c+1,:H+1]=tmp[:,:H+1];V[k:k+c+1,J+1:J+H+1]=tmp[:,H+1:]
            i+=a;k+=c
        new=np.r_[g.vec(V,v[-2],v[-1]),W,x[-len(fixed):]]
        x=retract(g,new)
        if x is None:
            print('NO_RETRACTION',J);break
        x=solvepath(g,x,1,count,.21)
        v,W,_=split(x)
        print('HOLD',J,json.dumps(g.audit(v,W)),flush=True)
        save()
run()
for name in ['design.json','design.npz']:
    if not pathlib.Path(name).exists():continue
    data=pathlib.Path(name).read_bytes()
    print('DIGEST',name,len(data),hashlib.sha256(data).hexdigest())
