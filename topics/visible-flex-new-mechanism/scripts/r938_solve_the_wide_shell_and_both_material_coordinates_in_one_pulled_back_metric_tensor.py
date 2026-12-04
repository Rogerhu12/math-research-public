"""Vary the single wide position and both material labels in the same pulled-back metric equations."""
from copy import copy
from fractions import Fraction
import numpy as np
from scipy.linalg import cho_factor, cho_solve
import r938_pull_the_physical_wide_cartesian_variations_back_to_the_actual_harmonic_latitudes as angular


def tensor(a,b):
    return np.stack((a[:,0]*b[:,0],(a[:,0]*b[:,1]+a[:,1]*b[:,0])/np.sqrt(2.),a[:,1]*b[:,1]),axis=1)


class PulledMetric:
    """Keep native spatial sites fixed while evaluating the target at the moving labels."""
    def __init__(self,Y,space,reg,c,metric,x,u):
        self.x,self.u=np.meshgrid(x,u,indexing='ij');self.shape=self.x.shape
        t,theta=reg.jets(self.x,self.u,c);P=Y.field(x,u)
        self.tx=t[0].ravel()/reg.L;tt=t[1:3].reshape(2,-1).T;vv=theta[1:3].reshape(2,-1).T
        A,Q,At,Qt=metric.read(self.tx);a=np.sqrt(A);q=np.sqrt(Q)
        J=np.stack((a[:,None]*tt,q[:,None]*vv),axis=1)
        self.G=np.swapaxes(J,1,2)@J
        C=np.linalg.inv(np.linalg.cholesky(self.G));self.C=C
        W=P[1:3].reshape(2,-1,3).transpose(1,0,2)
        T=C@W;B=C@np.swapaxes(J,1,2)
        self.spatial=C@(W@np.swapaxes(W,1,2)-self.G)@C.transpose(0,2,1)
        base=np.stack((self.spatial[:,0,0],np.sqrt(2.)*self.spatial[:,0,1],self.spatial[:,1,1]),axis=1)
        self.base=base;nr=len(self.tx)
        xx,uu=self.x.ravel(),self.u.ravel()
        RR=space.R(xx);Rt=space.R(xx,nu=1)/reg.L
        self.nx=len(space.terms);n=reg.n;self.n=n
        D=np.zeros((nr,3,self.nx+2*n))
        cross=np.cross(W[:,1],W[:,0]);area=np.linalg.norm(cross,axis=1);normal=cross/area[:,None]
        Aweight=np.repeat(np.diff(np.r_[0,(np.asarray(x)[1:]+np.asarray(x)[:-1])/2,1]),len(u))/len(u)
        notes,gw=np.polynomial.legendre.leggauss(36);ax=(notes+1)/2
        target=float(gw@np.sqrt(metric.A(ax)*metric.Q(ax))/2)
        self.area_mean=float(Aweight@area/target-1);self.area_slope=np.zeros(self.nx)
        for l,(d,k,j) in enumerate(space.terms):
            fun=np.sin if d==1 else np.cos
            v=np.stack((Rt[:,j]*fun(k*uu),RR[:,j]*k*fun(k*uu+np.pi/2)),axis=1)
            # d |Xu x Xt| for a unit variation in one fixed Cartesian component.
            ed=np.eye(3)[d]
            self.area_slope[l]=Aweight@(v[:,1]*np.sum(normal*np.cross(ed,W[:,0]),axis=1)+v[:,0]*np.sum(normal*np.cross(W[:,1],ed),axis=1))/target
            vel=(C@v[:,:,None])[:,:,0]
            D[:,:,l]=2*tensor(T[:,:,d],vel)
        def whiten(raw):return np.einsum('nij,njk->nik',C,raw,optimize=True)
        def product(w,V):
            return np.stack((2*w[:,0,None]*V[:,0],np.sqrt(2.)*(w[:,0,None]*V[:,1]+w[:,1,None]*V[:,0]),2*w[:,1,None]*V[:,1]),axis=1)
        radial=reg.linear(xx,uu);rot=reg.linear(xx,uu,True);dvalue=reg.L*radial[0]
        dT=np.stack(radial[1:3],axis=1)*reg.L
        dW1=whiten(a[:,None,None]*dT+(At/(2*a))[:,None,None]*tt[:,:,None]*dvalue[:,None,:])
        dW2=whiten((Qt/(2*q))[:,None,None]*vv[:,:,None]*dvalue[:,None,:])
        D[:,:,self.nx:self.nx+n]=-product(B[:,:,0],dW1)-product(B[:,:,1],dW2)
        D[:,:,self.nx+n:]=-product(B[:,:,1],whiten(q[:,None,None]*np.stack(rot[1:3],axis=1)))
        self.D=D
    def frozen_residual(self,Y,reg,c,metric):
        t,v=reg.jets(self.x,self.u,c);tt=t[1:3].reshape(2,-1).T;vv=v[1:3].reshape(2,-1).T
        A,Q,_,_=metric.read(t[0].ravel()/reg.L)
        J=np.stack((np.sqrt(A)[:,None]*tt,np.sqrt(Q)[:,None]*vv),axis=1)
        W=Y.field(self.x[:,0],self.u[0,:])[1:3].reshape(2,-1,3).transpose(1,0,2)
        M=self.C@(W@W.transpose(0,2,1)-J.transpose(0,2,1)@J)@self.C.transpose(0,2,1)
        return np.stack((M[:,0,0],np.sqrt(2.)*M[:,0,1],M[:,1,1]),axis=1)


