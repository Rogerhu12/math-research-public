"""Any amplitude is admissible for a shear in e depending on height and on the independent horizontal coordinate n.X."""
import numpy as np
from scipy.interpolate import BSpline


def safe_ceiling(cap,smoothing):
    S,h,P,C,a=(cap[k] for k in ('S','h','pole','center','cut'))
    beta=(P-C)/(S*h)
    # In the original vertical direction, S*h*(1-cos(v)cos(w/h))
    # is at most S*(1-cos(a))/h, since 1-cos(w/h) <= (1-cos w)/h^2.
    return P[2]-S*(1-np.cos(a))/h-S*a*np.sqrt(np.dot(beta[:2],beta[:2])+smoothing**2)-.016


class Shear:
    def __init__(self,theta,cap,op):
        self.e=np.asarray([np.cos(theta),np.sin(theta),0.]);self.n=np.asarray([-np.sin(theta),np.cos(theta),0.])
        self.low=op['lower'];self.high=safe_ceiling(cap,op['smoothing'])
        if self.high-self.low<.3:raise ValueError('No free open height band')
        knots=np.asarray(op['knots']);deg=5
        full=np.r_[np.repeat(knots[0],deg),knots,np.repeat(knots[-1],deg)]
        n=len(full)-deg-1
        self.rad=BSpline(full,np.eye(n),deg,extrapolate=False);self.nrad=n-6
        self.modes=op['modes'];self.freq=op['frequency']
        self.size=self.nrad*(2*self.modes+1)+1

    def table(self,X,order=2):
        scale=self.high-self.low;v=np.clip((X[:,2]-self.low)/scale,0.,1.)
        active=((X[:,2]>self.low)&(X[:,2]<self.high)).astype(float)
        s=X@self.n
        B=[];J=[]
        for d in range(order+1):
            B.append(self.rad(v,nu=d)[:,3:-3]*active[:,None]/scale**d)
            col=[np.ones(len(X)) if d==0 else np.zeros(len(X))]
            for m in range(1,self.modes+1):
                k=self.freq*m
                col.extend((np.cos(k*s+d*np.pi/2)*k**d,np.sin(k*s+d*np.pi/2)*k**d))
            J.append(np.stack(col,axis=1))
        q=v**3*(10+v*(-15+6*v))
        qz=30*v**2*(1-v)**2*active/scale
        qzz=60*v*(1-v)*(1-2*v)*active/scale**2
        zero=np.zeros(len(X));values=[]
        for i,j,l in [(0,0,q),(1,0,qz),(0,1,zero),(2,0,qzz),(1,1,zero),(0,2,zero)]:
            if i+j<=order:values.append(np.column_stack(((B[i][:,:,None]*J[j][:,None,:]).reshape(len(X),-1),l)))
        return values

    def columns(self,F,order=1):
        vals=self.table(F['X'],order)
        T=F['T'];a=T[:,:,2];b=T@self.n
        first=a[:,:,None]*vals[1][:,None,:]+b[:,:,None]*vals[2][:,None,:]
        return vals,first

    def eval(self,F,c):
        n=len(F['X']);Y={k:[] for k in ('X','T','N','G','K','II')}
        if 'acc' in F:Y['acc']=[]
        for start in range(0,n,800):
            s=slice(start,start+800)
            X,T,N,II=(F[k][s] for k in ('X','T','N','II'))
            f,gz,gs,vzz,vzs,vss=[x@c for x in self.table(X)]
            z=T[:,:,2];u=T@self.n
            dt=gz[:,None]*z+gs[:,None]*u
            dd=(vzz[:,None,None]*z[:,:,None]*z[:,None,:]+vss[:,None,None]*u[:,:,None]*u[:,None,:]
                +vzs[:,None,None]*(z[:,:,None]*u[:,None,:]+u[:,:,None]*z[:,None,:]))
            grad=gs[:,None]*self.n;grad[:,2]+=gz
            nlog=N-(N@self.e)[:,None]*grad;den=np.linalg.norm(nlog,axis=1)
            t=T+dt[:,:,None]*self.e
            form=(II-(N@self.e)[:,None,None]*dd)/den[:,None,None]
            G=t@t.transpose(0,2,1);inv=np.linalg.inv(np.linalg.cholesky(G))
            fields=dict(X=X+f[:,None]*self.e,T=t,N=nlog/den[:,None],G=G,II=form,K=np.linalg.eigvalsh(inv@form@inv.transpose(0,2,1)))
            if 'acc' in F:
                acc=F['acc'][s];fields['acc']=acc+(dd+np.einsum('nijd,nd->nij',acc,grad))[:,:,:,None]*self.e
            for k,val in fields.items():Y[k].append(val)
        return {k:np.concatenate(v,axis=0) for k,v in Y.items()}

    def stress(self,F,S):
        ans=np.zeros(self.size)
        for i in range(0,len(F['X']),900):
            idx=slice(i,i+900);ff={k:F[k][idx] for k in ('X','T')};_,delta=self.columns(ff)
            ans+=np.einsum('nk,nkm->m',S[idx]@self.e,delta)
        return ans

    def bend(self,F,ids,V,K):
        idx=np.array(ids);ff={k:F[k][idx] for k in ('X','T')}
        vs,D=self.columns(ff,2);T=ff['T'];N=F['N'][idx];bend=F['II'][idx]
        g=np.linalg.inv(T@T.transpose(0,2,1))
        # Tangential Christoffel terms cancel on pulling back the ambient Hessian.
        z=np.einsum('ni,ni->n',V,T[:,:,2]);s=np.einsum('ni,ni->n',V,T@self.n);tau=np.einsum('ni,nik->nk',V,T)
        h=z[:,None]**2*vs[3]+2*(z*s)[:,None]*vs[4]+s[:,None]**2*vs[5]
        gradN=vs[1]*N[:,2,None]+vs[2]*(N@self.n)[:,None];normal=(N@self.e)[:,None]
        k=K[:,None]
        return normal*(k*gradN-h)-2*k*(tau@self.e)[:,None]*np.einsum('ni,nim->nm',V,D)

def compose(F,actions):
    for shear,coeff in actions:F=shear.eval(F,coeff)
    return F
