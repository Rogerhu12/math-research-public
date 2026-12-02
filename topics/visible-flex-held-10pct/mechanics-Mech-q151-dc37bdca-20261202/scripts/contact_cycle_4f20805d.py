"""Quasistatic q151 waist contact cycle and independent releases (N, mm, rad)."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigvalsh
from scipy.sparse.linalg import ArpackNoConvergence, LinearOperator, eigsh
from scipy.optimize import minimize, minimize_scalar
from scipy.spatial.transform import Rotation

from free_shell_4f20805d import FreeShell
from contact_waist_4f20805d import Contact, skin
from q151_ritz import D, components


def json_save(path, data):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(data,allow_nan=False,indent=2)+'\n')
    tmp.replace(path)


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
            return dict(**diagnostics,contact_J=cp/1000,finger_J=finger_u/1000,
                        total_potential_J=total/1000,drive_torque_Nm=m/1000 if release is None else None,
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
                H = LinearOperator((len(best),len(best)),matvec=hv,dtype=float)
                try:
                    eig,ve = eigsh(H,k=1,which='SA',v0=rng.standard_normal(len(best)),
                                   tol=2.e-4,maxiter=300)
                    v = ve[:,0]
                    lam = float(eig[0])
                except ArpackNoConvergence:
                    stability = dict(converged=False)
                    break
                residual = float(np.linalg.norm(hv(v)-lam*v))
                t = args.hessian_step/2
                half = float(v@(potential(zref+t*v)[1]-potential(zref-t*v)[1])/(2*t))
                tol = max(2.e-4,5*abs(lam-half),5*residual)
                stability = dict(converged=True,least_ritz_curvature=lam,half_step_rayleigh=half,
                                 eigen_residual=residual,negative_resolved=lam < -tol,
                                 tolerance=tol,branch_restart_count=attempt)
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
    sh = FreeShell(args.cache,args.nr,args.nt,args.K,args.M,args.h,grid_dir=args.grid_dir)
    contact = Contact(sh,args.contact_radial,args.contact_angular,args.radius)
    ex = Experiment(sh,contact,args)
    x,d = np.zeros(sh.size),np.zeros(2)
    params = {k:(str(v) if isinstance(v,Path) else v) for k,v in vars(args).items()}
    data = dict(parameters=params,short_axis_skin_width_mm=contact.short_axis_skin_width_mm,
                rest_centers_mm=contact.rest_centers.tolist(),n_shell_dofs=sh.size,
                natural_projected_C_mm=sh.natural_C,states=[],releases=[])
    history = []
    for i,deg in enumerate(angles):
        row,x,d = ex.solve(x,d,np.deg2rad(deg))
        row['index'] = i
        row['direction'] = 'decreasing' if i and deg<angles[i-1] else 'increasing'
        data['states'].append(row)
        history.append((x.copy(),d.copy()))
        json_save(args.out/'cycle.json',data)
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
                row,_,_ = ex.solve(*history[i],np.deg2rad(angles[i]),release=hand)
                row['from_index'] = i
                data['releases'].append(row)
                json_save(args.out/'cycle.json',data)
    np.savez_compressed(args.out/'states.npz',x=np.stack([t[0] for t in history]),
                        d=np.stack([t[1] for t in history]),theta_deg=angles)
    data['all_stationary'] = all(r['stationary'] for r in data['states']+data['releases'])
    json_save(args.out/'cycle.json',data)


if __name__=='__main__':
    main()
