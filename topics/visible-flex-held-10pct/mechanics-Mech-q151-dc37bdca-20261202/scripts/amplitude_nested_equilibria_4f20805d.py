"""Continue the registered 90-degree full-amplitude K17 minimum in nested K21/K25 spaces."""
import argparse
from copy import copy
import gc
import hashlib
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace

import numpy as np
from scipy.linalg import eigh

import amplitude_radial_equilibrium_4f20805d as v1
import amplitude_radial_refine_4f20805d as v2
from q151_ritz import Basis, L, R


K17_DIGEST = 'e97626f2f3952b154ffc98b588e7140360017875fa9c1f33eb70548214da09d9'
LEVELS = (17,21,25)
SCHEMA = 'q151-H060-full90-nested-source-spans-v1'
K17_OBS = 'free_shell_H060_K17_full90_aligned_observed_4f20805d.json'


def signature(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True).encode()).hexdigest()


def make_shell(a,doc,degree):
    return v1.FreeShell(a.cache,48,128,degree,5,.6,scale=doc['scale'],
                        angles=doc['raw_angles_deg'],grid_dir=a.grid_dir)



def nested_shell(old,K):
    """Only the Cartesian harmonic truncation changes. Share the immutable material arrays."""
    shell=copy(old)
    shell.K=K
    shell.s=copy(old.s)
    shell.s.K=K
    shell.basis=Basis(old.grid,old.s.mask,K,old.M)
    shell.basis.extra=list(old.basis.extra)
    shell.s.basis=shell.basis
    shell.size=shell.basis.size+len(shell.basis.extra)
    shell.s.size=shell.size+2
    shell.s.xrest=np.zeros(shell.s.size)
    shell.s._last=shell._reference=None
    shell.gauge=shell.pose_rows(shell.registration_weights,shell.grid.yr[0])
    u=shell.grid.u
    er=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)))
    rows=[]
    for trig in (np.cos,np.sin):
        force=np.zeros_like(shell.grid.y0[0])
        force[shell.rings]=er*(2*trig(2*u)/(len(u)*len(shell.rings)))[:,None]
        rows.append(shell.position_adjoint(force))
    shell.observables=np.asarray(rows)
    return shell

def write_x(path,x,contract,iteration):
    path.parent.mkdir(parents=True,exist_ok=True)
    v1.write_array(path,x,contract,iteration)


def checked_x(path,expected,contract=None):
    with np.load(path,allow_pickle=False) as z:
        x=z['x'].copy()
        if contract is not None and str(z['contract'])!=contract:
            raise ValueError('Stored coefficient contract differs')
    if not np.isfinite(x).all() or v1.digest(x)!=expected:
        raise ValueError('Stored coefficient field differs from its receipt')
    return x


def restore_k17(a,doc,parent,source,obs,shell,solver,rules):
    if obs['correction']['corrected_x_sha256']!=K17_DIGEST or source['x_sha256']!=obs['source']['parent_x_sha256']:
        raise ValueError('Initial source record differs')
    if a.seed:
        x=checked_x(a.seed,K17_DIGEST)
        return x,dict(method='saved exact coefficient payload',file_sha256=v1.sha(a.seed))
    if not a.recover_missing:
        raise ValueError('Provide the original K17 checkpoint or explicitly request deterministic payload recovery')
    # Only reconstruct the missing payload of the single previously recorded step.
    # The accepted equilibrium and G5 result are read from their receipt.
    coarse=v1.SplitQuadrature(shell,rules[0],False)
    E,g=coarse.energy_gradient(parent)
    D=solver.control(90.,True)[6]
    p=D.T@g
    if abs(E/1000-obs['correction']['initial_G3_energy_J'])>1.e-11 or abs(max(abs(p))-obs['correction']['initial_G3_projected_inf'])>1.e-8:
        raise ValueError('Missing-payload replay diverged before the recorded step')
    values,V=v1.native_tangent(shell,parent,D)
    if values[0]<=0:
        raise ValueError('Recorded positive native tangent was not reproduced')
    direction=D@(-(V@((V.T@p)/values)))
    candidates=[]
    for step in .5**np.arange(14):
        trial=parent+step*direction
        h=v1.digest(trial)
        candidates.append(dict(step=float(step),x_sha256=h))
        if h==K17_DIGEST:
            return trial,dict(method='byte-exact recovery of missing coefficient vector from recorded damped Newton step',
                              matched_step=float(step),verified_x_sha256=h)
    v1.save(a.out/'K17_recovery_mismatch.json',dict(expected=K17_DIGEST,actual_candidates=candidates,
            source=source,energy_J=E/1000,projected_inf=float(max(abs(p)))))
    raise ValueError('Recovered payload does not equal the accepted K17 field; no richer solve was launched')


