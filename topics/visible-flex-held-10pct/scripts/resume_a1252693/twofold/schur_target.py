"""Write the explicit physical H and shoulder peak for the next nonlinear solves."""
import argparse
import json
from pathlib import Path

import numpy as np

from shoulder_dirichlet import read_tail,digest,write,R,W


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('tangent','shoulder','tail','out'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--allow-linear-end',action='store_true')
    ch=p.add_mutually_exclusive_group(required=True);ch.add_argument('--gap',type=float);ch.add_argument('--leading-height',type=float);ch.add_argument('--fixed-peak',action='store_true')
    p.add_argument('--fraction',type=float,default=1.)
    a=p.parse_args();tail=read_tail(a.tail,allow_linear=a.allow_linear_end)
    rec=json.loads((a.tangent/'shoulder-dn.json').read_text());meta=json.loads((a.shoulder/'summary.json').read_text());src=a.tangent/'shoulder-dn.npz'
    if not (digest(src)==rec['packet'] and rec['tangent_backward']<2e-12 and 0<a.fraction<=1 and meta['solver_success']):
        raise ValueError('A verified original shoulder derivative and an admissible fractional step are required')
    with np.load(src,allow_pickle=False) as z:
        H=tail['physical_H'];m=len(H)
        if not (np.array_equal(H,z['H']) and np.array_equal(H,meta['imposed_height']) and tail['metric']==z['annular_metric']==meta['annular_metric']
                and digest(a.shoulder/'state.npz')==meta['raw_sha256']==z['shoulder'] and digest(a.shoulder/'physical.npz')==z['physical']):
            raise ValueError('The actual shared height, metric or source is different')
        S=z['J'][:m]-tail['J'][:m];res=z['value'][:m]-tail['value'][:m]
        if a.fixed_peak:
            dH=np.linalg.solve(S,-res);db=0.;r=S@dH+res
        else:
            if a.gap is not None:
                bottom=z['support_gap_height_jacobian'];last=z['profile_G'].item();wanted=a.gap-meta['axis_support_gap']
            else:
                bottom=np.eye(m)[0];last=0.;wanted=a.leading_height-H[0]
            A=np.block([[S,z['profile_jets'][:m,None]],[bottom[None,:],np.array([[last]])]])
            rhs=np.r_[-res,wanted];change=np.linalg.solve(A,rhs);dH,db=change[:m],change[-1];r=A@change-rhs
        Hnext=H+a.fraction*dH;bnext=meta['peak']+a.fraction*db
        gpred=meta['axis_support_gap']+a.fraction*(z['support_gap_height_jacobian']@dH+(0. if a.fixed_peak else z['profile_G'].item()*db))
    a.out.parent.mkdir(parents=True,exist_ok=True)
    with a.out.open('xb') as fp:
        np.savez_compressed(fp,Hphysical=Hnext,angles=tail['angles'],radius=R,background_slope=W,peak=bnext,
                            metric=tail['metric'],source_shoulder=meta['raw_sha256'],source_tangent=digest(src),source_tail=digest(a.tail),
                            fraction=a.fraction,base_H=H,base_peak=meta['peak'],predicted_gap=gpred)
    report=dict(packet=digest(a.out),source_tangent=digest(src),source_tail=digest(a.tail),verified_nonlinear_deep=tail['verified_deep'],
                expected_annular_metric=tail['metric'].item(),fraction=a.fraction,H2=float(Hnext[0]),peak=float(bnext),predicted_G=float(gpred),
                full_linear_correction_residual=float(max(abs(r))),scope='Explicit proposed Dirichlet vector and prescribed shoulder metric for fresh original nonlinear solves.')
    write(a.out.with_suffix('.json'),report);print(json.dumps(report))


if __name__=='__main__':main()
