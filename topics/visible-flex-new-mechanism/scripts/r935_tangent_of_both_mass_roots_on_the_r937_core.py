"""Directional derivatives of the physical area root, positive density calibration and both angular marginals."""
import numpy as np
from r885_complete_named_scientific_operands import aid
from r930_registered_cartesian_surface_and_full_orbit import correction
from r933_positive_fourier_density_and_both_marginals import (
    Field,free_density,frequencies,h_basis,prod,plus,reparam)
from r933_whole_area_world_and_shared_frozen_metric import twist_function


def area_diff(Y,V):
    a,b,aa,ab=(Y[...,i,:] for i in (1,2,3,4))
    u,v,uu,uv=(V[...,i,:] for i in (1,2,3,4))
    c=np.cross(a,b);cx=np.cross(aa,b)+np.cross(a,ab)
    dc=np.cross(u,b)+np.cross(a,v)
    dcx=np.cross(uu,b)+np.cross(aa,v)+np.cross(u,ab)+np.cross(a,uv)
    mu=np.linalg.norm(c,axis=-1)
    if not np.isfinite(mu).all() or np.min(mu)<=0:raise ArithmeticError('positive physical area required')
    n=c/mu[...,None];dm=np.sum(n*dc,axis=-1);mx=np.sum(n*cx,axis=-1)
    dn=(dc-dm[...,None]*n)/mu[...,None]
    return mu,mx,dm,np.sum(dn*cx+n*dcx,axis=-1)


def direct(W,d,x,p):
    x,p=np.broadcast_arrays(np.asarray(x,float),np.asarray(p,float))
    if hasattr(W,'shape_direction'):return W.shape_direction(d,x,p)
    return W.book.unit('area_direct_named_cartesian_mode_at_the_actual_material_labels',
        [list(map(list,W.labels)),aid(d),aid(x),aid(p)],lambda:correction(W.labels,d,x,p))


class SpatialVariation:
    def __init__(self,W,d):
        self.W=W;self.d=np.asarray(d,float);self.dlambda=0.
        self.projected=hasattr(W,'shooting')
        if self.projected and np.any(d):
            G=W.shooting();x,p=G.u[:,None],G.p[None,:]
            mu,mx,dmu,dmx=area_diff(W.raw(x,p),direct(W,d,x,p));root=W.root()['quadrature_result']
            if root['slope']<=0:raise ArithmeticError('true local area branch unavailable')
            self.dlambda=-float(np.sum(dmu*G.weight))/root['slope']
    def field(self,x,p):
        x,p=np.broadcast_arrays(np.asarray(x,float),np.asarray(p,float))
        v=direct(self.W,self.d,x,p)
        if not self.dlambda:return v
        if hasattr(self.W,'area_direction'):return v+self.dlambda*self.W.area_direction(x,p)
        from r935_signed_physical_area_and_complete_closed_spatial_six import from_parent
        return v+self.dlambda*from_parent(self.W.input,x,p)


