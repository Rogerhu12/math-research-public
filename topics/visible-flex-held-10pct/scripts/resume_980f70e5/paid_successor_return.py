"""Continue from an explicitly signed, archived annulus, true cut, shoulder and 45-column parent."""
import argparse
from datetime import datetime, timezone
from pathlib import Path
import json
import os
import sys
from types import SimpleNamespace

from fresh_return_pipeline import STAGES, checkpoint, physical_stage, watched_stage
from fresh_joint_return import BASE, REF, current_field, digest, read, run, shoulder_return, verify_center, write
from null_actual_spectrum import measure

HERE = Path(__file__).resolve().parent

def identities(parent, target, design, ancestry):
    record = read(ancestry)
    assert record['target'] == digest(target) and record['design'] == digest(design)
    assert record['parent_checkpoint'] == digest(parent/'checkpoint-columns.json')
    saved = read(parent/'checkpoint-columns.json')
    assert saved['phase'] == 'columns' and saved['target'] == record['parent_target']
    assert record['parent_rim'] == digest(parent/'measured.json') and record['parent_spectrum'] == digest(parent/'actual-spectra.json')
    cc = parent/'columns'; note = read(cc/'receipt.json')
    assert digest(cc/'receipt.json') == record['parent_columns'] and digest(parent/'quad/result.json') == record['parent_quad']
    assert (note['field'], note['metric'], note['true_cut'], note['actual_outer']) == tuple(record[k] for k in ('parent_field','parent_metric','parent_cut','parent_outer'))
    final = read(parent/'annulus/final.json')
    old = SimpleNamespace(field=parent/'annulus'/final['field'],geometry=parent/'annulus'/final['geometry'],
        native=parent/'quad',columns=cc,shoulder=parent/'shoulder/dirichlet-001',shoulder_dn=parent/'shoulder-bound/shoulder-dn.npz')
    assert final['field_sha256']==digest(old.field)==note['field'] and final['target_sha256']==record['parent_target'] and final['fraction']==1
    assert final['geometry_file_sha256']==digest(old.geometry)==note['geometry']
    assert final in read(parent/'annulus/history.json')
    assert note['true_cut']==digest(parent/'native/cut-quad/boundary.npz') and note['actual_outer']==digest(parent/'native/outer-quad/outer-dn.npz')
    measured=read(old.shoulder/'summary.json')
    for f,k in ((old.shoulder/'state.npz','actual_shoulder'),(old.shoulder/'physical.npz','actual_shoulder_physical'),(old.shoulder_dn,'shoulder_jacobian'),
                (cc/'macro-columns.npz','guard_and_column_packet'),(cc/'all-node-tangents.npz','nodal_tangent_file')):
        assert digest(f)==note[k]
    t = read(target)
    assert t['base_field_sha256']==REF and t['base_metric']==BASE
    for tk,rk in (('current_field','field'),('current_metric','metric'),('source_shoulder','actual_shoulder'),
                  ('source_tangent','shoulder_jacobian'),('source_tail','actual_outer'),('source_macro_columns','guard_and_column_packet')):
        assert t[tk]==note[rk]
    assert t['fixed_peak_hex']==float(measured['peak']).hex() and t['fixed_turn_caps_hex']==[float(i).hex() for i in measured['turn_caps']]
    emit=read(design);assert emit['target_sha256']==record['target'] and emit['actual_center']==note['field'] and emit['source_45']==record['parent_columns']
    assert emit['source_cut']==note['true_cut'] and emit['source_deep']==note['native_root']
    return record,old,note,measured

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('work','out','lineage','target','design'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--phase',choices=(*STAGES,'check','check-small','archive'),required=True)
    p.add_argument('--checkpoint',choices=STAGES);p.add_argument('--workers',type=int,default=3);a=p.parse_args()
    work=a.work.resolve();out=a.out.resolve();out.mkdir(exist_ok=True,parents=True)
    parent=work/'paid';source=work/'center';target=a.target.resolve();reference=work/'reference'
    ancestry=read(a.lineage)
    if a.phase=='archive':
        assert a.checkpoint and digest(target)==ancestry['target']
        checkpoint(out,a.checkpoint,target=ancestry['target'],parent_artifact=ancestry['parent_artifact'],
                   extra=('signed-parent.json','actual-spectra.json','spectrum-progress.json'))
        return
    ancestry,old,rec,shoulder=identities(parent,target,a.design,a.lineage)
    if a.phase=='check-small':
        print('SIGNED_SMALL_INPUTS',rec['field'],digest(target));return
    if a.phase=='check':
        _,last,sh,cut,_=verify_center(old,rec)
        assert last==read(parent/'annulus/final.json') and digest(old.columns/'all-sampled-shape.npz')==rec['archived_sampled_shape']
        assert digest(old.shoulder.parent/'regular-port-48.json')==sh['port_file_sha256']
        assert digest(reference/'replay/field-021.npz')==REF
        for name,h in read(parent/'checkpoint-columns.json')['small_receipts'].items():
            rel=Path(name);assert not rel.is_absolute() and '..' not in rel.parts and digest(parent/rel)==h
        from quad_native_prior import verify_quad_prior
        verify_quad_prior(old.native,ancestry['parent_quad'])
        signed=dict(**ancestry,lineage_sha256=digest(a.lineage),driver=digest(Path(__file__)),
                    semantic_check='complete 45-center verification, full original F/J via the binary128 view, and original physical sources')
        write(out/'signed-parent.json',signed)
        write(out/'source-identity.json',dict(parent=rec['field'],parent_cut=rec['true_cut'],target=digest(target),commit=os.getenv('GITHUB_SHA')))
        print('SIGNED_COMPLETE_CENTER',rec['field'],digest(target));return
    assert read(out/'signed-parent.json')['lineage_sha256']==digest(a.lineage)
    cut=old.native/'independent-cut/boundary.npz';assert digest(cut)==rec['true_cut']
    if a.phase=='ring':
        run(out/'commands.jsonl','return all original rows at the new signed material controls',HERE/'scaled_plane_quartic_step.py',
            '--field',reference/'replay/field-021.npz','--geometry',reference/'replay/geometry-021.json','--port',reference/'port32/linear-port.json',
            '--restart',old.field,'--anchor-field',old.field,'--boundary',cut,'--target',target,'--out',out/'annulus',
            '--quartic-log',out/'quartic.jsonl','--node-nullspace','--check-linear','--angles',264,
            '--tol',2e-9,'--step',1,'--min-step',.015625,'--iterations',18,'--max-attempts',24)
    row,field,geo=current_field(out/'annulus',target)
    assert row['anchor_field_sha256']==rec['field'] and row['native_boundary_sha256']==rec['true_cut'] and row['target_sha256']==ancestry['target']
    if a.phase=='ring':
        measured_spectrum=read(parent/'actual-spectra.json')
        source_spectrum=measured_spectrum['actual'] if 'actual' in measured_spectrum else measured_spectrum['new']
        actual=measure(field,geo)
        assert source_spectrum['field']==rec['field'] and actual['field']==digest(field)
        write(out/'actual-spectra.json',dict(parent=source_spectrum,new=actual,field=digest(field),parent_field=rec['field']))
    elif a.phase=='shoulder':
        shoulder_return(SimpleNamespace(center=source,out=out,target=target),old,rec,cut,shoulder)
    else:
        physical_stage(a.phase,work,out,source,target,old.field,old.native,ancestry['parent_quad'],row,field,geo,a.workers,work/'successor-shoulder-factors')
    with (out/'stages.jsonl').open('a') as log:log.write(json.dumps(dict(phase=a.phase,field=digest(field),metric=row['metric'],target=digest(target),parent_cut=rec['true_cut'],utc=datetime.now(timezone.utc).isoformat()))+'\n')

if __name__=='__main__':
    if '--watch-rules' in sys.argv:watched_stage(Path(__file__))
    else:main()
