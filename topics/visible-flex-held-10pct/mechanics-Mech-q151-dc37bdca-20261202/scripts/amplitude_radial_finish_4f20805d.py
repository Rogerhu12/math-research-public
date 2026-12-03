"""Finish a saved corrected radial equilibrium's independent G5 readback after interruption."""
import argparse
import ctypes
import gc
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
import tempfile

import numpy as np

import amplitude_radial_equilibrium_4f20805d as v1
import amplitude_radial_refine_4f20805d as v2


class ChartBlock:
    def __init__(self,rule,chart,side,part):
        self.rule,self.label,self.side,self.part=rule,chart,side,part

    def integration(self,chart,side):
        q,w,u,wu=self.rule.integration(chart,side)
        s=self.part if (chart,side)==(self.label,self.side) else slice(0,0)
        return q[s],w[s],u,wu


def remove_native_storage(shell):
    # The G5 sampler rebuilds the same six jets from the producer's enrichment
    # coefficients, frame and original FFT count. All compact-rule evaluations
    # (including the two KKT diagnostics) have already finished.
    for name in ('y0','yr','spec','samples'):
        if hasattr(shell.grid,name):
            delattr(shell.grid,name)
    shell.basis.extra=[]
    shell.s._last=shell._reference=None
    for name in ('a','b','ai','detai','weights','yN'):
        setattr(shell.s,name,None)
    for name in ('centered','registration_weights','registration_template','weights'):
        setattr(shell,name,None)
    gc.collect()
    try:
        ctypes.CDLL(None).malloc_trim(0)
    except (AttributeError,OSError):
        pass


def save_partial(path,contract,position,totals,gradient):
    temp=path.with_suffix('.tmp')
    with temp.open('wb') as f:
        np.savez_compressed(f,contract=contract,position=position,totals=totals,gradient=gradient)
    temp.replace(path)


def readback(rule,shell,x,a,contract):
    chunks=[]
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            count=len(rule.axes[chart][0])
            for j in range(0,count,a.chunk):
                chunks.append((chart,side,slice(j,min(j+a.chunk,count))))
    totals=np.array([0.,0.,0.,0.,0.,np.inf])
    g=np.zeros_like(x)
    first=0
    progress=a.out/'states'/'g5_readback_partial.npz'
    progress.parent.mkdir(exist_ok=True)
    if progress.exists():
        with np.load(progress,allow_pickle=False) as z:
            if str(z['contract'])!=contract:
                raise ValueError('Existing partial belongs to another quadrature, field or chunk layout')
            totals,g,first=z['totals'],z['gradient'],int(z['position'])
        if not 0<=first<=len(chunks) or totals.shape!=(6,) or g.shape!=x.shape or not np.isfinite(g).all():
            raise ValueError('Invalid partial accumulation')
    count_file=a.out/'g5_readback_progress.json'
    for i in range(first,len(chunks)):
        chart,side,part=chunks[i]
        single=ChartBlock(rule,chart,side,part)
        block=v1.SplitQuadrature(shell,single,False)
        obs,force,_=block.evaluate(x)
        g+=force
        totals[:2]+=[obs['membrane_J'],obs['bending_J']]
        peaks=[obs[k] for k in ('quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')]
        totals[2:5]=np.maximum(totals[2:5],peaks)
        totals[5]=min(totals[5],obs['min_area_ratio'])
        if (i+1)%8==0 or i+1==len(chunks):
            save_partial(progress,contract,i+1,totals,g)
            v1.save(count_file,dict(contract=contract,completed_chunks=i+1,total_chunks=len(chunks),
                                    last_chart=chart,last_side=side))
    output=dict(membrane_J=totals[0],bending_J=totals[1],total_J=totals[0]+totals[1],
                quadrature_mid_abs=totals[2],quadrature_exterior_abs=totals[3],
                quadrature_interior_abs=totals[4],min_area_ratio=totals[5])
    return output,g,len(chunks),first


