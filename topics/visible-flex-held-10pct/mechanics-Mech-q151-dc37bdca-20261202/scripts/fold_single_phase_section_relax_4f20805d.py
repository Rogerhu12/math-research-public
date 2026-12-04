"""Projected quasi-Newton steps for one added, measured physical phase direction."""
import json
from pathlib import Path
import time

import numpy as np
from scipy.linalg import cho_solve

import amplitude_radial_equilibrium_4f20805d as radial
from amplitude_radial_finish_4f20805d import ChartBlock
from fold_source_checkpoint_4f20805d import atomic_json

KEYS = ('membrane_J', 'bending_J', 'quadrature_mid_abs', 'quadrature_exterior_abs',
        'quadrature_interior_abs', 'min_area_ratio')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def write_npz(path, **arrays):
    path.parent.mkdir(parents=True, exist_ok=True)
    staging = path.with_suffix('.tmp')
    with staging.open('wb') as stream:
        np.savez_compressed(stream, **arrays)
    staging.replace(path)


class RuleSweep:
    """One physical x per checkpoint; immutable natural chart tiles can serve multiple iterates."""
    def __init__(self, a, shell, rule, tag, contract, cache_blocks):
        self.shell, self.rule, self.a = shell, rule, a
        self.contract = contract
        self.folder = a.out/'sweeps'/tag
        self.folder.mkdir(parents=True, exist_ok=True)
        self.tiles = [(chart, side, i, min(i+16, len(rule.axes[chart][0])))
            for side in (1,-1) for chart in ('shoulder','cap')
            for i in range(0,len(rule.axes[chart][0]),16)]
        require(len(self.tiles) in (328,556) and len(rule.u)==128, 'Unexpected fixed-shoulder rule')
        self.cached = {}
        self.cache_blocks = cache_blocks

    def read(self, x):
        identity = self.contract + ':' + radial.digest(x)
        name = self.folder/(radial.digest(x)+'.npz')
        first = 0
        sums = np.array([0.,0.,0.,0.,0.,np.inf])
        g = np.zeros_like(x)
        if name.exists():
            with np.load(name, allow_pickle=False) as z:
                require(str(z['identity'])==identity, 'Partial source field or quadrature changed')
                first, sums, g = int(z['done']), z['sums'], z['gradient']
            require(0<=first<=len(self.tiles) and g.shape==x.shape and sums.shape==(6,) and
                    np.isfinite(g).all() and np.isfinite(sums).all(), 'Invalid source prefix')
        for j in range(first,len(self.tiles)):
            if time.monotonic() >= self.a.deadline:
                raise TimeoutError('Source prefix preserved')
            sweep = self.cached.get(j)
            if sweep is None:
                chart, side, lo, hi = self.tiles[j]
                block = ChartBlock(self.rule,chart,side,slice(lo,hi))
                sweep = radial.SplitQuadrature(self.shell,block,j < self.cache_blocks)
                if j < self.cache_blocks:
                    self.cached[j] = sweep
            obs, dg, _ = sweep.evaluate(x)
            g += dg
            sums[:2] += [obs[k] for k in KEYS[:2]]
            sums[2:5] = np.maximum(sums[2:5],[obs[k] for k in KEYS[2:5]])
            sums[5] = min(sums[5],obs[KEYS[5]])
            if (j+1)%8==0 or j+1==len(self.tiles):
                write_npz(name,identity=identity,done=j+1,sums=sums,gradient=g)
        values = {k:float(v) for k,v in zip(KEYS,sums,strict=True)}
        values['total_J'] = values['membrane_J']+values['bending_J']
        return values,g


def inverse_action(p, corrections, old_factor, new_curvature):
    work = p.copy()
    alphas = []
    for s,y in reversed(corrections):
        alpha = float(s@work)/float(s@y)
        work -= alpha*y
        alphas.append(alpha)
    z = np.r_[cho_solve(old_factor,work[:-1],check_finite=False), work[-1]/new_curvature]
    for (s,y),alpha in zip(corrections,reversed(alphas),strict=True):
        z += s*(alpha-float(y@z)/float(s@y))
    return z


def record_state(a, contract, frame, coordinates, witness, iteration, x, g, values, corrections, trace):
    path = a.out/'states'/(radial.digest(x)+'-'+radial.digest(g)[:16]+'-'+frame[:12]+'.npz')
    width = x.size-8
    s = np.asarray([pair[0] for pair in corrections],dtype=float).reshape(-1,width)
    y = np.asarray([pair[1] for pair in corrections],dtype=float).reshape(-1,width)
    write_npz(path,x=x,g=g,s=s,y=y,material_jets=witness(x))
    record = dict(contract=contract, iteration=iteration, frame=frame, physical_coordinates=coordinates,
        x_sha256=radial.digest(x), gradient_sha256=radial.digest(g),
        member=str(path.relative_to(a.out)), npz_sha256=radial.sha(path),
        G3_values=values, steps=trace)
    atomic_json(a.out/'progress.json',record)
    return record


