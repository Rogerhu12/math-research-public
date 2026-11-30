"""One global Cartesian field on the broad planar annulus, curved cap, C sleeve and distal pose."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import frame_target
from r935_whole_core_sparse_cartesian_spline_differential import scaled
from r940b_distributed_Gauss_two_jet_and_complete_normal_circle_spatial_projection import MaterialSpace,Field,macro_rows,flatten
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import reference,L,UPPER
from r940_common_center_support_and_inverse_radial_cartesian_shapes import Basis,Radial
from r940c_first_full_registered_spatial_fit_on_the_independent_constricted_material import restore_b
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import Registered,Source,ID
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured
import json


class SurfaceSpace:
    def __init__(self,breaks,count):
        self.raw=MaterialSpace(breaks,count);self.size=self.raw.size;self.end=breaks[-1]
    def at(self,k,t,p):
        if k.startswith('lower'):
            return self.raw.at(k,t,p)
        rr=reference(k,t,np.zeros_like(t));r,rt,_,rtt,_,_=rr[:,:,0].T
        z,zt,_,ztt,_,_=rr[:,:,2].T
        x=r-1.15+1.24-z;dx=rt-zt;d2=rtt-ztt
        inside=(x>=0.)&(x<=self.end);u=np.clip(x,0.,self.end)
        m,my,mp,myy,myp,mpp=self.raw.at('tube',u,p)
        return [m,scaled(my,inside*dx),mp,scaled(myy,inside*dx**2)+scaled(my,inside*d2),
                scaled(myp,inside*dx),mpp]


def end():return float(2.37-1.15+1.24-reference('tube',np.array([L]),np.array([0.]))[0,0,2])


def restore_C_last(src,donor):
    f=next(src.rglob('r940c-actual-inverse-radial-spatial-state.npz'))
    meta=json.loads(f.with_name('summary.json').read_text())
    if not meta['complete'] or meta['material']!=ID:raise ValueError('wrong C reconstruction metadata')
    w,_=restore_b(donor)
    with np.load(f,allow_pickle=False) as pack:a={k:pack[k].copy() for k in pack.files}
    w=Registered(Source(w),a['q'])
    for i in range(len(meta['accepted'])):
        j=str(i);rec=[(str(k),*r) for k,r in zip(a['patch_'+j],a['radial_angular_parameters_'+j],strict=True)]
        w=Radial(w,Basis(rec),a['co_'+j],a['center_'+j])
    return w,meta,a


class Shoulder:
    def __init__(self,w,width):self.w=w;self.width=width
    def six(self,k,t,p):
        Y=self.w.six(k,t,p)
        if k.startswith('lower'):return np.zeros_like(Y)
        diff=reference(k,t,p)-Y
        if k!='tube':return diff
        x=np.clip(t/self.width,0,1)
        b=1-x**4*(35+x*(-84+x*(70-20*x)))
        d=-140*x**3*(1-x)**3/self.width;dd=-420*x*x*(1-x)**2*(1-2*x)/self.width**2
        out=b[:,None,None]*diff
        out[:,1]+=d[:,None]*diff[:,0];out[:,3]+=2*d[:,None]*diff[:,1]+dd[:,None]*diff[:,0]
        out[:,4]+=d[:,None]*diff[:,2]
        return out


@measured('C_upper_open_shoulder_core_and_distal_Cartesian_space_full_Gauss_and_Gram_fit')
def fit(w,space,groups,geometry):
    sites=[]
    for group in groups:
        for k,t,p,g in group:
            ref=reference(k,t,np.zeros_like(p));r,rt,_,rtt,_,_=ref[:,:,0].T
            z,zt,_,ztt,_,_=ref[:,:,2].T
            m=np.hypot(rt,zt);mp=(rt*rtt+zt*ztt)/m
            if np.any(m<=0.) or np.any(r<=0.):raise ValueError('a fitted cap row is not regular in this chart')
            K=-(rtt*m-rt*mp)/(r*m**3)
            # At the reflected lower cap the reference radius is the magnitude of the horizontal derivative.
            Y=w.six(k,t,p);V=np.stack((Y[:,1]/m[:,None],Y[:,2]/r[:,None]),axis=1)
            H=np.stack(((Y[:,3]-(mp/m)[:,None]*Y[:,1])/(m*m)[:,None],
                    (Y[:,4]-(rt/r)[:,None]*Y[:,2])/(m*r)[:,None],
                    (Y[:,5]+(r*rt/m**2)[:,None]*Y[:,1])/(r*r)[:,None]),axis=1)
            _,ay,ap,ayy,ayp,app=space.at(k,t,p)
            op=[scaled(ay,1/m),scaled(ap,1/r),scaled(ayy-scaled(ay,mp/m),1/m**2),
                scaled(ayp-scaled(ap,rt/r),1/(m*r)),scaled(app+scaled(ay,r*rt/m**2),1/r**2)]
            v=np.unique(t);dv=np.gradient(v) if len(v)>1 else np.ones_like(v)
            ri=np.searchsorted(v,t);wt=dv[ri]*m*r/np.bincount(ri)[ri]
            wt/=wt.sum()
            sites.append((V,H,K,wt,op))
    V=np.concatenate([a[0] for a in sites]);H=np.concatenate([a[1] for a in sites])
    K=np.concatenate([a[2] for a in sites]);wt=np.concatenate([a[3] for a in sites]);wt/=wt.sum()
    op=[sparse.vstack([s[4][i] for s in sites]).tocsr() for i in range(5)]
    macro,info=macro_rows(w,space,groups[0],dict(held=geometry['held'],sampled_D=geometry['D0']))
    fields=[];rep=[]
    for rho in (.13,.43,.78):
        B,HS,point,diag=frame_target(V,H,K,.975/(.1*geometry['D0']),rho,3)
        q=wt*(.22+np.minimum(12.,point/max(1e-9,np.average(point,weights=wt))));q=np.sqrt(q/q.sum())
        fac=(1.,1.,rho,np.sqrt(2)*rho,rho);res=np.concatenate((B-V,HS-H),axis=1)
        Q=sparse.vstack([scaled(m,q*s) for m,s in zip(op,fac,strict=True)],format='csr')
        c=np.concatenate([q[:,None]*s*res[:,j] for j,s in enumerate(fac)])
        A=sparse.block_diag((Q,Q,Q),format='csr')
        for macro_weight in (.12,1.2):
            W=sparse.vstack((A,macro*macro_weight),format='csr');rhs=np.r_[flatten(c),0.]
            a=lsmr(W,rhs,damp=.006,atol=2e-8,btol=2e-8,maxiter=350);co=a[0].reshape(3,space.size).T
            co*=min(1.,.48/max(1e-10,np.linalg.norm(co,axis=1).max()))
            fields.append(Field(space,co))
            rep.append(dict(rho=rho,gram_macro_weight=macro_weight,global_shape_dof=len(a[0]),frame=diag,
                macro=info,before=float(rhs@rhs),after=float(np.sum((W@flatten(co)-rhs)**2))))
    return fields,rep
