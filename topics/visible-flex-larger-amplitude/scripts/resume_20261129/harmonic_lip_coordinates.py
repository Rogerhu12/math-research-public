"""Whole-annulus harmonic measure, true period, marked conjugate and their metric-homotopy derivatives."""
from math import pi
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from numpy.polynomial.chebyshev import chebder,chebvander
from numpy.polynomial.legendre import leggauss

TAU=2*np.pi

def scalar_metric(j):
    U=j[...,1,:];V=j[...,2,:]
    E=np.sum(U*U,axis=-1);F=np.sum(U*V,axis=-1);G=np.sum(V*V,axis=-1)
    return np.stack((E,F,F,G),axis=-1).reshape(E.shape+(2,2))

def conductivity(g,dg):
    d=np.linalg.det(g)
    if np.any(d<=1.e-15) or not np.all(np.isfinite(d)):
        raise ArithmeticError("true material metric is degenerate in harmonic registration")
    inv=np.linalg.inv(g);A=np.sqrt(d)[...,None,None]*inv
    dt=np.einsum("...ij,...ji->...",inv,dg)
    grad=.5*dt[...,None,None]*A-A@dg@inv
    return A,grad

def contract(g,v):return np.einsum("...ij,...j->...i",g,v)

class Basis:
    def __init__(self,n,k,kind):
        self.n=n;self.k=k;self.kind=kind
        self.count=(n+1)*(2*k+1)-(kind=="angle")
        self.radial=[]
        for order in range(3):
            c=chebder(np.eye(n+1),m=order,axis=0)*2**order
            self.radial.append(c)
    def split(self,x,q,dx=0,dq=0):
        x=np.asarray(x).ravel();q=np.asarray(q).ravel()
        def rb(j):
            c=self.radial[j]
            return chebvander(2*x-1,len(c)-1)@c
        r=rb(dx)
        if self.kind=="harmonic":
            if dx==0:r=(x*(1-x))[:,None]*r
            elif dx==1:r=(x*(1-x))[:,None]*r+(1-2*x)[:,None]*rb(0)
            else:r=(x*(1-x))[:,None]*r+2*(1-2*x)[:,None]*rb(1)-2*rb(0)
        k=np.arange(1,self.k+1)
        theta=q[:,None]*k+dq*pi/2
        p=np.empty((len(x),2*self.k+1));p[:,0]=1. if dq==0 else 0.
        p[:,1::2]=np.cos(theta)*k**dq;p[:,2::2]=np.sin(theta)*k**dq
        return r,p
    def matrix(self,x,q,dx=0,dq=0):
        r,p=self.split(x,q,dx,dq)
        out=(r[:,:,None]*p[:,None,:]).reshape(len(r),-1)
        if self.kind=="angle":
            out=out[:,1:]
            if not dx and not dq:
                r0,p0=self.split(np.array([0.]),np.array([0.]))
                out=out-(r0[:,:,None]*p0[:,None,:]).ravel()[1:]
        return out

def gate(x,band,order=0):
    # The periodic velocity is identically zero on an open physical collar.
    x=np.asarray(x);d=np.minimum(x,1-x);y=np.clip((d-band)/band,0.,1.)
    if order==0:return y**3*(10-15*y+6*y*y)
    if order==1:return 30*y*y*(1-y)**2*np.where(x<=.5,1.,-1.)/band
    return 60*y*(1-y)*(1-2*y)/band**2

def flat_grid(n,m):
    gx,gw=leggauss(n);x,q=np.meshgrid((gx+1)/2,TAU*np.arange(m)/m,indexing="ij")
    w=np.broadcast_to(gw[:,None]/2*TAU/m,x.shape)
    return x,q,w

