"""Natural-state Koiter energetic size of the source extension approximation and discarded directions."""
import argparse
import json
import resource
from pathlib import Path

import contact_dense_space_correction_4f20805d as model
import numpy as np
from contact_phase_analytic_source_4f20805d import AnalyticCapSpectrum
from contact_phase_source_subspace_stream_4f20805d import old_columns
from q151_ritz import NU,forms


def local_factors(y,area):
    metric,curvature,normal,jac=forms(y)
    ai=(metric[2]/jac**2,-metric[1]/jac**2,metric[0]/jac**2)
    gq=ai[0][...,None]*y[1]+ai[1][...,None]*y[2]
    gu=ai[1][...,None]*y[1]+ai[2][...,None]*y[2]
    gamma=[(np.sum(gq*h,axis=-1),np.sum(gu*h,axis=-1)) for h in y[3:]]
    x=np.sqrt(ai[0]).ravel()
    z=1/(jac.ravel()*x)
    maps=[w.reshape(-1,1) for w in (x,ai[1].ravel()/x,z)]
    return metric,curvature,normal,gamma,maps


def weighted_rows(tensor,coefficient,area,maps):
    e11,e12,e22=tensor
    x,y,z=maps
    h11=x*x*e11+2*x*y*e12+y*y*e22
    h22=z*z*e22
    h12=x*z*e12+y*z*e22
    w=(2*coefficient*area).reshape(-1,1)
    return (np.sqrt(.5*(1+NU)*w)*(h11+h22),np.sqrt(.5*(1-NU)*w)*(h11-h22),np.sqrt(2*(1-NU)*w)*h12)


def grams(y,fields,weights,cm,cb):
    a,b,n,gamma,maps=local_factors(y,weights)
    def dot(v,w):
        return np.einsum('ijc,ijck->ijk',v,w).reshape(-1,fields.shape[-1])
    dp,du=fields[1:3]
    membrane=(dot(y[1],dp),.5*(dot(y[1],du)+dot(y[2],dp)),dot(y[2],du))
    bend=[dot(n,w-gq[...,None,None]*dp-gu[...,None,None]*du) for w,(gq,gu) in zip(fields[3:],gamma)]
    mats=[sum(x.T@x for x in weighted_rows(t,C,weights,maps)) for t,C in ((membrane,cm),(bend,cb))]
    direct={}
    for h in (1.e-3,1.e-4):
        energy=np.zeros(2)
        for sign in (-1,1):
            aa,bb,_,_=forms(y+sign*h*fields[...,0])
            for i,(now,reference,scale,C) in enumerate(((aa,a,.5,cm),(bb,b,1.,cb))):
                tens=[(scale*(v-u)).reshape(-1,1) for v,u in zip(now,reference)]
                energy[i]+=sum(float((z*z).sum()) for z in weighted_rows(tens,C,weights,maps))*.5
        direct[h]=energy/(h*h)
    return mats,direct


def report(G,reference,error):
    n=G[reference,reference];e=G[error,error]
    lam,v=np.linalg.eigh((n+n.T)/2)
    top=max(float(lam[-1]),0.)
    cutoff=top*max(100*len(lam)*np.finfo(float).eps,1.e-14)
    valid=lam>cutoff
    if valid.any():
        w=v[:,valid]/np.sqrt(lam[valid])
        t=w.T@e@w
        ratio=float(np.sqrt(max(np.linalg.eigvalsh((t+t.T)/2)[-1],0.)))
    else:
        ratio=None
    return dict(directions=len(lam),target_energy_gram_rank=int(valid.sum()),eigenvalue_cutoff_Nmm=cutoff,
        min_target_eigenvalue_Nmm=float(lam[0]),max_target_eigenvalue_Nmm=top,
        max_unit_coefficient_error_quadratic_J=.5*max(0.,float(np.linalg.eigvalsh((e+e.T)/2)[-1]))/1000,
        max_individual_error_quadratic_J=.5*max(0.,float(np.diag(e).max()))/1000,
        relative_energy_norm_on_resolved_target=ratio)


