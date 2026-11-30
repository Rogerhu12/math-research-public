"""Genuine clamped periodic changes of both material coordinates on the single fixed R935 reference."""
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import lsmr
from r885_complete_named_scientific_operands import sha,raw,aid
from r925_complete_time_flow_and_actual_metric_at_fixed_labels import push
from r935_whole_core_sparse_cartesian_spline_differential import scaled
from r935_full_log_metric_and_ordered_contact_spline_derivatives import quality,better
from r935_true_point_polar_correction_and_full_step_gram_bounds import Grid


def bounds(basis,co):
    ny,n=basis.radial_count,basis.count;v=np.asarray(co).reshape(ny,n,2)
    full=np.pad(v,((3,3),(0,0),(0,0)),mode='constant')
    t=basis.radial.t;span=t[4:4+len(full)-1]-t[1:len(full)]
    if np.any(span<=0):raise ArithmeticError('invalid derivative control interval')
    a=3*np.diff(full[:,:,0],axis=0)/span[:,None]
    b=(np.roll(full[:,:,1],-1,axis=1)-full[:,:,1])*n/(2*np.pi)
    return float(np.min(a)),float(np.min(b))


def terms(basis,co,y,p):
    v=basis.matrices(y,p)
    return [np.asarray(a@co,float) for a in v]


class Registered:
    def __init__(self,parent,basis,co):
        self.parent=parent;self.base=parent.base;self.book=parent.book;self.basis=basis;self.co=np.asarray(co,float)
        if self.co.shape!=(basis.size,2) or not np.isfinite(self.co).all():raise ValueError('incomplete radial and angular coordinates')
        l,r=bounds(basis,self.co);self.floors=[1+l,1+r]
        if min(self.floors)<.200001:raise ValueError('orientation guard on the whole triangular chart')
        self._tag=['two clamped periodic positive splines on the fixed whole material',parent.tag(),basis.name,aid(self.co)]
    def tag(self):return self._tag
    def original(self,*args):return self.parent.original(*args)
    def added_displacement(self):return self.parent.added_displacement()

    def coordinates(self,y,p):
        y=np.ravel(y);p=np.ravel(p);u,uy,up,uyy,uyp,upp=terms(self.basis,self.co[:,0],y,p)
        Y=y+u;Yy=1+uy;Yp=up
        if np.any((Y<0)|(Y>1)) or not np.isfinite(Y).all():raise ArithmeticError('off-material radial image')
        v,vy,vp,vyy,vyp,vpp=terms(self.basis,self.co[:,1],Y,p)
        P=p+v;Py=vy*Yy;Pp=1.+vp+vy*Yp
        Pyy=vyy*Yy**2+vy*uyy
        Pyp=(vyy*Yp+vyp)*Yy+vy*uyp
        Ppp=vyy*Yp**2+2*vyp*Yp+vpp+vy*upp
        J=np.stack((Yy,Yp,Py,Pp),axis=1).reshape(-1,2,2)
        H=np.stack((uyy,uyp,uyp,upp,Pyy,Pyp,Pyp,Ppp),axis=1).reshape(-1,2,2,2)
        if not np.isfinite(J).all() or not np.isfinite(H).all() or np.min(np.linalg.det(J))<=0:
            raise ArithmeticError('nonpositive or invalid evaluated material chart')
        return Y,P,J,H

    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def read():
            Y,P,J,H=self.coordinates(y,p+beta)
            surf=self.parent.orbit(Y,P,0.)['six'].reshape(-1,6,3)
            return dict(six=push(surf,J,H,beta).reshape(y.shape+(6,3)))
        return self.book.unit('full positive radial and angular chart with both complete hard jets',
                              [self.tag(),aid(y),aid(p),float(beta)],read)


def log_rows(d):
    B=d.grid.B;C=B@B.swapaxes(1,2);la,E=np.linalg.eigh(C);a,b=la.T
    if a.min()<=0.:raise ArithmeticError('nonpositive material spectrum')
    Q=E.swapaxes(1,2)@np.linalg.inv(d.grid.L);T=d.six[:,1:3];D=Q@T
    t0,t1=D[:,0],D[:,1];z=np.log(la)
    mag=abs(z).max(axis=1)
    w=(d.grid.radial_weights[:,None]*d.grid.angular_weights[None,:]).ravel()
    w=np.sqrt(np.maximum(w*len(w),1.e-6))*(1.+3.*(mag/max(mag.max(),1.e-9))**2)
    gap=(b-a)/a;frac=np.sqrt(2.)*np.divide(np.log1p(gap),gap,out=np.ones_like(gap),where=gap!=0.)/a
    h,hy,hp=d.h[:3];D0=scaled(hy,Q[:,0,0])+scaled(hp,Q[:,0,1]);D1=scaled(hy,Q[:,1,0])+scaled(hp,Q[:,1,1])
    jets=[d.six[:,[3,4]],d.six[:,[4,5]]];by=[]
    dot=lambda x,y:np.einsum('ij,ij->i',x,y)
    for k,H in enumerate(jets):
        Z=Q@H;K0,K1=Z[:,0],Z[:,1];A=T[:,k]
        diag0=scaled(h,2*w/a*dot(t0,K0))+scaled(D0,2*w/a*dot(t0,A))
        off=scaled(h,w*frac*(dot(t1,K0)+dot(t0,K1)))+scaled(D0,w*frac*dot(t1,A))+scaled(D1,w*frac*dot(t0,A))
        diag1=scaled(h,2*w/b*dot(t1,K1))+scaled(D1,2*w/b*dot(t1,A))
        by.append(sp.vstack((diag0,off,diag1),format='csr'))
    return sp.hstack(by,format='csr'),np.r_[w*z[:,0],np.zeros(len(z)),w*z[:,1]]


