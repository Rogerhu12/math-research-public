"""Combine a verified fixed-height shoulder tangent with an updated nonlinear deep return at exactly that height."""
import argparse
import json
from pathlib import Path

import numpy as np

from shoulder_dirichlet import read_tail,digest,write


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('shoulder','tangent','tail','out'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--desired-gap',type=float)
    a=p.parse_args()
    packet=a.tangent/'shoulder-dn.npz'
    orig=json.loads((a.tangent/'shoulder-dn.json').read_text())
    if digest(packet)!=orig['packet'] or orig['tangent_backward']>2e-12:
        raise ValueError('Invalid original finite shoulder derivative receipt')
    tail=read_tail(a.tail,allow_linear=False)
    if tail['verified_deep'] is not True:
        raise ValueError('Coupled rebinding requires a verified nonlinear deep endpoint')
    meta=json.loads((a.shoulder/'summary.json').read_text());m=len(tail['physical_H'])
    with np.load(packet,allow_pickle=False) as src:
        z={key:src[key] for key in src.files}
    if not (meta['solver_success'] and meta['fixed'] and digest(a.shoulder/'state.npz')==z['shoulder']==orig['state']
            and digest(a.shoulder/'physical.npz')==z['physical']==orig['physical']
            and z.get('previous_annular_metric',z['annular_metric'])==meta['annular_metric']
            and z['annular_metric']==tail['metric']==orig['annular_metric']
            and np.array_equal(z['H'],tail['physical_H']) and np.array_equal(z['H'],meta['imposed_height'])):
        raise ValueError('The fixed physical heights, annular metric or actual shoulder fields differ')
    difference=z['value']-tail['value'];S=z['J'][:m]-tail['J'][:m]
    move=np.linalg.solve(S,-difference[:m]);sv=np.linalg.svd(S,compute_uv=False)
    fields=dict(H=z['H'],slope_gap=difference[:m],all_jet_gaps=difference,schur=S,
                fixed_profile_proposed_H=z['H']+move,fixed_profile_displacement=move,physical_H_source=digest(packet),
                true_tail=digest(a.tail),fixed_annular_metric=tail['metric'],shoulder=z['shoulder'])
    result=dict(original_shoulder_tangent=digest(packet),original_boundary=z['shoulder_boundary'].item(),
                true_tail=digest(a.tail),annular_metric=tail['metric'].item(),shoulder=z['shoulder'].item(),
                verified_nonlinear_deep=tail['verified_deep'],slope_gap_max=float(max(abs(difference[:m]))),
                max_fixed_profile_proposal=float(max(abs(move))),fixed_profile_proposed_H2=float(z['H'][0]+move[0]),
                schur_singular_range=[float(sv[-1]),float(sv[0])],
                fixed_profile_linear_residual=float(max(abs(S@move+difference[:m]))),
                scope='The finite coupled slope residual and its full Jacobian are evaluated at this one height. Both proposed moves require new nonlinear solves.')
    if a.desired_gap is not None:
        F=np.block([[S,z['profile_jets'][:m,None]],[z['support_gap_height_jacobian'][None,:],z['profile_G'].reshape(1,1)]])
        rhs=np.r_[-difference[:m],a.desired_gap-meta['axis_support_gap']];change=np.linalg.solve(F,rhs)
        fields.update(augmented=F,profile_proposed_H=z['H']+change[:m],profile_proposed_beta=meta['peak']+change[-1])
        result.update(desired_gap=a.desired_gap,profile_shift=float(change[-1]),profile_proposed_beta=float(meta['peak']+change[-1]),
                      profile_linear_residual=float(max(abs(F@change-rhs))))
    a.out.mkdir(parents=True,exist_ok=False);out=a.out/'coupled-proposal.npz';np.savez_compressed(out,**fields)
    result['proposal_sha256']=digest(out);write(a.out/'coupled-proposal.json',result);print(json.dumps(result))


if __name__=='__main__':main()