def dfit(W,sp):
    data=W.density_data();r=data['receipt'];cfg=W.rule
    cuts=r['knots'];H=r['common_square_root_jets'];m=cfg['harmonics'];delta=cfg['delta']
    count=cfg['angle_count'];offset=cfg['angle_offset']
    p=2*np.pi*(np.arange(count)+offset)/count
    xx,pp=cuts[:,None],p[None,:]
    mu,mx,dmu,dmx=area_diff(W.raw(xx,pp),sp.field(xx,pp))
    h=np.sqrt(mu-delta);dh=dmu/(2*h)
    dx=dmx/(2*h)-mx*dh/(2*h*h)
    shift=np.exp(-2j*np.pi*np.arange(-m,m+1)*offset/count)
    z=frequencies(dh,m)*shift;zx=frequencies(dx,m)*shift
    z[[0,-1]]=0.;zx[[0,-1]]=0.
    zxx=np.gradient(zx,cuts,axis=0,edge_order=2)
    if getattr(W,'imposed_density_jet_orders',lambda:2)()==3:zxx[[0,-1]]=0.
    dH=np.stack((z,zx,zxx),axis=1)
    dH[:,:,m]=dH[:,:,m].real
    for j in range(1,m+1):
        v=.5*(dH[:,:,m+j]+np.conj(dH[:,:,m-j]))
        dH[:,:,m+j]=v;dH[:,:,m-j]=np.conj(v)
    coeff=[];square=[]
    for i,(a,b) in enumerate(zip(cuts[:-1],cuts[1:],strict=True)):
        h0=h_basis(a,b,H[i],H[i+1]);hd=h_basis(a,b,dH[i],dH[i+1])
        coeff.append(2*prod(h0,hd));square.append(prod(h0,h0))
    du=Field(cuts,coeff)
    if not sp.projected:return du,0.
    from r935_area_projected_world_and_calibrated_material import window
    cal=data['calibration'];eps=cal['epsilon'];k=cal['lambda_density'];cuts=data['cuts']
    u=Field(r['knots'],square).refine(cuts);du=du.refine(cuts);w=window(cuts,eps)
    t=[prod(f,d) for f,d in zip(w,du.parts,strict=True)]
    tt=[prod(f,d) for f,d in zip(w,t,strict=True)]
    db=Field(cuts,t).column[du.m].real;dc=Field(cuts,tt).column[du.m].real
    dk=-(du.column[du.m].real+2*k*db+k*k*dc)/(2*(cal['b']+k*cal['c']))
    one=np.ones((1,1),complex);result=[]
    for z,d,f in zip(u.parts,du.parts,w,strict=True):
        b=plus(one,k*f)
        result.append(plus(prod(prod(b,b),d),2*dk*prod(prod(b,f),z)))
    return Field(cuts,result),float(dk)


def selector_pair(m,dm,e):
    g=np.array([0.,0.,0.,10.,-15.,6.],complex)[:,None]
    ss=[];ds=[]
    for a,b,r,d in zip(m.cuts[:-1],m.cuts[1:],m.parts,dm.parts,strict=True):
        if b<=e:f=reparam(g,a/e,(b-a)/e)
        elif a>=1-e:f=reparam(g,(1-a)/e,-(b-a)/e)
        else:f=np.ones((1,1),complex)
        ss.append(prod(f,r));ds.append(prod(f,d))
    s=Field(m.cuts,ss);dd=Field(m.cuts,ds);mass=s.column[0].real;change=dd.column[0].real
    return Field(m.cuts,[r/mass for r in ss]),Field(m.cuts,[plus(z/mass,-r*change/mass**2) for z,r in zip(ds,ss,strict=True)])


def derivatives(W,d):
    nq=len(W.q);v=np.asarray(d,float)
    if len(v)!=nq+len(W.area):raise ValueError('direction size differs from current model')
    sp=SpatialVariation(W,v[:nq]);chart=W.prepared();U,N=chart.nu,chart.n;m=W.mass();cuts=m.cuts
    if np.any(v[:nq]):du,dk=dfit(W,sp);du=du.refine(cuts)
    else:du=Field(cuts,[np.zeros_like(c) for c in U.parts]);dk=0.
    dm=Field(cuts,[np.zeros_like(c) for c in m.parts])
    if W.frozen is None:
        dm=Field(cuts,[r[:,du.m:du.m+1] for r in du.parts])
    elif not sp.projected and np.any(v[:nq]):
        m0=W.frozen.mass().refine(cuts)
        s0,_=selector_pair(m0,dm,W.rule['edge_window'])
        dm=Field(cuts,[r*du.column[du.m].real for r in s0.parts])
    w,dw=selector_pair(m,dm,W.rule['edge_window'])
    col=U.column.copy();col[U.m]=0.;dc=du.column.copy();dc[du.m]=0.
    fam=W.density_family() if hasattr(W,'density_family') else [(k,j) for kind,j,k in W.control if kind=='redistribution']
    coeff=v[nq:nq+len(fam)];parts=[]
    for a,b,r,s,ds in zip(cuts[:-1],cuts[1:],dm.parts,w.parts,dw.parts,strict=True):
        parts.append(plus(plus(r,plus(ds*col[None,:],s*dc[None,:])),getattr(W,'local_density',free_density)(fam,coeff,a,b)))
    return sp,du,Field(cuts,parts),dm,twist_function(v[nq+len(fam):],0),dk
