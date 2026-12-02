"""Check all rigid release coordinates and compare dense/shifted Hessian spectra."""
import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.linalg import eigh
from scipy.sparse.linalg import LinearOperator, eigsh
from scipy.spatial.transform import Rotation
from contact_cycle_4f20805d import Experiment, left_jacobian
from contact_waist_4f20805d import Contact
from free_shell_4f20805d import FreeShell


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cycle',type=Path,required=True)
    p.add_argument('--states',type=Path,required=True)
    p.add_argument('--cache',required=True)
    p.add_argument('--grid-dir')
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    data=json.loads(args.cycle.read_text())
    a=SimpleNamespace(**data['parameters'])
    family_step=float(getattr(a,'family_step_deg',15.))
    sh=FreeShell(args.cache,a.nr,a.nt,a.K,a.M,a.h,
                 angles=np.arange(family_step,180.,family_step),grid_dir=args.grid_dir)
    cp=Contact(sh,a.contact_radial,a.contact_angular,a.radius)
    ex=Experiment(sh,cp,a)
    W=ex.Wrel
    n=W.shape[1]
    source=Path(__file__).parent
    receipt=dict(input_sha256={str(p):hashlib.sha256(p.read_bytes()).hexdigest()
                              for p in (args.cycle,args.states)},
                 scripts_sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest()
                                 for p in (Path(__file__),source/'contact_cycle_4f20805d.py',
                                           source/'contact_waist_4f20805d.py',source/'free_shell_4f20805d.py')},
                 physical_parameters={k:getattr(a,k) for k in
                     ('h','gap','end','penalty','finger_stiffness','nr','nt','K','M','contact_radial','contact_angular')},
                 tests=[])
    states=np.load(args.states)
    candidates=[('natural',np.zeros(sh.size),np.zeros(2),0.,np.zeros(3),np.zeros(3))]
    i=next(i for i,r in enumerate(data['releases']) if r['release']=='polar' and abs(r['theta_deg']-90)<1e-6)
    r=data['releases'][i]
    candidates.append(('polar_at_90',states['release_x'][i],states['release_d'][i],
                       np.deg2rad(r['theta_deg']),np.array(r['pose_increment_rotvec_rad']),
                       np.array(r['pose_translation_mm'])))
    for name,x0,d0,theta,rv0,shift0 in candidates:
        def fg(z):
            x=x0+W@z[:n]
            d=d0+z[n:n+2]
            rv=rv0+z[n+2:n+5]/30
            shift=shift0+z[-3:]
            energy,g=sh.energy_gradient(x)
            ce,cg,dg,m,st=cp.value(x,theta,d,a.penalty,Rotation.from_rotvec(rv).as_matrix(),shift)
            return (energy+ce+.5*a.finger_stiffness*(d@d),
                    np.r_[W.T@(g+cg),dg+a.finger_stiffness*d,
                          left_jacobian(rv).T@st['pose_moment_Nmm']/30,st['pose_force_N']])
        zero=np.zeros(n+8)
        def hv(v,step=2e-5):
            return (fg(zero+step*v)[1]-fg(zero-step*v)[1])/(2*step)
        eye=np.eye(n+8)
        H=np.column_stack([hv(v) for v in eye])
        val,vec=eigh((H+H.T)/2)
        v=vec[:,0]
        original=LinearOperator(H.shape,matvec=hv,dtype=float)
        shifted=LinearOperator(H.shape,matvec=lambda v:hv(v)+2.37*v,dtype=float)
        start=np.random.default_rng(151).standard_normal(len(zero))
        unshifted=eigsh(original,k=1,which='SA',v0=start,tol=1e-8,maxiter=600,return_eigenvectors=False)
        shifted_value=eigsh(shifted,k=1,which='SA',v0=start,tol=1e-8,maxiter=600,return_eigenvectors=False)-2.37
        fd=[]
        probe=zero.copy()
        probe[n+2:n+5]=30*np.array([.13,-.19,.21])
        probe[-3:]=[.8,-.4,.5]
        gradient=fg(probe)[1]
        for j in range(n+2,n+8):
            for step in (1e-5,5e-6):
                numerical=(fg(probe+step*eye[j])[0]-fg(probe-step*eye[j])[0])/(2*step)
                fd.append(dict(coordinate=j-n-2,step=step,analytic=float(gradient[j]),
                               numerical=float(numerical),absolute_error=float(abs(numerical-gradient[j])),
                               scaled_error=float(abs(numerical-gradient[j])/max(1.,abs(gradient[j])))))
        row=dict(case=name,dimension=len(zero),least_dense_eigenvalues=val[:12].tolist(),
                 unshifted_eigsh=float(unshifted[0]),shifted_eigsh=float(shifted_value[0]),
                 matrix_skew_norm=float(np.linalg.norm(H-H.T)),
                 matrix_norm=float(np.linalg.norm(H)),
                 least_dense_halfstep=float(v@hv(v,1e-5)),
                 least_dense_residual=float(np.linalg.norm(hv(v)-val[0]*v)),
                 pure_pose_hvp_norm=[float(np.linalg.norm(H[:,j])) for j in range(n+2,n+8)],
                 pure_pose_rayleigh=np.diag(H)[-6:].tolist(),
                 pose_block_eigenvalues=eigh((H[-6:,-6:]+H[-6:,-6:].T)/2,eigvals_only=True).tolist(),
                 pose_gradient_fd=fd)
        receipt['tests'].append(row)
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_text(json.dumps(receipt,indent=2,allow_nan=False)+'\n')
        print(name,'dense',val[:7],'shifted',shifted_value,flush=True)


if __name__=='__main__':
    main()