class System:
    def __init__(self,sp,level):
        n=sp["harmonic_radial_modes"];k=sp["harmonic_angular_modes"];self.sp=sp
        self.H=Basis(n,k,"harmonic");self.A=Basis(n+1,k,"angle");self.V=Basis(n,k,"velocity")
        self.x,self.q,w=flat_grid(round(sp["harmonic_integral_radial"]*level),round(sp["harmonic_integral_angles"]*level))
        self.w=w.ravel();p=self.x.ravel();q=self.q.ravel()
        self.hd=np.stack((self.H.matrix(p,q,1),self.H.matrix(p,q,0,1)),axis=1)
        self.ad=np.stack((self.A.matrix(p,q,1),self.A.matrix(p,q,0,1)),axis=1)
        self.hv=self.H.matrix(p,q);self.av=self.A.matrix(p,q)
        self.xv=self.V.matrix(p,q)
        a=self.ad.reshape(-1,self.A.count)
        self.ac=cho_factor(a.T@(np.repeat(self.w,2)[:,None]*a),check_finite=False)
        self.band=sp["registration_open_collar"]
        self.vbasis=self.xv*gate(p,self.band)[:,None]
        self.vc=cho_factor(self.vbasis.T@(self.w[:,None]*self.vbasis)+np.eye(self.V.count)*1.e-12,check_finite=False)
        self.rimq=self.q[0]
        self.rimh=[];self.rima=[]
        for val in (0.,1.):
            xx=self.rimq*0+val
            self.rimh.append(np.stack((self.H.matrix(xx,self.rimq,1),self.H.matrix(xx,self.rimq,0,1)),axis=1))
            self.rima.append(self.A.matrix(xx,self.rimq))
    def packet(self,g,dg,rim_g,rim_dg,cutoff):
        A,dA=conductivity(g,dg);hd,ad=self.hd,self.ad
        stiff=np.einsum("ndi,nde,nej,n->ij",hd,A,hd,self.w,optimize=True)
        cf=cho_factor(stiff,check_finite=False)
        rhs=-np.einsum("ndi,nd,n->i",hd,A[:,:,0],self.w,optimize=True)
        co=cho_solve(cf,rhs,check_finite=False)
        dh=np.einsum("ndi,i->nd",hd,co);dh[:,0]+=1.
        dotted=-np.einsum("ndi,nd,n->i",hd,contract(dA,dh),self.w,optimize=True)
        dc=cho_solve(cf,dotted,check_finite=False);ddh=np.einsum("ndi,i->nd",hd,dc)
        J=contract(A,dh);dJ=contract(dA,dh)+contract(A,ddh)
        P=np.sum(self.w*np.sum(dh*J,axis=1))
        dP=np.sum(self.w*np.sum(dh*contract(dA,dh),axis=1))
        if not np.isfinite(P) or P<=0:raise ArithmeticError("nonpositive harmonic-measure energy period")
        target=TAU/P*np.stack((-J[:,1],J[:,0]),axis=-1)
        dtarget=TAU/P*np.stack((-dJ[:,1],dJ[:,0]),axis=-1)-target*dP/P
        base=target.copy();base[:,1]-=1.
        def solve_angle(v):
            return cho_solve(self.ac,np.einsum("ndi,nd,n->i",ad,v,self.w,optimize=True),check_finite=False)
        ang=solve_angle(base);dang=solve_angle(dtarget)
        dtheta=np.einsum("ndi,i->nd",ad,ang);dtheta[:,1]+=1.
        C=np.stack((dh,dtheta),axis=1);dotC=np.stack((self.hv@dc,self.av@dang),axis=1)
        det=np.linalg.det(C)
        ridge=self.sp["chart_velocity_ridge"]
        ct=C.transpose(0,2,1)
        v=-np.linalg.solve(ct@C+ridge*ridge*np.eye(2),contract(ct,dotC)[...,None])[...,0]
        h=self.x.ravel()+self.hv@co
        chi=gate(h,cutoff)
        wanted=chi[:,None]*v
        vc=cho_solve(self.vc,self.vbasis.T@(self.w[:,None]*wanted),check_finite=False)
        actual=self.vbasis@vc
        residual=dotC+contract(C,actual)
        mid=(chi>=1-1.e-12)&(gate(self.x.ravel(),self.band)>=1-1.e-12)
        flux=[];rim_angles=[];rim_omega=[]
        for i in (0,1):
            ra,_=conductivity(rim_g[i],rim_dg[i]);grad=np.einsum("ndi,i->nd",self.rimh[i],co);grad[:,0]+=1.
            flux.append(contract(ra,grad)[:,0]);rim_angles.append(self.rimq+self.rima[i]@ang)
            rim_omega.append(-.5*np.log(np.einsum("ni,nij,nj->n",grad,np.linalg.inv(rim_g[i]),grad)))
        omega=-.5*np.log(np.einsum("ni,nij,nj->n",dh,np.linalg.inv(g),dh))
        facts=dict(P_variational=float(P),P_derivative=float(dP),P_by_lower_upper_flux=[float(np.mean(f)*TAU) for f in flux],
            maximum_closed_form_mismatch=float(np.max(np.linalg.norm(dtheta-target,axis=-1))),
            minimum_chart_determinant=float(np.min(det)),nonpositive_chart_nodes=int(np.sum(det<=0)),
            maximum_full_middle_velocity_defect=float(np.max(np.linalg.norm(residual[mid],axis=-1))) if np.any(mid) else None,
            maximum_projected_velocity_difference=float(np.max(np.linalg.norm(actual-wanted,axis=-1))),
            minimum_harmonic_energy_density=float(np.min(np.exp(-2*omega))),
            lower_marked_twist=float(rim_angles[1][0]))
        return vc,dict(h=co,angle=ang,omega=omega,flux=flux,rim_angles=rim_angles,rim_omega=rim_omega,P=P,facts=facts,
                   chart_nodes=np.stack((h,self.q.ravel()+self.av@ang),axis=-1),canonical_jacobian=det)

