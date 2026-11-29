"""Real one-scalar Dirichlet fit, marked conjugate and a single C2 material position.

Positive-depth cap curves may be nonelliptical. Their retained Fourier horizontal
traces determine the two nonconstant Dirichlet data and all collar derivatives.
"""
from math import factorial

import numpy as np
from numpy.polynomial import Polynomial

from r836_horizontal_dirichlet_full_qr import Material, Leaf, HorizontalSolve
from r844_scalar_capacity_and_single_material_angle import CapacityBasis, angular_basis, MaterialAngle, marked_flux
from r847_world_ellipse_and_actual_angular_rim_jets import SIX, world_six, nested_trace_report


def ordinary(c):
    v=c.copy()
    for i in range(3):
        for j in range(3):
            v[i,j]*=factorial(i)*factorial(j)
    return v


def scalar_table(basis, r, phi, coeff, lift):
    a,b=basis.a,basis.b
    t=(r-a)/(b-a)
    angular=[angular_basis(phi,basis.order,j) for j in range(3)]
    weights=coeff.reshape(-1,basis.angular_columns)
    out=np.empty((3,3,len(r),len(phi)))
    for i in range(3):
        rr=basis.radial(r,nu=i)@weights
        for j in range(3):
            v=rr@angular[j].T
            l,u=lift[0][0,j].real,lift[1][0,j].real
            if i==0:v+=(1-t[:,None])*l+t[:,None]*u
            elif i==1:v+=(u-l)/(b-a)
            out[i,j]=v
    return out


def angle_table(angle,r,phi,outer_mark):
    expn=np.exp(1j*angle.n[:,None]*phi[None,:])
    out=np.empty((3,3,len(r),len(phi)))
    for i in range(3):
        radial=angle.primitive(r,i)
        for j in range(3):
            value=(radial@((1j*angle.n[:,None])**j*expn)).real
            if j==0:
                rpart=angle.anchor(r)-angle.outer_value if i==0 else angle.anchor_rate(r,i-1)
                value+=rpart[:,None]
                if i==0:value+=angle.turn*phi+outer_mark
            if i==0 and j==1:value+=angle.turn
            out[i,j]=value
    return out


def boundary_data(traces,phi,direction=None):
    if direction is None:
        return [ordinary(t.log_taylor(phi)) for t in traces]
    return [ordinary(trace.variation(phi,v,*direction["pose"])) for trace,v in
            zip(traces,direction["boundary"],strict=True)]


class Dirichlet:
    def __init__(self,basis,r,phi,weights,G,zr,zp,traces,block=4):
        self.basis,self.traces=basis,tuple(traces)
        self.r,self.phi=np.asarray(r,float),np.asarray(phi,float)
        self.w,self.G,self.zr,self.zp=map(lambda t:np.asarray(t,float),(weights,G,zr,zp))
        self.shape=(len(self.r),len(self.phi))
        if (not isinstance(basis,CapacityBasis) or not isinstance(block,(int,np.integer)) or block<=0 or
                self.G.shape!=(*self.shape,2,2) or self.w.shape!=self.shape or
                self.zr.shape!=self.shape or self.zp.shape!=self.shape or np.any(self.w<=0) or
                not np.isfinite(self.w).all() or not np.array_equal(self.G[...,0,1],self.G[...,1,0]) or
                self.r[0]!=basis.a or self.r[-1]!=basis.b or np.any(np.diff(self.r)<=0)):
            raise ValueError("complete fixed material grid and positive integration weights required")
        nested=nested_trace_report(*traces)
        if not nested["sampled_with_analytic_majorants"]:
            raise ValueError("the declared graphical source rims and positive separation do not pass")
        self.rim=boundary_data(self.traces,self.phi)
        self.zero=np.zeros(basis.columns)
        lift=scalar_table(basis,self.r,self.phi,self.zero,self.rim)
        leaves=[];self.blocks=[]
        for k in range(0,len(self.r),block):
            ids=slice(k,min(k+block,len(self.r)))
            columns,bv=basis.block(self.r[ids],self.phi)
            t=self.G[ids]
            form=Material.from_metric(t[...,0,0].ravel(),t[...,0,1].ravel(),t[...,1,1].ravel(),
                                      self.zr[ids].ravel(),self.zp[ids].ravel())
            wt=self.w[ids].ravel()
            gr,gp=[bv[j].reshape(len(wt),len(columns)) for j in (1,2)]
            br,bp=[np.column_stack((lift[i,j,ids].reshape(-1),np.zeros(len(wt)))) for i,j in ((1,0),(0,1))]
            A=form.energy_rows(gr,gp,wt);b=form.energy_rows(br,bp,wt)
            leaves.append(Leaf(columns,A,b));self.blocks.append((ids,columns,form,wt,gr,gp,br,bp))
        self.qr=HorizontalSolve(leaves,basis.columns)
        self.pair=self.qr.solve()
        self.coeff=self.pair[:,0].copy()

    def variation(self,dt,dzr,dzp,dmeasure,drim):
        dt,dzr,dzp,dmeasure=map(np.asarray,(dt,dzr,dzp,dmeasure))
        if (dt.shape!=self.G.shape or any(s.shape!=self.shape for s in (dzr,dzp,dmeasure))
                or not np.array_equal(dt[...,0,1],dt[...,1,0])):
            raise ValueError("complete true material/measure and boundary response required")
        dlift=scalar_table(self.basis,self.r,self.phi,self.zero,drim)
        parts=[]
        for ids,cols,form,wt,gr,gp,br,bp in self.blocks:
            t=dt[ids]
            lw,db=form.derivative(t[...,0,0].ravel(),t[...,0,1].ravel(),t[...,1,1].ravel(),
                                  dzr[ids].ravel(),dzp[ids].ravel())
            dbr,dbp=[np.column_stack((dlift[i,j,ids].ravel(),np.zeros(len(wt)))) for i,j in ((1,0),(0,1))]
            row_args=(wt,dmeasure[ids].ravel(),lw,db)
            parts.append((cols,form.row_derivative(gr,gp,0.,0.,*row_args),
                          form.row_derivative(br,bp,dbr,dbp,*row_args)))
        return self.qr.variation(self.pair,parts)[:,0]