def run(cache,grid,plan,out):
    shell=model.FreeShell(cache,8,64,6,4,.6,angles=model.phase_angles(5.),grid_dir=grid)
    sp=AnalyticCapSpectrum(model.Q151Geometry.from_cache(cache),model.components)
    compact,area=model.fit_factor(shell,sp)
    n=len(shell.basis.extra);g=shell.grid
    en=model.Completion(compact[:,:n],compact[:,n:],sp,24,plan['relative_tolerance'])
    tail=en.modes.shape[1]-en.r
    dim=142+2*tail
    gram={c:np.zeros((2,dim,dim)) for c in ('shoulder','cap')}
    direct={h:np.zeros(2) for h in (1.e-3,1.e-4)}
    u=np.arange(256)*2*np.pi/256
    for chart,side,rows in model.groups(shell):
        for idx in rows:
            q=g.q[[idx]]
            sample=shell.sample(chart,q,u,side)
            old=old_columns(sample.basis.extra).reshape(6,1,256,3,-1)
            old[:,:,::4]=old_columns(shell.basis.extra,[idx]).reshape(6,1,64,3,-1)
            old=old.reshape(-1,n)
            y=sample.grid.y0
            y[:,:,::4]=g.y0[:,[idx]]
            w=np.linalg.norm(np.cross(y[1],y[2]),axis=-1)*g.w[idx]*(2*np.pi/256)
            f=sp.columns(sp.spectra(chart,q,side),u,True)
            target=f@en.unit
            error=old@en.unit_old+(f@en.modes[:,:en.r])@en.unit_new-target
            near=f@en.modes[:,en.r:]
            missing=old@en.old_tail-near
            fields=np.column_stack((target,error,near,missing)).reshape(6,1,256,3,dim)
            mats,finite=grams(y,fields,w,shell.Cm,shell.Cb)
            gram[chart]+=mats
            for h in direct:
                direct[h]+=finite[h]
    gram['entire_shell']=gram['shoulder']+gram['cap']
    result={}
    for chart,data in gram.items():
        result[chart]={}
        for kind,matrix in [('membrane',data[0]),('bending',data[1]),('total',data.sum(axis=0))]:
            result[chart][kind]=dict(all_71_source=report(matrix,slice(71),slice(71,142)),
                                    discarded_near_intersection=report(matrix,slice(142,142+tail),slice(142+tail,dim)))
    truth=gram['entire_shell'][:,0,0]
    checks={str(h):dict(finite_difference_Nmm=z.tolist(),analytic_Nmm=truth.tolist(),
        relative=((z-truth)/truth).tolist()) for h,z in direct.items()}
    model.save(out,dict(reference='Natural stress-free H150, PA12 h=.6 mm. Energies are one half of v.T H0 v in joules; H0 is the natural elastic potential Hessian only. This test is independent of the constrained Hessian and contact residual at 30 degrees.',native=[8,256],old_dof=shell.size,added_dof=en.r,near_intersection_count=tail,
        training_area_ratio=area,physical_states_optimized=0,norms=result,physical_energy_check=checks,
        plan_geometry_hashes=plan['input_sha256'],scripts_sha256={name:model.sha(model.HERE/name) for name in (Path(__file__).name,'contact_phase_analytic_source_4f20805d.py','contact_phase_cap_spectrum_4f20805d.py','contact_phase_source_subspace_stream_4f20805d.py','ritz_tangent.py')},
        native_sixjet_rank_reference='contact_phase_analytic_cap_candidate_4f20805d.json',peak_rss_kib_linux=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache',type=Path,required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    plan=json.loads((model.BASE/'parameters/contact_phase_halfstep_plan_4f20805d.json').read_text())
    run(args.cache,args.grid_dir,plan,args.out)

