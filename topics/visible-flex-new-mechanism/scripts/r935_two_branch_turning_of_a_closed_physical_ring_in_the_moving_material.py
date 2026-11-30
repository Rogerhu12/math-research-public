"""Whole raw-ring geodesic turning and the two inverse slopes of the actual fixed shoulder."""
import numpy as np
from scipy import sparse as sp
from scipy.optimize import linprog

from r935_actual_broad_shoulder_and_shared_closed_material import A,B,CENTRAL,WAIST,Z0,step1
from r935_two_material_coordinates_on_the_actual_broad_shoulder_height import height,Chart,radial_rate_controls
from r935_weak_gauss_measures_on_the_actual_two_coordinate_physical_shell import target
from r935_whole_core_sparse_cartesian_spline_differential import scaled,component_columns


def desired_cosine(F,y,s):
    t=np.clip((s-Z0)/F.dz,0.,1.)
    v=step1(t);a=np.hypot(1.,CENTRAL*v/F.dz)
    c=(F.r1-WAIST)/F.dz*v/a
    turn=(y>=A)&(y<B);x=(B-y[turn])/(B-A)
    if np.any(turn):
        h=F.turn(x,1)
        c[turn]=-h[:,0]/np.linalg.norm(h,axis=1)
    c[y>=B]=-1.
    return c


class RingTurning:
    def __init__(self,d):
        g=d.d.grid
        self.nr,self.np=g.shape
        self.y=g.y.reshape(g.shape)[:,0]
        weights=np.asarray(g.angular_weights,float)
        if np.any(weights<=0.) or not np.isfinite(weights).all():raise ValueError('invalid angular quadrature')
        self.int=sp.kron(sp.eye(self.nr),sp.csr_matrix((weights/weights.sum())[None,:]),format='csr')
        F=d.F
        self.high=float(desired_cosine(F,np.array([.25*A]),np.array([Z0+.5*F.dz]))[0])

    def read(self,d,s,r,p,derivative):
        F=d.F;g=d.d.grid;h=d.d.h
        X=d.d.six+np.stack([a@s for a in h],axis=1)
        T=X[:,1:3];t=X[:,2];tt=X[:,5]
        n=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(n,axis=1)
        den=np.sum(t*t,axis=1)
        if np.any(area<=0.) or np.any(den<=0.):raise ValueError('singular current raw latitude')
        n/=area[:,None];b=np.cross(t,tt)/den[:,None]
        q=np.einsum('ni,ni->n',n,b)
        S=d.h0+d.value@r.ravel();pp=1.+d.pp@p.ravel()
        c=desired_cosine(F,g.y,S)
        # Exact degree has mass one. In finite quadrature use the observed positive
        # mass, so every constant scalar is reproduced on its ring.
        mass=self.int@pp
        if np.any(pp<=0.) or np.any(~np.isfinite(mass)) or np.any(mass<=0.):
            raise ValueError('nonpositive or nonfinite actual lifted angle mass')
        ph=self.int@q
        ref=(self.int@(c*pp))/mass
        residual=ph-ref
        lo=c.reshape(g.shape).min(axis=1);hi=c.reshape(g.shape).max(axis=1)
        rec=dict(y=self.y.tolist(),physical=ph.tolist(),target=ref.tolist(),difference=residual.tolist(),
                 finite_angular_mass=mass.tolist(),target_extrema_at_sampled_angles=[lo.tolist(),hi.tolist()],
                 fixed_material=self.inverse_central(F,ph))
        if not derivative:return residual,rec
        met=T@T.swapaxes(1,2);gamma=np.linalg.solve(met,T@b[:,:,None])[:,:,0]
        a=-gamma[:,0,None]*n
        b1=(np.cross(tt,n)-2*q[:,None]*t)/den[:,None]-gamma[:,1,None]*n
        b2=np.cross(n,t)/den[:,None]
        xyz=component_columns((h[1],h[2],h[5]),(a,b1,b2))
        neg_derivative,_=target(F,g.y,S)
        # target() returns -dc/dS in the central chart; d.value vanishes throughout the outer band.
        factor=np.repeat(1./mass,self.np);cent=np.repeat(ref,self.np)
        J=sp.hstack((xyz,scaled(d.value,factor*neg_derivative*pp),
                     -scaled(d.pp,factor*(c-cent))),format='csr')
        return residual,self.int@J,rec

    def inverse_central(self,F,physical):
        ix=np.flatnonzero(self.y<A);vals=physical[ix];d=F.r1-WAIST
        # Clipping only supplies the nearest feasible cosine as a search direction.
        # Each violated physical cosine is recorded separately.
        z=np.clip(vals,0.,self.high)
        v=F.dz*z/np.sqrt(d*d-CENTRAL*CENTRAL*z*z)
        root=np.sqrt(np.maximum(0.,1.-4*np.sqrt(np.maximum(v,0.)/30)))
        lower=Z0+.5*F.dz*(1.-root);upper=Z0+.5*F.dz*(1.+root)
        H,h1,_=height(F,self.y[ix]);closest=np.where(abs(H-lower)<=abs(H-upper),lower,upper)
        valid=(vals>=0.)&(vals<=self.high)
        return dict(maximum_cosine=self.high,lower_roots=lower.tolist(),upper_roots=upper.tolist(),
                inside_full_range=valid.tolist(),central_indices=ix.tolist(),
                signed_distance_to_nearest_height=(closest-H).tolist(),
                owner='finite observed physical ring; inverse values outside range are clipped warm directions')

    def positive_scalar_clock(self,d,rad,angle,rules):
        z=np.zeros((d.basis.size,3));rr=np.zeros(rad.shape)
        _,report=self.read(d,z,rr,angle.q,False)
        F=d.F;target=report['fixed_material'];ix=np.asarray(target['central_indices'],int);y=self.y[ix]
        h=np.asarray(target['signed_distance_to_nearest_height'])
        # All angular coefficients of the height field agree. Their periodic basis sums to one.
        S=sp.csr_matrix(rad.basis.radial(y/A));controls=radial_rate_controls(rad.basis.radial,np.eye(rad.shape[0]))/A
        st=sp.csr_matrix(controls);hmin=float(np.min(F.height.derivative().c));ones=sp.csr_matrix(-np.ones((len(h),1)))
        lhs=sp.vstack((sp.hstack((S,ones)),sp.hstack((-S,ones)),
                        sp.hstack((-st,sp.csr_matrix((st.shape[0],1))))),format='csr')
        out=[]
        for cap in rules:
            b=np.r_[h,-h,np.full(st.shape[0],.70*hmin)]
            fit=linprog(np.r_[np.zeros(S.shape[1]),1.],A_ub=lhs,b_ub=b,
                        bounds=[(-cap,cap)]*S.shape[1]+[(0.,None)],method='highs')
            if not fit.success:
                out.append((None,dict(height_cap=cap,status=int(fit.status))));continue
            r=np.broadcast_to(fit.x[:-1,None],rad.shape).copy()
            chart=Chart(F,d.basis,rad,angle.n,r,angle.q)
            _,after=self.read(d,z,r,angle.q,False)
            out.append((r,dict(height_cap=cap,status=0,objective=float(fit.fun),positive_chart=chart.degrees,
                               first=report,actual_fitted=after)))
        return out