def transfer(old,new,x,row):
    if (old.angles!=new.angles or old.enrichment!=new.enrichment or old.M!=new.M or old.K>=new.K
        or old.grid.nt!=new.grid.nt or old.grid.ss!=new.grid.ss or old.scale!=new.scale
        or any(not np.array_equal(old.enrichment_coeff[k],new.enrichment_coeff[k]) for k in old.enrichment)
        or not np.array_equal(old.centroid,new.centroid)
        or not np.array_equal(old.grid.q[old.rings],new.grid.q[new.rings])):
        raise ValueError('Native phase carriers, material rings or enrichment coordinates are not nested')
    y=np.zeros(new.size)
    y[:new.basis.size].reshape(new.basis.shape)[:,:old.K,:]=x[:old.basis.size].reshape(old.basis.shape)
    y[new.basis.size:]=x[old.basis.size:]
    # The hierarchical index m,j,Cartesian component and both old angular parities are unchanged.
    # Added spherical radial orders are zero; the independently normalized carriers match byte for byte.
    err=np.zeros(6)
    ref=np.zeros(6)
    hits=0
    for side in (1,-1):
        for chart,extent in (('shoulder',L),('cap',R)):
            native=np.flatnonzero((old.grid.side==side)&((old.grid.dq<0)==(chart=='shoulder')))
            sample=[(old.grid.q[native[np.linspace(0,len(native)-1,4,dtype=int)]],old.grid.u[[0,9,31,64,97,127]]),
                    (extent*np.array([.00317,.1857,.6119,.9981]),np.array([.013,.917,2.801,4.529,6.174]))]
            for q,u in sample:
                a=old.sample(chart,q,u,side).jets(x)
                b=new.sample(chart,q,u,side).jets(y)
                err=np.maximum(err,np.max(abs(a-b),axis=(1,2,3)))
                ref=np.maximum(ref,np.max(abs(a),axis=(1,2,3)))
                hits+=len(q)*len(u)
    off0,J0=old.projected_equator(np.deg2rad(row['degree']))
    off1,J1=new.projected_equator(np.deg2rad(row['degree']))
    c0,c1=off0+J0@x,off1+J1@y
    pose_delta=float(max(abs(old.gauge@x-new.gauge@y)))
    if max(err/np.maximum(1.,ref))>1.e-9 or max(abs(c0-c1))>1.e-9 or pose_delta>1.e-8:
        raise ValueError('Exact-space transfer did not preserve field, frame or original rings')
    return y,dict(nodes=hits,old_K=old.K,new_K=new.K,old_x_sha256=v1.digest(x),embed_x_sha256=v1.digest(y),
        six_jet_absolute=err.tolist(),six_jet_relative=(err/np.maximum(1.,ref)).tolist(),material_C_S_mm=c1.tolist(),
        ring_delta_mm=float(max(abs(c0-c1))),frame_delta=pose_delta,ring_q=new.grid.q[new.rings].tolist())


def snapshot(a,K,contract,x,index,E,p,history):
    state=a.out/'states'/f'K{K}_step{index:03d}.npz'
    write_x(state,x,contract,index)
    v1.save(a.out/f'K{K}_progress.json',dict(contract=contract,iteration=index,total_J=E/1000,
        projected_inf=float(max(abs(p))),state_name=state.name,checkpoint_sha256=v1.sha(state),x_sha256=v1.digest(x),history=history))
    return state


