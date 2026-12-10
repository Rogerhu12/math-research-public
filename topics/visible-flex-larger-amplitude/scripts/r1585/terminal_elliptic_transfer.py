"""Finite static short-shoulder and complete polar curvature-angle transfer.
Four actual subintervals outside the unchanged cylinder; k is an unknown.
The first-order solution is used only as the seed of a nonlinear BVP."""
import numpy as np, json, hashlib, pathlib, os
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.linalg import solve
from scipy.fft import dct
BE=0.097
def ivp(fun,interval,y):
    result=solve_ivp(fun,interval,y,method="DOP853",rtol=2e-11,
                     atol=4e-13,dense_output=True)
    if not result.success:
        raise ValueError(result.message)
    return result.sol

def ease(t):
    return t*t*(3-2*t)

def mother(u,eta,J,n):
    intervals=[0.,BE,BE+eta,BE+u,BE+u+eta]
    state=np.array([1.,0.,1.,0.,1.,0.])
    samples=[]
    for region,(lo,hi) in enumerate(zip(intervals,intervals[1:])):
        def pot(x):
            if region==0:return 0.
            if region==1:return ease((x-lo)/(hi-lo))
            if region==2:return 1.
            return 1.-(1.+J)*ease((x-lo)/(hi-lo))
        def derivatives(x,Y):
            r,rp,a,ap,h,hp=Y
            p=pot(x)
            return [rp,p*r,ap,-3*p*a,hp,-15*p*h]
        solution=ivp(derivatives,(lo,hi),state)
        state=solution(hi)
        if n:
            points=lo+(hi-lo)*n[region-1] if region else np.array([lo,hi])
            q=np.array([pot(x) for x in points])
            samples.append((points,*solution(points),q))
    return state,samples

def design(u,eta,n):
    nominal=((np.tanh(u)+np.sqrt(3)*np.tan(np.sqrt(3)*u))/2)**2
    def aim(J):
        (r,rp,a,ap,_,_),_=mother(u,eta,J,0)
        return ap/a-rp/r+2*np.sqrt(J)
    J=brentq(aim,.25*nominal,3.5*nominal,xtol=2e-13)
    (r,rp,a,ap,_,_),pieces=mother(u,eta,J,n)
    x=-rp/(r*np.sqrt(J))
    if not -1<x<0:raise ValueError("ellipsoidal return")
    H=1/(np.sqrt(J)*(1-x*x));R=r/np.sqrt(1-x*x);c=BE+u+eta-H*x
    return dict(J=J,H=H,R=R,c=c,x=x,exitA=a,match=aim(J)),pieces

word=int(os.environ['ELLIPSE_FREE'])
u0,eta,k0=[(.42,.031,1.7406),(.42,.012,1.738),
    (.455,.023,1.74),(.375,.035,1.74),(.49,.027,1.78),(.355,.016,1.72)][word]
