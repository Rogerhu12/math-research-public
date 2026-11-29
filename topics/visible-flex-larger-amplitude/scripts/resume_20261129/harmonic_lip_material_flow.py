"""Smooth material diffeomorphism from the real harmonic cylinder, with full Cartesian two-jet registration."""
import numpy as np
from scipy.interpolate import CubicSpline
from harmonic_lip_periodic_map import Map
from scipy.linalg import cho_factor,cho_solve
from harmonic_lip_coordinates import gate,scalar_metric,green_evidence,curvature,TAU

def identity(x,q):
    p=np.stack((x,q),axis=-1);n=len(p)
    return p,np.broadcast_to(np.eye(2),(n,2,2)).copy(),np.zeros((n,2,2,2))

class Motion:
    def __init__(self,system,coefficients,steps):
        self.system=system;self.c=np.asarray(coefficients);self.steps=steps
        self.path=None if len(self.c)==1 else CubicSpline(np.linspace(0,1,len(self.c)),self.c,axis=0)
    def rhs(self,state,time):
        p,J,H=state;x=p[:,0];q=p[:,1]
        c=self.c[0] if self.path is None else self.path(time)
        b=self.system.V
        c=c.reshape(b.n+1,2*b.k+1,2)
        r,ang=b.split(x,q,0,0);rx,aq=b.split(x,q,1,1);rxx,aqq=b.split(x,q,2,2)
        v=lambda a,g:np.einsum("nr,rkc,nk->nc",a,c,g,optimize=True)
        f=v(r,ang);fx=v(rx,ang);fq=v(r,aq)
        b0=gate(x,self.system.band)[:,None];b1=gate(x,self.system.band,1)[:,None];b2=gate(x,self.system.band,2)[:,None]
        jac=np.stack((b1*f+b0*fx,b0*fq),axis=-1)
        hxx=b2*f+2*b1*fx+b0*v(rxx,ang);hxq=b1*fq+b0*v(rx,aq);hqq=b0*v(r,aqq)
        h=np.stack((np.stack((hxx,hxq),axis=-1),np.stack((hxq,hqq),axis=-1)),axis=-2)
        return b0*f,jac@J,np.einsum("nab,nbij->naij",jac,H)+np.einsum("nabc,nbi,ncj->naij",h,J,J,optimize=True)
    def apply(self,state,refinement=1):
        count=self.steps*refinement;h=1/count
        for i in range(count):
            t=i*h;z=state
            a=self.rhs(z,t);b=self.rhs(tuple(v+.5*h*k for v,k in zip(z,a)),t+.5*h)
            c=self.rhs(tuple(v+.5*h*k for v,k in zip(z,b)),t+.5*h)
            d=self.rhs(tuple(v+h*k for v,k in zip(z,c)),t+h)
            state=tuple(v+h/6*(u+2*w+2*y+z1) for v,u,w,y,z1 in zip(z,a,b,c,d))
        return state

def pull_jet(j,state):
    _,D,H=state;U=np.stack((j[...,1,:],j[...,2,:]),axis=-2)
    T=np.stack((np.stack((j[...,3,:],j[...,4,:]),axis=-2),
                 np.stack((j[...,4,:],j[...,5,:]),axis=-2)),axis=-3)
    first=np.einsum("nav,nai->niv",U,D)
    second=np.einsum("nabv,nai,nbj->nijv",T,D,D,optimize=True)+np.einsum("nav,naij->nijv",U,H)
    return np.stack((j[...,0,:],first[:,0],first[:,1],second[:,0,0],second[:,0,1],second[:,1,1]),axis=1)

def metric_der(j):
    f=j[:,1:3,:];h=np.stack((np.stack((j[:,3,:],j[:,4,:]),axis=1),
                              np.stack((j[:,4,:],j[:,5,:]),axis=1)),axis=1)
    total=np.einsum("naiv,njv->naij",h,f)
    return total+total.swapaxes(-1,-2)

def whiten(A,z):
    if z.ndim==3:return A@z@A.transpose(0,2,1)
    return np.einsum("nai,nijf,nbj->nabf",A,z,A,optimize=True)

def symmetric(z):
    return np.stack((z[:,0,0],np.sqrt(2)*z[:,0,1],z[:,1,1]),axis=1)

def base_pairs(base,piece,x,q,alpha):
    # A true seam has two one-sided charts. Normal routing is safe for the
    # paired interior; use the explicit lip chart at exact boundaries.
    out=np.empty((len(x),6,3));inside=(x>2.e-14)&(x<1-2.e-14)
    if np.any(inside):out[inside]=base.read_pairs(piece+x[inside],q[inside],alpha)
    for mask,value in ((x<=2.e-14,0.),(x>=1-2.e-14,1.)):
        if np.any(mask):out[mask]=base.chart(piece,np.full(np.sum(mask),value),q[mask],alpha)
    return out

