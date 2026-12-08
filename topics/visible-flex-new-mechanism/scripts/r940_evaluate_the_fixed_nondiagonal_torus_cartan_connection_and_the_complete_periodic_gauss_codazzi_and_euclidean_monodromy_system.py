"""Fixed-g Gauss--Codazzi equations, two Euclidean periods, and the periodic world-gradient projector."""
import numpy as np
from scipy import sparse
from scipy.linalg import expm,expm_frechet
from scipy.sparse.linalg import lsmr
from scipy.spatial.transform import Rotation
from scipy.signal import resample
import r940_price_closed_representatives_and_dual_period_calibrations_on_the_actual_prescribed_area_torus_before_a_common_metric_continuation as target

def fields(metric,p):
    p=p%1;x,y=metric.freq;u=np.exp(2j*np.pi*p[:,:1]*x);v=np.exp(2j*np.pi*p[:,1:]*y)
    k=[];B=[]
    for j,n in enumerate(metric.u.shape):
        t=p[:,j]*n;i=np.floor(t).astype(int)[:,None]+np.arange(-2,4);k.append(i%n)
        B.append([np.nan_to_num(target.SPL(t[:,None]-i+3,nu=a),nan=0.)*n**a for a in range(3)])
    S=metric.u[k[0][:,:,None],k[1][:,None,:]];ans=[]
    for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
        vv=np.einsum('pl,pld->pd',v*(2j*np.pi*y)**b,np.tensordot(u*(2j*np.pi*x)**a,metric.a,axes=(1,0)),optimize=True).real
        f=np.einsum('pi,pij,pj->p',B[0][a],S,B[1][b],optimize=True)
        ans.append(np.column_stack([vv,f]))
    return np.stack(ans)

def mul(x,y):
    z=[x[0]*y[0],x[0]*y[1]+x[1]*y[0],x[0]*y[2]+x[2]*y[0]]
    for k,(a,b) in enumerate(((1,1),(1,2),(2,2)),3):z.append(x[k]*y[0]+x[a]*y[b]+x[b]*y[a]+x[0]*y[k])
    return np.stack(z)

def exp(a):
    z=a.copy();z[0]=1
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):z[k]+=a[i]*a[j]
    return np.exp(a[0])*z

def cartan(metric,p):
    Z=fields(metric,p);x,b,z,h=Z.transpose(2,0,1);scale=np.sqrt(metric.c)
    A=scale*exp(x+h);B=scale*mul(b,exp(h));C=scale*exp(z+h)
    ws=(B[1]-A[2])/C[0];wu=(C[1]+B[0]*ws)/A[0]
    wss=(B[3]-A[4]-C[1]*ws)/C[0];wsu=(B[4]-A[5]-C[2]*ws)/C[0]
    wus=(C[3]+B[1]*ws+B[0]*wss-A[1]*wu)/A[0];K=(wsu-wus)/(A[0]*C[0])
    return np.stack([A[0],B[0],C[0],ws,wu,K])

def periodic_diff(n):
    k=2j*np.pi*np.fft.fftfreq(n)*n;return np.real(np.fft.ifft(k[:,None]*np.fft.fft(np.eye(n),axis=0),axis=0))

def grid(n,m):
    p=np.stack(np.meshgrid(np.arange(n)/n,np.arange(m)/m,indexing='ij'),axis=-1)
    return p.reshape(-1,2)

def skew(x):
    a,b,c=x;return np.array([[0.,-c,b],[c,0.,-a],[-b,a,0.]])

def group(g,h,axis,ds,fder):
    A,B,C,ws,wu,K=g;a,b,c=h
    if axis==0:v=np.array([b*A,-a*A,ws]);q=np.array([A,0,0]);dv=np.array([[0,-A,0],[A,0,0],[0,0,0]])
    else:v=np.array([b*B+c*C,-a*B-b*C,wu]);q=np.array([B,C,0]);dv=np.array([[0,-B,0],[B,-C,0],[C,0,0]])
    Z=np.zeros((4,4));Z[:3,:3]=skew(v);Z[:3,3]=q;E=expm(ds*Z)
    if not fder:return E,None
    deriv=[]
    for v in dv:
        D=np.zeros((4,4));D[:3,:3]=skew(v);deriv.append(expm_frechet(ds*Z,ds*D,compute_expm=False))
    return E,np.stack(deriv)

