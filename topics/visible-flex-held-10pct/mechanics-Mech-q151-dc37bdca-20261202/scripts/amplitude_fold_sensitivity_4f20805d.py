"""Audit radial-fold Schur derivatives at the exact signed K21 center without solving a new section."""
import argparse
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace

import numpy as np
from scipy.linalg import eigh

from amplitude_fold_archive_readback_4f20805d import recover
from amplitude_grid_correct_4f20805d import save
from amplitude_paths_4f20805d import PathSolver,provenance
from free_shell_4f20805d import E,NU,FreeShell


SOURCE=('46931697963','fold-a90-K21','15653395019',
        'fe0ea407e509a206a5af0f3fb96567e20ca4f65d2f74f631e84c33990e4e4312')
EXPECTED_FOLD='668f51f88ff7c061280ef79e34daba53fbbdaecf8ff79a36f58cbe9ac78afa32'
EXPECTED_X='185d41a850ba51d5b82e2cd83047e56eb8444d87c9ff4076f7330c4205d89477'


@contextmanager
def material(s,h,derivative=False):
    old=(s.h,s.Cm,s.Cb)
    s.h=h
    cm=E*h/(2*(1-NU**2))
    cb=E*h**3/(24*(1-NU**2))
    s.Cm=s.s.Cm=cm/h if derivative else cm
    s.Cb=s.s.Cb=3*cb/h if derivative else cb
    try:
        yield
    finally:
        s.h,s.Cm,s.Cb=old
        s.s.Cm,s.s.Cb=s.Cm,s.Cb


def immediate_action(s,x,v):
    # Its closure captures stresses but reads material coefficients again in
    # the constitutive variation. Complete the action before switching h.
    return s.hessian_action(x)(v)


def difference(x,y,floor):
    return float(abs(x-y)/max(abs(x),abs(y),floor))


