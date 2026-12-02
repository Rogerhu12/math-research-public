"""Run a new RK256 or RK512 native solve and export its complete physical tangent at fixed annulus input."""
import argparse
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

import numpy as np

from native_graph_physical import blocks,export
from native_grassmann import digest,read
from q151_analytic_cut import analytic
from q151_feedback_collar_stages import BASE_CUT,BASE_FIELD,FIELD,METRIC,ORIGINAL,command

HERE=Path(__file__).resolve().parent
TAIL=HERE.parent/'resume_a1252693/tail'
PAID_COMPLETE='05218f90835e51a10bab5e690505666c51eaafe3aa7099b6eca94b8c77aa8fad'
PAID_ROOT='912786257bd6ef3227aff021a0355b5baaede80f220dffde3207d20454ced1ee'
PAID_PHYSICAL='af1858a23e569e5bd6c68c2da5b5de778d4675d34c47639fb42ef3fef43a3cc9'


def save(path,obj):path.write_text(json.dumps(obj,indent=2)+'\n')


def main(a):
    r=a.root.resolve();s=a.steps;assert s in (256,512)
    low=r/'paid128/step-science/steps-128';prior=low/'portable-native';raw=low/'root';oldcut=low/'independent-cut/boundary.npz';oldwire=low/'final-wire/004.output'
    parent=r/'fine-science';stage=parent/f'steps-{s}';stage.mkdir(exist_ok=True,parents=True)
    work=r/f'working-{s}';work.mkdir(exist_ok=True);N=work/'native';wire=stage/'wire';final=wire/'final'
    original=stage/'original-root';chart=stage/'chart';jets=stage/'jets';cut=stage/'independent-cut'
    def py(script,*args):command(r,[sys.executable,'-u',script,*args])
    if a.phase=='prepare':
        assert digest(low/'complete.json')==PAID_COMPLETE
        complete=read(low/'complete.json');assert (complete['steps'],complete['field'],complete['metric'])==(128,FIELD,METRIC)
        for name,h in complete['manifest'].items():
            path=(low/name).resolve();assert path.is_relative_to(low.resolve()) and digest(path)==h,name
        assert digest(raw/'verified-state.npz')==PAID_ROOT
        physical=r/'four/four-physical/physical128/physical-0.npz'
        assert digest(physical)==PAID_PHYSICAL
        d=r/'design';base=r/'base';joint=r/'joint';ring=joint/'ring-target-002'
        field=ring/'field-008.npz';anchor=d/'replay/field-021.npz';old=base/'jets09341/boundary.npz'
        assert digest(field)==FIELD and digest(anchor)==BASE_FIELD and digest(old)==BASE_CUT
        assert digest(ring/'geometry-008.json')=='c915f8a843b67377461ac500c1b3b0681316d45d02a9f346afd794b31bbc10b1'
        template=next(p.parent for p in (r/'template').rglob('design.json') if digest(p)==ORIGINAL)
        py(TAIL/'q151_native_dn.py','--work',N,'--chord',r/'source-work/chord-source','--factory',r/'factory/bundle/topics/visible-flexible-closed-surface',
           '--template',template,'--annulus',field,'--history',ring/'history.json','--geometry',ring/'geometry-008.json','--angular-port',d/'port32/linear-port.json',
           '--affine-base-field',anchor,'--affine-target',joint/'proposals-full/target-002.json','--affine-anchor-field',anchor,'--affine-anchor-boundary',old,
           '--affine-anchor-binding',base/'native09341/binding.json','--workers',4,'--nonlinear-steps',s,'--step-reference-work',prior,'--step-reference-root',raw,
           '--step-reference-boundary',oldcut,'--export-input-only')
        for name in ('binding.json','runtime.json','ready.json','graph.json','initial-export.json','native/native-manifest.json','native/native-parallel-plan.json'):
            dest=stage/'portable-native'/name;dest.parent.mkdir(exist_ok=True,parents=True);shutil.copyfile(N/name,dest)
        b=read(N/'binding.json');rep=b['nonlinear_integration_refinement'];assert (rep['original_RK_steps'],rep['refined_RK_steps'],rep['preceding_root'])==(128,s,PAID_ROOT)
        save(stage/'prior.json',dict(prior_complete=PAID_COMPLETE,source_root=PAID_ROOT,prior_final_FJ=digest(oldwire),prior_physical=PAID_PHYSICAL,
                                    binding=digest(N/'binding.json'),original_first=read(N/'initial-export.json'),steps=s,field=FIELD,metric=METRIC))
    elif a.phase=='solve':
        py(TAIL/'q151_step_refine.py','--work',N,'--prior-work',prior,'--prior-root',raw,'--prior-boundary',oldcut,'--prior-output',oldwire,
           '--out',original,'--wire',wire,'--workers',4,'--span',12)
        got=read(original/'return.json');receipt=read(final/'004.output.parallel.json');grids=read(original/'step-grids.json')
        assert got['verified'] and got['nonlinear_steps']==s and got['root']==digest(original/'verified-state.npz')
        assert (got['field'],got['metric'])==(FIELD,METRIC) and got['final_output']==digest(final/'004.output')!=digest(oldwire)
        assert got['final_input']==digest(final/'004.input') and got['final_stage_receipt']==digest(final/'004.output.parallel.json')
        assert receipt['success'] and receipt['with_jacobian'] and receipt['all_original_stage_payloads_verified'] and receipt['stages']==1152 and receipt['modes']==32
        assert grids['previous_FJ']==digest(oldwire) and grids['original_cusp_interval_starts_strictly_nested'] and grids['fine_only_points']>0
        # Consolidated genuine F/J is authoritative. The input and every completed fragment
        # remain available if the solve times out before this verification is reached.
        for directory in wire.iterdir():
            if directory==final:
                if (final/'blocks').is_dir():shutil.rmtree(final/'blocks')
            elif directory.is_dir():shutil.rmtree(directory)
    elif a.phase=='chart':
        py(HERE/'native_grassmann.py','--native',N,'--root',original,'--wire',final/'004.output','--out',chart,'--precision',128)
        cert=read(chart/'return.json');assert cert['mantissa_precision_bits']==113 and cert['stages']==1152 and cert['modes']==32
        assert cert['root']==digest(chart/'verified-state.npz') and cert['all_node_tangents']==digest(chart/'node-tangents.npz')
        assert cert['source_root']==digest(original/'verified-state.npz') and cert['final_original_output']==digest(final/'004.output')
    elif a.phase=='physical':
        # Use the verified high-precision graph in the actual original cut driver at this root.
        # Both the full trajectory audit and every independent physical cut row use these same nodal states.
        py(TAIL/'q151_binary_jets.py','--work',N,'--root',chart,'--out',jets,'--audit-block',40)
        py(TAIL/'q151_bound_cut.py','--work',N,'--root',chart,'--jets',jets,'--out',cut)
        contract=read(cut/'return.json');cert=read(chart/'return.json');assert contract['saved_root']==cert['root'] and cert['root']==digest(chart/'verified-state.npz')
        assert contract['verified_nonlinear_deep'] and contract['J_shape']==[98,32] and (contract['field'],contract['metric'])==(FIELD,METRIC)
        material=stage/'original-material.json';oldjets=read(jets/'jets.json')
        with tempfile.TemporaryDirectory() as tmp:
            deps=export([dict(source=str(jets/'state.json'),output=str(material))],N/'runtime.json',N,Path(tmp))
        data=read(material);assert data['jets']==oldjets['jets'] and data['graph']==oldjets['J']['graph']
        with np.load(chart/'verified-state.npz') as z:assert np.array_equal(z['graph'].ravel(),data['graph'])
        assert np.finfo(np.longdouble).nmant==63
        values=[np.longdouble(t) for t in (chart/'graph-decimal.txt').read_text().splitlines()]
        assert len(values)==32*32 and digest(chart/'graph-decimal.txt')==cert['graph_decimal']
        current,diagnostics=analytic({**data,'graph':values},np.longdouble)
        stored,old_diag=analytic(data,np.longdouble)
        assert current.shape==(98,32) and np.isfinite(current).all() and np.array_equal(current[-32:],np.eye(32))
        physical=r/'four/four-physical/physical128/physical-0.npz';assert digest(physical)==PAID_PHYSICAL
        with np.load(physical) as z:priorJ=z['assembled'];assert priorJ.shape==current.shape
        np.savez_compressed(stage/'physical.npz',assembled=current,serialized=stored)
        save(stage/'complete.json',dict(steps=s,prior_steps=128,field=FIELD,metric=METRIC,actual_original=read(original/'return.json'),
          chart=cert['root'],chart_receipt=digest(chart/'return.json'),tangents=cert['all_node_tangents'],graph=cert['graph_decimal'],
          material=digest(material),original_jets=digest(jets/'jets.json'),complete_trajectory_audit=digest(jets/'audit.json'),
          independent_cut=contract['boundary_sha256'],physical=digest(stage/'physical.npz'),prior_physical=PAID_PHYSICAL,
          prior_minus_new=blocks(priorJ-current),serialization_difference=blocks(stored-current),analytic_checks=diagnostics,
          serialized_analytic_checks=old_diag,original_cut_sources=deps))
        print(json.dumps(read(stage/'complete.json'),indent=2),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--root',type=Path,required=True)
    parser.add_argument('--steps',type=int,choices=(256,512),required=True);parser.add_argument('--phase',choices=('prepare','solve','chart','physical'),required=True)
    main(parser.parse_args())
