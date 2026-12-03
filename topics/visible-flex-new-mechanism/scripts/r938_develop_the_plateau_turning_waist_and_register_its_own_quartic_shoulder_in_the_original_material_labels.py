"""The smooth turning plateau's own mass and Cartesian evolution, in original arclength.

The input is the explicitly defined C-infinity plateau, not a read of a J12 position
or a J12 coefficient. Two independent Galerkin/physical grids give finite diagnostics
and restorable endpoint data. Continuum existence and geometry use separate proofs.
"""
import argparse
import hashlib
import json
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import expit, roots_legendre

import r938_develop_the_exact_J12_quartic_shoulders_to_the_full_target_and_archive_their_true_traces as existing

frame = existing.parent
mass = frame.mass
flip = np.array([-1., -1., 1.])
T0 = Fraction(5882007452315891, 18014398509481984)
T1 = T0 + Fraction.from_float(.028)


def clean(value):
    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean(v) for v in value]
    if isinstance(value, np.ndarray):
        return clean(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    return value


def density(theta):
    distance = np.abs((theta % np.pi) - np.pi / 2)
    y = (distance - .09) / .03
    q = np.ones_like(y)
    q[y >= 1] = 0.
    interior = (0 < y) & (y < 1)
    x = y[interior]
    q[interior] = expit(1 / x - 1 / (1 - x))
    return .36 + (.64 * np.pi / .21) * q


class OriginalWaist:
    def __init__(self, order):
        self.x, self.w = roots_legendre(order)
        self.cuts = np.pi / 2 + np.array([-np.pi / 2, -.12, -.09, .09, .12, np.pi / 2])
        self.full = [np.zeros(3)]
        for a, b in zip(self.cuts[:-1], self.cuts[1:], strict=True):
            self.full.append(self.full[-1] + self.integral(a, np.array([b]))[0])
        self.full = np.array(self.full)
        self.A = -.5 * self.full[-1, 1]
        self.B = self.point(np.array([np.pi / 2]))[1][0, 1]

    def integral(self, a, b):
        h = (b - a) * .5
        raw = a + h[:, None] * (1 + self.x)
        w = density(raw) * self.w * h[:, None]
        return np.stack((w.sum(1), -(w*np.sin(raw)).sum(1), (w*np.cos(raw)).sum(1)), axis=1)

    def point(self, angles):
        if np.any(angles < 0) or np.any(angles > np.pi):
            raise ValueError('angle outside the registered upper half-period')
        idx = np.searchsorted(self.cuts[1:-1], angles, side='right')
        ans = np.empty((len(angles), 3))
        for j in np.unique(idx):
            take = (idx == j)
            ans[take] = self.full[j] + self.integral(self.cuts[j], angles[take])
        return ans[:, 0], np.column_stack((self.A + ans[:, 1], ans[:, 2], np.full(len(ans), .01)))

    def initial(self, model, theta, coef):
        state = np.zeros((2, model.k + 1), complex)
        state[0] = coef[:model.k + 1].real
        state[0, 0] = 1.
        target = theta + model.primitive(model.values(state[0])-1)
        if abs(target[0])>2e-13:
            raise ArithmeticError('reflection origin drift in initial label map')
        target -= target[0]
        if np.min(np.diff(target)) <= 0:
            raise ArithmeticError('invalid original-material label map')
        t = theta.copy()
        lo = np.zeros(len(t))
        hi = np.full(len(t), np.pi)
        for _ in range(32):
            u, pos = self.point(t)
            delta = target - u
            pending = np.abs(delta) > 2e-14
            if not np.any(pending):
                break
            lo = np.where(pending & (delta > 0), t, lo)
            hi = np.where(pending & (delta < 0), t, hi)
            new = t + delta / density(t)
            t = np.where(pending, np.where((new > lo) & (new < hi), new, (lo+hi)/2), t)
        u, pos = self.point(t)
        inv_error = np.max(np.abs(u-target))
        if inv_error > 1e-12:
            raise ArithmeticError('plateau arclength inversion failed')
        e = np.column_stack((-np.sin(t), np.cos(t), 0*t))
        T = np.zeros_like(e)
        T[:, 2] = 1.
        R = np.stack((e, T, np.cross(T, e)), axis=-1)
        quat = np.zeros((model.n, 4))
        quat[:, 0] = 1.
        return state, R, (quat, pos), inv_error


def uniform_labels(u, data, counts, parity):
    if abs(u[0])>2e-13:
        raise ArithmeticError('reflection origin drift in physical labels')
    u=u-u[0]
    if np.any(np.diff(u) <= 0) or u[-1] >= np.pi:
        raise ArithmeticError('invalid arclength interpolation interval')
    abscissa = np.r_[u, u+np.pi, 2*np.pi]
    values = np.concatenate((data, data * parity, data[:1]), axis=0)
    return CubicSpline(abscissa, values, axis=0, bc_type='periodic')(np.arange(counts)*np.pi/counts)


def run_level(out, opt, knots, uniform_count, doc, save):
    k, quadrature = opt['half_frequency'], opt['gauss_order']
    model = existing.QuarticMass(k, existing.Quartic(float(T1)))
    theta = np.arange(model.n)*np.pi/model.n
    fft_n = 2**(int(np.ceil(np.log2(16*(k+1)))))
    coef = np.fft.rfft(density(np.arange(fft_n)*np.pi/fft_n), norm='forward')
    fine = np.fft.rfft(density(np.arange(2*fft_n)*np.pi/(2*fft_n)), norm='forward')
    waist = OriginalWaist(quadrature)
    state, R, body, inv_error = waist.initial(model, theta, fine)
    jet = model.timejet(0., state)
    initial_state = state.copy()
    cfft = model.values(state[0])
    other = OriginalWaist(quadrature+24)
    independent_u, independent_x = other.point(theta)
    base_u, base_x = waist.point(theta)
    rec = dict(settings=opt, times=[], waist=dict(A=waist.A, B=waist.B, discrepancy=waist.A-waist.B,
        generated_half_perimeter=waist.full[-1,0], quarter_shift_floor=.942, density_degree_2k=2*k,
        sample_max_inlet_density_error=float(np.max(np.abs(cfft-density(theta)))),
        coefficient_discrepancy_between_FFTs=float(np.max(abs(coef[:k+1]-fine[:k+1]))),
        sampled_inversion_residual=inv_error, independent_quadrature_arclength_error=np.max(abs(independent_u-base_u)),
        independent_quadrature_position_error=np.linalg.norm(independent_x-base_x,axis=-1).max()))
    doc['levels'].append(rec)
    alljets, six, lmn, utimes, reads = [], [], [], [], []
    fullpos = []
    stats = dict(step_count=0, rejected=0, maximum_transport_speed=0., max_nonlinear_residual_sample=0.)
    jfile = out/f'plateau-mass-time-field-{k}.npz'
    xfile = out/f'plateau-original-material-physical-{k}.npz'
    # Save every time jet for direct residual verification. The recipient also
    # gets fixed-label coordinates and the last body frame for continuation.
    def checkpoint(i):
        np.savez_compressed(jfile, exact_times=np.array([str(x) for x in knots[:i+1]]),
            t=np.array([float(x) for x in knots[:i+1]]), mode=model.wave, field_time_jet=np.array(alljets),
            first_state=initial_state, initial_frame=R, quaternion=body[0], position=body[1],
            metric_controls=np.array([1.,0.,0.,0.,1/64]))
        np.savez_compressed(xfile, t=np.array(utimes), material_u=np.arange(uniform_count)*np.pi/uniform_count,
            quantity_order=np.array(['X','Xt','Xu','Xtt','Xtu','Xuu','e','N']),
            material_jets=np.array(six), lmn=np.array(lmn), full_mass_angle=theta,
            saved_ring_indices=np.array(sorted(set([0,len(knots)-1,*range(0,len(knots),8)])))[:len(fullpos)],
            retained_position_mass_chart=np.array(fullpos), waist_half_height=.01,
            convention='one half circle, horizontal z half-turn for other half; inward N=Xt cross e')
        rec.update(last_valid_time=str(knots[i]), mass_file=frame.meta(jfile), xyz_file=frame.meta(xfile),
                   integrator_statistics=stats)
        save()

    for i, t_exact in enumerate(knots):
        t = float(t_exact)
        if i:
            left = float(knots[i-1]); dt=t-left
            state, nstep, rejected, speed = model.step(left,state,t,opt['maximum_time_step'],.32)
            newjet = model.timejet(t,state)
            poly = mass.polynomial(jet,newjet,dt)
            body = frame.step_body(model,R,body,poly,left,t,opt['frame_substeps'])
            stats['step_count'] += nstep
            stats['rejected'] += rejected
            stats['maximum_transport_speed'] = max(stats['maximum_transport_speed'],speed)
            for z in (.25,.5,.75):
                y,dy = mass.evaluate(poly,z,dt)
                d = mass.measure(model,left+z*dt,y,dy)
                stats['max_nonlinear_residual_sample'] = max(stats['max_nonlinear_residual_sample'],d['sup_E'])
            jet = newjet
        alljets.append(jet)
        reading, y, u = frame.physical(model,R,body,t,jet)
        reading['floating_mirror_origin_label']=float(u[0])
        p,v,pp,_ = model.metric(t)
        C,Y=model.values(state)
        n = np.cross(y[1],y[2])
        n /= np.linalg.norm(n,axis=1)[:,None]
        bundle=np.moveaxis(np.concatenate((y,y[2:3]/p,n[None,:,:]),axis=0),1,0)
        if min(C)<=0:
            raise ArithmeticError('nonpositive mass density')
        lm = np.column_stack((1/(p*C),Y/(p*p*C),Y*Y/(p**3*C)-pp*C))
        full = uniform_labels(u,bundle,uniform_count,flip)
        xyz_lmn = np.stack((np.sum(full[:,5]*full[:,7],-1)/p**2,
                            np.sum(full[:,4]*full[:,7],-1)/p,np.sum(full[:,3]*full[:,7],-1)),axis=-1)
        tr = uniform_labels(u,lm,uniform_count,1.)
        six.append(full);lmn.append(tr);utimes.append(t)
        reading['material_form_difference_from_independent_XYZ'] = np.max(abs(tr-xyz_lmn),axis=0)
        rec['times'].append(reading)
        if i%8==0 or i+1==len(knots):
            fullpos.append(y[0].astype('float64',copy=True))
        if i%16==0 or i+1==len(knots):
            checkpoint(i)
    rec['status']='completed new plateau waist and full true-metric collar at original labels'
    save()
    return np.asarray(six),np.asarray(lmn)


def main():
    ap = argparse.ArgumentParser()
    for k in ('config','out'):
        ap.add_argument('--'+k, type=Path, required=True)
    o=ap.parse_args()
    c=json.loads(o.config.read_bytes());o.out.mkdir(exist_ok=True,parents=True)
    if c['rho']!={'r':'9/25','a':'9/100','transition':'3/100','step':'flat expit','mean_q':'21/(100*pi)'}:
        raise ValueError('different input waist')
    if Fraction(c['first_endpoint'])!=T0 or Fraction(c['final_endpoint'])!=T1:
        raise ValueError('different material window')
    a,b=c['radial_panels']
    knots=[T0*i/a for i in range(a+1)]+[T0+(T1-T0)*i/b for i in range(1,b+1)]
    if len(set(knots))!=len(knots):raise ValueError('repeated nominal time label')
    started=time.perf_counter_ns()
    doc=dict(status='started',source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             config_sha256=hashlib.sha256(o.config.read_bytes()).hexdigest(),old_J12_science_or_input_coordinates=0,
             mathematical_domain='own original material u, dt^2 + (1+t^4/64)^2 du^2',
             scope='New plateau from its actual smooth density on the turning circle. Floating approximations, numerical refinement and original-label position derivatives. No directed interval enclosure for these files; mathematical existence and the full geometric construction are separate.',levels=[])
    def save():
        doc['science_ns']=time.perf_counter_ns()-started
        path=o.out/'summary.json';tmp=path.with_suffix('.tmp')
        tmp.write_text(json.dumps(clean(doc),allow_nan=False)+'\n');tmp.replace(path)
    try:
        save()
        data=[run_level(o.out,opt,knots,c['label_count'],doc,save) for opt in c['readings']]
        x0,s0=data[0];x1,s1=data[1]
        dg=np.max(np.linalg.norm(x1-x0,axis=-1),axis=1)
        df=np.max(abs(s1-s0),axis=1)
        doc['independent_same_label_comparison']=dict(all_times_sixjet_and_frame=dg.max(axis=0),
            terminal_sixjet_and_frame=dg[-1],terminal_form=df[-1],all_times_form=df.max(axis=0))
        for tr in doc['levels']:
            tr['max_gram_on_saved_native_rings']=max(row['maximum_true_relative_Gram'] for row in tr['times'])
            tr['max_position_curvature_on_saved_native_rings']=max(row['maximum_true_position_principal_curvature'] for row in tr['times'])
        doc['status']='completed two independent original-label plateau developments';save()
        print('TRUE_PLATEAU_OUTLET_RETURN',json.dumps(clean({**doc,'levels':[{k:v for k,v in d.items() if k!='times'} for d in doc['levels']]}),allow_nan=False),flush=True)
    except Exception as exc:
        doc.update(status='partial, preserved completed C/Y and physical checkpoints',error=repr(exc));save();raise


if __name__=='__main__':
    main()
