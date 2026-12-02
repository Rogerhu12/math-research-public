"""Readback of the free shell's geometry, force adjoints and constrained tangent."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

import numpy as np
from scipy.linalg import eigvalsh
from free_shell_4f20805d import FreeShell


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir')
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--grid',default='4,24,3,3')
    args=p.parse_args()
    nr,nt,K,M=map(int,args.grid.split(','))
    s=FreeShell(args.cache,nr,nt,K,M,.6,grid_dir=args.grid_dir)
    rng=np.random.default_rng(124)
    direction=rng.normal(size=s.size)
    direction/=np.linalg.norm(direction)
    x=.3*s.phase_seed(45.)+rng.normal(size=s.size)*.001
    eps=1.e-5
    f,g=s.energy_gradient(x)
    fp,gp=s.energy_gradient(x+eps*direction)
    fm,gm=s.energy_gradient(x-eps*direction)
    fd=(fp-fm)/(2*eps)
    hv=s.hessian_action(x)(direction)
    fdh=(gp-gm)/(2*eps)
    errors=dict(gradient_relative=abs(fd-g@direction)/max(abs(fd),abs(g@direction),1.e-14),
                hessian_action_relative=float(np.linalg.norm(fdh-hv)/np.linalg.norm(fdh)))
    cases=[]
    for side in [1,-1]:
        for chart in ['shoulder','cap']:
            same=(s.grid.side==side)&((s.grid.dq<0)==(chart=='shoulder'))
            ii=np.flatnonzero(same)[::5]
            jj=np.arange(0,nt,3)
            sample=s.sample(chart,s.grid.q[ii],s.grid.u[jj],side)
            want=s.jets(x)[:,ii][:,:,jj]
            actual=sample.jets(x)
            v=rng.normal(size=s.size)
            f=rng.normal(size=actual.shape)
            lhs=float(np.vdot(f,sample.basis.apply(v)))
            rhs=float(sample.jet_adjoint(f)@v)
            cases.append(dict(side=side,chart=chart,jet_relative=float(np.linalg.norm(actual-want)/np.linalg.norm(want)),
                              jet_abs=float(np.max(abs(want-actual))),
                              adjoint_relative=abs(lhs-rhs)/max(1.,abs(lhs),abs(rhs))))
    frame=[]
    for deg in [0.,30.,45.,60.,90.]:
        q=s.phase_seed(deg)
        off,J=s.projected_equator(np.deg2rad(deg))
        c,ss=off+J@q
        frame.append(dict(alpha_deg=deg,C_mm=c,S_mm=ss,
                          frame_inf=float(np.max(abs(s.gauge@q)))))
    P=s.whitener(s.gauge)
    v=rng.normal(size=s.size)
    v=P@np.linalg.lstsq(P,v,rcond=None)[0]
    stiffness=s.reference_stiffness()
    expected=stiffness@v
    hessian=s.hessian_action(np.zeros(s.size))(v)
    errors['reference_HVP_relative']=float(np.linalg.norm(expected-hessian)/np.linalg.norm(expected))
    values=eigvalsh(P.T@stiffness@P)
    root=Path(__file__).resolve().parent
    def digest(path):
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()
    result=dict(schema='q151-free-ritz-backend-audit-v1',grid=[nr,nt,K,M],h_mm=.6,scale_case='H150',
                source_revision=subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip(),
                script_sha256={name:digest(root/name) for name in
                               ('free_shell_4f20805d.py','amplitude_backend_audit_4f20805d.py',
                                'q151_ritz.py','q151_geometry.py','ritz_tangent.py')},
                input_sha256={name:digest(args.cache/name) for name in
                              ('15391484434/tensor.npz','15391678210/cap-field.npz','joined/cartesian-cap-basis.npz')},
                n_coeff=s.size,frame_rank=int(np.linalg.matrix_rank(s.gauge)),natural_C_mm=s.natural_C,
                natural_energy_Nmm=s.energy_gradient(np.zeros(s.size))[0],family_checks=frame,
                finite_difference_step=eps,seed=124,relative_errors=errors,
                sampled_charts=cases,reference_whitened_min=float(values[0]),
                reference_whitened_max=float(values[-1]))
    result['pass']=bool(result['frame_rank']==6 and result['natural_energy_Nmm']==0 and
                        max(errors.values())<1.e-6 and max(r['frame_inf'] for r in frame)<1.e-8 and
                        max(abs(r['C_mm']-s.natural_C)+abs(r['S_mm']) for r in frame)<1.e-8 and
                        max(max(r['jet_relative'],r['adjoint_relative']) for r in cases)<1.e-8 and
                        max(abs(values-1))<1.e-6)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    if not result['pass']:
        raise ValueError('geometry, rigid frame, tangent or force-adjoint audit failed')


if __name__=='__main__':
    main()
