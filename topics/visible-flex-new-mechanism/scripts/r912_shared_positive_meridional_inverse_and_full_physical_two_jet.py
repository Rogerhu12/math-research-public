"""A shared periodic, C2 meridional inverse and all six jets of the actual length-corrected world."""
import numpy as np
from scipy.interpolate import PchipInterpolator
from r885_complete_named_scientific_operands import aid
from r912_displaced_circular_meridian_and_folded_sheet import END
from r912_original_three_component_material_on_the_whole_connector import material_box,all_gram
from r912_actual_meridian_length_and_symmetric_spatial_corrections import integration_mesh,coeff
from r912_two_whole_caps_and_one_free_connector_at_fixed_material import grid


def build(curve,work_n,nphi,order):
    W=curve.W
    edges=np.unique(np.r_[grid(work_n,False),curve.left,END-curve.right])
    p=np.arange(nphi)*(2*np.pi/nphi)
    if nphi%2==0:raise ValueError('odd complete Fourier angular rule required')
    plan=[aid(edges),order]
    nodes,weights=W.book.unit('R912_shared_radial_positive_gauss_cells',plan,lambda:integration_mesh(edges,order))
    F=curve.read(nodes.reshape(-1,1),p[None,:])
    M=material_box(W.book,nodes)
    key=[curve.key,aid(edges),aid(p),order]
    def form():
        n=len(edges);h=np.diff(edges)
        speed=np.linalg.norm(F[...,1,:],axis=-1).reshape(nodes.shape+(nphi,))
        if np.min(speed)<=0:raise ValueError('corrected field has zero speed')
        actual=np.vstack((np.zeros(nphi),np.cumsum(np.sum(weights[...,None]*speed,axis=1),axis=0)))
        target=np.r_[0.,np.cumsum(np.sum(weights*np.sqrt(M[...,0,0]),axis=1))]
        fractions=target/target[-1]
        inv=np.array([PchipInterpolator(actual[:,j],edges)(fractions*actual[-1,j]) for j in range(nphi)]).T
        inv[0]=0.;inv[-1]=END;sec=np.diff(inv,axis=0)/h[:,None]
        if np.min(sec)<=0:raise ValueError('material length inversion lost strictly increasing rows')
        # Use a shared positive nodal slope and zero second derivative at every
        # knot. Both hard slopes are precisely one in this finite chart.
        slopes=np.ones_like(inv)
        slopes[1:-1]=np.minimum(sec[:-1],sec[1:])
        at=coeff(inv.T).T;dv=coeff(slopes.T).T
        # Build derivative controls, still in Fourier coordinates. Derivatives
        # are of the common Hermite rows, not a second independent spline.
        c=np.diff(at,axis=0)/h[:,None]
        control=np.stack((dv[:-1],dv[:-1],5*c-2*(dv[:-1]+dv[1:]),dv[1:],dv[1:]),axis=1)
        lower=np.min(control[...,0].real-2*np.sum(abs(control[...,1:]),axis=-1))
        blend=1. if lower>=.10 else .88/(1-lower)
        if not 0<blend<=1:raise ValueError('no orientation-preserving finite chart')
        at=at*blend;at[:,0]+=(1-blend)*edges
        dv=dv*blend;dv[:,0]+=1-blend
        # These shared hard binary values specify the endpoint map exactly.
        at[0]=0.;at[-1]=0.;at[-1,0]=END
        dv[[0,-1]]=0.;dv[[0,-1],0]=1.
        ctrl=np.diff(at,axis=0)/h[:,None]
        cc=np.stack((dv[:-1],dv[:-1],5*ctrl-2*(dv[:-1]+dv[1:]),dv[1:],dv[1:]),axis=1)
        low=float(np.min(cc[...,0].real-2*np.sum(abs(cc[...,1:]),axis=-1)))
        if low<=.05:raise ValueError('reconstructed whole-period orientation bound failed')
        return dict(edges=edges,nodes=at,slopes=dv,second_order_at_nodes=0,bandwidth=len(at[0])-1,
            finite_derivative_floor=low,blend=blend,raw_floor=float(lower),actual_lengths=actual[-1],
            target_length=float(target[-1]),original_cumulative=actual,target_cumulative=target,
            sampled_inverse=inv,canonical_hard_ends=True,conversion_and_roundoff_certified=False)
    return W.book.unit('R912_complete_shared_twojet_arc_inverse_and_orientation',key,form)


def rule(a,j):
    p=np.asarray(a,float);k=np.arange(j)
    return np.exp(1j*p[...,None]*k)*np.r_[1.,np.full(j-1,2.)]


def de_casteljau(c,x,j):
    if j:
        for _ in range(j):c=(c.shape[-1]-1)*np.diff(c,axis=-1)
    for _ in range(c.shape[-1]-1):c=c[...,:-1]*(1-x[...,None])+c[...,1:]*x[...,None]
    return c[...,0]

class Radial:
    def __init__(self,curve,rep):
        self.curve=curve;self.rep=rep;self.key=[curve.key,aid(rep['nodes']),aid(rep['slopes']),aid(rep['edges'])]
    def table(self,t,p):
        tt,pp=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float));e=self.rep['edges']
        if np.any(tt<0) or np.any(tt>END):raise ValueError('outside the complete connector')
        i=np.clip(np.searchsorted(e,tt,side='right')-1,0,len(e)-2);h=e[i+1]-e[i];x=(tt-e[i])/h
        phase=rule(pp,self.rep['nodes'].shape[-1]);k=np.arange(phase.shape[-1])
        def coeffs(da):
            v=phase*(1j*k)**da
            def read(c):return np.einsum('...k,...k->...',v,c).real
            l,r=read(self.rep['nodes'][i]),read(self.rep['nodes'][i+1])
            a,b=read(self.rep['slopes'][i])*h/5,read(self.rep['slopes'][i+1])*h/5
            return np.stack((l,l+a,l+2*a,r-2*b,r-b,r),axis=-1)
        c,c1,c2=(coeffs(j) for j in range(3))
        return (de_casteljau(c,x,0),de_casteljau(c,x,1)/h,de_casteljau(c1,x,0),
            de_casteljau(c,x,2)/(h*h),de_casteljau(c1,x,1)/h,de_casteljau(c2,x,0))
    def read(self,t,p):
        tt,pp=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float))
        key=[self.key,aid(tt),aid(pp)];book=self.curve.W.book
        v,vt,vp,vtt,vtp,vpp=book.unit('R912_actual_analytic_inverse_hard_clock_six',key,lambda:self.table(tt,pp))
        if np.min(vt)<=0 or v.min()<-.000000000001 or v.max()>END+.000000000001:
            raise ValueError('finite material clock left the original connector')
        z=self.curve.read(np.clip(v,0,END),pp)
        def complete():
            a,b=vt[...,None],vp[...,None];U,V,UU,UV,VV=(z[...,j,:] for j in range(1,6))
            return np.stack((z[...,0,:],a*U,V+b*U,a*a*UU+vtt[...,None]*U,
                 a*UV+a*b*UU+vtp[...,None]*U,VV+2*b*UV+b*b*UU+vpp[...,None]*U),axis=-2)
        six=book.unit('R912_length_root_and_positive_chart_full_physical_two_jet',key,complete)
        m=material_box(book,tt)
        return six,book.unit('R912_retracted_field_all_original_relative_gram',key,lambda:all_gram(six,m))
