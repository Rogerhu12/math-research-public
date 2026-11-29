"""Analytic R847 source response from the selected paid scalar R, coefficients and original marked potential.

All geometry is on the original two finite material grids. No new QR or SVD is
used to recreate the parent's scalar solve. Energy derivative blocks absent
from the parent's checkpoint are explicit new once-only objects.
"""
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import PPoly
from scipy.linalg import solve_triangular

from r785_actual_matched_pose_search import arrays
from r809_same_surface_full_position_observer import quadrature,rigid
from r836_horizontal_dirichlet_full_qr import Material
from r836_actual_design_curvature_and_material_harmonic_rows import design
from r844_scalar_capacity_and_single_material_angle import MaterialAngle,angular_basis,marked_flux
from r847_marked_physical_source_and_radial_design import CENTRAL,SIX,lift_inner,radial_metric
from r847_world_ellipse_and_actual_angular_rim_jets import CapTrace
from r847_nonconstant_dirichlet_and_matched_cap_world_field import MaterialPosition,scalar_table,boundary_data
from r847_full_scalar_material_surface_and_two_shells import translate_caps
from r854_material_physical_row_variation import raw,row_blocks
from r854_true_support_and_length_rows import translation_caps,world_margins,world_barriers,length_rows


def height_change(sp,d,r,p):
    c,_,q=sp.components(d);lift=lift_inner(r,sp.a,sp.b)
    out=[]
    for i,j in SIX:
        item=sp.bs(r,i)@q@angular_basis(p,sp.degree,j).T
        if j==0:item+=lift[i,:,None]*c[2]
        out.append(item)
    return np.stack(out)


def radial_change(r,E0,Ep0,eta,deta):
    E,Ep,delta=radial_metric(r,E0,Ep0,eta)
    a,b=CENTRAL;t=np.clip((r-a)/(b-a),0.,1.);w=64*t**3*(1-t)**3
    wp=192*t*t*(1-t)**2*(1-2*t)/(b-a)
    speed=np.sqrt(E0)+eta*w
    dE=2*speed*deta*w
    dEp=2*deta*(w*(Ep0/(2*np.sqrt(E0))+eta*wp)+speed*wp)
    return E,Ep,delta,dE,dEp,deta*(b-a)*16/35


def metric_grid(r,p,E,dE):
    G=np.zeros((len(r),len(p),2,2))
    G[...,0,0]=E[:,None];G[...,1,1]=r[:,None]**2
    dG=np.zeros_like(G);dG[...,0,0]=dE[:,None]
    return G,dG


def restored_angle(q):
    a=MaterialAngle.__new__(MaterialAngle);a.r=q['r_fit'];a.turn=1.
    n=len(q['phi_fit']);a.n=np.rint(np.fft.fftfreq(n)*n).astype(int)
    a.primitive=PPoly.construct_fast(q['angle_polynomial'],a.r,extrapolate=False)
    a.anchor_rate=PPoly.construct_fast(q['anchor_rate'],a.r,extrapolate=False)
    a.anchor=a.anchor_rate.antiderivative();a.outer_value=a.anchor(a.r[-1])
    return a


