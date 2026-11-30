"""Clock-fixed whole radial spectral fit, with cubic curvature controls and complete hard end jets."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import eigh
from scipy.optimize import linprog


class Radial:
    def __init__(self,s,length,knots,left,right,curvature):
        self.length=float(length);self.curvature=float(curvature)
        interior=np.asarray(knots,dtype=float)
        self.points=np.unique(np.r_[0.,interior,1.])
        self.x=np.r_[[0.]*3,self.points,[1.]*3]
        self.n=len(self.x)-4;self.B=BSpline(self.x,np.eye(self.n),3)
        self.at=self.B(np.asarray(s)/self.length)
        self.bounds=[(1.e-8,None)]*self.n+[(None,None)]*self.n
        greville=np.array([self.x[i+1:i+4].mean() for i in range(self.n)])
        for i in range(4):
            self.bounds[i]=(left,left);self.bounds[self.n+i]=(0.,0.)
            j=self.n-1-i;u=right+self.length*(1-greville[j])
            self.bounds[j]=(u,u);self.bounds[self.n+j]=(0.,0.)
        # Exact cubic Bernstein value controls, and the elevated affine second
        # derivative. These are affine in all control coefficients on every span.
        restrictions=[]
        for a,b in zip(self.points[:-1],self.points[1:],strict=True):
            f,h=self.B(a),self.B(b)
            u=np.array([f,f+(b-a)*self.B(a,1)/3,h-(b-a)*self.B(b,1)/3,h])
            d,e=self.B(a,2)/self.length**2,self.B(b,2)/self.length**2
            second=np.array([d,(2*d+e)/3,(d+2*e)/3,e])
            for sign in (-1,1):restrictions.extend(sign*second-self.curvature*u)
        self.linear=np.column_stack((np.array(restrictions),np.zeros((len(restrictions),self.n))))

    def tensors(self,q,m):
        D=self.at@q[:self.n];v=self.at@q[self.n:]
        G=np.empty((len(m),2,2))
        G[:,0,0]=m*m+v*v;G[:,0,1]=G[:,1,0]=v*D;G[:,1,1]=D*D
        return G


class Common:
    def __init__(self,profile,m,H):
        self.R=profile;self.m=np.asarray(m);self.H=np.asarray(H)
        n=self.H.shape[1]
        self.slot=np.arange(len(m)).repeat(n);self.flat=self.H.reshape(-1,2,2)
        val,frame=np.linalg.eigh(self.flat)
        if not np.isfinite(val).all() or val.min()<=0:raise ArithmeticError('singular true latitude tensor')
        self.sqrt=(frame*np.sqrt(val)[:,None,:])@frame.swapaxes(1,2)
        self.inv=(frame*(1/np.sqrt(val))[:,None,:])@frame.swapaxes(1,2)
        self.mm=self.m[self.slot]

    def pencils(self,q):
        n=self.R.n;U=(self.R.at@q[:n])[self.slot];V=(self.R.at@q[n:])[self.slot]
        P=np.zeros((len(U),2,2));P[:,0,0]=self.mm;P[:,1,0]=V;P[:,1,1]=U
        adj=np.zeros_like(P);adj[:,0,0]=U;adj[:,1,0]=-V;adj[:,1,1]=self.mm
        return P@self.inv,self.sqrt@adj,self.mm*U

    def row(self,mode,indices,u,v,eta):
        basis=self.R.at[self.slot[indices]];m=self.mm[indices]
        if mode==0:
            z=(self.inv[indices]@v[:,:,None])[:,:,0]
            ud=u[:,1]*z[:,1];vd=u[:,1]*z[:,0]
            rhs=1/np.sqrt(1-eta)-u[:,0]*m*z[:,0]
        else:
            z=(self.sqrt[indices]@u[:,:,None])[:,:,0]
            ud=z[:,0]*v[:,0]-np.sqrt(1+eta)*m;vd=-z[:,1]*v[:,0]
            rhs=-z[:,1]*v[:,1]*m
        return np.column_stack((ud[:,None]*basis,vd[:,None]*basis)),rhs

    def check(self,q):
        G=self.R.tensors(q,self.m)
        L=np.linalg.inv(np.linalg.cholesky(G))
        mat=L[:,None]@self.H@L[:,None].swapaxes(-1,-2)
        ev=np.linalg.eigvalsh(mat)
        i,j,k=np.unravel_index(np.argmax(abs(ev-1)),ev.shape)
        return dict(eta=float(abs(ev[i,j,k]-1)),s_index=int(i),angle_index=int(j),spectrum=ev[i,j].tolist(),
                    curvature_control_excess=float(np.max(self.R.linear@q)))

    def solve(self,eta,initial,max_iterations):
        q=initial.copy()
        if any((a is not None and x<a) or (b is not None and x>b) for x,(a,b) in zip(q,self.R.bounds,strict=True)):
            raise ValueError('initial profile violates its declared coefficient bounds')
        extra=[];right=[];history=[]
        for iteration in range(max_iterations):
            A,B,MU=self.pencils(q);choices=[]
            for mode,values in enumerate((A,B)):
                left,sval,rightT=np.linalg.svd(values)
                limit=1/np.sqrt(1-eta) if mode==0 else np.sqrt(1+eta)*MU
                excess=sval[:,0]-limit
                per=excess.reshape(self.H.shape[:2])
                ids=np.unique(np.r_[np.argsort(excess)[-40:],np.arange(len(per))*per.shape[1]+np.argmax(per,axis=1)])
                ids=ids[excess[ids]>-1.e-9]
                if len(ids):
                    a,b=self.row(mode,ids,left[ids,:,0],rightT[ids,0],eta)
                    extra.append(a);right.append(b)
                choices.append(float(np.max(excess)))
            curv=float(np.max(self.R.linear@q));history.append([*choices,curv])
            if max(choices)<2.e-8 and curv<2.e-8:return q,dict(feasible_sampled=True,history=history)
            # A single nonnegative feasibility slack for measured spectral rows;
            # the shape-independent whole radial curvature controls stay hard.
            e=np.vstack(extra) if extra else np.empty((0,len(q)))
            b=np.concatenate(right) if right else np.empty(0)
            con=np.vstack((np.column_stack((e,-np.ones(len(e)))),
                           np.column_stack((self.R.linear,np.zeros(len(self.R.linear))))))
            rhs=np.r_[b,np.zeros(len(self.R.linear))]
            res=linprog(np.r_[np.zeros(len(q)),1.],A_ub=con,b_ub=rhs,
                        bounds=self.R.bounds+[(0.,None)],method='highs')
            if not res.success or res.fun>1.e-7:
                return None,dict(feasible_sampled=False,history=history,status=res.message,
                                 relaxation_slack=float(res.fun) if res.success else None)
            q=res.x[:-1]
        return None,dict(feasible_sampled=False,history=history,status='cut limit')


def test_family(radial,m,donors,holdout,initial):
    train=Common(radial,m,donors);ind=Common(radial,m,holdout)
    warm=initial.copy();upper=.9999;lower=0.;best=None;history=[]
    for j in range(14):
        eta=upper if j==0 else (upper+lower)/2
        q,report=train.solve(eta,warm,25)
        if q is None:lower=eta
        else:
            warm=q;best=q;upper=eta
        history.append(dict(target=eta,result=report))
        if j==0 and q is None:break
    return best,dict(fitted=best is not None,observed_bracket=[lower,upper],history=history,
                     donor=train.check(best) if best is not None else None,
                     independent=ind.check(best) if best is not None else None,
                     floating_feasibility_only=True,exact_material_selected=False)
