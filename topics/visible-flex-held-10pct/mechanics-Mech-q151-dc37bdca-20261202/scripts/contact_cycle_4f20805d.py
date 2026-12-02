"""Quasistatic q151 waist contact cycle and independent releases (N, mm, rad)."""
import argparse
import atexit
import fcntl
import hashlib
import json
import os
from pathlib import Path

import numpy as np
from scipy.linalg import eigvalsh
from scipy.sparse.linalg import ArpackNoConvergence, LinearOperator, eigsh
from scipy.optimize import minimize, minimize_scalar
from scipy.spatial.transform import Rotation

from free_shell_4f20805d import FreeShell
from phase_enrichment_4f20805d import phase_angles, sampler_audit
from contact_waist_4f20805d import Contact, skin
from q151_ritz import D, components


def json_save(path, data):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(data,allow_nan=False,indent=2)+'\n')
    tmp.replace(path)


def work_balance(states):
    """Trapezoidal external work, including the turning point in both sweeps."""
    sweeps = {}
    for prev, cur in zip(states, states[1:]):
        angle = np.deg2rad(cur['theta_deg'] - prev['theta_deg'])
        work = float(.5 * angle * (prev['drive_torque_Nm'] + cur['drive_torque_Nm']))
        delta = cur['total_potential_J'] - prev['total_potential_J']
        rec = sweeps.setdefault(cur['direction'], dict(steps=0, work_J=0., delta_potential_J=0.,
                                                       max_abs_step_defect_J=0.))
        rec['steps'] += 1
        rec['work_J'] += work
        rec['delta_potential_J'] += delta
        rec['max_abs_step_defect_J'] = max(rec['max_abs_step_defect_J'], abs(work-delta))
    for rec in sweeps.values():
        rec['work_minus_delta_J'] = rec['work_J'] - rec['delta_potential_J']
    return dict(sweeps=sweeps, work_J=sum(r['work_J'] for r in sweeps.values()),
                delta_potential_J=sum(r['delta_potential_J'] for r in sweeps.values()),
                work_minus_delta_J=sum(r['work_minus_delta_J'] for r in sweeps.values()))


def save_cycle(out, data, loaded, released):
    """Publish the self-contained restart before its human-readable JSON mirror."""
    data['external_work'] = work_balance(data['states'])
    n = data['n_shell_dofs']
    release_rows = data['releases']
    tmp = out/'states.npz.tmp'
    with tmp.open('wb') as stream:
        np.savez_compressed(stream, checkpoint_version=2, metadata=json.dumps(data, allow_nan=False),
            x=np.asarray([s[0] for s in loaded]).reshape(-1,n),
            d=np.asarray([s[1] for s in loaded]).reshape(-1,2),
            theta_deg=np.asarray([r['theta_deg'] for r in data['states']]),
            release_x=np.asarray([s[0] for s in released]).reshape(-1,n),
            release_d=np.asarray([s[1] for s in released]).reshape(-1,2),
            release_from_index=np.asarray([r['from_index'] for r in release_rows], dtype=int),
            release_hand=np.asarray([r['release'] for r in release_rows], dtype='U5'),
            release_rotvec_rad=np.asarray([r['pose_increment_rotvec_rad'] for r in release_rows]).reshape(-1,3),
            release_shift_mm=np.asarray([r['pose_translation_mm'] for r in release_rows]).reshape(-1,3))
    tmp.replace(out/'states.npz')
    json_save(out/'cycle.json', data)


def resume_cycle(out, data, angles):
    archive = out/'states.npz'
    if not archive.exists():
        if (out/'cycle.json').exists():
            raise ValueError('Existing partial JSON has no restart coefficients. Use a new output directory.')
        return data, [], []
    with np.load(archive, allow_pickle=False) as z:
        if 'checkpoint_version' not in z or int(z['checkpoint_version']) != 2:
            raise ValueError('Legacy output has no complete restart metadata. Use a new output directory.')
        saved = json.loads(z['metadata'].item())
        if saved.get('model_source_sha256') != data.get('model_source_sha256'):
            raise ValueError('Restart model source differs from the saved coefficient basis or contact law')
        for key, value in data['parameters'].items():
            if key not in ('out','cache','grid_dir') and saved['parameters'].get(key) != value:
                raise ValueError(f'Restart parameter differs: {key}')
        n, m = len(saved['states']), len(saved['releases'])
        if (z['x'].shape != (n,data['n_shell_dofs']) or z['d'].shape != (n,2)
                or z['release_x'].shape != (m,data['n_shell_dofs']) or z['release_d'].shape != (m,2)
                or n > len(angles) or not np.allclose(z['theta_deg'],angles[:n],rtol=0,atol=1e-9)):
            raise ValueError('Inconsistent restart dimensions or loading history')
        if (not np.array_equal(z['release_from_index'],[r['from_index'] for r in saved['releases']]) or
                z['release_hand'].tolist()!=[r['release'] for r in saved['releases']] or
                not np.allclose(z['theta_deg'],[r['theta_deg'] for r in saved['states']],rtol=0,atol=1e-9)):
            raise ValueError('Restart source-state labels disagree with diagnostics')
        loaded = list(zip(z['x'],z['d']))
        released = list(zip(z['release_x'],z['release_d']))
    json_save(out/'cycle.json', saved)
    return saved, loaded, released


