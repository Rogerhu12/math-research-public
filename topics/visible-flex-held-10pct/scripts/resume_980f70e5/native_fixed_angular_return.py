"""Evaluate and bind all physical cut outputs of an accepted fixed-port high-order native root."""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

from native_graph_physical import export
from native_grassmann import digest,read
from q151_analytic_cut import analytic

HERE=Path(__file__).resolve().parent
TAIL=HERE.parent/'resume_a1252693/tail'


def execute(script,*args):subprocess.run([sys.executable,'-u',script,*map(str,args)],check=True)


def original_analytic(model,jets,chart,material):
    rr=read(chart/'return.json');dec=chart/'graph-decimal.txt'
    assert digest(dec)==rr['graph_decimal'] and digest(chart/'verified-state.npz')==rr['root']
    assert digest(model/'binding.json')==rr['native_binding']
    with tempfile.TemporaryDirectory() as td:
        deps=export([dict(source=str(jets/'state.json'),output=str(material))],model/'runtime.json',model,Path(td))
    data=read(material);original=read(jets/'jets.json')
    assert data['jets']==original['jets'] and data['graph']==original['J']['graph']
    m=rr['modes'];graph=[np.longdouble(v) for v in dec.read_text().splitlines()]
    assert len(graph)==m*m and np.finfo(np.longdouble).nmant==63
    full,checks=analytic({**data,'graph':graph},np.longdouble)
    assert full.shape==(3*m+2,m) and np.isfinite(full).all() and np.array_equal(full[-m:],np.eye(m))
    return full,checks,deps


def main(a):
    stage=a.stage.resolve();m=a.modes;N=stage/'native';raw=stage/'original-root';chart=stage/'chart';cut=stage/'independent-cut';jets=stage/'jets';reg=read(stage/'fixed-input.json');wire=stage/'wire/final/004.output'
    old=a.lower/'cut-quad';root=read(raw/'return.json');assert root['verified'] and root['modes']==m and root['stages']==1152
    assert root['field']==reg['fixed_reference_field'] and root['metric']==reg['fixed_metric'] and root['source_root']==reg['lower_root']
    assert root['final_original_output']==digest(wire)
    if a.phase=='chart':
        execute(HERE/'native_grassmann.py','--native',N,'--root',raw,'--wire',wire,'--out',chart,'--precision',128)
        rr=read(chart/'return.json');assert rr['source_root']==digest(raw/'verified-state.npz') and rr['root']==digest(chart/'verified-state.npz')
        assert rr['modes']==m and rr['mantissa_precision_bits']==113 and rr['all_node_tangents']==digest(chart/'node-tangents.npz')
        return
    rr=read(chart/'return.json');assert rr['root']==digest(chart/'verified-state.npz') and rr['final_original_output']==digest(wire)
    execute(TAIL/'q151_binary_jets.py','--work',N,'--root',chart,'--out',jets,'--audit-block',32)
    execute(TAIL/'q151_bound_cut.py','--work',N,'--root',chart,'--jets',jets,'--out',cut)
    rc=read(cut/'return.json');assert rc['verified_nonlinear_deep'] and rc['J_shape']==[3*m+2,m] and rc['saved_root']==rr['root']
    assert rc['boundary_sha256']==digest(cut/'boundary.npz') and digest(old/'boundary.npz')==reg['lower_actual_cut']
    with np.load(cut/'boundary.npz') as high,np.load(old/'boundary.npz') as lo:
        assert high['source_field'].item()==lo['source_field'].item()==reg['fixed_reference_field']
        assert high['geometry'].item()==lo['geometry'].item()==reg['fixed_metric']
        assert np.array_equal(high['U'][:32],lo['U']) and not np.any(high['U'][32:])
        hp,lp=high['P'],lo['P'];hj,lj=high['J'],lo['J'];assert hp.shape==(m+1,) and hj.shape==(m+1,m)
        high_q=high['physical_second'];low_q=lo['physical_second']
        matrix=dict(shared_slope_value=float(max(abs(hp[:33]-lp))),new_slope_value=float(max(abs(hp[33:]))),
                    shared_physical_second=float(max(abs(high_q[:33]-low_q))),new_physical_second=float(max(abs(high_q[33:]))),
                    shared_normalized_slope_derivative=float(np.max(abs(hj[:33,:32]-lj))),new_output_on_lower_directions=float(np.max(abs(hj[33:,:32]))),
                    all_rows_on_new_inputs=float(np.max(abs(hj[:,32:]))))
    md=stage/'original-material.json';low_md=stage/'lower-original-material.json'
    full,checks,deps=original_analytic(N,jets,chart,md)
    low_jets=a.lower/'jets-quad';oldrc=read(old/'return.json')
    assert digest(low_jets/'state.json')==oldrc['source_input'] and digest(low_jets/'jets.json')==oldrc['bound_native_J']
    lower,low_checks,low_deps=original_analytic(a.lower/'native',low_jets,a.lower/'root-quad',low_md)
    assert lower.shape==(98,32)
    R=np.longdouble(.295);upper_slope=R*np.vstack([full[2*m],full[:m]])
    lower_slope=R*np.vstack([lower[64],lower[:32]])
    groups={'slope':(full[:32,:32],lower[:32]),'second':(full[m:m+32,:32],lower[32:64]),
            'mean_slope':(full[2*m,:32],lower[64]),'mean_second':(full[2*m+1,:32],lower[65]),
            'height':(full[-m:-m+32,:32],lower[-32:])}
    comparison={name:float(np.max(abs(upper-prev))) for name,(upper,prev) in groups.items()}
    comparison.update(shared_normalized_slope=float(np.max(abs(upper_slope[:33,:32]-lower_slope))),
                      new_output_on_shared_slope_inputs=float(np.max(abs(upper_slope[33:,:32]))),
                      normalized_slope_on_new_inputs=float(np.max(abs(upper_slope[:,32:]))))
    np.savez_compressed(stage/'physical.npz',assembled=full,lower=lower)
    report=dict(verified=True,experiment='fixed native input U32 plus zero new angular coefficients',scope=reg['scope'],lower_native=reg['lower_root'],
                lower_original_cut=reg['lower_actual_cut'],new_original_FJ=rr['final_original_output'],new_original_root=rr['source_root'],new_root=rr['root'],
                native_input=digest(stage/'fixed-input.json'),all_node_tangent=rr['all_node_tangents'],rank=m,original_rows=root['rows'],
                actual_cut=rc['boundary_sha256'],full_analytic_matrix=digest(stage/'physical.npz'),physical_shape=list(full.shape),original_material=digest(md),
                original_finite_difference_cut_comparison=matrix,high_vs_low_analytic=comparison,analytic_checks=checks,
                lower_original_material=digest(low_md),lower_analytic_checks=low_checks,original_evaluator_sources=deps,lower_original_evaluator_sources=low_deps)
    (stage/'complete.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--stage',type=Path,required=True);p.add_argument('--lower',type=Path,required=True)
    p.add_argument('--modes',type=int,choices=(40,48),required=True);p.add_argument('--phase',choices=('chart','physical'),required=True);main(p.parse_args())