def relax(a, contract, frame, coordinates, witness, D, x, g, values, factor, new_curvature, G3, feasible, target):
    progress=a.out/'progress.json'
    step=0
    corrections=[]
    trace=[]
    if progress.exists():
        record=json.loads(progress.read_bytes())
        path=a.out/record['member']
        require(record['contract']==contract and radial.sha(path)==record['npz_sha256'], 'Changed accepted field')
        with np.load(path,allow_pickle=False) as z:
            x,g=z['x'],z['g']
            saved=witness(x)
            signed=z['material_jets']
            require(signed.shape==saved.shape and all(np.max(abs(v-w))/max(1.,np.max(abs(w)))<1.e-9
                for v,w in zip(saved,signed,strict=True)), 'Saved field has different physical material jets')
            if record['frame']==frame and record['physical_coordinates']==coordinates:
                corrections=list(zip(z['s'],z['y'],strict=True))
        require(radial.digest(x)==record['x_sha256'] and radial.digest(g)==record['gradient_sha256']
                and feasible(x), 'Accepted field did not replay')
        values,step,trace=record['G3_values'],record['iteration'],record['steps']
        if record['physical_coordinates']!=coordinates:
            values,g=G3.read(x)
            old_energy=record['G3_values']['total_J']
            require(abs(values['total_J']-old_energy)<=1.e-13+1.e-7*abs(old_energy),
                    'Restored physical field energy changed on the new numerical coordinates')
            record=record_state(a,contract,frame,coordinates,witness,step,x,g,values,[],trace)
    else:
        record=record_state(a,contract,frame,coordinates,witness,step,x,g,values,[],[])
    for _ in range(a.max_steps):
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Saved an accepted G3 iterate')
        p=D.T@g
        residual=float(np.max(abs(p)))
        if residual<=target:
            return x,g,values,record,'stationary'
        def direction(corr):
            return -inverse_action(p,corr,factor,new_curvature)
        z=direction(corrections)
        if not np.isfinite(z).all() or p@z>=0:
            corrections=[]
            z=direction(corrections)
        slope=float(p@z)
        require(np.isfinite(slope) and slope<0, 'Positive search preconditioner failed')
        dx=D@z
        e=values['total_J']*1000
        # On a different runner a coordinate basis can rotate slightly. Finish a previously
        # started trial at its exact physical x before making any new direction.
        pending=a.out/'states'/'pending_trial.npz'
        prior_trial=None
        if pending.exists():
            with np.load(pending,allow_pickle=False) as saved:
                if str(saved['parent'])==radial.digest(x) and str(saved['contract'])==contract:
                    prior_trial=(int(saved['j']),saved['x'],str(saved['frame']))
        start_j=0 if prior_trial is None else prior_trial[0]
        for j in range(start_j,20):
            scale=2.**(-j)
            resumed_trial=prior_trial is not None and j==start_j
            trial=prior_trial[1] if resumed_trial else x+scale*dx
            if not feasible(trial):
                continue
            step_slope=float(g@(trial-x)) if resumed_trial else scale*slope
            require(step_slope<0.,'Saved physical trial does not have a descent derivative')
            if not resumed_trial:
                write_npz(pending,contract=contract,parent=radial.digest(x),j=j,frame=frame,x=trial)
            tv,tg=G3.read(trial)
            energy=tv['total_J']*1000
            tp=D.T@tg
            next_res=float(np.max(abs(tp)))
            if tv['min_area_ratio']<=0 or not np.isfinite(tg).all():
                continue
            armijo=energy<e and energy<=e+1.e-4*step_slope
            rounding=energy<=e+5.e-12*max(1.,abs(e)) and next_res<residual
            if armijo or rounding:
                break
        else:
            return x,g,values,record,'line_search_no_progress'
        s,y=scale*z,tp-p
        same_step=not resumed_trial or (prior_trial[2]==frame and np.array_equal(trial,x+scale*dx))
        if same_step and s@y>1.e-10*np.linalg.norm(s)*np.linalg.norm(y):
            corrections=(corrections+[(s,y)])[-8:]
        step+=1
        trace=trace+[dict(step=step, scale=scale, energy_J=tv['total_J'],
            projected_inf=next_res, armijo=bool(armijo), source_min_area_ratio=tv['min_area_ratio'])]
        x,g,values=trial,tg,tv
        record=record_state(a,contract,frame,coordinates,witness,step,x,g,values,corrections,trace)
    status='stationary' if np.max(abs(D.T@g))<=target else 'iteration_budget'
    return x,g,values,record,status