def left_jacobian(v):
    a = np.linalg.norm(v)
    x,y,z = v
    cross = np.array([[0,-z,y],[z,0,-x],[-y,x,0.]])
    if a < 1.e-4:
        b,c = .5-a*a/24,1/6-a*a/120
    else:
        b,c = (1-np.cos(a))/a**2,(a-np.sin(a))/a**3
    return np.eye(3)+b*cross+c*cross@cross


class Isometry:
    """Position-only material family in the polar-hand body frame."""
    def __init__(self,shell):
        self.shell = shell
        g = shell.grid
        self.spec = np.fft.fft(g.samples[0],axis=1)
        m = self.spec.shape[1]
        self.frequency = np.fft.fftfreq(m,1/m)
        self.labels = np.arange(0.,np.pi,np.pi/36)
        self.bank = np.stack([self.position(a) for a in self.labels])
        self.w = shell.weights/shell.area

    def position(self,a):
        g = self.shell.grid
        y = np.fft.ifft(self.spec*np.exp(-1j*a*self.frequency)[None,:,None],axis=1)
        return components(y.real[:,::g.ss,:][None,...],g.u,True)[0]

    def evaluate(self,x,theta,stats):
        shell = self.shell
        g = shell.grid
        y = shell.jets(x)[0]
        def ms(a):
            delta = y-self.position(a)
            return np.einsum('ruc,ruc,ru->',delta,delta,self.w)
        scores = [np.einsum('ruc,ruc,ru->',y-p,y-p,self.w) for p in self.bank]
        a = self.labels[np.argmin(scores)]
        step = np.pi/36
        fit = minimize_scalar(ms,bounds=(a-step,a+step),method='bounded',
                              options={'xatol':1e-7})
        a = fit.x
        for f in stats['fingers']:
            if 'peak_material' not in f:
                continue
            p = f['peak_material']
            j = np.asarray(shell._geom.jets(p['chart'],np.array([p['q']]),np.array([p['u']]),
                                           alpha=a,side=p['side']))*shell.scale*150/shell._geom.height
            sign = p['side']*(-1 if p['chart']=='shoulder' else 1)
            ref, n, _, _ = skin(j,sign,shell.h)
            f['inward_from_fitted_family_mm'] = float((ref[0,0]-f['current_skin_body_mm'])@(sign*n[0,0]))
        c,s = shell.natural_observables+shell.observables@x
        r = np.linalg.norm(y[shell.rings,:,:2],axis=-1)
        harmonic = 2*np.mean(r*np.exp(-2j*g.u))
        natural_rad = np.linalg.norm(g.y0[0,shell.rings,:,:2],axis=-1)
        natural_r2 = abs(2*np.mean(natural_rad*np.exp(-2j*g.u)))
        return dict(projected_C_mm=float(c),projected_S_mm=float(s),
                    projected_amplitude_ratio=float(np.hypot(c,s)/abs(shell.natural_C)),
                    material_harmonic_angle_deg=float(np.rad2deg(np.arctan2(s,c))/2),
                    radius_R2_mm=float(abs(harmonic)),radius_R2_ratio=float(abs(harmonic)/natural_r2),
                    fitted_alpha_mod180_deg=float(np.rad2deg(a)%180),
                    fitted_alpha_plus_theta_wrapped_deg=float((np.rad2deg(a+theta)+90)%180-90),
                    fitted_family_rms_mm=float(np.sqrt(fit.fun)),
                    minus_theta_family_rms_mm=float(np.sqrt(ms(-theta))))