class System:
    def __init__(self,metric,n,m):
        self.n=n;self.m=m;self.N=n*m;self.p=grid(n,m);self.geom=cartan(metric,self.p);A,B,C,s,u,self.K=self.geom
        self.d=[sparse.kron(periodic_diff(n),sparse.eye(m),format='csr'),sparse.kron(sparse.eye(n),periodic_diff(m),format='csr')]
        d,e=self.d;D=sparse.diags;O=sparse.csr_matrix((self.N,self.N))
        scale=D(1/(A*C));L=(d@D(B)-e@D(A));H=d@D(C);h=D(s*B-u*A);q=D(s*C)
        self.cod=sparse.block_diag([scale,scale])@sparse.bmat([[L,H-h,-q],[h,L+q,H]],format='csr')
        self.cyc=[]
        for axis,nn in enumerate((n,m)):
            ix=(np.arange(nn)*m if axis==0 else np.arange(nn));fix=np.zeros((nn,2));fix[:,axis]=(np.arange(nn)+.5)/nn
            self.cyc.append((ix,cartan(metric,fix).T,axis,1/nn))
    def periods(self,s,diff=False):
        s=s.reshape(3,-1).T;vals=[];J=[]
        for ix,gs,axis,ds in self.cyc:
            nxt=np.roll(ix,-1);sides=(s[ix]+s[nxt])/2;pre=[np.eye(4)];M=[];D=[]
            for g,h in zip(gs,sides):
                z,j=group(g,h,axis,ds,diff);M.append(z);D.append(j);pre.append(pre[-1]@z)
            L=pre[-1]-np.eye(4);L[:3,3]/=3;vals.extend(L[:3].ravel())
            if not diff:continue
            suf=np.eye(4);JJ=np.zeros((12,3,self.N))
            for j in range(len(M)-1,-1,-1):
                z=pre[j]@D[j]@suf;z[:,:3,3]/=3;v=z[:,:3,:].reshape(3,12).T*.5
                for i in [ix[j],nxt[j]]:JJ[:,:,i]+=v
                suf=M[j]@suf
            J.extend(JJ.reshape(12,-1))
        return np.array(vals),np.array(J) if diff else None
    def residual(self,x,start,diff=True):
        a,b,c=x.reshape(3,-1);g=a*c-b*b-self.K;cod=self.cod@x;vp,Jp=self.periods(x,diff)
        S=np.stack([a,b,b,c],axis=-1).reshape(-1,2,2);v,U=np.linalg.eigh(S);ex=np.maximum(abs(v)-1/.94906,0);N=self.N
        gain=1.5e-2;pen=5.;wt=np.sqrt(N)*.55
        y=np.r_[cod,g*2.,wt*vp,pen*ex.ravel(),gain*(x-start)]
        stats=[float(np.sqrt(np.mean(cod**2))),float(abs(cod).max()),float(np.sqrt(np.mean(g**2))),float(abs(g).max()),
               float(np.linalg.norm(vp[:12])),float(np.linalg.norm(vp[12:])),float(abs(v).max())]
        if not diff:return y,None,stats
        dg=sparse.hstack([sparse.diags(c),sparse.diags(-2*b),sparse.diags(a)],format='csr')
        ds=np.stack([U[:,0]**2,2*U[:,0]*U[:,1],U[:,1]**2],axis=-1)*np.where(ex>0,np.sign(v),0)[:,:,None]
        ids=np.arange(2*N);rows=np.repeat(ids,3);cols=(np.tile(np.arange(N)[:,None],(1,2)).reshape(-1,1)+N*np.arange(3)).ravel()
        D=sparse.csr_matrix((ds.ravel(),(rows,cols)),shape=(2*N,3*N))
        J=sparse.vstack([self.cod,2*dg,wt*sparse.csr_matrix(Jp),pen*D,gain*sparse.eye(3*N)],format='csr')
        return y,J,stats
    def optimize(self,start,steps):
        x=start.copy();log=[]
        for it in range(steps):
            y,J,stat=self.residual(x,start,True);grad=J.T@y;norms=np.sqrt(np.asarray(J.power(2).sum(axis=0)).ravel()+.02)
            z=lsmr(J@sparse.diags(1/norms),-y,damp=.012,atol=3e-6,btol=3e-6,maxiter=230)
            d=z[0]/norms;d*=min(1.,.13/(np.max(abs(d))+1e-16));old=float(y@y);ok=0.
            for a in (1.,.5,.25,.125,.0625):
                new=x+a*d;res,unused,data=self.residual(new,start,False)
                if res@res<old-1.e-9:
                    x=new;ok=a;break
            log.append([it,old,stat,int(z[2]),float(ok)])
            if not ok:break
        return x,log

