"""Frozen 30° state first variation on the common quadrature, streamed with exact unilateral-contact bands."""
import argparse
import json
import resource
import tempfile
from pathlib import Path
from types import SimpleNamespace

import contact_dense_space_correction_4f20805d as model
import numpy as np
from scipy.linalg import eigh,null_space
from contact_phase_analytic_source_4f20805d import AnalyticCapSpectrum
from contact_phase_source_koiter_norm_4f20805d import local_factors,weighted_rows
from contact_waist_4f20805d import Band,SIGNS,skin,rotate_z
from q151_ritz import D,ORD,Ritz,dot,forms


def reference_stiffness(y,fields,weights,cm,cb):
    _,_,normal,gamma,maps=local_factors(y,weights)
    def projection(vector,derivative):
        return np.einsum('ijc,ijck->ijk',vector,derivative).reshape(-1,fields.shape[-1])
    dp,du=fields[1:3]
    membrane=(projection(y[1],dp),.5*(projection(y[1],du)+projection(y[2],dp)),projection(y[2],du))
    bending=[projection(normal,h-q[...,None,None]*dp-u[...,None,None]*du) for h,(q,u) in zip(fields[3:],gamma)]
    return sum(v.T@v for tens,C in ((membrane,cm),(bending,cb)) for v in weighted_rows(tens,C,weights,maps))


def elastic(y,fields,coords,weights,cm,cb,with_gradient=True):
    a0,b0,_,j0=forms(y)
    ref=SimpleNamespace(ai=(a0[2]/j0**2,-a0[1]/j0**2,a0[0]/j0**2),detai=1/j0**2,weights=weights)
    body=y+fields@coords
    a,b,n,jac=forms(body)
    e=[(z-ref)/2 for z,ref in zip(a,a0)]
    k=[z-ref for z,ref in zip(b,b0)]
    um,S=Ritz.invariant(ref,e,cm)
    ub,B=Ritz.invariant(ref,k,cb)
    val=np.array([um.sum(),ub.sum()])
    if not with_gradient:
        return val
    sv,bv=([q[...,None] for q in group] for group in (S,B))
    _,p,u,r,s,t=body
    gn=bv[0]*r+2*bv[1]*s+bv[2]*t
    gc=(gn-dot(gn,n)[...,None]*n)/np.maximum(jac,1.e-18)[...,None]
    force=np.stack((sv[0]*p+sv[1]*u+np.cross(u,gc),sv[1]*p+sv[2]*u+np.cross(gc,p),bv[0]*n,2*bv[1]*n,bv[2]*n))
    return val,force.ravel()@fields[1:].reshape(-1,len(coords))


def view_at(old,sp,en,chart,q,u,side,embedded=None):
    f=old.sample(chart,q,u,side)
    if embedded is not None:
        factor=len(u)//old.grid.nt
        f.grid.y0[:,:,::factor]=old.grid.y0[:,[embedded]]
        for i,z in enumerate(old.basis.extra):
            f.basis.extra[i][:,:,::factor]=z[:,[embedded]]
    if en is not None:
        raw=sp.columns(sp.spectra(chart,q,side),u,True)
        extra=(raw@en.modes[:,:en.r]).reshape(6,len(q),len(u),3,-1)
        f.basis.extra.extend(np.moveaxis(extra,-1,0))
        f.size+=en.r
    return f


def matrix(view):
    b=view.basis
    t=np.zeros((6,len(view.grid.q),len(view.grid.u),3,view.size))
    for j,(qi,ui) in enumerate(ORD):
        modes=np.einsum('qmk,um->qumk',b.B[qi],b.H[ui]).reshape(len(view.grid.q),len(view.grid.u),-1)
        for k in range(3):
            t[j,:,:,k,k:b.size:3]=modes
    for i,h in enumerate(b.extra):
        t[...,b.size+i]=h
    return t


