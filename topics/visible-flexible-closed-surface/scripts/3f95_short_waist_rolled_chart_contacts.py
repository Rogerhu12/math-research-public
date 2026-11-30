"""Rayleigh separation on exact nonlinear marked Gram tensors of the two equatorial charts."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import linprog

class Green:
    def __init__(self,chart):
        x,w=np.polynomial.legendre.leggauss(6)
        t=((np.arange(chart.n)[:,None]+(1+x)*.5)/chart.n).ravel()
        w=np.tile(w/(2*chart.n),chart.n)
        d=[chart.bs(t,k)[:,3:-3]/(1-chart.cut)**k for k in range(3)]
        a,b,c=[v.T@(w[:,None]*v) for v in d]
        length=.065
        self.rows=[]
        for k in np.r_[0,chart.k,chart.k]:
            z=1+(length*k)**2
            self.rows.append(cho_factor(z*z*a+2*z*length**2*b+length**4*c,lower=True))
    def inverse(self,x):
        ans=np.empty_like(x)
        for n,ch in enumerate(self.rows):
            block=x[:,:,:,n,:]
            order=block.transpose(2,0,1,3)
            ans[:,:,:,n,:]=cho_solve(ch,order.reshape(order.shape[0],-1)).reshape(order.shape).transpose(1,2,0,3)
        return ans

def collect(chart,meshes,parent,trial,limit):
    rows=[];b=[]
    for grid in meshes:
        for j,B in enumerate(grid.blocks):
            residual,cov=B.state(parent[j],True);new=B.state(trial[j])
            e,f,g=new.transpose(2,0,1)
            for sign in (1,-1):
                val=.5*(sign*(e+g)+np.hypot(e-g,np.sqrt(2)*f))
                theta=.5*np.arctan2(sign*np.sqrt(2)*f,sign*(e-g))
                used=set();count=0
                for index in np.argsort(val.ravel())[::-1]:
                    i,k=np.unravel_index(index,val.shape)
                    key=int(B.t[i]*20),int((B.u[k]%(2*np.pi))*48/(2*np.pi))
                    if key in used:continue
                    used.add(key)
                    p,q=np.cos(theta[i,k]),np.sin(theta[i,k])
                    ray=sign*np.array([p*p,np.sqrt(2)*p*q,q*q])
                    price=ray@cov[i,k].reshape(3,6);price=price.reshape(3,2)
                    J=np.zeros(chart.shape)
                    for weight,R,A in zip(price,(B.r[0],B.r[1],B.r[0]),(B.a[0],B.a[0],B.a[1])):
                        J[j]+=R[i,:,None,None]*A[k,None,:,None]*weight[None,None,:]
                    rows.append(J);b.append(ray@residual[i,k]);count+=1
                    if count==limit:break
    return rows,b

def propose(chart,green,meshes,c,steps=4):
    evaluate=lambda field:[m.error(field) for m in meshes]
    prev=evaluate(c);peak=max(prev);rows,b=collect(chart,meshes,c,c,3);best=None
    for exchange in range(steps):
        J=np.stack(rows);Z=green.inverse(J).reshape(len(J),-1);K=J.reshape(len(J),-1)@Z.T
        norms=np.sqrt(np.maximum(1e-20,K.diagonal()))
        scale=(peak/np.median(norms))/norms
        H=K*scale;f=np.r_[np.full(2*len(J),1e-5),1.]
        Amat=np.vstack([np.column_stack((H,-H,-np.ones(len(J))))/peak,np.r_[np.ones(2*len(J)),0.]])
        miss=None
        for trust in (3.,12.):
            sol=linprog(f,A_ub=Amat,b_ub=np.r_[-np.asarray(b)/peak,trust],bounds=(0,None),method='highs')
            if not sol.success:continue
            delta=(((sol.x[:len(J)]-sol.x[len(J):-1])*scale)@Z).reshape(c.shape)
            for a in (1.,.65,.4,.2,.08,.035,.01):
                y=c+a*delta;norm=chart.derivative_bound(y)
                if norm>=.8:continue
                score=evaluate(y);top=max(score)
                if a==1 and (miss is None or top<miss[0]):miss=top,y
                if all(x<z for x,z in zip(score,prev)) and (best is None or top<best[0]):
                    best=top,y,score,dict(alpha=a,trust=trust,exchange=exchange,derivative_bound=norm)
        if miss is not None and exchange+1<steps:
            add,jb=collect(chart,meshes,c,miss[1],2);rows+=add;b+=jb
    return best