def ffder(X,a,b):
    n,m=X.shape[:2];k=(2j*np.pi*np.fft.fftfreq(n)*n)[:,None]**a*(2j*np.pi*np.fft.fftfreq(m)*m)[None,:]**b
    return np.fft.ifftn(np.fft.fftn(X,axes=(0,1))*k[(...,)+(None,)*(X.ndim-2)],axes=(0,1)).real

def integ(p,q,n,m,damp,lowpass=False):
    p=p.reshape(n,m,-1);q=q.reshape(n,m,-1);P=np.fft.fftn(p,axes=(0,1));Q=np.fft.fftn(q,axes=(0,1))
    x=(2*np.pi*np.fft.fftfreq(n)*n)[:,None];y=(2*np.pi*np.fft.fftfreq(m)*m)[None,:];d=x*x*damp[0]+y*y*damp[1];d[0,0]=1.
    z=(-1j*x[:,:,None]*P*damp[0]-1j*y[:,:,None]*Q*damp[1])/d[:,:,None];z[0,0]=0
    if lowpass:z*=np.exp(-.45*((2*x/(np.pi*n))**4+(2*y/(np.pi*m))**4))[:,:,None]
    return np.fft.ifftn(z,axes=(0,1)).real

def rotate_frame(W,S,sys):
    n,m=sys.n,sys.m;A,B,C,ws,wu,K=sys.geom;a,b,c=S.reshape(3,-1)
    t=W[:,1:3];N=np.cross(t[:,0],t[:,1]);N/=np.linalg.norm(N,axis=1)[:,None];E=t[:,0]/np.linalg.norm(t[:,0],axis=1)[:,None]
    R=np.stack([E,np.cross(N,E),N],axis=-1).reshape(n,m,3,3);eye=R.copy()
    desired=[np.stack([b*A,-a*A,ws],axis=1),np.stack([b*B+c*C,-a*B-b*C,wu],axis=1)]
    wt=1/np.mean(A*A),1/np.mean(B*B+C*C)
    def defect(R):
        v=[]
        for j in range(2):
            H=R.swapaxes(-1,-2)@ffder(R,1-j,j);H=(H-H.swapaxes(-1,-2))/2
            om=np.stack([H[:,:,2,1],H[:,:,0,2],H[:,:,1,0]],axis=-1).reshape(-1,3)
            v.append(np.einsum('pij,pj->pi',R.reshape(-1,3,3),desired[j]-om))
        return sum(np.mean(np.sum(y*y,axis=1))*w for y,w in zip(v,wt)),v
    initial=defect(R)[0];updates=[]
    for it in range(6):
        loss,err=defect(R);om=integ(*err,n,m,wt).reshape(-1,3);mx=np.linalg.norm(om,axis=1).max();om*=min(1.,.2/(1e-14+mx))
        for f in (1.,.5,.25,.125):
            Q=Rotation.from_rotvec(f*om).as_matrix().reshape(R.shape)@R
            if defect(Q)[0]<loss*(1-2e-7):
                R=Q;updates.append(f);break
        else:break
    F=R.reshape(-1,3,3)
    Ts=A[:,None]*F[:,:,0];Tu=B[:,None]*F[:,:,0]+C[:,None]*F[:,:,1]
    Z=integ(Ts-t[:,0],Tu-t[:,1],n,m,wt,True)
    return Z,[initial,defect(R)[0],updates,float(np.max(np.linalg.norm(Z,axis=-1)))]