def material_step(S,D,basis,nets,ph,lev,before,lb):
    systems=[log_rows(d) for d in D];A=sp.vstack([m for m,r in systems],format='csr')
    residual=np.concatenate([r for m,r in systems])
    # A material registration leaves the surface image unchanged. Penalize its
    # coordinate curvature at the local knot scale; an artificial 1/h² cost on
    # a 2.5e-5 material interval would suppress exactly the observed radial mode.
    smooth=[]
    for d in D:
        y=d.grid.y;k=np.clip(np.searchsorted(basis.breaks,y,side='right')-1,0,len(basis.breaks)-2)
        h=np.diff(basis.breaks)[k];a=2*np.pi/basis.count
        smooth.extend((scaled(d.h[3],h*h),scaled(d.h[4],np.sqrt(2.)*h*a),d.h[5]*a*a))
    bend=sp.vstack(smooth,format='csr')
    bend=sp.block_diag((bend,bend),format='csr')
    attempts=[]
    for pen in lev['chart_bending']:
        J=sp.vstack((A,pen*bend),format='csr')
        inverse=1./np.maximum(np.sqrt(np.asarray(J.multiply(J).sum(axis=0)).ravel()),lev['column_floor'])
        sol=lsmr(J.multiply(inverse).tocsr(),-np.r_[residual,np.zeros(bend.shape[0])],damp=lev['ridge'],
                 atol=lev['linear_tol'],btol=lev['linear_tol'],maxiter=lev['lsmr_steps'])
        q=(inverse*sol[0]).reshape(2,basis.size).T
        if not np.isfinite(q).all():raise ArithmeticError('nonfinite two-coordinate proposal')
        l,r=bounds(basis,q)
        scale=min(1.,.77/max(1.e-12,-l,-r),.065/max(abs(q[:,0]).max(),1.e-12),.30/max(abs(q[:,1]).max(),1.e-12))
        for f in (1.,.375,.125,.03125):
            co=scale*f*q;T=Registered(S,basis,co);G=[Grid(T,n,ph) for n in nets];ordinary=[g.report() for g in G];logs=quality(G)
            rec=dict(penalty=pen,scale=scale,fraction=f,min_Dy_and_Dp=T.floors,Gram=ordinary,log_metric=logs,
                     linear_residual=float(sol[3]),within_metric_acceptance=better(ordinary,logs,before,lb))
            attempts.append((max(z['objective'] for z in logs),T,rec,co))
    return sorted(attempts,key=lambda v:v[0])


def check_chart(S,grids,diffs,basis,seed,eps):
    rng=np.random.default_rng(seed);v=rng.normal(size=(basis.size,2));v/=np.linalg.norm(v)
    results=[]
    for g,df in zip(grids,diffs,strict=True):
        C=g.B@g.B.swapaxes(1,2);l,E=np.linalg.eigh(C);m=abs(np.log(l)).max(axis=1)
        w=(g.radial_weights[:,None]*g.angular_weights[None,:]).ravel()
        w=np.sqrt(np.maximum(w*len(w),1.e-6))*(1.+3.*(m/max(m.max(),1.e-9))**2)
        data=[]
        for sign in (1,-1):
            T=Registered(S,basis,sign*eps*v);G=Grid(T,g.observer,g.phases)
            lam,U=np.linalg.eigh(G.B@G.B.swapaxes(1,2))
            Q=E.swapaxes(1,2)@U;z=(Q*np.log(lam)[:,None,:])@Q.swapaxes(1,2)
            data.append(np.r_[w*z[:,0,0],np.sqrt(2.)*w*z[:,0,1],w*z[:,1,1]])
        obs=(data[0]-data[1])/(2*eps);A,_=log_rows(df)
        results.append(float(np.linalg.norm(obs-A@v.T.ravel())/max(1.,np.linalg.norm(obs))))
    return results