class ActualResponse:
    def __init__(self,book,key,field,q,offset,mu,cfg):
        self.b,self.key,self.f,self.q,self.offset,self.mu,self.cfg=book,key,field,q,offset,mu,cfg
        self.sp=sp=field.space;r,p=q['r_fit'],q['phi_fit']
        if not (np.array_equal(r,field.rfit) and np.array_equal(p,field.pfit)):
            raise ValueError('different parent scalar fit grid')
        tr=sp.boundaries(q['x'],field.c0,field.opt['ellipse_scale'],field.opt['angular_certification_nodes'])
        if any(not np.array_equal(q['rim'+str(i)],v.trace.c) for i,v in enumerate(tr)):
            raise ValueError('different original true cap coefficients')
        F=self.F=MaterialPosition.__new__(MaterialPosition)
        f=F.fit=SimpleNamespace(basis=field.basis,traces=tr,r=r,phi=p,coeff=q['coeff'])
        F.widths=np.asarray(field.opt['collar_widths']);F.spin=field.opt['relative_winding']
        F.branch=tr[0].ellipse;F.anchor=float(tr[1].log_taylor(np.array([0.]))[0,0,0].imag)
        F.angle=restored_angle(q);F.sigma=q['desired_flux']
        self.zero=np.zeros(field.basis.columns);self.h=scalar_table(field.basis,r,p,self.zero,boundary_data(tr,p))
        self.rim=boundary_data(tr,p);b=scalar_table(field.basis,r,p,f.coeff,self.rim)
        self.grad=np.stack((b[1,0],b[0,1]))
        f.zr,f.zp=sp.height(q['x'],r,p)[1:3]
        E,_,_=radial_metric(r,field.Efit,field.Epfit,float(q['eta']))
        f.G,_=metric_grid(r,p,E,np.zeros_like(E))
        self.weight=np.broadcast_to(quadrature(r)[:,None]*(2*np.pi/len(p)),f.zr.shape)
        self.starts=np.arange(0,len(r),field.opt['radial_qr_block'])
        self.R=q['root_R']
        if self.R.shape!=(len(f.coeff),len(f.coeff)) or q['singular'][-1]<=0:
            raise ValueError('parent full scalar spectrum or triangular factor unavailable')
        self.cache={}
        self.state_cache={}

    def leaf(self,i):
        if i in self.cache:return self.cache[i]
        f=self.F.fit;r,p=f.r,f.phi
        s=slice(self.starts[i],min(self.starts[i]+self.f.opt['radial_qr_block'],len(r)))
        def make():
            cols,bv=f.basis.block(r[s],p)
            g=f.G[s];z,zp=f.zr[s].ravel(),f.zp[s].ravel()
            fm=Material.from_metric(g[...,0,0].ravel(),g[...,0,1].ravel(),g[...,1,1].ravel(),z,zp)
            w=self.weight[s].ravel();gr,gp=(bv[k].reshape(len(w),len(cols)) for k in (1,2))
            br,bp=(self.h[i,j,s].reshape(-1,1) for i,j in ((1,0),(0,1)))
            A=fm.energy_rows(gr,gp,w);b=fm.energy_rows(br,bp,w)
            return dict(cols=cols,gr=gr,gp=gp,br=br,bp=bp,A=A,w=w,
                        residual=A@f.coeff[cols]+b[:,0],**{'material_'+k:v for k,v in vars(fm).items()})
        q=arrays(self.b,self.key+f'_analytic_unstored_energy_block_{i}',make)
        fm=Material(**{k[9:]:v for k,v in q.items() if k.startswith('material_')})
        self.cache[i]=(s,q,fm)
        return self.cache[i]

    def input_direction(self,d):
        f=self.F.fit;sp=self.sp;c,de,_=sp.components(d);r,p=f.r,f.phi
        dc=complex(c[0],c[1]);delta=[]
        for i,t in enumerate(f.traces):
            coeff=np.zeros_like(t.trace.c)
            if i==0:coeff[0,t.trace.n==0]=dc
            delta.append(CapTrace(t.trace.n,coeff))
        inp=dict(boundary=delta,pose=(dc,0j,0j))
        rims=boundary_data(f.traces,p,inp);u=height_change(sp,d,r,p)
        E,_,_,dE,_,_=radial_change(r,self.f.Efit,self.f.Epfit,float(self.q['eta']),de)
        _,dG=metric_grid(r,p,E,dE)
        du0=scalar_table(f.basis,r,p,self.zero,rims)
        force=np.zeros_like(f.coeff)
        for i in range(len(self.starts)):
            s,v,fm=self.leaf(i);cols=v['cols'];a=dG[s]
            w=v['w'];lw,dbeta=fm.derivative(a[...,0,0].ravel(),a[...,0,1].ravel(),a[...,1,1].ravel(),
                                            u[1,s].ravel(),u[2,s].ravel())
            args=(w,np.zeros_like(w),lw,dbeta)
            dA=fm.row_derivative(v['gr'],v['gp'],0.,0.,*args)
            db=fm.row_derivative(v['br'],v['bp'],du0[1,0,s].reshape(-1,1),du0[0,1,s].reshape(-1,1),*args)[:,0]
            force[cols]-=dA.T@v['residual']+v['A'].T@(db+dA@f.coeff[cols])
        # Uses retained R and R^T, never forms A^T A. Expose linearized flux for the independent check.
        coeff=solve_triangular(self.R,solve_triangular(self.R,force,trans='T'))
        du=scalar_table(f.basis,r,p,coeff,rims)
        _,ds=marked_flux(f.G,f.zr,f.zp,self.grad,-1.,(dG,u[1],u[2],np.stack((du[1,0],du[0,1])),0.))
        anchor=float(boundary_data(f.traces,np.array([0.]),inp)[1][0,0,0].imag)
        return dict(input=inp,coeff=coeff,angle=MaterialAngle(r,p,ds,variation=True),
                    anchor=anchor,sigma=ds),force

    def local(self,d,label='work'):
        f=self.f;q=self.q;sp=self.sp;r,p,_,E0,Ep0=sp.src.records[label]
        dc,de,_=sp.components(d);direc,force=self.input_direction(d)
        z=sp.height(q['x'],r,p);dz=height_change(sp,d,r,p)
        v=self.F.read(r,p,z,direc,dz)
        world=v['world']+(1.-self.mu)*self.offset[label] if self.mu!=1 else v['world']
        dw=v['dworld'];log=v['log_chart'];dl=v['dlog_chart']
        E,Ep,L,dE,dEp,dL=radial_change(r,E0,Ep0,float(q['eta']),de)
        G,_,lo,K=design(world,r,E,Ep,1.);_,dG=metric_grid(r,p,E,dE)
        dlo=np.zeros_like(lo);dlo[...,0,0]=dEp[:,None]/2.
        dK=((dEp/E**2-2*Ep*dE/E**3)/(2*r))[:,None]
        desired,ds=marked_flux(G,z[1],z[2],log[[1,2]].real,-1.,
                              (dG,dz[1],dz[2],dl[[1,2]].real,0.))
        conj=log[[1,2]].imag-desired;dconj=dl[[1,2]].imag-ds
        dconj[0]=(dconj[0]-.5*conj[0]*(dE/E)[:,None])/np.sqrt(E)[:,None]
        conj[0]/=np.sqrt(E)[:,None];conj[1]/=r[:,None];dconj[1]/=r[:,None]
        fac=self.mu*self.cfg['conjugate_weight']*self.cfg['physical_length_scale']
        jet=raw(world,dw,G,dG,lo,dlo,K,dK,f.theta,self.cfg['curvature_soft_guard'])
        mass=quadrature(r)[:,None]*r[:,None]*np.sqrt(E[:,None])
        vals,col,blocks=row_blocks(mass,G,dG,jet,self.cfg,(fac*conj,fac*dconj))
        zerr=f.info['zerr'];C=q['center'];caps=translate_caps(f.info['caps'],f.c0,C)
        dcaps=translation_caps(f.info['caps'],caps,f.c0,C,dc)
        a,b=f.info['hard_radii']
        I=rigid(a,p,f.theta,C,0.)[0];O=rigid(b,p,0.,np.zeros(3),0.)[0]
        pts=np.concatenate((I[None],world[0],O[None]))
        dp=np.concatenate((np.broadcast_to(dc,I.shape)[None],dw[0],np.zeros_like(O)[None]))
        tail=world_barriers(world_margins(pts,dp,C,dc,f.theta,zerr,dcaps),self.cfg['world_weight'])
        ly,lcol=length_rows(f.info['S']+L-zerr,dL,C,dc,f.theta,self.cfg['world_weight'])
        return dict(rows=np.r_[vals,ly,tail['rows']],column=np.r_[col,lcol,tail['d']],
                    signed_world_left=tail['left'],signed_world_right=tail['right'],
                    world_margins=tail['margins'],world_branch=tail['nondifferentiable_in_this_direction'],
                    blocks=np.array([v[1] for v in blocks]+[len(ly),len(tail['rows'])]),
                    scalar_coefficient_direction=direc['coeff'],linearized_flux_force=force)
