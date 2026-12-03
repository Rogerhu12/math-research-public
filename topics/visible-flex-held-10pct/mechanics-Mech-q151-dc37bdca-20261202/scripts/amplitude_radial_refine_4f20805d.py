"""Source-aligned K17 equilibrium, with streamed blocks and fine-denominator comparisons."""
import argparse
import hashlib
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace

import numpy as np
import amplitude_radial_equilibrium_4f20805d as v1

V1_SHA = 'fb4436dcedd425a3856973e361a68fe3b3adbfee41ce9d72766f90afdf2e99d6'
METRICS = ('membrane_J','bending_J','total_J','quadrature_mid_abs',
           'quadrature_exterior_abs','quadrature_interior_abs')


def compare_metrics(lo,hi):
    comparisons={}
    for key in METRICS:
        a,b = float(lo[key]),float(hi[key])
        if not np.isfinite([a,b]).all():
            raise ValueError('Non-finite coarse/fine observable '+key)
        gap=abs(a-b)
        relative=gap/abs(b) if b else None
        scale=max(abs(a),abs(b))
        comparisons[key]=dict(coarse=a,fine=b,absolute_difference=gap,
             relative_to_abs_fine=relative,passes_fine_2pct=relative<=.02 if b else None,
             zero_fine_denominator=(b==0.),legacy_symmetric_difference=gap/scale if scale else 0.)
    passes=[v['passes_fine_2pct'] for v in comparisons.values()]
    all_pass=False if False in passes else (None if None in passes else True)
    return comparisons,all_pass


def material_gates(report):
    levels=[report['coarse'],report['fine']]
    if any(r['stationarity_gate']!=v1.GATE for r in levels):
        raise ValueError('Original residual threshold differs')
    return all(r['projected_inf']<=v1.GATE and r['constraint_pose_pass'] and
               r['min_area_ratio']>0 for r in levels)


def postprocess(input_path,output):
    old=json.loads(input_path.read_bytes())
    if (old['schema']!='q151-source-aligned-radial-equilibrium-4f20805d-v1' or not old['complete']
        or old['provenance']['script_sha256'][Path(v1.__file__).name]!=V1_SHA):
        raise ValueError('Expected a completed original v1 readback')
    metrics,all_pass=compare_metrics(old['coarse'],old['fine'])
    for key,m in metrics.items():
        if abs(m['legacy_symmetric_difference']-old['adjacent_2pct'][key]['relative_difference'])>1.e-14:
            raise ValueError('Original relative difference does not reproduce')
    physical=material_gates(old)
    if physical!=old['two_radial_stationarity_pass']:
        raise ValueError('Original physical criterion did not replay')
    result=dict(schema='q151-fine-denominator-radial-readback-v2',case=old['case'],
        source_result_sha256=v1.sha(input_path),source_result_schema=old['schema'],
        script_sha256=v1.sha(Path(__file__)),source_x_sha256=old['source']['x_sha256'],
        corrected_x_sha256=old['corrected_x_sha256'],fine_relative_criteria=metrics,
        all_six_quadrature_metrics_2pct=all_pass,two_radial_stationarity_pass=physical,
        legacy_symmetric_all_six_2pct=old['all_six_quadrature_metrics_2pct'],
        accepted_radial_correction=bool(physical and all_pass is True and old['changed_parent']))
    v1.save(output,result)


