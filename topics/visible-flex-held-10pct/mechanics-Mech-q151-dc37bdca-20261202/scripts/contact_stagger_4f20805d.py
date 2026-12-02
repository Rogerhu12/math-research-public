"""Replay released equilibria with fixed material quadrature shifted by half a cell."""
import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.linalg import eigh, null_space
from scipy.spatial.transform import Rotation
from contact_cycle_4f20805d import Experiment, left_jacobian
from contact_waist_4f20805d import Contact, SIGNS
from contact_readback_4f20805d import model_class
from phase_enrichment_4f20805d import phase_angles, sampler_audit


class ShiftedWaist:
    def __init__(self,shell,offset,nangular):
        self._shell=shell
        self._delta=offset*2*np.pi/nangular

    def __getattr__(self,key):
        return getattr(self._shell,key)

    def sample(self,chart,q,u,side):
        # Keep the one-latitude initial-width probe at the same physical point.
        if chart=='shoulder' and len(q)>1:
            u=np.asarray(u)+self._delta
        return self._shell.sample(chart,q,u,side)


def spectrum(ex,theta,x,d,row):
    sh,cp,p=ex.shell,ex.contact,ex.args
    W=ex.Wrel
    n=W.shape[1]
    nd=2 if p.gap=='compliant' else 0
    rv=np.array(row['pose_increment_rotvec_rad'])
    shift=np.array(row['pose_translation_mm'])
    center=cp.rest_centers.copy()
    center[:,1]+=SIGNS*d
    axis=center[1]-center[0]
    axis/=np.linalg.norm(axis)
    rot=Rotation.from_rotvec(rv).as_matrix()
    c0=cp.value(x,theta,d,p.penalty,rot,shift)[0]
    G=Rotation.from_rotvec(.17*axis).as_matrix()
    c1=cp.value(x,theta,d,p.penalty,G@rot,center[0]+G@(shift-center[0]))[0]
    N=n+nd+6
    zero=np.zeros(N)
    def contact_grad(z):
        rotvec=rv+z[-6:-3]/30
        finger=d+z[n:n+nd] if nd else d
        _,cg,dg,_,stats=cp.value(x+W@z[:n],theta,finger,p.penalty,
                                 Rotation.from_rotvec(rotvec).as_matrix(),shift+z[-3:])
        return np.r_[W.T@cg,(dg+p.finger_stiffness*finger)[:nd],
                     left_jacobian(rotvec).T@stats['pose_moment_Nmm']/30,stats['pose_force_N']]
    shv=sh.hessian_action(x)
    def hv(v,eps):
        out=(contact_grad(zero+eps*v)-contact_grad(zero-eps*v))/(2*eps)
        if np.any(v[:n]):
            out[:n]+=W.T@shv(W@v[:n])
        return out
    eps=p.hessian_step
    I=np.eye(N)
    H=np.column_stack([hv(v,eps) for v in I])
    sym=(H+H.T)/2
    full=eigh(sym,eigvals_only=True)
    active=[i for i,f in enumerate(row['fingers']) if f['active_nodes']>0]
    if not active:
        neutral=I[:,-6:]
    else:
        axes=[axis] if len(active)==2 else np.eye(3)
        neutral=np.zeros((N,len(axes)))
        for i,a in enumerate(axes):
            neutral[-6:-3,i]=30*np.linalg.solve(left_jacobian(rv),a)
            neutral[-3:,i]=np.cross(a,shift-center[active[0]])
        neutral=np.linalg.qr(neutral,mode='reduced')[0]
    Q=null_space(neutral.T)
    vals,vec=eigh(Q.T@sym@Q)
    v=Q@vec[:,0]
    half=hv(v,eps/2)
    residual=float(np.linalg.norm(Q.T@half-vals[0]*vec[:,0]))
    difference=float(abs(v@half-vals[0]))
    tolerance=max(2e-4,5*difference,5*residual)
    margin=float(vals[0])
    classification=('resolved_negative' if margin< -tolerance else
                    'resolved_positive' if margin>tolerance else 'unresolved')
    return dict(exact_two_center_rotation_energy_difference_Nmm=float(c1-c0),
                expected_neutral_count=neutral.shape[1],neutral_basis_hvp_norms=np.linalg.norm(H@neutral,axis=0).tolist(),
                full_least=full[:min(10,N)].tolist(),transverse_least=vals[:8].tolist(),
                transverse_halfstep_rayleigh=float(v@half),transverse_residual=residual,
                transverse_tolerance=tolerance,transverse_class=classification,
                skew_over_matrix=float(np.linalg.norm(H-H.T)/max(1.,np.linalg.norm(H))))