def diagnose(s,solver,x,degree,C,h,fractions):
    """Assemble once on a fixed-C stationary section; the control C is in mm."""
    off,rows,_,_,_,lift,D,_=solver.control(degree,True)
    p=lift[:,0]
    with material(s,h):
        energy,g=s.energy_gradient(x)
        full=s.hessian_action(x)
        projected=np.column_stack([D.T@full(d) for d in D.T])
        Hp=full(p)
        del full
        norm=max(1e-30,np.linalg.norm(projected))
        skew=float(np.linalg.norm(projected-projected.T)/norm)
        val,V=eigh((projected+projected.T)/2)
        if val[0]<=1e-7 or skew>1e-8:
            raise ValueError(f'Invalid transverse Hessian: minimum={val[0]:g}, relative skew={skew:g}')
        def inverse(rhs):
            return V@((V.T@rhs)/val)
        a=p-D@inverse(D.T@Hp)
        Ha=immediate_action(s,x,a)
        k=float(a@Ha)
        r=float(p@g)
        with material(s,h,True):
            gh=s.energy_gradient(x)[1]
            Hha=immediate_action(s,x,a)
        b=-D@inverse(D.T@gh)
        Hb=immediate_action(s,x,b)
        rh=float(a@gh)
        raw=dict(h_mm=h,C_mm=C,C_over_C0=C/s.natural_C,energy_J=energy/1000,
            r_N=r,k_N_per_mm=k,projected_gradient_inf=float(abs(D.T@g).max()),
            frame_residual=float(abs(s.gauge@x).max()),control_residual_mm=float(abs(off+rows@x-[C,0]).max()),
            transverse_min=float(val[0]),transverse_max=float(val[-1]),negative=int(np.sum(val< -1e-7)),
            transverse_dimension=len(val),transverse_relative_skew=skew,
            r_h_N_per_mm=rh,r_h_via_fixed_lift=float(p@(gh+Hb)),
            k_via_fixed_lift=float(p@Ha),k_h_explicit_N_per_mm2=float(a@Hha),
            control_of_dX_dC=(rows@a).tolist(),control_of_dX_dh=(rows@b).tolist(),
            frame_of_dX_dC=float(abs(s.gauge@a).max()),frame_of_dX_dh=float(abs(s.gauge@b).max()),
            transversality_dX_dC=float(np.linalg.norm(D.T@Ha,np.inf)),
            transversality_dX_dh=float(np.linalg.norm(D.T@(gh+Hb),np.inf)))
        levels=[]
        for f in fractions:
            dh=f*h
            dc=f*s.natural_C
            Ct,Cm=x+dc*a,x-dc*a
            ht,hm=x+dh*b,x-dh*b
            # Partial geometric third variation in the original h material.
            Apos=immediate_action(s,Ct,a)
            Aneg=immediate_action(s,Cm,a)
            aaC=(Apos-Aneg)/(2*dc)
            kac=float(a@aaC)
            cross_permuted=float(b@aaC)
            geom_h=float(a@(immediate_action(s,ht,a)-immediate_action(s,hm,a))/(2*dh))
            kh=float(a@Hha)+geom_h
            rc=float(p@(s.energy_gradient(Ct)[1]-s.energy_gradient(Cm)[1])/(2*dc))
            with material(s,h+dh):
                gp=s.energy_gradient(ht)[1]
                Hap=immediate_action(s,ht,a)
            with material(s,h-dh):
                gm=s.energy_gradient(hm)[1]
                Ham=immediate_action(s,hm,a)
            rh_fd=float(p@(gp-gm)/(2*dh))
            kh_joint=float(a@(Hap-Ham)/(2*dh))
            levels.append(dict(fraction=f,dh_mm=dh,dC_mm=dc,k_C_N_per_mm2=kac,
                k_h_N_per_mm2=kh,k_h_joint_fd_N_per_mm2=kh_joint,
                r_C_tangent_fd_N_per_mm=rc,r_h_joint_fd_N_per_mm=rh_fd,
                third_aab_N_per_mm2=geom_h,third_aba_N_per_mm2=cross_permuted))
        keys=('k_C_N_per_mm2','k_h_N_per_mm2','k_h_joint_fd_N_per_mm2','r_C_tangent_fd_N_per_mm',
              'r_h_joint_fd_N_per_mm','third_aab_N_per_mm2','third_aba_N_per_mm2')
        coarse,fine=levels
        ext={key:(4*fine[key]-coarse[key])/3 for key in keys}
        # A nearly zero k at the fold is compared absolutely as well. This
        # diagnostic does not relax the original r/k or side-margin gates.
        changes={key:dict(absolute=abs(fine[key]-coarse[key]),
                          relative=difference(fine[key],coarse[key],1e-12)) for key in keys}
        cross={
          'r_h_vs_joint_fd':difference(rh,ext['r_h_joint_fd_N_per_mm'],1e-12),
          'k_h_vs_joint_fd':difference(ext['k_h_N_per_mm2'],ext['k_h_joint_fd_N_per_mm2'],1e-12),
          'third_derivative_permutation':difference(ext['third_aab_N_per_mm2'],ext['third_aba_N_per_mm2'],1e-12),
          'r_C_vs_k_absolute_N_per_mm':abs(k-ext['r_C_tangent_fd_N_per_mm']),
          'r_C_vs_k_relative':difference(k,ext['r_C_tangent_fd_N_per_mm'],1e-12),
          'r_h_via_two_lifts':difference(rh,raw['r_h_via_fixed_lift'],1e-12),
          'k_via_two_lifts_absolute_N_per_mm':abs(k-raw['k_via_fixed_lift'])}
        J=np.array([[rh,k*s.natural_C],[ext['k_h_N_per_mm2'],ext['k_C_N_per_mm2']*s.natural_C]])
        update=np.linalg.solve(J,-np.array([r,k]))
        raw.update(finite_difference_levels=levels,richardson=ext,two_level_changes=changes,
            derivative_consistency=cross,Jacobian_columns_h_mm_C_fraction=J.tolist(),
            predicted_delta_h_mm=float(update[0]),predicted_delta_C_over_C0=float(update[1]),
            predicted_relative_delta_h=float(update[0]/h),
            Jacobian_condition_after_scaling_h_by_center=float(np.linalg.cond(J@np.diag([h,1.]))))
        raw['derivative_2pct']=all(changes[key]['relative']<=.02 for key in
               ('k_C_N_per_mm2','k_h_N_per_mm2','r_h_joint_fd_N_per_mm','third_aab_N_per_mm2','third_aba_N_per_mm2')) and all(
               cross[key]<=.02 for key in ('r_h_vs_joint_fd','k_h_vs_joint_fd','third_derivative_permutation','r_h_via_two_lifts'))
        raw['all_reported_FD_quantities_pointwise_2pct']=all(v['relative']<=.02 for v in changes.values())
        raw['affine_sensitivities_valid']=bool(np.max(abs(rows@a-[1.,0.]))<=1e-8 and
               np.max(abs(rows@b))<=1e-8 and max(raw['frame_of_dX_dC'],raw['frame_of_dX_dh'])<=1e-8)
        raw['Newton_step_is_only_a_prediction']=True
    return raw