def solve(args,tmp):
    if v1.sha(Path(v1.__file__))!=V1_SHA:
        raise ValueError('v1 physical solver bytes changed')
    doc,row,parent,source,src=v1.signed_source(args,tmp)
    src['script_sha256'][Path(__file__).name]=v1.sha(Path(__file__))
    geom=v1.Q151Geometry.from_cache(args.cache)
    rules=[v1.RadialRule(geom,*spec) for spec in v1.RULES]
    report=dict(schema='q151-source-aligned-radial-equilibrium-4f20805d-v2',case=args.case,
        source=source,provenance=src,original_C0_mm=doc['C0_mm'],
        original_mode_counts=[doc[k] for k in ('nr','nt','K','M')],phase_carriers_deg=doc['raw_angles_deg'],
        rules=[r.meta for r in rules],stream_blocks=args.stream,
        status='loading_source_field',iteration_history=[],complete=False)
    contract=dict(source=source,original_shell=doc['provenance']['script_sha256'],
                  implementation=src['script_sha256'],rules=report['rules'],
                  gate=v1.GATE,stored_angles=doc['raw_angles_deg'])
    report['contract_sha256']=hashlib.sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
    shell=v1.FreeShell(args.cache,doc['nr'],doc['nt'],doc['K'],doc['M'],doc['h_mm'],
                       angles=doc['raw_angles_deg'],scale=doc['scale'],grid_dir=args.grid_dir)
    shell._geom=geom
    report['transfer']=v1.transfer(shell,parent,row)
    solver=v1.PathSolver(shell,SimpleNamespace(maxiter=0,stationarity=v1.GATE))
    report['old_native_parent']=v1.assess(shell,solver,row,parent,shell.energy_gradient(parent)[1])
    if not report['old_native_parent']['stationarity_pass']:
        raise ValueError('Original native parent fails its own signed gate')
    output=args.out/'radial_equilibrium.json'
    report['status']='original_parent_verified'
    v1.save(output,report)
    # Keep the signed original parent as a recovery point, even if a first long streamed pass is interrupted.
    first=args.out/'states'/'radial_parent.npz'
    first.parent.mkdir(exist_ok=True)
    v1.write_array(first,parent,report['contract_sha256'],0)
    coarse=v1.SplitQuadrature(shell,rules[0],not args.stream)
    report['status']='correcting'
    x,state=v1.corrected(args,shell,solver,coarse,row,parent,report)
    report.update(corrected_x_sha256=v1.digest(x),checkpoint_sha256=v1.sha(state),
                  coefficient_step_l2=float(np.linalg.norm(x-parent)),status='checking_coarse')
    v1.save(output,report)
    obs,g,_=coarse.evaluate(x)
    report['coarse']=dict(**obs,**v1.assess(shell,solver,row,x,g))
    del coarse
    report['status']='checking_fine'
    v1.save(output,report)
    fine=v1.SplitQuadrature(shell,rules[1],False)
    obs,g,_=fine.evaluate(x)
    report['fine']=dict(**obs,**v1.assess(shell,solver,row,x,g))
    report['old_native_corrected']=v1.assess(shell,solver,row,x,shell.energy_gradient(x)[1])
    metrics,all_pass=compare_metrics(report['coarse'],report['fine'])
    report['adjacent_2pct']=metrics
    report['all_six_quadrature_metrics_2pct']=all_pass
    report['two_radial_stationarity_pass']=material_gates(report)
    report['changed_parent']=report['corrected_x_sha256']!=source['x_sha256']
    passed=report['two_radial_stationarity_pass'] and all_pass is True and report['changed_parent']
    report.update(complete=True,accepted_radial_correction=passed,
                  status='radial_correction_passed' if passed else 'radial_correction_unresolved',
                  scope='Three energy and three integration-node strain maxima, original material controls and full projected first variations on adjacent radial rules. A full corrected Hessian and a displacement-space comparison are separate calculations.')
    v1.save(output,report)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--postprocess',type=Path,help='Read a completed v1 JSON without evaluating its material field')
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--case',choices=v1.SELECTIONS)
    p.add_argument('--cache',type=Path)
    p.add_argument('--grid-dir',type=Path)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--archive',type=Path)
    p.add_argument('--stream',action='store_true',help='Rebuild each geometry block on demand during optimization')
    p.add_argument('--resume',type=Path)
    p.add_argument('--max-steps',type=int,default=14)
    a=p.parse_args()
    if a.postprocess:
        a.out.parent.mkdir(parents=True,exist_ok=True)
        postprocess(a.postprocess,a.out)
        return
    if not a.cache or not a.case or a.max_steps<1:
        p.error('A solve requires --cache, --case and a positive --max-steps')
    a.out.mkdir(parents=True,exist_ok=True)
    if a.grid_dir:
        a.grid_dir.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='radial-source-',dir=a.grid_dir) as scratch:
        solve(a,Path(scratch))


if __name__=='__main__':
    main()