def run(a,tmp):
    partial=json.loads(a.receipt.read_bytes())
    if partial['schema']!='q151-source-aligned-radial-equilibrium-4f20805d-v2' or partial['status']!='checking_fine':
        raise ValueError('Expected the interrupted fine readback of a completed coarse correction')
    expected=partial['provenance']['script_sha256']
    for path in (Path(v1.__file__),Path(v2.__file__)):
        if expected[path.name]!=v1.sha(path):
            raise ValueError('Readback correction driver bytes differ')
    a.case=partial['case']
    doc,row,parent,source,src=v1.signed_source(a,tmp)
    if source!=partial['source'] or src['input_sha256']!=partial['provenance']['input_sha256']:
        raise ValueError('Physical model differs from signed coarse record')
    if v1.sha(a.state)!=partial['checkpoint_sha256']:
        raise ValueError('Corrected coefficient checkpoint differs')
    with np.load(a.state,allow_pickle=False) as z:
        x=z['x']
        if str(z['contract'])!=partial['contract_sha256'] or v1.digest(x)!=partial['corrected_x_sha256']:
            raise ValueError('Changed coefficient vector or equilibrium contract')
    geom=v1.Q151Geometry.from_cache(a.cache)
    rules=[v1.RadialRule(geom,*s) for s in v1.RULES]
    if [r.meta for r in rules]!=partial['rules']:
        raise ValueError('Original coarse/fine integration axes differ')
    shell=v1.FreeShell(a.cache,doc['nr'],doc['nt'],doc['K'],doc['M'],doc['h_mm'],
                       angles=doc['raw_angles_deg'],scale=doc['scale'],grid_dir=a.grid_dir)
    shell._geom=geom
    solver=v1.PathSolver(shell,SimpleNamespace(maxiter=0,stationarity=v1.GATE))
    check=v1.assess(shell,solver,row,parent,shell.energy_gradient(parent)[1])
    if abs(check['projected_inf']-partial['old_native_parent']['projected_inf'])>1.e-9:
        raise ValueError('Original whitened constraint basis did not replay')
    native=v1.assess(shell,solver,row,x,shell.energy_gradient(x)[1])
    if max(abs(native[k]-partial['coarse'][k]) for k in ('C_mm','S_mm','pose_error'))>1.e-10:
        raise ValueError('Corrected material controls differ')
    remove_native_storage(shell)
    digest=v1.sha(Path(__file__))
    identity=dict(partial_v2_report_sha256=v1.sha(a.receipt),source_x_sha256=v1.digest(parent),
                  corrected_x_sha256=v1.digest(x),corrected_npz_sha256=v1.sha(a.state),
                  processor_sha256=digest,chunk=a.chunk,rule=rules[1].meta)
    contract=hashlib.sha256(json.dumps(identity,sort_keys=True).encode()).hexdigest()
    obs,g,n,start=readback(rules[1],shell,x,a,contract)
    partial['fine']=dict(**obs,**v1.assess(shell,solver,row,x,g))
    partial['old_native_corrected']=native
    metrics,all_pass=v2.compare_metrics(partial['coarse'],partial['fine'])
    partial.update(adjacent_2pct=metrics,all_six_quadrature_metrics_2pct=all_pass,
                   two_radial_stationarity_pass=v2.material_gates(partial),
                   changed_parent=partial['corrected_x_sha256']!=source['x_sha256'])
    passed=partial['two_radial_stationarity_pass'] and all_pass is True and partial['changed_parent']
    partial.update(complete=True,accepted_radial_correction=passed,
        status='radial_correction_passed' if passed else 'radial_correction_unresolved',
        readback_recovery=dict(**identity,contract_sha256=contract,completed_chunks=n,
                               resumed_from_chunk=start,previous_process_exit=137),
        scope='One H150 h0.6 K17 fixed-C full-amplitude 90-degree section. First variations and integration-node extrema at both radial orders. Corrected Hessian inertia, dedicated peak searches and displacement-space convergence remain separate.')
    v1.save(a.out/'radial_equilibrium_complete.json',partial)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('receipt','state','cache','out','grid-dir'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--archive',type=Path)
    p.add_argument('--chunk',type=int,default=8)
    a=p.parse_args()
    if not 1<=a.chunk<=16:
        p.error('Use 1 to 16 radial stations per chunk')
    a.out.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='radial-check-',dir=a.grid_dir) as t:
        run(a,Path(t))


if __name__=='__main__':
    main()
