"""Numerical inclusion in the actual preconditioned, mean-pose-constrained 8x256 contact spaces."""
import argparse
import json
import resource
from pathlib import Path
from types import SimpleNamespace

import contact_dense_space_correction_4f20805d as model
import numpy as np
from scipy.linalg import eigh,null_space,solve_triangular
from contact_dense_seed_residual_4f20805d import matrix,reference_stiffness,view_at
from contact_phase_analytic_source_4f20805d import AnalyticCapSpectrum
from q151_ritz import D


def ortho_operator(H,A):
    a=A/np.linalg.norm(A,axis=1)[:,None]
    q=null_space(a)
    hz=q.T@H@q
    values=eigh((hz+hz.T)/2,eigvals_only=True)
    clip=max(1.e-10,values[-1]*1.e-13)
    dummy=SimpleNamespace(size=len(H),reference_stiffness=lambda:H)
    w=model.FreeShell.whitener(dummy,A)
    s=np.linalg.svd(w,compute_uv=False)
    cut=s[0]*max(w.shape)*np.finfo(float).eps
    small=int(np.count_nonzero(values<clip))
    return q,w,dict(W_shape=list(w.shape),rank_W=int(np.sum(s>cut)),rank_cutoff=cut,least_singular=float(s[-1]),
        largest_singular=float(s[0]),condition_W=float(s[0]/s[-1]),upper_constraints=int(np.linalg.matrix_rank(a)),
        mean_pose_times_W_relative=float(np.linalg.norm(a@w,2)/(np.linalg.norm(a,2)*s[0])),
        constrained_natural_eig_min_Nmm=float(values[0]),constrained_natural_eig_max_Nmm=float(values[-1]),
        native_preconditioner_eigenvalue_floor_Nmm=clip,denominators_floored=small,
        directions_deleted_by_floor=0,all_preconditioner_columns_retained=bool(w.shape[1]==len(H)-np.linalg.matrix_rank(a)))


def relative_norm(G,base,error):
    ref=base.T@G@base
    lu,v=eigh((ref+ref.T)/2)
    cutoff=lu[-1]*max(ref.shape)*10*np.finfo(float).eps
    valid=lu>cutoff
    transform=v[:,valid]/np.sqrt(lu[valid])
    e=error@transform
    err=e.T@G@e
    return dict(target_dimension=len(lu),resolved=int(valid.sum()),min_target_eigen=float(lu[0]),
                max_target_eigen=float(lu[-1]),target_rank_cutoff=float(cutoff),
                relative_worst_norm=float(np.sqrt(max(0.,eigh((err+err.T)/2,eigvals_only=True)[-1]))))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out'):
        parser.add_argument('--'+k,type=Path,required=True)
    args=parser.parse_args()
    plan=json.loads((model.BASE/'parameters/contact_phase_halfstep_plan_4f20805d.json').read_text())
    for k,h in plan['input_sha256'].items():
        model.check(model.sha(args.cache/k)==h,'Geometry mismatch '+k)
    shell=model.FreeShell(args.cache,8,64,6,4,.6,angles=model.phase_angles(5.),grid_dir=args.grid_dir)
    sp=AnalyticCapSpectrum(model.Q151Geometry.from_cache(args.cache),model.components)
    compact,_=model.fit_factor(shell,sp);n=len(shell.basis.extra)
    en=model.Completion(compact[:,:n],compact[:,n:],sp,24,plan['relative_tolerance'])
    size=shell.size+en.r;nt=256;u=np.arange(nt)*2*np.pi/nt;g=shell.grid
    H=np.zeros((size,size)); G=np.zeros_like(H);tr=np.zeros((3,size));ro=np.zeros_like(tr);pos=np.zeros(3);total=0.;area=0.
    for chart,side,rows in model.groups(shell):
        for j in rows:
            view=view_at(shell,sp,en,chart,g.q[[j]],u,side,j)
            y=view.grid.y0
            w=np.linalg.norm(np.cross(y[1],y[2]),axis=-1)*g.w[j]*2*np.pi/nt
            z=matrix(view)
            H+=reference_stiffness(y,z,w,shell.Cm,shell.Cb)
            field=(z*np.sqrt(w)[None,:,:,None,None]).reshape(-1,size)
            G+=field.T@field;area+=w.sum()
            if side>0 and g.d[j]<=.1*D:
                ww=w.ravel();r=y[0,0]
                pos+=ww@r;total+=ww.sum()
                tr+=np.einsum('u,uck->ck',ww,z[0,0])
                for i,axis in enumerate(np.eye(3)):
                    ro[i]+=np.einsum('u,uc,uck->k',ww,np.cross(axis,r),z[0,0])
    for i,axis in enumerate(np.eye(3)):
        ro[i]-=np.cross(axis,pos/total)@tr
    A=np.vstack((tr,ro))/total
    G/=area
    old=shell.size
    qo,wo,od=ortho_operator(H[:old,:old],A[:,:old])
    qr,wr,rd=ortho_operator(H,A)
    # Orthogonal QR of the actual (scaled) rich W, then solve actual W c = old W.
    basis,R=np.linalg.qr(wr,mode='reduced')
    embed=np.pad(wo,((0,en.r),(0,0)))
    qo=np.pad(qo,((0,en.r),(0,0)))
    coefs=solve_triangular(R,basis.T@embed)
    residual=wr@coefs-embed
    output=dict(old=od,rich=rd,common_native=[8,256],physical_states_optimized=0,
        model_sources={k:model.sha(model.HERE/k) for k in (Path(__file__).name,'contact_dense_space_correction_4f20805d.py','contact_dense_seed_residual_4f20805d.py','contact_phase_source_koiter_norm_4f20805d.py','contact_phase_analytic_source_4f20805d.py','free_shell_4f20805d.py')},
        geometry_inputs=plan['input_sha256'],old_tangent_to_rich_tangent_max_principal_sine=float(np.linalg.norm(qo-qr@(qr.T@qo),2)),
        actual_old_tangent_to_rich_W_max_principal_sine=float(np.linalg.norm(qo-basis@(basis.T@qo),2)),
        representation_using_actual_W=dict(coefficient_euclidean=relative_norm(np.eye(size),embed,residual),
            natural_koiter=relative_norm(H,embed,residual),area_weighted_sixjet=relative_norm(G,embed,residual)),
        full_spectrum_dimension_from_W=int(wr.shape[1]),fd_columns_per_step=int(wr.shape[1]),
        peak_rss_kib_linux=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    model.save(args.out,output)


if __name__=='__main__':
    main()

