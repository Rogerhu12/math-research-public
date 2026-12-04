"""Read both coefficient gradients at each unchanged physical deformation on common source nodes."""
from pathlib import Path
import time

import numpy as np

import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_radial_finish_4f20805d as pieces
import fold_source_blocks_4f20805d as blocks
import fold_wall_complete_material_virtual_work_4f20805d as work

require = work.require


def read(a, folder, rule, old, canonical, fields, probes, contract):
    points = blocks.spans(rule)
    n = len(fields)
    require(len(points) == (328 if rule.meta['order'] == 3 else 556), 'Different source layout')
    state = dict(old_gradient=np.zeros((n,old.size)), canonical_gradient=np.zeros((n,canonical.size)),
        reference_relative=np.zeros(8), energy=np.zeros((n,2)), minarea=np.full(n, np.finfo(float).max), direct=np.zeros(n),
        absolute_work=np.zeros(n), fd_energies=np.zeros((n,4)), test_minarea=np.full((n,4),np.finfo(float).max))
    steps = np.asarray([1.e-4,-1.e-4,5.e-5,-5.e-5])
    sigs = [radial.digest(v) for v in probes]
    folder.mkdir(parents=True,exist_ok=True)
    file = folder / ('G'+str(rule.meta['order'])+'.npz')
    start = 0
    if file.exists():
        with np.load(file,allow_pickle=False) as z:
            require(str(z['contract'])==contract and list(z['probes'])==sigs, 'Different work checkpoint')
            start=int(z['done'])
            for key, blank in state.items():
                v=z[key]
                require(v.shape==blank.shape and np.isfinite(v).all(), 'Invalid accumulated '+key)
                state[key]=v
        require(0<start<=len(points),'Invalid source cursor')
    for ip in range(start,len(points)):
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Saved signed physical work through the last reported source block')
        chart,side,part=points[ip]
        tile=pieces.ChartBlock(rule,chart,side,part)
        (b,j,sign),=radial.SplitQuadrature(old,tile,False).blocks()
        (can,jcan,can_sign),=radial.SplitQuadrature(canonical,tile,False).blocks()
        natural_pairs = [*zip(b.grid.y0,can.grid.y0,strict=True),(j,jcan),(b.s.weights,can.s.weights)]
        rel = np.array([np.max(abs(u-v))/max(1.,float(np.max(abs(u)))) for u,v in natural_pairs])
        state['reference_relative'] = np.maximum(state['reference_relative'],rel)
        require(can_sign==sign and b.h==can.h and b.Cm==can.Cm and b.Cb==can.Cb and
                np.max(rel)<1e-9, 'Incompatible natural shells or material measures')
        for i,(x,v) in enumerate(zip(fields,probes,strict=True)):
            y,f,em,eb,jx=work.forces(b,x)
            state['energy'][i]+=(em.sum(),eb.sum())
            state['minarea'][i]=min(state['minarea'][i],float(np.min(jx/j)))
            state['old_gradient'][i]+=b.basis.adj(f)
            state['canonical_gradient'][i]+=can.basis.adj(f)
            dy=can.basis.apply(v)
            direct=np.asarray([np.vdot(force,delta).real for force,delta in zip(f,dy[1:],strict=True)])
            state['direct'][i]+=direct.sum()
            state['absolute_work'][i]+=sum(np.vdot(abs(force),abs(delta)).real for force,delta in zip(f,dy[1:],strict=True))
            for t,step in enumerate(steps):
                _,area,es,ks=b.forms_at(y+step*dy)
                me=b.s.invariant(es,b.Cm)[0]
                be=b.s.invariant(ks,b.Cb)[0]
                state['fd_energies'][i,t]+=(me-em).sum()+(be-eb).sum()
                state['test_minarea'][i,t]=min(state['test_minarea'][i,t],float(np.min(area/j)))
        if (ip+1)%8==0 or ip+1==len(points):
            work.checkpoint(file,contract=contract,done=ip+1,probes=np.asarray(sigs),**state)
    return state,dict(rule=rule.meta,restored_blocks=start,total_blocks=len(points),path=str(file.relative_to(a.out)),
                      sha256=radial.sha(file),trial_steps=steps.tolist(),probe_sha256=sigs)