HERMITE=(Polynomial([1.,0.,0.,-10.,15.,-6.]),Polynomial([0.,1.,0.,-6.,8.,-3.]),
         Polynomial([0.,0.,.5,-1.5,1.5,-.5]))


class MaterialPosition:
    def __init__(self,fit,widths,spin_branch):
        self.fit,self.widths=fit,np.asarray(widths,float)
        if (self.widths.shape!=(2,) or np.any(self.widths<=0) or not np.isfinite(self.widths).all()
                or self.widths.sum()>fit.basis.b-fit.basis.a or not isinstance(spin_branch,(int,np.integer))):
            raise ValueError("disjoint real collar widths and an integer relative angle class required")
        self.spin=int(spin_branch)
        u=scalar_table(fit.basis,fit.r,fit.phi,fit.coeff,fit.rim)
        self.gradient=np.stack((u[1,0],u[0,1]))
        self.sigma=marked_flux(fit.G,fit.zr,fit.zp,self.gradient,-1.)
        self.angle=MaterialAngle(fit.r,fit.phi,self.sigma)
        self.anchor=float(fit.traces[1].log_taylor(np.array([0.]))[0,0,0].imag)
        self.branch=fit.traces[0].ellipse

    def direction(self,direction):
        f=self.fit
        dt,dzr,dzp,dmeasure=(direction[k] for k in ("metric","height_r","height_phi","measure"))
        rims=boundary_data(f.traces,f.phi,direction)
        dc=f.variation(dt,dzr,dzp,dmeasure,rims)
        du=scalar_table(f.basis,f.r,f.phi,dc,rims)
        dg=np.stack((du[1,0],du[0,1]))
        _,ds=marked_flux(f.G,f.zr,f.zp,self.gradient,-1.,(dt,dzr,dzp,dg,0.))
        anchor=float(boundary_data(f.traces,np.array([0.]),direction)[1][0,0,0].imag)
        return dict(input=direction,coeff=dc,angle=MaterialAngle(f.r,f.phi,ds,variation=True),
                    anchor=anchor,sigma=ds)

    def charts(self,r,phi,direction=None):
        f=self.fit
        r,phi=map(lambda x:np.asarray(x,float),(r,phi))
        if (r.ndim!=1 or phi.ndim!=1 or not np.isfinite(r).all() or not np.isfinite(phi).all()
                or np.any(r<f.basis.a) or np.any(r>f.basis.b)):
            raise ValueError("out of the finite true material interval")
        direct=None if direction is None else direction["input"]
        bc=boundary_data(f.traces,phi,direct)
        c,ang,anch=(f.coeff,self.angle,self.anchor) if direction is None else (
            direction["coeff"],direction["angle"],direction["anchor"])
        def raw(rad):
            return scalar_table(f.basis,rad,phi,c,bc)+1j*angle_table(ang,rad,phi,anch)
        original=raw(r)
        result=original.copy()
        ends=np.array([f.basis.a,f.basis.b])
        source=raw(ends)
        for side,sgn in enumerate((1.,-1.)):
            offset=sgn*(r-ends[side])/self.widths[side]
            live=np.flatnonzero((offset>=0.)&(offset<1.))
            if not len(live):continue
            delta=bc[side]-source[:,:,side]
            if side==0 and direction is None:
                delta[0,0]+=2j*np.pi*self.spin
            for i in range(3):
                for k in range(3):
                    h=(sgn*self.widths[side])**(k-i)*HERMITE[k].deriv(i)(offset[live])
                    result[i][:,live]+=h[None,:,None]*delta[k,:,None,:]
        return result,original

    def read(self,r,phi,height,direction=None,dheight=None):
        z,raw=self.charts(r,phi)
        q=np.stack([z[i,j] for i,j in SIX])
        if direction is None:
            return dict(world=world_six(q,height,self.branch),log_chart=q,
                        unconstrained=np.stack([raw[i,j] for i,j in SIX]))
        zd,_=self.charts(r,phi,direction)
        dq=np.stack([zd[i,j] for i,j in SIX])
        world,dworld=world_six(q,height,self.branch,dq,dheight,direction["input"]["pose"])
        return dict(world=world,dworld=dworld,log_chart=q,dlog_chart=dq)

    def original_boundary_flux(self):
        f=self.fit
        bc=f.rim
        measured_positive_phase=float(self.angle.anchor(self.fit.r[-1])-self.angle.anchor(self.fit.r[0]))
        expected=float(bc[1][0,0,0].imag-bc[0][0,0,0].imag-2*np.pi*self.spin)
        return dict(inner_angular=self.sigma[1,0]-bc[0][0,1].imag,
                    outer_angular=self.sigma[1,-1]-bc[1][0,1].imag,
                    radial_mark=measured_positive_phase-expected,measured_radial_mark=measured_positive_phase,
                    expected_radial_mark=expected,angular_periods=self.angle.original_angular_mean-1.)