def scaled_gradient(H,rows,x,g):
    A=rows/np.linalg.norm(rows,axis=1)[:,None]
    q=null_space(A)
    ev,vec=eigh((q.T@H@q+(q.T@H@q).T)/2)
    cutoff=max(1.e-10,ev[-1]*1.e-13)
    W=(q@vec)/np.sqrt(np.maximum(ev,cutoff))
    h=W.T@g
    return dict(allowed=len(h),constraint_rank=int(np.linalg.matrix_rank(A)),
        raw_coefficient_gradient_l2=float(np.linalg.norm(g)),constraint_resid_inf=float(np.max(np.abs(A@x))),
        tangent_cutoff_Nmm=float(cutoff),native_whitener_clipped=int(np.sum(ev<cutoff)),
        g_scaled_inf=float(np.max(abs(h))),g_scaled_l2=float(np.linalg.norm(h)),
        basis_independent_linf_lower_bound=float(np.linalg.norm(h)/np.sqrt(len(h))),
        stationary_in_this_discretization=bool(max(abs(h))<=2.e-5))


def stream(old,sp,en,row,p,x,pad,nt):
    g=old.grid
    size=old.size+(en.r if en is not None else 0)
    xx=np.pad(x,(0,size-old.size))
    random=np.random.default_rng(15130)
    witness=random.normal(size=size);witness/=np.linalg.norm(witness)
    hs=(1.e-4,5.e-5)
    finite={h:np.zeros(2) for h in hs}
    stats=dict(h_mm=old.h,fingers=[dict(active_area_mm2=0.,active_nodes=0,peak_overlap_mm=0.,pressure_normal_force_N=0.) for _ in range(2)])
    def empty_stats():
        return dict(h_mm=old.h,fingers=[dict(active_area_mm2=0.,active_nodes=0,peak_overlap_mm=0.,pressure_normal_force_N=0.) for _ in range(2)])
    eq=old.sample('shoulder',[0.],[np.pi/2,3*np.pi/2],1)
    centers=skin(eq.grid.y0,-1,old.h)[0][0].copy()
    centers[:,1]+=SIGNS*(p.radius+pad)
    rotation=rotate_z(np.eye(3),np.deg2rad(row['theta_deg'])).T
    H=np.zeros((size,size))
    shell_energy=np.zeros(2);shell_force=np.zeros(size)
    ce=torque=0.
    cf=np.zeros(size);gc=np.zeros(2)
    pos=np.zeros(3);wtotal=0.
    trans=np.zeros((3,size));rot=np.zeros((3,size))
    def band(view,sign,weights):
        nonlocal ce,torque,cf,gc
        b=Band(view,sign,weights)
        energy,grad,force,moment,_=b.contribution(xx,rotation,np.zeros(3),centers,p.radius,p.penalty,stats)
        ce+=energy;cf+=grad;gc+=force;torque+=moment[2]
        for h in hs:
            for i,t in enumerate((-h,h)):
                value=b.contribution(xx+t*witness,rotation,np.zeros(3),centers,p.radius,p.penalty,empty_stats())[0]
                finite[h][i]+=value
    qmax=min(model.L,np.ceil(.30*g.nr/model.L)*model.L/g.nr)
    u=np.arange(nt)*2*np.pi/nt
    for chart,side,indices in model.groups(old):
        for j in indices:
            field=view_at(old,sp,en,chart,g.q[[j]],u,side,j)
            y=field.grid.y0
            weights=np.linalg.norm(np.cross(y[1],y[2]),axis=-1)*g.w[j]*(2*np.pi/nt)
            modes=matrix(field)
            energy,grad=elastic(y,modes,xx,weights,old.Cm,old.Cb)
            shell_energy+=energy;shell_force+=grad
            H+=reference_stiffness(y,modes,weights,old.Cm,old.Cb)
            for h in hs:
                for i,t in enumerate((-h,h)):
                    finite[h][i]+=sum(elastic(y,modes,xx+t*witness,weights,old.Cm,old.Cb,False))
            if side>0 and g.d[j]<=.1*D:
                w=weights.ravel();v=y[0,0]
                pos+=w@v;wtotal+=w.sum()
                trans+=np.einsum('u,uck->ck',w,modes[0,0])
                for ax,a in enumerate(np.eye(3)):
                    rot[ax]+=np.einsum('u,uc,uck->k',w,np.cross(a,v),modes[0,0])
            if chart!='shoulder' or g.q[j]>=qmax:
                band(field,(-side if chart=='shoulder' else side),weights)
    nodes,gauss=np.polynomial.legendre.leggauss(3)
    edges=np.linspace(0.,qmax,p.contact_radial+1)
    nearq=((edges[:-1,None]+edges[1:,None])/2+np.diff(edges)[:,None]*nodes/2).ravel()
    nearw=(np.diff(edges)[:,None]*gauss[None,:]/2).ravel()
    nearu=np.arange(p.contact_angular)*2*np.pi/p.contact_angular
    for side in (-1,1):
        for q,w in zip(nearq,nearw):
            field=view_at(old,sp,en,'shoulder',np.array([q]),nearu,side)
            n=field.grid.y0
            weights=np.linalg.norm(np.cross(n[1],n[2]),axis=-1)*w*(2*np.pi/len(nearu))
            band(field,-side,weights)
    center=pos/wtotal
    for i,a in enumerate(np.eye(3)):
        rot[i]-=np.cross(a,center)@trans
    A=np.vstack([trans,rot])/wtotal
    total_grad=cf+shell_force
    rec=dict(shell_native=[g.nr,nt],near_rule=[p.contact_radial,p.contact_angular],coordinates=size,
        membrane_J=shell_energy[0]/1000,bending_J=shell_energy[1]/1000,contact_J=ce/1000,
        potential_J=(sum(shell_energy)+ce)/1000,drive_torque_Nm=torque/1000,force_N=(-gc).tolist(),
        active_contact_nodes=[t['active_nodes'] for t in stats['fingers']],
        scaled_in_old_space=scaled_gradient(H[:old.size,:old.size],A[:,:old.size],x,total_grad[:old.size]),
        scaled_in_actual_space=scaled_gradient(H,A,xx,total_grad),directional_derivative_Nmm=float(total_grad@witness),
        finite_difference={str(h):float((v[1]-v[0])/(2*h)) for h,v in finite.items()},
        relative_finite_difference={str(h):float(abs((v[1]-v[0])/(2*h)-total_grad@witness)/max(abs(total_grad@witness),1.e-30)) for h,v in finite.items()})
    if en is not None:
        rec['new_coordinates_before_constraint_projection_l2']=float(np.linalg.norm(total_grad[old.size:]))
    return rec