class Experiment:
    def __init__(self,shell,contact,args):
        self.shell,self.contact,self.args = shell,contact,args
        g = shell.grid
        patch = g.d <= .1*D
        top = shell.frame((patch & (g.side>0))[:,None])
        bottom = shell.frame((patch & (g.side<0))[:,None])
        load = top if args.end=='free' else np.vstack((top,bottom[-1]))
        self.constraint_rows = load
        self.W = shell.whitener(load)
        self.pose_weights = []
        for side in (1,-1):
            w = shell.weights*(patch & (g.side==side))[:,None]
            w = w/w.sum()
            p0 = g.y0[0]-(w[...,None]*g.y0[0]).sum(axis=(0,1))
            self.pose_weights.append((w,p0))
        # During polar release the upper mean-pose rows merely define body
        # coordinates; a free rotation and translation move this frame in lab.
        self.Wrel = self.W if args.end=='free' else shell.whitener(top)
        self.iso = Isometry(shell)

    def pose_branch(self,x,sync):
        y = self.shell.jets(x)[0]
        values = []
        for w,p in self.pose_weights:
            H = np.einsum('ruc,rud,ru->cd',p,y,w)
            H0 = np.einsum('ruc,rud,ru->cd',p,p,w)
            if not values:
                a = np.trace(H)*np.eye(3)-(H+H.T)/2
                a0 = np.trace(H0)*np.eye(3)-H0
                values.append(float(eigvalsh(a,a0)[0]))
            else:
                values.append(float((H[0,0]+H[1,1])/(H0[0,0]+H0[1,1])))
        return dict(upper_pose_min_correlation=values[0],lower_yaw_correlation=values[1],
                    proper_pose=values[0]>0 and (not sync or values[1]>0))

    def solve(self,x0,d0,theta,release=None):
        args,shell = self.args,self.shell
        W = self.Wrel if release=='polar' else self.W
        n = W.shape[1]
        soft = args.gap=='compliant' and release!='waist'
        nf = 2 if soft else 0
        free_pose = release=='polar'
        start = np.zeros(n+nf+6*free_pose)
        def unpack(z):
            x = x0+W@z[:n]
            d = d0+z[n:n+2] if soft else np.zeros(2)
            rot = z[n+nf:n+nf+3]/30 if free_pose else np.zeros(3)
            shift = z[-3:] if free_pose else np.zeros(3)
            return x,d,rot,shift
        def potential(z,details=False):
            x,d,rot,shift = unpack(z)
            u, gx = shell.energy_gradient(x)
            finger_u = 0.
            if release=='waist':
                cp, m, stats = 0.,0.,{'fingers':[]}
                gd = np.zeros(2)
            else:
                rr = Rotation.from_rotvec(rot).as_matrix() if free_pose else None
                cp,gc,gd,m,stats = self.contact.value(x,theta,d,args.penalty,rr,shift)
                gx += gc
                if soft:
                    finger_u = .5*args.finger_stiffness*(d@d)
                    gd += args.finger_stiffness*d
            gradient = W.T@gx
            if soft:
                gradient = np.r_[gradient,gd]
            if free_pose:
                gr = (left_jacobian(rot).T@stats['pose_moment_Nmm'])/30
                gradient = np.r_[gradient,gr,stats['pose_force_N']]
            total = u+cp+finger_u
            if not details:
                return total,gradient
            diagnostics = shell.strains(x)
            diagnostics.update(self.iso.evaluate(x,theta,stats))
            upper = lower = None
            if release is None:
                lower = 0.
                if args.end == 'sync':
                    A = self.constraint_rows
                    norms = np.linalg.norm(A, axis=1)
                    multipliers = np.linalg.lstsq((A/norms[:,None]).T, gx, rcond=None)[0] / norms
                    w, p = self.pose_weights[-1]
                    y = shell.jets(x)[0]
                    correlation = np.sum(w*(p[...,0]*y[...,0] + p[...,1]*y[...,1]))
                    lower = float(multipliers[-1]*correlation/1000)
                upper = float(m/1000 - lower)
            return dict(**diagnostics,contact_J=cp/1000,finger_J=finger_u/1000,
                        total_potential_J=total/1000,drive_torque_Nm=m/1000 if release is None else None,
                        upper_drive_torque_Nm=upper,lower_drive_torque_Nm=lower,
                        fingers=stats['fingers'],pose_translation_mm=shift.tolist(),
                        pose_increment_rotvec_rad=rot.tolist(),
                        grad_inf_scaled=float(abs(gradient).max()))
        best = start
        iterations = 0
        for _ in range(args.restarts+1):
            r = minimize(potential,best,method='L-BFGS-B',jac=True,
                         options={'maxiter':args.maxiter,'maxcor':24,'maxls':40,
                                  'gtol':args.gtol/4,'ftol':2.e-15})
            best = r.x
            iterations += int(r.nit)
            if abs(r.jac).max() <= args.gtol:
                break
        stability = None
        do_check = args.stability=='all' or (args.stability!='none' and any(
            abs(np.rad2deg(theta)-float(a))<1.e-6 for a in args.stability.split(',')))
        if do_check:
            # H is in the same constrained, stiffness-scaled coordinates used
            # for stationarity. Finite differences also differentiate contact
            # normals and the six free-pose variables on release.
            for attempt in range(3):
                zref = best.copy()
                rng = np.random.default_rng(151)
                def hv(v):
                    norm = np.linalg.norm(v)
                    if not norm:
                        return np.zeros_like(v)
                    t = args.hessian_step/norm
                    return (potential(zref+t*v)[1]-potential(zref-t*v)[1])/(2*t)
                # ARPACK can project its initial residual into range(H),
                # losing an exact rigid kernel. An algebraic spectral shift
                # retains that subspace; it is not added to physical energy.
                spectral_shift = 2.37
                H = LinearOperator((len(best),len(best)),
                                   matvec=lambda v:hv(v)+spectral_shift*v,dtype=float)
                try:
                    eig,ve = eigsh(H,k=1,which='SA',v0=rng.standard_normal(len(best)),
                                   tol=1.e-8,maxiter=500)
                    v = ve[:,0]
                    lam = float(eig[0]-spectral_shift)
                except ArpackNoConvergence:
                    stability = dict(converged=False)
                    break
                residual = float(np.linalg.norm(hv(v)-lam*v))
                t = args.hessian_step/2
                half = float(v@(potential(zref+t*v)[1]-potential(zref-t*v)[1])/(2*t))
                tol = max(2.e-4,5*abs(lam-half),5*residual)
                stability = dict(converged=True,least_ritz_curvature=lam,half_step_rayleigh=half,
                                 eigen_residual=residual,negative_resolved=lam < -tol,
                                 tolerance=tol,branch_restart_count=attempt,
                                 spectral_shift=spectral_shift,neutral_or_unresolved=abs(lam)<=tol)
                if free_pose:
                    pose = np.eye(len(best))[-6:]
                    stability['pure_pose_rayleigh'] = [float(v@hv(v)) for v in pose]
                if lam >= -tol or attempt==2:
                    break
                options = []
                for sign in (1,-1):
                    seed = best+sign*.03*v
                    trial = minimize(potential,seed,method='L-BFGS-B',jac=True,
                                     options={'maxiter':args.maxiter,'maxcor':24,'maxls':40,
                                              'gtol':args.gtol/4,'ftol':2.e-15})
                    iterations += int(trial.nit)
                    options.append(trial)
                trial = min(options,key=lambda t:t.fun)
                if trial.fun >= potential(best)[0]-1.e-10:
                    break
                best,r = trial.x,trial
        row = potential(best,True)
        row.update(theta_deg=float(np.rad2deg(theta)),release=release,iterations=iterations,
                   stationary=row['grad_inf_scaled']<=args.gtol,optimizer_message=str(r.message))
        x,d,_,_ = unpack(best)
        row.update(self.pose_branch(x,args.end=='sync' and release!='polar'))
        row['stability_check'] = stability
        row['stability_status'] = ('unchecked' if stability is None else
                                   'inconclusive' if not stability['converged'] else
                                   'resolved_negative' if stability['negative_resolved'] else
                                   'no_resolved_negative')
        row['stationary'] = row['stationary'] and row['proper_pose']
        return row,x,d


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--grid-dir')
    p.add_argument('--h',type=float,default=.6)
    p.add_argument('--gap',choices=['fixed','compliant'],default='fixed')
    p.add_argument('--end',choices=['free','sync'],default='free')
    p.add_argument('--finger-stiffness',type=float,default=1.)
    p.add_argument('--radius',type=float,default=10.)
    p.add_argument('--penalty',type=float,default=8.)
    p.add_argument('--nr',type=int,default=6)
    p.add_argument('--nt',type=int,default=48)
    p.add_argument('--K',type=int,default=4)
    p.add_argument('--M',type=int,default=3)
    p.add_argument('--family-step-deg',type=float,choices=[5.,15.],default=15.,
                   help='Spacing of exact family trial-space enrichments; independent of loading step')
    p.add_argument('--contact-radial',type=int,default=4)
    p.add_argument('--contact-angular',type=int,default=96)
    p.add_argument('--step',type=float,default=15.)
    p.add_argument('--angles',help='explicit comma-separated degrees for partial pilot')
    p.add_argument('--skip-release',action='store_true')
    p.add_argument('--gtol',type=float,default=2.e-4)
    p.add_argument('--stability',default='none',help='none, all or a comma-separated list of degrees')
    p.add_argument('--hessian-step',type=float,default=2.e-5)
    p.add_argument('--maxiter',type=int,default=450)
    p.add_argument('--restarts',type=int,default=1)
    args = p.parse_args()
    if min(args.step,args.finger_stiffness,args.penalty,args.gtol)<=0:
        p.error('step, stiffness, penalty and tolerance must be positive')
    if args.angles:
        angles = np.array(list(map(float,args.angles.split(','))))
    else:
        n = round(360/args.step)
        if n<1 or not np.isclose(n*args.step,360):
            p.error('step must divide 360 degrees')
        forward = np.linspace(0.,360.,n+1)
        angles = np.r_[forward,forward[-2::-1]]
    args.out.mkdir(exist_ok=True,parents=True)
    # Each output directory belongs to one continuation at a time.
    directory_fd = os.open(args.out, os.O_RDONLY)
    atexit.register(os.close, directory_fd)
    fcntl.flock(directory_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    sh = FreeShell(args.cache,args.nr,args.nt,args.K,args.M,args.h,
                   angles=phase_angles(args.family_step_deg),grid_dir=args.grid_dir)
    phase_map = sampler_audit(sh)
    contact = Contact(sh,args.contact_radial,args.contact_angular,args.radius)
    ex = Experiment(sh,contact,args)
    x,d = np.zeros(sh.size),np.zeros(2)
    params = {k:(str(v) if isinstance(v,Path) else v) for k,v in vars(args).items()}
    data = dict(parameters=params,short_axis_skin_width_mm=contact.short_axis_skin_width_mm,
                rest_centers_mm=contact.rest_centers.tolist(),n_shell_dofs=sh.size,
                natural_projected_C_mm=sh.natural_C,states=[],releases=[],
                raw_angles_deg=list(sh.angles),independent_phase_basis=phase_map)
    scripts = Path(__file__).resolve().parent
    data['model_source_sha256'] = {name: hashlib.sha256((scripts/name).read_bytes()).hexdigest() for name in
        ('contact_cycle_4f20805d.py','contact_waist_4f20805d.py','free_shell_4f20805d.py',
         'q151_ritz.py','q151_geometry.py','ritz_tangent.py','phase_enrichment_4f20805d.py')}
    data, history, released = resume_cycle(args.out, data, angles)
    if history:
        x,d = history[-1]
    for i in range(len(history),len(angles)):
        deg = angles[i]
        row,x,d = ex.solve(x,d,np.deg2rad(deg))
        row['index'] = i
        row['direction'] = 'decreasing' if i and deg<angles[i-1] else 'increasing'
        data['states'].append(row)
        history.append((x.copy(),d.copy()))
        save_cycle(args.out,data,history,released)
        print(f"{i}  theta={deg:g}  U={row['total_potential_J']:.8g} J  "
              f"torque={row['drive_torque_Nm']:.8g} Nm  ginf={row['grad_inf_scaled']:.4g}  nit={row['iterations']}",flush=True)
    if not args.skip_release:
        candidates = {int(np.argmax([r['total_potential_J'] for r in data['states']])),
                      int(np.argmin([r['projected_amplitude_ratio'] for r in data['states']]))}
        for deg in (45.,90.,360.):
            found = np.flatnonzero(np.isclose(angles,deg))
            if len(found):
                candidates.add(int(found[0]))
        for i in sorted(candidates):
            for hand in ('waist','polar'):
                if any(r['from_index']==i and r['release']==hand for r in data['releases']):
                    continue
                row,rx,rd = ex.solve(*history[i],np.deg2rad(angles[i]),release=hand)
                row['from_index'] = i
                data['releases'].append(row)
                released.append((rx,rd))
                save_cycle(args.out,data,history,released)
    data['all_stationary'] = all(r['stationary'] for r in data['states']+data['releases'])
    save_cycle(args.out,data,history,released)


if __name__=='__main__':
    main()