class Registration:
    def __init__(self,system,base,side,phase,level,material_type):
        self.S=system;self.base=base;self.side=side;self.piece=1+2*side;self.phase=phase
        sp=system.sp;self.steps=max(4,round(sp["material_flow_steps"]*level))
        self.cut=sp["harmonic_level_cutoffs"][material_type];self.moves=[]
        self.minimum_material_det=1.;self.maximum_ode_refinement=1;self.representation=None
        x=system.x;q=system.q
        qr=system.rimq
        def rim(t):
            return np.stack([scalar_metric(base.chart(self.piece,np.full_like(qr,i),qr,t)) for i in (0.,1.)])
        if not hasattr(system,"initial"):system.initial={}
        if side not in system.initial:system.initial[side]=(base.chart(self.piece,x,q,0.),rim(0.))
        j0,rg0=system.initial[side];jt=j0 if phase==0 else base.chart(self.piece,x,q,phase)
        g0=scalar_metric(j0).reshape(-1,2,2);g=scalar_metric(jt).reshape(-1,2,2);rg=rg0 if phase==0 else rim(phase)
        self.path_facts=[];packets=[];coeff=[]
        eta=np.linspace(0.,1.,sp["harmonic_metric_homotopy_knots"])
        for a in eta:
            c,p=system.packet(g0+a*(g-g0),g-g0,rg0+a*(rg-rg0),rg-rg0,self.cut)
            self.path_facts.append(dict(eta=float(a),**p["facts"]));coeff.append(c);packets.append(p)
        self.p0,self.p1=packets[0],packets[-1]
        self.canonical=Motion(system,coeff,self.steps)
        self.correction_cost=[]
        if phase:
            for _ in range(sp["physical_registration_updates"]):
                reg=self.field(x.ravel(),q.ravel())
                where=scalar_metric(reg)
                co,cost=self.correction(reg,where,g0)
                self.correction_cost.append(cost)
                self.moves.append(Motion(system,[co],self.steps))
        # Select one common time grid for the entire two-dimensional material
        # map. Every point and every subsequent two-jet of this phase uses it.
        for refinement in (1,2,4,8):
            self.maximum_ode_refinement=refinement
            try:
                fit=Map(system,level,self.characteristic)
                self.representation=fit
                final_state=self.mapping(x.ravel(),q.ravel())
            except ArithmeticError:
                if refinement==8:raise
            else:break
        px,pq=final_state[0].T
        original=base_pairs(self.base,self.piece,px,pq,self.phase) if phase else j0.reshape(-1,6,3)
        final=pull_jet(original,final_state)
        A=np.linalg.inv(np.linalg.cholesky(g0))
        before=whiten(A,g-g0);after=whiten(A,scalar_metric(final)-g0)
        def peak(v):return float(np.max(abs(np.linalg.eigvalsh(v))))
        region0=self.p0["chart_nodes"][:,0];gated=gate(region0,self.cut)
        hp=px+system.H.matrix(px,pq)@self.p1["h"];ang=pq+system.A.matrix(px,pq)@self.p1["angle"]
        angle_gap=(ang-self.p0["chart_nodes"][:,1]+np.pi)%TAU-np.pi
        zones=[]
        eigen=np.max(abs(np.linalg.eigvalsh(after)),axis=-1)
        for label,subset in (("end",gated<=1.e-12),("transition",(gated>1.e-12)&(gated<1-1.e-12)),("middle",gated>=1-1.e-12)):
            def mx(a):return float(np.max(abs(a[subset]))) if np.any(subset) else None
            zones.append(dict(name=label,count=int(np.sum(subset)),true_initial_gram=mx(eigen),
                  harmonic_level_drift=mx(hp-region0),marked_angle_drift=mx(angle_gap)))
        self.facts=dict(real_phase=float(phase),material_piece=self.piece,actual_registered_regions=zones,
          maximum_material_displacement_components=np.max(abs(final_state[0]-np.stack((x.ravel(),q.ravel()),axis=-1)),axis=0).tolist(),
          maximum_Gaussian_change_at_same_physical_point=float(np.max(abs(curvature(final)[0]-curvature(original)[0]))),
          boundary_flux_profile_difference=[float(np.max(abs(a-b))) for a,b in zip(self.p1["flux"],self.p0["flux"])],
          true_period_reconstruction_energy_ratio=float(self.p1["P"]/self.p0["P"]),
          both_marked_boundary_angle_profile_difference=[float(np.max(abs(a-b))) for a,b in zip(self.p1["rim_angles"],self.p0["rim_angles"])],
          relative_lower_boundary_angle=float(self.p1["rim_angles"][1][0]-self.p0["rim_angles"][1][0]),
          upper_lower_flux_samples=[f.tolist() for f in self.p1["flux"]],
          homotopy=self.path_facts,actual_metric_shape_updates=self.correction_cost,
          frozen_material_map=fit.facts,
          true_curvature_green_reconstruction=green_evidence(system,j0,jt,self.p0,self.p1,side),
          full_collocation_gram_before_registration=peak(before),full_collocation_gram_after_registration=peak(after),
          minimum_sampled_material_jacobian=self.minimum_material_det,
          scalar_source_and_period_scope="Endpoint flux, twist and angle differential measured in the two finite harmonic charts of the true physical metrics. The cutoff and physical fitting regions use the actual registered world 2-jet.")
    def characteristic(self,x,q):
        z=identity(x,q)
        if self.phase:
            use=(x>self.S.band)&(x<1-self.S.band)
            ids=np.flatnonzero(use)
            for i in range(0,len(ids),512):
                sel=ids[i:i+512];v=tuple(a[sel] for a in z)
                for m in self.moves[::-1]:v=m.apply(v,self.maximum_ode_refinement)
                v=self.canonical.apply(v,self.maximum_ode_refinement)
                for a,r in zip(z,v):a[sel]=r
        p=z[0];det=np.linalg.det(z[1]);self.minimum_material_det=min(self.minimum_material_det,float(np.min(det)))
        if (not all(np.all(np.isfinite(t)) for t in z) or np.min(det)<=0 or
               np.min(p[:,0])< -1.e-9 or np.max(p[:,0])>1+1.e-9):
            raise ArithmeticError("finite genuine material flow lost its annular diffeomorphism in evaluation")
        return z
    def mapping(self,x,q):
        if self.representation is None:return self.characteristic(x,q)
        z=self.representation.jet(x,q);d=np.linalg.det(z[1]);self.minimum_material_det=min(self.minimum_material_det,float(np.min(d)))
        if not all(np.all(np.isfinite(t)) for t in z) or np.min(d)<=0 or np.min(z[0][:,0])<0 or np.max(z[0][:,0])>1:
            raise ArithmeticError("the one stored material field loses annular range or orientation at an actual physical address")
        return z
    def field(self,x,q):
        z=self.mapping(x,q);p=z[0]
        return pull_jet(base_pairs(self.base,self.piece,p[:,0],p[:,1],self.phase),z)
    def correction(self,j,g,g0):
        S=self.S;x=S.x.ravel();q=S.q.ravel();b=S.V.matrix(x,q)
        b0=gate(x,S.band)[:,None];b1=gate(x,S.band,1)[:,None]
        grad=np.stack((b1*b+b0*S.V.matrix(x,q,1),b0*S.V.matrix(x,q,0,1)),axis=1);b=b0*b
        dg=metric_der(j);cols=[]
        for component in (0,1):
            cross=np.einsum("nif,nj->nijf",grad,g[:,component,:])
            cols.append(dg[:,component,:,:,None]*b[:,None,None,:]+cross+cross.swapaxes(1,2))
        A=np.linalg.inv(np.linalg.cholesky(g0))
        design=symmetric(whiten(A,np.concatenate(cols,axis=-1)))
        R=symmetric(whiten(A,g-g0))
        weights=np.sqrt(S.w*np.sqrt(np.linalg.det(g0)));weights/=np.linalg.norm(weights)
        L=(design*weights[:,None,None]).reshape(-1,2*b.shape[1])
        r=(R*weights[:,None]).ravel()
        damping=S.sp["material_elastic_damping"]
        c=cho_solve(cho_factor(L.T@L+damping*damping*np.eye(L.shape[1]),check_finite=False),-L.T@r,check_finite=False)
        c=c.reshape(2,-1).T
        sample=b@c;maxnorm=np.sqrt(np.mean(np.sum(sample**2,axis=-1)))
        scale=S.sp["material_elastic_relaxation"]/np.sqrt(1+(maxnorm/S.sp["material_elastic_rms_cap"])**2)
        return scale*c,dict(actual_relative_frobenius_rms=float(np.linalg.norm(r)),
                      material_rms=float(maxnorm),smooth_relaxation=float(scale))