def relax(a,model,solver,coarse,row,initial,K,contract):
    D=solver.control(row['degree'],True)[6]
    x=initial.copy()
    history=[]
    E,g=coarse.energy_gradient(x)
    p=D.T@g
    spectrum=None
    inverse=None
    restarted=0
    # An interrupted level can resume its last feasible x without storing a dense inverse Hessian.
    prog=a.out/f'K{K}_progress.json'
    if prog.is_file():
        prior=json.loads(prog.read_bytes())
        state=a.out/'states'/f"K{K}_step{int(prior['iteration']):03d}.npz"
        if prior['state_name']!=state.name or prior['contract']!=contract or v1.sha(state)!=prior['checkpoint_sha256']:
            raise ValueError('Existing nested progress is inconsistent')
        x=checked_x(state,prior['x_sha256'],contract)
        E,g=coarse.energy_gradient(x)
        p=D.T@g
        history=prior['history']
        restarted=int(prior['iteration'])
    for i in range(restarted,restarted+a.max_steps+1):
        status=v1.assess(model,solver,row,x,g)
        if not status['constraint_pose_pass'] or model.strains(x)['registration_min_eigen_mm2']<=0:
            raise ValueError('A richer-space iterate lost the original constraints or registration')
        if not history or history[-1]['i']!=i:
            history.append(dict(i=i,projected_inf=float(max(abs(p))),total_J=float(E/1000)))
        state=snapshot(a,K,contract,x,i,E,p,history)
        if max(abs(p))<=v1.GATE/10 or i==restarted+a.max_steps:
            break
        if inverse is None:
            vals,V=v1.native_tangent(model,x,D)
            spectrum=[float(vals[0]),float(vals[-1])]
            # This positive approximate inverse chooses a descent direction. Actual positivity is measured
            # separately on the complete G3/G5 source material Hessians.
            inverse=(V/np.maximum(abs(vals),1.e-4))@V.T
        dz=-(inverse@p)
        slope=float(p@dz)
        if not np.isfinite(slope) or slope>=0:
            raise ValueError('Invalid descent direction')
        dx=D@dz
        for step in .5**np.arange(18):
            trial=x+step*dx
            Et,gt=coarse.energy_gradient(trial)
            if np.isfinite(Et) and Et<E and Et<=E+1.e-4*step*slope:
                break
        else:
            history[-1]['stop']='coarse line search exhausted'
            break
        pt=D.T@gt
        y=pt-p
        s=step*dz
        sy=float(s@y)
        if sy>1.e-10*np.linalg.norm(s)*np.linalg.norm(y):
            t=inverse@y
            inverse+=(1+y@t/sy)*np.outer(s,s)/sy-(np.outer(s,t)+np.outer(t,s))/sy
            inverse=(inverse+inverse.T)/2
        history[-1]['accepted_step']=float(step)
        x,E,p=trial,Et,pt
        g=gt
    final=a.out/'states'/f'K{K}_corrected.npz'
    write_x(final,x,contract,i)
    return x,history,final,spectrum


def reduced_comparison(previous,current):
    metrics,passes=v2.compare_metrics(previous['fine'],current['fine'])
    def quantity(a,b):
        gap=abs(a-b)
        return dict(coarse=a,fine=b,absolute_difference=gap,relative_to_abs_fine=gap/abs(b) if b else None,
                    passes_fine_2pct=bool(gap<=.02*abs(b)) if b else None)
    return dict(from_K=previous['K'],to_K=current['K'],six_metrics=metrics,all_six_pass=passes,
        C_reaction_N=quantity(previous['fine']['C_reaction_N'],current['fine']['C_reaction_N']),
        torque_Nm=quantity(previous['fine']['torque_Nm'],current['fine']['torque_Nm']))


