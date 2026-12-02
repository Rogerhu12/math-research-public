"""Continue the archived positive-sign b=.43 Codazzi torus, with a free skew.

The old 29 coefficients are copied from the published fixed row. On every
trial the remote odd part of the longitudinal second form is lifted by a
radial Codazzi potential. All geometric checks still involve the full circle.
The two physical developments are never used as an embedded reach estimate.
"""
import argparse
import json
import os
import time

for name in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[name] = os.environ.get('TORUS_BLAS_THREADS', '1')

import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.optimize import least_squares
from scipy.special import expit
import torsion_helix_rolling_center_whole_bvp as roll
import torsion_helix_scalar_codazzi_period as old

TAU = 2*np.pi
ARCHIVE = '44311ca4ae8d4d1cc9c632c80af5fc1edaa1d493953d5df1438a0ac211ea2926'
SEED = np.array([0.33537005998783614,-0.2484294533388761,-0.001818300778678246,-0.7110966602241282,-4.319944709304093,0.4185323893443042,2.3504719130244083,-0.8397296815318742,0.8397296923831242,-0.24184368197475048,-0.4018925766288404,-0.8397293315049192,0.22385188364341885,-0.15556739455571342,0.09154889726131017,-0.39174775348325525,0.04483589150489054,0.04055246534397157,0.10302890280238117,-0.17619043942428145,-0.031484734563448594,0.027871955306662918,0.00630542023483586,0.038568672156981954,0.05684138078111368,0.0054508649692891235,0.02797678217814591,0.08361005126976152,-0.0003489203721092885], dtype=float)


def step_and_prime(y):
    value = np.zeros_like(y)
    derivative = np.zeros_like(y)
    value[y >= 1.] = 1.
    inside = (y > 0.) & (y < 1.)
    x = y[inside]
    value[inside] = expit(-1./x + 1./(1.-x))
    derivative[inside] = value[inside]*(1.-value[inside])*(x**-2 + (1.-x)**-2)
    return value, derivative