class Charts:
    def __init__(self,ns):
        self.ns=ns
        self.parts=[.5-.5*np.cos(np.arange(n+1)*np.pi/n) for n in ns]
        self.d,self.pieces=design(u0,eta,self.parts)
        self.B=[]
        for pp in self.pieces[1:]:
            t,r,rp,a,ap,h,hp,Q=pp
            self.B.append((t,r,rp,Q))
        self.B.append((self.parts[-1],None,None,None))
    def geom(self,k,direct=False):
        data=[]
        for i,(t,r,rp,Q) in enumerate(self.B):
            if i<3:
                sn=np.sqrt(1+(k*rp)**2);L=t[-1]-t[0]
                dat=(k*r/sn/L,-k*rp/sn,-Q*(k*r/sn)**2,1/(r*sn),r,t/k)
            else:
                H=self.d['H']/k;R=self.d['R'];xe=self.d['x']
                x=xe+t*(1-xe);v=1-x*x
                sn=np.sqrt(H*H*v+(R*x)**2)
                dat=(R*v/(sn*(1-xe)),R*x/sn,(R/sn)**2,H/(R*sn),R*np.sqrt(v),self.d['c']/k+H*x)
            data.append(np.column_stack(dat))
        if direct:return data
        return np.vstack([b[:-1] for b in data]+[data[-1][-1:]]).T[:5]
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
    def solve(self,v,W):
        for it in range(26):
            f,A=self.fun(v,W,True)
            norm=max(abs(f))
            if norm<5e-11:return v,it,norm,True
            delta=solve(A,-f,overwrite_a=True,check_finite=False)
            for j in range(12):
                vt=v+2.**-j*delta
                if abs(vt[-2])>1.45 or not .50<vt[-1]<2.7 or np.max(abs(vt))>20:continue
                p=self.full(vt,W)[:,:self.J+1]@self.C
                if p.min()<.06 or p.max()>11:continue
                loss=max(abs(self.fun(vt,W)))
                if loss<norm:
                    v=vt;break
            else:break
        return v,it,max(abs(self.fun(v,W))),False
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
    def linear(self,W,k):
        # Linearized BVP p=-W at the waist, y=0, y=-p at pole.
        B,c,l,_,_=charts.geom(k)
        L=len(B);D=self.D
        M=np.block([[B[:,None]*D-np.diag(2*c*l),-2*np.eye(L)],
                    [np.diag(-2*l),B[:,None]*D-np.diag(c*(1+l))]])
        M[L-1]=0;M[L-1,0]=1
        M[L+self.redundant]=0;M[L+self.redundant,L]=1
        M[-1]=0;M[-1,L-1]=M[-1,-1]=1
        rhs=np.zeros(2*L);rhs[L-1]=-W
        s=solve(M,rhs)
        a=np.zeros(self.free.shape);a[:,0]=1
        a[:,1]=s[:L];a[:,self.J+1]=s[L:]
        return self.vec(a,s[-1],k)
    def audit(self,v,W):
        global charts
        J=self.J;k=v[-1]
        U=self.full(v,W);waist=U[0,:J+1]
        fine=Charts([2*n+3 for n in charts.ns])
        gg=Grid(4,J,wide=4*J+4)
        t=self.k
        a=sum(waist/(1-t*t));b=sum(waist*(-1.)**np.arange(len(t))/(1-t*t))
        i=0;rows=[]
        for n,x,d in zip(charts.ns,fine.parts,fine.geom(k,True)):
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
        return dict(k=k,sg=v[-2],gap=abs(a-b),a=a,b=b,p4=waist[2],p6=waist[3],
            mean=waist[0]-1,E=R[:,0].max(),C=R[:,1].max(),pmin=R[:,2].min(), 
            pmax=R[:,3].max(),Dround=R[:,4].max(),Cround=R[:,5].max(),parts=rows)
records=[];states={}
for ns0,J in [([8,13,9,24],10),([11,17,12,32],17),([13,22,14,42],22)]:
    charts=Charts(ns0)
    g=Grid(sum(ns0),J);g.mesh()
    v=g.linear(.063,k0);old=None
    for iw,W in enumerate([.063,.098,.143,.195,.25,.305,.36,.415,.47,.525,.58,.635,.69,.745,.80,.855,.91,.965]):
        try:
            vt,it,err,ok=g.solve(v if old is None else v+(v-old)*min(1.3,(W-lastW)/(lastW-prevW)),W)
            rec=dict(ns=ns0,J=J,W=W,iw=iw,ok=ok,e=err,it=it,**g.audit(vt,W))
            states['p%d_%d'%(J,iw)]=vt
        except (ValueError,np.linalg.LinAlgError,ArithmeticError) as exc:
            ok=False;rec=dict(ns=ns0,J=J,W=W,iw=iw,ok=False,guard=str(exc))
        print('CAPNEXT',json.dumps(rec));records.append(rec)
        pathlib.Path('returns.json').write_text(json.dumps(records))
        if not ok:break
        prevW=lastW if iw else 0;lastW=W
        old=v if iw else None;v=vt
    np.savez_compressed('states.npz',**states)
for name in ['returns.json','states.npz']:
    raw=pathlib.Path(name).read_bytes()
    print('DIGEST',name,len(raw),hashlib.sha256(raw).hexdigest())