def run(a,tmp):
    a.case='full90'
    doc,row,archive_parent,source,provenance=v1.signed_source(a,tmp)
    if row['target_mm']!=doc['C0_mm']:
        raise ValueError('Expected original full-amplitude 90-degree section')
    ref=json.loads((a.base/'results'/K17_OBS).read_bytes())
    geom=v1.Q151Geometry.from_cache(a.cache)
    rules=[v1.RadialRule(geom,*spec) for spec in v1.RULES]
    original=make_shell(a,doc,17)
    original._geom=geom
    if a.native_start:
        if a.seed or a.recover_missing:
            raise ValueError('Native-start mode excludes exact-field recovery options')
        x=archive_parent
        origin=dict(method='independent K21 solve from original signed native K17 seed',
                    initial_x_sha256=v1.digest(x),accepted_K17_comparison_x_sha256=K17_DIGEST,
                    physical_branch_identity='unresolved across the different K17 initial fields')
    else:
        original_solver=None if a.seed else v1.PathSolver(original,SimpleNamespace(maxiter=0,stationarity=v1.GATE))
        x,origin=restore_k17(a,doc,archive_parent,source,ref,original,original_solver,rules)
        del original_solver
    proof=dict(source=source,original_corrected_x_sha256=K17_DIGEST,source_root_SHA=v1.sha(a.base/'results'/K17_OBS),
               recovered_seed=origin,native_model=doc['provenance']['script_sha256'],inputs=provenance['input_sha256'],
               source_files={name:v1.sha(Path(__file__).with_name(name)) for name in (Path(__file__).name,
                   'amplitude_radial_refine_4f20805d.py','amplitude_radial_equilibrium_4f20805d.py',
                   'amplitude_source_section_4f20805d.py')},rules=[q.meta for q in rules],M=5,h_mm=.6,alpha=90.,
               natural_C_mm=doc['C0_mm'],ring_q=original.grid.q[original.rings].tolist(),stationarity_gate=v1.GATE)
    levels=[dict(K=17,x_sha256=K17_DIGEST,fine=ref['G5'],coarse=ref['G3'],radial_pass=True)]
    out=dict(schema=SCHEMA,inputs=proof,complete=False,levels=levels,space_comparisons=[])
    first_name='K17_original_native.npz' if a.native_start else 'K17_exact.npz'
    write_x(a.out/'states'/first_name,x,signature(proof),0)
    result=a.out/'nested_full90.json'
    v1.save(result,out)
    for K in (v for v in LEVELS[1:] if v<=a.to_K):
        shell=nested_shell(original,K)
        embedded,tr=transfer(original,shell,x,row)
        del original
        gc.collect()
        solver=v1.PathSolver(shell,SimpleNamespace(maxiter=0,stationarity=v1.GATE))
        shell._reference=None
        shell.s._last=None
        contract=signature(dict(proof=proof,K=K,previous=tr['old_x_sha256'],embedded=tr['embed_x_sha256']))
        coarse=v1.SplitQuadrature(shell,rules[0],not a.stream)
        y,hist,state,rng=relax(a,shell,solver,coarse,row,embedded,K,contract)
        lo,gl,_=coarse.evaluate(y)
        del coarse
        hi,gh,_=v1.SplitQuadrature(shell,rules[1],False).evaluate(y)
        lo.update(v1.assess(shell,solver,row,y,gl));hi.update(v1.assess(shell,solver,row,y,gh))
        metrics,all_pass=v2.compare_metrics(lo,hi)
        level=dict(K=K,M=shell.M,n_coeff=shell.size,reference_frame_rank=int(np.linalg.matrix_rank(shell.gauge)),
                   tangent_dimension=solver.control(row['degree'],True)[6].shape[1],contract_sha256=contract,
                   x_sha256=v1.digest(y),checkpoint_sha256=v1.sha(state),parent_x_sha256=tr['old_x_sha256'],
                   exact_embedding=tr,history=hist,compact_preconditioner_range=rng,
                   coarse=lo,fine=hi,adjacent_2pct=metrics,all_six_quadrature_metrics_2pct=all_pass)
        level['radial_pass']=v2.material_gates(level) and all_pass is True
        cmp=reduced_comparison(levels[-1],level)
        cmp['initialization']=('independent original-native seed; branch correspondence must be checked separately' if a.native_start and K==21 else 'continuation from the preceding corrected state')
        levels.append(level)
        out['space_comparisons'].append(cmp)
        v1.save(result,out)
        if not level['radial_pass']:
            out['stop_reason']='Richer state failed independent radial quantities or either stationarity gate'
            v1.save(result,out)
            return
        del solver
        original,x=shell,y
    out['complete']=True
    out['all_requested_adjacent_energy_strain_checks_pass']=all(c['all_six_pass'] is True for c in out['space_comparisons'])
    out['all_requested_adjacent_C_reaction_checks_pass']=all(c['C_reaction_N']['passes_fine_2pct'] is True for c in out['space_comparisons'])
    out['scope']='K refinement at fixed M=5; three energies, three integration-node strain peaks, force and torque. Independent complete-tangent computation is a distinct stage.'
    v1.save(result,out)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--archive',type=Path)
    p.add_argument('--seed',type=Path)
    p.add_argument('--recover-missing',action='store_true')
    p.add_argument('--native-start',action='store_true',help='Start K21 from the original signed native K17 state; reuse only the accepted K17 comparison receipt')
    p.add_argument('--to-K',type=int,choices=(21,25),default=25)
    p.add_argument('--max-steps',type=int,default=50)
    p.add_argument('--stream',action='store_true')
    a=p.parse_args()
    if a.max_steps<1:
        p.error('positive --max-steps required')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='exact-nested-input-',dir=a.grid_dir) as tmp:
        run(a,Path(tmp))


if __name__=='__main__':
    main()