def fft_derivative(a, scale):
    freq = np.fft.fftfreq(len(a), 1./len(a))
    if len(a)%2 == 0:
        freq[len(a)//2] = 0.
    return np.fft.ifft((1j*freq/scale)[:,None,None]*np.fft.fft(a,axis=0),axis=0).real


class Lifted(old.Basis):
    def __init__(self, n, core, modes, nfft):
        super().__init__(n, 3, modes, 3, .43, core, 1)
        self.probe = old.angular_grid(nfft)
        self.mode = np.arange(2,nfft//2,2)
        self.k = self.mode/core.d
        self.u = self.b*self.z
        self.du = self.u[1]
        width = .22*(self.u[-1]-.015)
        x, dx = step_and_prime((self.u-.015)/width)
        y, dy = step_and_prime((self.u[-1]-self.u)/width)
        self.chi = x*y
        self.chip = (dx*y-x*dy)/width
        self.last_lift = {}

    def recovered(self):
        # The old ordered (m,j,sine/cosine) block is a prefix of the new block.
        nx = np.zeros(self.count)
        nx[:len(SEED)-1] = SEED[:-1]
        nx[-1] = SEED[-1]
        return nx

    def intrinsic(self, angles, x):
        hhalf = np.pi*x[-1]
        all_angles = np.r_[angles, self.probe-hhalf]
        a, ap, app, rad, l, m, n = super().intrinsic(all_angles, x)
        old_l = l[len(angles):,-1]
        fourier = np.fft.rfft(old_l)/len(old_l)
        odd = -2*fourier[self.mode].imag
        l, m, n = l[:len(angles)], m[:len(angles)], n[:len(angles)]
        k2 = self.k[:,None]**2
        logpp = app/a-(ap/a)**2
        logppp = np.gradient(logpp, self.du, edge_order=2)
        H = -k2/a**2-logpp
        Hp = 2*k2*ap/a**3-logppp
        fraw = self.chi*H
        fpraw = self.chip*H+self.chi*Hp
        rhs = -k2*fraw/a**2 + ap*fpraw/a
        direct = cumulative_simpson(rhs, dx=self.du, axis=1, initial=0.)[:,-1]
        # Integrating by parts up to EACH u gives integral H*f + (a'/a)f.
        # This fixes the endpoint normalization with the positive squared norm,
        # while the independently sampled derivative form checks radial resolution.
        integrated = cumulative_simpson(self.chi*H**2,dx=self.du,axis=1,initial=0.) + (ap/a)*fraw
        denom = integrated[:,-1]
        if not np.all(np.isfinite(denom)) or np.min(denom)<=0.:
            raise ArithmeticError('The radial quadrature has no positive lifting norm')
        integrated[:,self.u <= .015] = 0.
        weights = -odd/denom
        angle = (angles[:,None]+hhalf)*self.mode
        sn = np.sin(angle)*weights
        cc = np.cos(angle)*(weights*self.k)
        delta_l = sn@integrated
        delta_m = cc@fraw
        delta_n = (sn@fpraw)/a
        self.last_lift = dict(odd_before_sample=max(abs(old_l-old_l[(-np.arange(len(old_l)))%len(old_l)]))/2,
               odd_coeff_peak=np.max(abs(odd)), minimum_moment_ratio=np.min(direct/denom),
               maximum_moment_ratio=np.max(direct/denom), maximum_added_l=np.max(abs(delta_l)),
               maximum_added_m=np.max(abs(delta_m)), maximum_added_n=np.max(abs(delta_n)),
               edge_added_m=np.max(abs(delta_m[:,[0,-1]])), edge_added_n=np.max(abs(delta_n[:,[0,-1]])))
        return a, ap, app, rad, l+delta_l, m+delta_m, n+delta_n

    def report(self, x, ns, cloud):
        # Fixed coefficients and angular lifting bandwidth across physical meshes.
        out = self.measure(x, ns, cloud)
        out['lift'] = self.last_lift.copy()
        t = TAU*(np.arange(ns)+.3271)/ns
        data = self.data(x, t, True)
        a, ap, app, rad, l, m, n = data['fields']
        p = data['points'][:ns]
        frames = data['frames'][:ns]
        sjet = fft_derivative(p,self.core.d)-a[::2][None,:,None]*frames[:,:,:,0]
        gauss = data['gauss'][:ns]
        index = np.unravel_index(np.argmax(abs(gauss)),gauss.shape)
        curvature = data['curvature'][:ns]
        ki = np.unravel_index(np.argmax(curvature),curvature.shape)
        out.update(odd_remote_l_offgrid=.5*np.max(abs(data['parity'])),
             gauss_L95=np.quantile(abs(gauss),.95), gauss_arg=[t[index[0]], self.u[index[1]]],
             curvature_arg=[t[ki[0]],self.u[ki[1]]], transported_sjet_rms=np.sqrt(np.mean(sjet**2)),
             offgrid_whole_position=np.max(np.linalg.norm(data['close'],axis=1)),
             offgrid_whole_frame=np.max(np.linalg.norm(data['frame'],axis=(1,2))))
        return out

    def objective(self, x, loc, predictor, weights):
        wg, wf, wc = weights
        ns = len(loc)
        anchor = -np.pi*x[-1]
        d = self.data(x, np.r_[loc,anchor], True)
        # loc is equispaced; the additional true fixed point is never used in a Fourier derivative.
        a, ap, app, rad, _, _, _ = d['fields']
        fr = d['frames'][:ns]
        pos = d['points'][:ns]
        jet = fft_derivative(pos,self.core.d)-a[::2][None,:,None]*fr[:,:,:,0]
        gauss = d['gauss'][:ns]
        kc = d['curvature'][:ns]
        size = gauss.size
        diam = self.core.row['win']['upper']
        radius = .1*diam
        pos_error = d['close'][:ns]/diam
        frame_error = d['frame'][:ns]
        # Previous dimensionless-Gauss-only scaling suppressed frame-incompatible
        # off-collar fields. Also fit directly transported longitudinal directions,
        # worst points in each u-slice, the independent axis anchor, and curvature.
        parts = [wg*radius**2*gauss/np.sqrt(size),
                 .31*wg*radius**2*np.max(abs(gauss),axis=0)/np.sqrt(gauss.shape[1]),
                 wf*pos_error/np.sqrt(ns), .43*wf*frame_error/np.sqrt(3*ns),
                 wf*.32*d['close'][ns]/diam, wf*.15*d['frame'][ns],
                 .53*wf*jet/np.sqrt(jet.size/3),
                 wc*np.maximum(radius*kc-.99,0.)/np.sqrt(size),
                 .40*wc*np.maximum(radius*np.max(kc,axis=0)-.99,0.)/np.sqrt(kc.shape[1]),
                 .5*np.maximum(.075-rad,0.)/np.sqrt(len(rad)),
                 np.array([max(1.-d['positive_mass']/(4*np.pi),0.)]),
                 .0025*(x-predictor)]
        return np.concatenate([q.ravel() for q in parts])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--steps',type=int,default=28)
    parser.add_argument('--s-nodes',type=int,default=36)
    parser.add_argument('--fine-steps',type=int,nargs='+',default=[48,80])
    parser.add_argument('--fine-nodes',type=int,nargs='+',default=[56,96])
    parser.add_argument('--modes',type=int,default=4)
    parser.add_argument('--lift-fft',type=int,default=128)
    parser.add_argument('--twists',type=float,nargs='+',default=[.035,.095,.17])
    parser.add_argument('--evals',type=int,default=22)
    parser.add_argument('--free-evals',type=int,default=24)
    parser.add_argument('--checkpoint-file',default=os.environ.get('CODAZZI_CHECKPOINT_FILE','helical_unlocked_checkpoints.jsonl'))
    opts = parser.parse_args()
    if (opts.steps < 16 or len(opts.fine_steps)!=len(opts.fine_nodes) or not opts.fine_steps
            or opts.lift_fft<32 or opts.lift_fft%4 or not 3<=opts.modes<=8
            or opts.s_nodes<4*opts.modes+4 or max(abs(q) for q in opts.twists)>=.48
            or min(opts.evals,opts.free_evals)<=0 or min(opts.fine_steps)<opts.steps
            or min(opts.fine_nodes)<opts.s_nodes):
        parser.error('Invalid meshes, bandwidth or continuation controls')
    start = time.perf_counter_ns()
    cp = roll.ScientificCheckpoint(opts.checkpoint_file)
    try:
        row = next(r for r in roll.RECORDS if r['index']==4)
        core = roll.Core(row, stored_period=row['source_period'])
        core.row_k = -3.1425587226191007
        master = Lifted(opts.steps,core,opts.modes,opts.lift_fft)
        x = master.recovered()
        # Reproduce the actual predecessor independently, without its 12 fits.
        legacy = old.Basis(64,3,3,3,.43,core,1).measure(SEED,68,False)
        comparison = max(abs(legacy['rms_Gauss']-6.818088388256438),
                         abs(legacy['max_transverse_closing_position']-.4621611206218126),
                         abs(legacy['max_transverse_closing_frame']-1.2370744693448141))
        cp.save('official_positive_b043_recovery',dict(input_coefficients=SEED,
               summary_sha256=ARCHIVE,run=46876253732,job=143443088582,
               maximum_recovery_discrepancy=comparison,state=legacy))
        if comparison>2.e-5:
            raise ArithmeticError('Recovered b=.43 fixed row differs from the official state')
        first = master.report(x,opts.s_nodes,False)
        cp.save('parity_lift_of_actual_recovered_state',dict(state=first,coefficients=x))
        loc = old.angular_grid(opts.s_nodes)
        na=master.aord
        lim = np.r_[np.array([1.15/j**1.15 for j in range(1,na+1)]),
              np.full(na+1,9.),np.array([2.75/(m**1.03) for m,_,_ in master.waves]),.49]
        history = []
        fixes = []
        def run_fixed(twist,pred):
            oldx = pred.copy()
            oldx[-1] = twist
            def fun(y):
                return master.objective(np.r_[y,twist],loc,oldx,(2.1,1.45,.92))
            ans = least_squares(fun,oldx[:-1],bounds=(-lim[:-1],lim[:-1]),
                       max_nfev=opts.evals,method='trf',ftol=3.e-6,xtol=7.e-7,gtol=1.e-6)
            post=np.r_[ans.x,twist]
            checkpoint=dict(fixed_twist=twist,coefficients=post,nfev=ans.nfev,cost=ans.cost,
                            before_cost=.5*np.sum(fun(oldx[:-1])**2),state=master.report(post,opts.s_nodes,False))
            cp.save('nonzero_fixed_skew_continuation',checkpoint)
            return post,checkpoint
        for twist in opts.twists:
            x,now = run_fixed(twist,x)
            history.append(now)
            fixes.append(x.copy())
        best = min(range(len(history)), key=lambda j:history[j]['cost'])
        pred = fixes[best].copy()
        weights=(2.5,1.7,1.1)
        fun = lambda z:master.objective(z,loc,pred,weights)
        ans = least_squares(fun,pred,bounds=(-lim,lim),method='trf',
                   max_nfev=opts.free_evals,ftol=3.e-6,xtol=7.e-7,gtol=1.e-6)
        cp.save('released_skew_optimizer',dict(coefficients=ans.x,nfev=ans.nfev,
                  cost=ans.cost,before_cost=.5*np.sum(fun(pred)**2),starting_fixed_index=best))
        selected=[('best_fixed',pred),('released',ans.x)]
        final=[]
        for name,z in selected:
            states=[]
            for ns,nv in zip(opts.fine_nodes,opts.fine_steps):
                model=Lifted(nv,core,opts.modes,opts.lift_fft)
                state=model.report(z,ns,True)
                cp.save('fixed_state_whole_seam_independent_grid',dict(name=name,
                        coefficients=z,state=state))
                states.append(state)
            final.append(dict(name=name,coefficients=z,grids=states))
        result=dict(options=vars(opts),archived_sha256=ARCHIVE,legacy_discrepancy=comparison,
               original=legacy,projected=first,continuation=history,final=final,
               scope='Each complete seam and both fundamental forms are checked. Two developments with residuals are not a closed embedded surface.',
               science_ns=time.perf_counter_ns()-start)
        print(json.dumps(roll.json_safe(result),allow_nan=False,sort_keys=True),flush=True)
    finally:
        cp.close()
        print('UNLOCKED_CODAZZI_EXECUTION_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    main()