def direction(Y,space,reg,labels,metric,spatial_systems,x,u,options):
    """Eliminate the two free label blocks in the regularized joint quadratic model."""
    G=PulledMetric(Y,space,reg,labels,metric,x,u);n=G.nx;m=2*G.n
    H=np.eye(n+m)*options['joint_ridge'];H[n:,n:]*=options['label_ridge_ratio']
    f=np.zeros(n+m);gr=G.base;sv=np.max(abs(np.linalg.eigvalsh(G.spatial)),axis=1)
    # Nonuniform native radial quadrature, with additional weight on actual worst stretches.
    edges=np.r_[0,(np.asarray(x)[1:]+np.asarray(x)[:-1])/2,1]
    area=np.repeat(np.diff(edges),len(u))*np.sqrt(np.linalg.det(G.G))
    wt=area*(1+options['tail_weight']*(sv/max(.01,float(max(sv))))**4);wt/=wt.sum()
    use=G.D.reshape(-1,n+m);w=np.repeat(wt,3)*options['joint_metric_weight']
    H+=use.T@(w[:,None]*use);f-=use.T@(w*gr.ravel())
    Aw=options['total_area_weight']/max(abs(G.area_mean),.035)**2
    H[:n,:n]+=Aw*np.outer(G.area_slope,G.area_slope);f[:n]-=Aw*G.area_mean*G.area_slope
    trust=[];counts=[]
    for J,r,k,T in spatial_systems:
        if J.shape[1]!=n:raise ValueError('Different Cartesian dictionary')
        if len(T):
            trust.append(T);H[:n,:n]+=options['trust_regularizer']*(T.T@T)/len(T)
        for key in (3,4,5,6,7,9,10,13,14):
            take=k==key
            if not np.any(take):continue
            scale=max(options['family_floors'][key],np.max(abs(r[take])))
            j=J[take]/scale;v=r[take]/scale
            weight=options['family_weights'][key]/len(v)
            H[:n,:n]+=weight*(j.T@j);f[:n]-=weight*(j.T@v)
        counts.append(np.bincount(k,minlength=len(options['family_weights'])).tolist())
    L=cho_factor(H[n:,n:],lower=True)
    H1=H[:n,:n]-H[:n,n:]@cho_solve(L,H[n:,:n])
    z=cho_solve(cho_factor((H1+H1.T)/2,lower=True),f[:n]-H[:n,n:]@cho_solve(L,f[n:]))
    v=cho_solve(L,f[n:]-H[n:,:n]@z)
    physical=max([0.,*[float(np.max(abs(T@z))) for T in trust]])
    # The exact whole-annulus weak norm of the increment also limits the label change.
    rad=reg.guard(v)['frobenius_squared_upper']
    ltrust=np.sqrt(float(Fraction(rad)))/options['label_increment_norm']
    alpha=1/max(1.,physical,ltrust);d=np.r_[z,v]*alpha
    # A simultaneous directional check uses exactly the same native points and the frozen normalization.
    h=options['difference_step']
    local=copy(space);local.X=Y
    hp=local.field(h*d[:n]);hm=local.field(-h*d[:n])
    fd=(G.frozen_residual(hp,reg,labels+h*d[n:],metric)-G.frozen_residual(hm,reg,labels-h*d[n:],metric))/(2*h)
    pred=np.einsum('nij,j->ni',G.D,d,optimize=True);gap=float(np.max(abs(fd-pred)))
    if gap>options['difference_tolerance']*(1+float(np.max(abs(pred)))):raise ArithmeticError('Native derivative mismatch '+str(gap))
    return d[:n],d[n:],dict(shape_variables=n,label_variables=m,native_sites=len(wt),
        max_relative_eigen_error=float(np.max(sv)),base_weighted_rms=float(np.sqrt(wt@(gr*gr).sum(axis=1))),
        joint_weighted_rms_prediction=float(np.sqrt(wt@((gr+pred)**2).sum(axis=1))),
        sampled_total_area_ratio_error=G.area_mean,projected_total_area_error=G.area_mean+G.area_slope@d[:n],shape_trust=physical,label_trust=ltrust,common_fraction=alpha,central_difference_gap=gap,geometry_rows=counts)