def main():
    parse=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','archive','out'):
        parse.add_argument('--'+name,type=Path,required=True)
    a=parse.parse_args()
    plan=json.loads((model.BASE/'parameters/contact_phase_halfstep_plan_4f20805d.json').read_text())
    with tempfile.TemporaryDirectory() as temp:
        p,row,x,d,parent=model.unpack_parent(a,plan,Path(temp))
        old=model.FreeShell(a.cache,8,64,6,4,.6,angles=model.phase_angles(5.),grid_dir=a.grid_dir)
        sp=AnalyticCapSpectrum(model.Q151Geometry.from_cache(a.cache),model.components)
        out=dict(source=parent,source_index=3,source_x_sha256=model.rawsha(x),source_d_sha256=model.rawsha(d),
            archived_g_scaled_inf=row['grad_inf_scaled'],archived_potential_J=row['total_potential_J'],
            archived_torque_Nm=row['drive_torque_Nm'],physical_states_optimized=0,
            scripts_sha256={f:model.sha(model.HERE/f) for f in (Path(__file__).name,'contact_dense_space_correction_4f20805d.py','contact_phase_source_koiter_norm_4f20805d.py','contact_phase_analytic_source_4f20805d.py','contact_waist_4f20805d.py','free_shell_4f20805d.py','q151_ritz.py')})
        native=stream(old,sp,None,row,p,x,d,64)
        out['original_native']=native
        model.save(a.out,out)
        model.check(np.isclose(native['potential_J'],row['total_potential_J'],rtol=1.e-8) and np.isclose(native['drive_torque_Nm'],row['drive_torque_Nm'],rtol=1.e-8),'Original physical state did not replay')
        compact,_=model.fit_factor(old,sp);n=len(old.basis.extra)
        en=model.Completion(compact[:,:n],compact[:,n:],sp,24,plan['relative_tolerance'])
        out['common_analytic_candidate_at_saved_state']=stream(old,sp,en,row,p,x,d,256)
        out['peak_rss_kib_linux']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        model.save(a.out,out)


if __name__=='__main__':
    main()