def summary(row):
    keys=('total_potential_J','membrane_J','bending_J','contact_J','finger_J','surface_abs',
          'projected_amplitude_ratio','fitted_alpha_mod180_deg','fitted_family_rms_mm',
          'drive_torque_Nm','grad_inf_scaled','stationary','pose_translation_mm','pose_increment_rotvec_rad')
    return dict(**{k:row[k] for k in keys},pad_force_N=[f['outward_center_force_N'] for f in row['fingers']],
                pad_area_mm2=[f['active_area_mm2'] for f in row['fingers']],optimizer_stability=row['stability_check'])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache',required=True)
    parser.add_argument('--grid-dir')
    parser.add_argument('--frozen-free-shell',type=Path,help='exact producer FreeShell source for archived coefficients')
    parser.add_argument('--cycle',required=True,type=Path)
    parser.add_argument('--states',required=True,type=Path)
    parser.add_argument('--out',required=True,type=Path)
    parser.add_argument('--angles',default='90,360')
    parser.add_argument('--contact-radial',type=int)
    parser.add_argument('--contact-angular',type=int)
    a=parser.parse_args()
    data=json.loads(a.cycle.read_text())
    p=SimpleNamespace(**data['parameters'])
    p.stability='all'
    nr=a.contact_radial or p.contact_radial
    nu=a.contact_angular or p.contact_angular
    here=Path(__file__).resolve().parent
    FreeShell,replay_model=model_class(data,here,a.frozen_free_shell)
    sh=FreeShell(a.cache,p.nr,p.nt,p.K,p.M,p.h,
                 angles=phase_angles(float(getattr(p,'family_step_deg',15.))),grid_dir=a.grid_dir)
    if sh.size!=data['n_shell_dofs']:
        raise ValueError('Producer and evaluator coefficient counts differ')
    if 'raw_angles_deg' in data and list(sh.angles)!=data['raw_angles_deg']:
        raise ValueError('Producer and evaluator phase enrichments differ')
    phase_map=sampler_audit(sh)
    ids=[]
    for angle in map(float,a.angles.split(',')):
        match=next((i for i,r in enumerate(data['states']) if r['direction']=='increasing' and
                    np.isclose(r['theta_deg'],angle,rtol=0,atol=1e-8)),None)
        if match is None: raise ValueError(f'missing increasing-sweep state at {angle:g} degrees')
        ids.append(match)
    with np.load(a.states,allow_pickle=False) as z:
        if 'metadata' in z:
            meta=json.loads(z['metadata'].item())
            if (meta['model_source_sha256']!=data['model_source_sha256'] or
                    meta['parameters']!=data['parameters']):
                raise ValueError('coefficient checkpoint and JSON source disagree')
        if z['x'].shape!=(len(data['states']),sh.size) or not np.allclose(z['theta_deg'],
                   [r['theta_deg'] for r in data['states']],rtol=0,atol=1e-8):
            raise ValueError('coefficient checkpoint and phase sequence disagree')
        init={i:(z['x'][i].copy(),z['d'][i].copy()) for i in ids}
    files=[a.cycle,a.states,Path(__file__)]+[here/s for s in
           ('contact_cycle_4f20805d.py','contact_waist_4f20805d.py','phase_enrichment_4f20805d.py','contact_readback_4f20805d.py')]
    result=dict(sha256={str(f):hashlib.sha256(f.read_bytes()).hexdigest() for f in files},
                recorded_model_source_sha256=data['model_source_sha256'],replay_model_source_sha256=replay_model,
                raw_angles_deg=list(sh.angles),independent_phase_basis=phase_map,
                physical_parameters=data['parameters'],angular_nodes=nu,radial_panels=nr,cases=[],paired=[])
    a.out.parent.mkdir(parents=True,exist_ok=True)
    ex=None
    for offset in (0.,.5):
        if ex is not None:
            del ex.contact
        cp=Contact(ShiftedWaist(sh,offset,nu),nr,nu,p.radius)
        if ex is None:
            ex=Experiment(sh,cp,p)
        else:
            ex.contact=cp
        for i in ids:
            theta=np.deg2rad(data['states'][i]['theta_deg'])
            held,xh,dh=ex.solve(*init[i],theta)
            release,xr,dr=ex.solve(xh,dh,theta,release='polar')
            result['cases'].append(dict(offset_cells=offset,source_index=i,theta_deg=float(np.rad2deg(theta)),
                                        held=summary(held),polar_release=summary(release),
                                        spectrum=spectrum(ex,theta,xr,dr,release)))
            a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
            print(i,offset,release['total_potential_J'],result['cases'][-1]['spectrum']['transverse_class'],flush=True)
        del cp
    for i in ids:
        first,second=[r for r in result['cases'] if r['source_index']==i]
        r,s=first['polar_release'],second['polar_release']
        result['paired'].append(dict(source_index=i,theta_deg=first['theta_deg'],
            offset_half_minus_zero={k:s[k]-r[k] for k in ('total_potential_J','surface_abs',
                'projected_amplitude_ratio','fitted_family_rms_mm')},
            transverse_classes=[first['spectrum']['transverse_class'],second['spectrum']['transverse_class']],
            max_pad_force_difference_N=float(np.max(np.abs(np.array(s['pad_force_N'])-r['pad_force_N']))),
            both_relaxed_stationary=all(q['stationary'] for q in (first['held'],second['held'],r,s))))
    a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