def curvature(j):
    U,V=j[...,1,:],j[...,2,:];cross=np.cross(U,V);area=np.linalg.norm(cross,axis=-1)
    n=cross/area[...,None];A,M,C=(np.sum(n*j[...,i,:],axis=-1) for i in (3,4,5))
    return (A*C-M*M)/area**2,area,n

def harmonic_extension(p,where,k):
    rho=p["P"]/TAU;y,theta=where.T
    def angular(t):
        arg=t[:,None]*np.arange(1,k+1)
        return np.column_stack((np.ones(len(t)),np.cos(arg),np.sin(arg)))
    coeff=[np.linalg.lstsq(angular(t),b,rcond=1.e-12)[0] for t,b in zip(p["rim_angles"],p["rim_omega"])]
    basis=angular(theta);out=0*y
    freq=np.tile(np.arange(1,k+1),2)[None,:]/rho
    for c,t in zip(coeff,(1-y,y)):
        # Equivalent sinh ratio without exponent overflow on thin cylinders.
        ratio=np.exp(-freq*(1-t[:,None]))*(-np.expm1(-2*freq*t[:,None]))/(-np.expm1(-2*freq))
        out+=c[0]*t+np.sum(basis[:,1:]*ratio*c[None,1:],axis=1)
    return out

def green_evidence(system,j0,jt,p0,p1,side):
    grid=np.stack((system.x.ravel(),system.q.ravel()),axis=-1)
    q=[];m=[];pred=[];facts=[];ks=[];ars=[];ns=[]
    for jet,p in ((j0,p0),(jt,p1)):
        K,area,n=curvature(jet);where=p["chart_nodes"];rho=p["P"]/TAU
        basis=system.H.matrix(*where.T)
        q.append(basis.T@(system.w*K.ravel()*area.ravel()/rho))
        g=system.hd
        m.append(cho_factor(np.einsum("ni,nj,n->ij",g[:,0],g[:,0],system.w,optimize=True)+
                            np.einsum("ni,nj,n->ij",g[:,1],g[:,1],system.w/rho**2,optimize=True),check_finite=False))
        coeff=cho_solve(m[-1],q[-1],check_finite=False)
        def prediction(nodes):
            return harmonic_extension(p,nodes,system.A.k)+system.H.matrix(*nodes.T)@coeff
        back=prediction(where);pred.append(prediction(grid))
        jac=p["canonical_jacobian"];predarea=rho*np.exp(2*p["omega"])*jac
        facts.append(dict(maximum_spatial_Log_scale_reconstruction_residual=float(np.max(abs(back-p["omega"]))),
            normalized_chart_area_error=float(np.max(abs(predarea/area.ravel()-1))),
            signed_coordinate_area=float(np.sum(system.w*jac)),minimum_computed_h=float(np.min(where[:,0])),
            maximum_computed_h=float(np.max(where[:,0]))))
        ks.append(K.ravel());ars.append(area.ravel());ns.append(n.reshape(-1,3))
    G0=cho_solve(m[0],q[1]-q[0],check_finite=False)
    period_potential=system.hv@(cho_solve(m[1],q[1],check_finite=False)-cho_solve(m[0],q[1],check_finite=False))
    home=harmonic_extension(p1,grid,system.A.k)-harmonic_extension(p0,grid,system.A.k)
    green=system.hv@G0;log=pred[1]-pred[0]
    with np.errstate(over="ignore"):
        ratio=np.exp(2*log)
        cost=np.max(np.maximum(abs(ratio-1),abs(ratio*(p1["P"]/p0["P"])**2-1)))
    er=np.array([np.cos(1.98),np.sin(1.98)])
    mask=[]
    for n in ns:
        z=abs(n[:,2])>1.e-8;sl=np.zeros((len(n),2))
        sl[z]=-n[z,:2]/n[z,2,None];mask.append(z&(np.linalg.norm(sl-.26*er,axis=1)<=.105))
    return dict(actual_chart_reconstruction=facts,maximum_fixed_period_signed_curvature_green_potential=float(np.max(abs(green))),
         maximum_modulus_only_potential_difference=float(np.max(abs(period_potential))),
         maximum_actual_boundary_harmonic_extension_difference=float(np.max(abs(home))),
         maximum_predicted_log_scale_difference=float(np.max(abs(log))),
         maximum_canonical_predicted_relative_gram=float(cost) if np.isfinite(cost) else None,
         signed_R883_actual_endpoint_patch_mass=[float((1-2*side)*np.sum(system.w*k*a*use)) for k,a,use in zip(ks,ars,mask)],
         signed_R883_material_reference_patch_change=float((1-2*side)*np.sum(system.w*ks[0]*ars[0]*(mask[1].astype(float)-mask[0]))),
         scope="Two finite weak Green solves with each actual modulus, marked boundary traces and signed physical curvature pushes. The global registered six-jet Gram is measured separately.")