def check_bracket(doc):
    h=doc['fold']['h_mm']
    rec=doc['fold']['state']
    lo,hi=doc['side_checks']
    roots=sorted(lo['stationary_roots'],key=lambda r:r['C_over_C0'])
    side=[r['state'] for r in roots]
    margin=min(abs(lo['min_reaction_N']),abs(hi['min_reaction_N']))
    controls=[rec,*side]
    fixed=all(r['stationary'] and r['projected_gradient']<=2e-5 and r['constraint_residual_mm']<=1e-8
              and r['registration_min_eigen_mm2']>0 and r['hessian_min']>1e-7 for r in controls)
    passed=(len(roots)==2 and not hi['stationary_roots'] and fixed and abs(lo['h_mm']/h-.99)<1e-10
            and abs(hi['h_mm']/h-1.01)<1e-10 and lo['min_reaction_N']<0<hi['min_reaction_N']
            and side[0]['radial_stiffness_N_per_mm']<0<side[1]['radial_stiffness_N_per_mm']
            and abs(rec['amplitude_reaction_N'])<2e-5 and abs(rec['radial_stiffness_N_per_mm'])<2e-5
            and abs(rec['amplitude_reaction_N'])<.1*margin and all(abs(r['amplitude_reaction_N'])<.1*margin for r in side))
    if not doc['bracket_verified'] or not passed:
        raise ValueError('Original actual two-sided fold checks failed')
    side_slope=(hi['min_reaction_N']-lo['min_reaction_N'])/(hi['h_mm']-lo['h_mm'])
    return dict(original_fold_h_mm=h,original_fold_fraction=doc['fold']['C_over_C0'],
         side_checked=True,original_root_reaction_fraction=abs(rec['amplitude_reaction_N'])/margin,
         below_h_mm=lo['h_mm'],above_h_mm=hi['h_mm'],below_min_reaction_N=lo['min_reaction_N'],
         above_min_reaction_N=hi['min_reaction_N'],below_roots=roots,above_roots=hi['stationary_roots'],
         side_minimum_reaction_secant_N_per_mm=side_slope,
         scope='The existing bracket belongs to the actual original center. A predicted Newton update has no new bracket.')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--source',nargs=4,default=SOURCE)
    p.add_argument('--archive',type=Path)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir',type=Path)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--fd-fraction',type=float,default=.001)
    opts=p.parse_args()
    if not 0<opts.fd_fraction<=.02:
        p.error('Expected a small positive dimensionless finite difference')
    with tempfile.TemporaryDirectory(prefix='q151-fold-sensitivity-') as tmp:
        fold,x,origin=recover(opts,Path(tmp))
    if tuple(opts.source)==SOURCE and (origin['fold_sha256']!=EXPECTED_FOLD or origin['x_sha256']!=EXPECTED_X):
        raise ValueError('Original K21 fold document or center coefficients changed')
    src=provenance(opts.cache,(Path(__file__).name,'amplitude_fold_archive_readback_4f20805d.py',
                        'amplitude_grid_correct_4f20805d.py','amplitude_paths_4f20805d.py'))
    if src['input_sha256']!=fold['input_sha256'] or any(src['script_sha256'][k]!=fold['script_sha256'][k]
          for k in ('q151_geometry.py','q151_ritz.py','free_shell_4f20805d.py','ritz_tangent.py')):
        raise ValueError('Original shell geometry, Ritz basis or natural metric changed')
    source_bracket=check_bracket(fold)
    h=fold['fold']['h_mm']
    C=fold['fold']['C_over_C0']*fold['C0_mm']
    original=fold['fold']['state']
    s=FreeShell(opts.cache,*fold['grid'],fold['parameters']['seed_h'],angles=fold.get('raw_angles_deg'),
                grid_dir=opts.grid_dir)
    if len(x)!=s.size or abs(s.natural_C-fold['C0_mm'])>1e-9:
        raise ValueError('Original coefficient dimension or material amplitude changed')
    solver=PathSolver(s,SimpleNamespace(maxiter=0,stationarity=2e-5))
    raw=diagnose(s,solver,x,fold['angle_deg'],C,h,[opts.fd_fraction,opts.fd_fraction/2])
    if (abs(raw['energy_J']-original['total_J'])>1e-12 or abs(raw['r_N']-original['amplitude_reaction_N'])>1e-8
        or abs(raw['k_N_per_mm']-original['radial_stiffness_N_per_mm'])>1e-8
        or raw['projected_gradient_inf']>2e-5 or raw['frame_residual']>1e-8 or raw['control_residual_mm']>1e-8
        or abs(raw['transverse_min']-original['hessian_min'])>1e-7):
        raise ValueError('Actual signed center values failed to reproduce')
    raw['source_proper_registration_min_eigen_mm2']=float(s.strains(x)['registration_min_eigen_mm2'])
    if raw['source_proper_registration_min_eigen_mm2']<=0:
        raise ValueError('The restored original frame is improper')
    raw['r_h_vs_one_percent_minimum_force_secant_relative']=difference(raw['r_h_N_per_mm'],
                                   source_bracket['side_minimum_reaction_secant_N_per_mm'],1e-12)
    result=dict(schema='q151-fold-schur-sensitivity-4f20805d-v1',source=origin,reader=src,
        original_grid=fold['grid'],angle_deg=fold['angle_deg'],whitening_seed_h_mm=fold['parameters']['seed_h'],
        frozen_center=raw,actual_source_bracket=source_bracket,performed_equilibrium_solves=0,
        new_fold_accepted=False,scope='Native stationary-section derivative consistency only; no new equilibrium, '
              'critical thickness or spatial-convergence conclusion follows from a predicted update.')
    opts.out.parent.mkdir(parents=True,exist_ok=True)
    save(opts.out,result)


if __name__=='__main__':
    main()
