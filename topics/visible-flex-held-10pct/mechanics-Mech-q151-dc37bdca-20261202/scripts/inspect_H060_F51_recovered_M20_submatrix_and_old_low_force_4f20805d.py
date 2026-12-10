"""Measure the recovered M20 restriction and its dual force at the stored H060 point."""
import argparse
import json
import os
from pathlib import Path
from zipfile import ZipFile
import numpy as np
from scipy.linalg import cho_factor, cho_solve, qr
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
check=io.require
PROJECT=["scripts/compare_H060_measured_M28_with_preserved_H080_M20_and_patch_moments_4f20805d.py","f2803b88a1711348be2f4b8862ea2533becf708f058afe283f740fbbace59b23"]
OBSERVED=["results/runs/48516460140/extension-1-inspect-H060-M28-H080-M20-common-matrix-and-low-patch-moments/output/H060_observed_common_M20_and_high_harmonic_budget.json","b1f84a69493b00da252e789255b96b6685d15b7da9d002218341f275f4a0b0f6"]
METRICS=[["results/runs/47168598134/extension-1-contact-F15-outgoing80-K24-M16-to-M20/output/ritz_summary.json","ff58c37d91220d087774ccbbf33eaf40bc4322a0f38ad3c45c31566f637034fe"],["results/runs/47200813531/extension-1-contact-H060-fixed-free-80-K24-M20-to-M24/output/ritz_summary.json","3539ebf525833918e04798f3d8e84bccb50ebb340b0209e8c044d652b4602af1"],["results/runs/47213375578/extension-1-contact-H060-fixed-free-80-K24-M24-to-M28/output/ritz_summary.json","d3835f8e6703f3e4db3ab60a1b1fd89f6f401de5b96d2726f66a61dbaa1bd36e"]]
SCALING=["scripts/contact_F15_nested_ritz_4f20805d.py","e8477bcf410cdbbe635e498734b6edd1b757bb08d1c20ab30d16d9c2e957115f"]
raw=io.module(PROJECT).raw


def dual(A,H,g,inc,measured):
    # Decompose in an orthogonal QR frame (Z,R); R has six columns.
    B=A/np.linalg.norm(A,axis=1)[:,None]
    Q,_=qr(B.T,mode='full')
    Z,R=Q[:,6:].copy(),Q[:,:6].copy()
    s=float(np.linalg.svd(B,compute_uv=False)[-1])
    K=Z.T@(H@Z)
    K=(K+K.T)/2
    L=Z.T@(H@R)
    C=R.T@(H@R)
    f=Z.T@g
    a=R.T@g
    mu=measured['estimated_low']
    check(mu>0 and measured['h']==.6 and s>.001 and
          np.linalg.norm(B@Z)<1e-10 and np.max(np.abs(H-H.T))==0,
          'Different recovered six-row normalization')
    factor=cho_factor(K,lower=True)
    y=cho_solve(factor,f)
    r=f-K@y
    dy=cho_solve(factor,r)
    y+=dy
    r=f-K@y
    n=len(g)
    u=np.finfo(float).eps/2
    gam=n*u/(1-n*u)
    fn=float(np.linalg.norm(g))
    est=float(np.linalg.norm(np.abs(Z).T@np.abs(g)))*gam
    hyp=measured['projection_roundoff']
    rr=np.linalg.norm(r)+est+gam*np.linalg.norm(np.abs(K)@np.abs(y))+hyp*np.linalg.norm(y)
    energy=float(y@(K@y))
    err=float(hyp*(y@y)+2*gam*np.abs(y)@(np.abs(K)@np.abs(y)))
    rho=float(np.sqrt(max(energy+err,0.))+rr/np.sqrt(mu))
    # For the original M20 tangent W, K is the block on ker(A).
    # The bound 1024 retains the 1000 from the old 1e-10 absolute floor
    # and 1e-13 multiplier, as in the registered H060 residual procedure.
    check(inc['old_metric_floor']==1e-10 and inc['new_metric_floor_count']==0 and
          0<=inc['Koiter_cross_after']<1e-9 and inc['control_residual']<1e-12,
          'Different historical Gram budget')
    delta=np.sqrt(6.)*inc['control_residual']
    Rnorm=float(np.linalg.norm(L,2))
    Cnorm=float(np.linalg.norm(C,2))
    # Allow for QR and the old finite precision evaluation of B@W.
    qerr=float(np.linalg.norm(B@Z))+4*gam*np.linalg.norm(B)
    sx=s-qerr
    check(sx>0,'Unresolved normal rank')
    b0=delta/sx
    b1=qerr/sx
    hmargin=4*hyp
    ell=Rnorm+hmargin
    c=Cnorm+hmargin
    D=mu-hmargin-2*ell*b1-c*b1*b1
    E=b0*(ell+c*b1)
    check(D>0,'Unresolved tangent lower estimate')
    F=1024.+c*b0*b0
    t=(E+np.sqrt(E*E+D*F))/D
    b=b0+b1*t
    kt=np.sqrt(1024.+2*ell*t*b+c*b*b+hmargin*t*t)
    dot=2*gam*(t+b)*fn
    normal=float(np.linalg.norm(a))+2*gam*fn
    estimate=float(kt*rho+normal*b+dot)
    return dict(rank=len(f),physical_force_norm=fn,normal_force_norm=normal,
        projected_inf=float(np.max(abs(f))),projected_l2=float(np.linalg.norm(f)),
        metric_energy=energy,metric_energy_sensitivity=err,dual_estimate=rho,
        solve_residual_l2=float(np.linalg.norm(r)),solve_correction_l2=float(np.linalg.norm(dy)),
        signed_low_projection_budget=hyp,mu=mu,sigma_min=s,qerr=qerr,normal_intercept=b0,
        normal_slope=b1,mixed_norm=Rnorm,normal_matrix_norm=Cnorm,metric_upper=1024.,
        tangent_coefficient_estimate=t,normal_coefficient_estimate=b,
        tangent_metric_length_estimate=kt,normal_term=normal*b,dot_sensitivity=dot,
        estimated_original_2961_force_upper=estimate,
        missing_1152_force_upper=None,whole_chart_sufficient=False,
        method='Numerical QR, old Gram and norm estimates. No interval claim or complete force gate.')


def run(a):
    ref=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p=io.doc(ref)
    check(p['entry']==[HERE.relative_to(io.BASE).as_posix(),io.digest(HERE)] and
          p['case']==os.environ['CASE'] and p['observed']==OBSERVED and p['project']==PROJECT and
          p['summaries']==METRICS and p['scaling']==SCALING,'Different nested inputs')
    lib=io.module(PROJECT)
    cfg=io.doc(lib.INPUT)
    io.FIXED={r['path']:r for r in [*cfg['fixed_sources'],*p['fixed']]}
    io.CACHE=a.grid_dir/'original'
    io.signed(SCALING)
    observed=io.doc(OBSERVED)
    prior=io.doc(lib.OBS)
    low,middle,high=map(io.doc,METRICS)
    reg=[r['target_frame_identity'] for r in (low,middle,high)]
    for i,r in enumerate((middle,high)):
        check(reg[i]['H0_sha256']==r['reference']['registered_H0'] and
              reg[i]['W_sha256']==r['inclusion']['old_W_sha256'] and
              r['inclusion']['old_columns_retained_exact'],'Different signed historical nesting')
    check(prior['archive_read_complete'] and prior['original_archive']==cfg['continued']['archive']
          and observed['observed_M28']==cfg['completed_natural_stage']['archive']
          and observed['original_M20']==cfg['M20_archive'],'Different original archive chain')
    delivery=io.module(cfg['transport'])
    def path(arc,tag):
        return lib.archive(delivery,arc,a.grid_dir/tag)
    A,_=lib.low_source(path(cfg['M20_archive'],'low'),io.doc(cfg['copied_M20']))
    full,_=lib.current_source(path(observed['observed_M28'],'reconstructed'),
                              prior['natural_matrix_comparison']['observed'])
    base=np.r_[np.arange(2952),np.arange(4104,4119)]
    mid=np.r_[np.arange(3528),np.arange(4104,4119)]
    H=full[np.ix_(base,base)]
    J=full[np.ix_(mid,mid)]
    check(raw(A)==reg[0]['A_sha256']==observed['comparison']['free_six']['six_row_sha256']
          and raw(H)==reg[0]['H0_sha256']==observed['comparison']['comparisons'][1]['raw6'],
          'Unverified M20 original A/H0')
    old20=middle['inclusion']['relative_H0_restriction']*float(np.linalg.norm(H))
    info=dict(schema=p['schema'],request=ref,measured_at=dict(source=os.environ['GITHUB_SHA'],
              run=int(os.environ['GITHUB_RUN_ID']),case=p['case']),
              summaries=METRICS,observed=OBSERVED,raw_A20=raw(A),
              raw_H20=raw(H),raw_H24_restriction=raw(J),raw_H28=raw(full),
              registered=reg,H24_raw_match=raw(J)==reg[1]['H0_sha256'],
              H28_raw_match=raw(full)==reg[2]['H0_sha256'],
              H20_norm_F=float(np.linalg.norm(H)),H24_restriction_norm_F=float(np.linalg.norm(J)),
              old_H24_to_H20_absolute_F=old20,
              H20_principal_diff_with_restricted_current_H24=float(np.linalg.norm(
                 J[np.ix_(np.r_[0:2952,3528:3543],np.r_[0:2952,3528:3543])]-H)),
              unverified_old_high_rows=1152,stationary=None,new_integrations=0)
    io.save(a.out/'H060_M20_and_M24_block_identities.json',info)
    root=prior['current']
    with ZipFile(path(prior['original_archive'],'state')) as z:
        f=io.fields(z,root['source'])
    g=f['physical']
    actual=root['actual']
    check(g.shape==(4227,) and raw(g)==actual['physical_total']==raw(f['gs']+f['gc']) and
          raw(f['gs'])==root['shell_gradient'] and raw(f['gc'])==actual['contact_gradient'] and
          raw(f['x'])==root['x'] and raw(f['d'])==root['d'] and
          root['accepted_new_steps']==0,'Different current TOTAL or physical state')
    info['state']=root['source']
    info['full_physical_total']=raw(g)
    info['M20_physical_total']=raw(g[base])
    info['known_108_groups']=actual['original_scale']['groups']
    info['bands']=[dict(first=lo,stop=hi,force_l2=float(np.linalg.norm(g[lo:hi])),
                    force_linf=float(np.max(abs(g[lo:hi])))) for lo,hi in ((2952,3528),(3528,4104))]
    info['diagnostic']=dual(A,H,g[base],low['inclusion'],observed['comparison']['free_six']['records'][0])
    io.save(a.out/'H060_signed_low_six_dual_force_at_the_actual_point.json',info)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for arg in ('plan','grid-dir','out'):
        ap.add_argument('--'+arg,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True)
    args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    try:
        run(args)
    except Exception as exc:
        import traceback
        io.save(args.out/'H060_low_six_dual_force_stop.json',
                dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-3200:]))
        raise
