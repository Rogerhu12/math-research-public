"""Return the signed joint-axis target from its own original Gram root and recompute its complete native, shoulder and physical columns."""
import argparse,os,sys
from pathlib import Path
from types import SimpleNamespace
from gram_return import (STAGES,checkpoint,current_field,measure,original_trace,package,physical_stage,
                         read,restore_parent,ring,sha,shoulder_return,true_rim,watched_stage,write)

TARGET='0f49448a6c275f073949358be027e6a6c170c0b5815e674cc48624d5a51e35dc'
DESIGN='068e1b7151b5f0f34735ec9652e1f37270e97d4d38df5461fd72559aca88ecb0'
ARCHIVE='15622029919'
ZIP='e71ced5318e74421ab8f429994ecba9db4a4c7bd07c1c1f42d4b436e69038551'
TAR='ade79c9205216379864ba826aa93b46239280dee81c86c9a38d74d106900dc00'
REPORT='ef1069f5b87b48ee9006dd89c7e7296d4373d44c1a64bf6e2eb6f2b532cca642'
COLUMNS='99949e371cc51650f6a794fa22c9357f6bcd9f74430592c88218a3ac03e118bc'
QUAD='7369e7eaa4e90ec6f77451d5451a2217b9d0d42f7b99d42af3c38560e6934847'
FIELD='5cd6c5d790e2fe4075db6d1788cb093c382eb301d2666444a8744a48acbda3ed'

def identity(parent,target,design):
    spec=read(target);chosen=read(design)
    assert sha(target)==TARGET==chosen['target_sha256'] and sha(design)==DESIGN
    assert sha(parent/'checkpoint-columns.json')==REPORT and sha(parent/'quad/result.json')==QUAD
    receipt=parent/'columns/receipt.json';rec=read(receipt);selected=read(parent/'genuine-ring.json')
    assert sha(receipt)==COLUMNS==chosen['source_45'] and rec['shape']==[98,45] and rec['cases']==45
    assert FIELD==selected['field']==rec['field']==chosen['actual_center']==spec['current_field']
    assert sha(parent/'genuine-ring.json')==chosen['center_selection']
    assert sha(parent/'rational-rim.json')==chosen['center_ratio'] and chosen['exact_peak']=='79bebf41312024eb90cd9857d939c1e360889b801dac71cefb0933e50baadc28'
    assert rec['source_native_receipt']==QUAD==chosen['center_quad']
    rows=read(parent/'annulus/history.json')
    row=next(z for z in rows if z['accepted'] and z['field_sha256']==FIELD)
    assert row['fraction']==1 and any(z['accepted'] and z['field_sha256']==chosen['previous'] for z in rows)
    old=SimpleNamespace(field=parent/'annulus'/row['field'],geometry=parent/'annulus'/row['geometry'],native=parent/'quad',columns=parent/'columns',shoulder=parent/'shoulder/dirichlet-001')
    for f,k in ((old.field,'field'),(old.geometry,'geometry'),(old.native/'independent-cut/boundary.npz','true_cut'),
                (old.native/'outer/outer-dn.npz','actual_outer'),(old.shoulder/'state.npz','actual_shoulder'),
                (old.shoulder/'physical.npz','actual_shoulder_physical'),(old.columns/'all-node-tangents.npz','nodal_tangent_file'),
                (old.columns/'macro-columns.npz','guard_and_column_packet'),(parent/'shoulder-bound/shoulder-dn.npz','shoulder_jacobian')):
        assert sha(f)==rec[k],str(f)
    assert rec['native_root']==chosen['source_deep'] and rec['true_cut']==chosen['source_cut']
    assert rec['metric']==spec['current_metric'] and rec['guard_and_column_packet']==spec['source_macro_columns']==chosen['source_columns']
    assert rec['actual_shoulder']==spec['source_shoulder'] and rec['shoulder_jacobian']==spec['source_tangent'] and rec['actual_outer']==spec['source_tail']
    assert rec['nodal_tangent_file']==chosen['source_all_nodes'] and rec['actual_shoulder_physical']==chosen['measured_physical']
    assert old.field.name=='field-001.npz' and sha(old.field.with_name('field-000.npz'))==chosen['previous']
    return old,rec

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('work','out','target','design'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--phase',choices=('restore','check',*STAGES,'archive'),required=True)
    p.add_argument('--checkpoint',choices=STAGES);p.add_argument('--workers',type=int,default=3)
    a=p.parse_args();work=a.work.resolve();out=a.out.resolve();out.mkdir(exist_ok=True,parents=True)
    target=a.target.resolve();design=a.design.resolve()
    if a.phase=='archive':
        assert a.checkpoint and sha(target)==TARGET
        extra=('original-steps.json','raw-trials','actual-spectra.json','true-rim.json','checkpoint.json','rational-rim.json','genuine-ring.json')
        if a.checkpoint=='native' and not (out/'native/original-root.json').is_file():extra+=('native/trials','native/warm-wire')
        checkpoint(out,a.checkpoint,target=TARGET,parent_artifact=ARCHIVE,extra=extra);return
    if a.phase=='restore':
        package(work,Path(os.environ['GITHUB_WORKSPACE']),'center');restore_parent(work,'gram-return','gram-paid',ZIP,TAR,REPORT)
    old,rec=identity(work/'gram-return',target,design);cut=old.native/'independent-cut/boundary.npz'
    if a.phase in ('restore','check'):return
    if a.phase=='ring':ring(work,out,target,old,rec,read(design),previous_name='field-000.npz',target_sha=TARGET)
    row,f,g=current_field(out/'annulus',target)
    assert row['accepted'] and row['fraction']==1 and row['anchor_field_sha256']==rec['field'] and row['native_boundary_sha256']==rec['true_cut'] and row['target_sha256']==TARGET
    if a.phase=='ring':
        _,data=original_trace(f,g,cut,old.field,rec)
        assert data['actual_original_rows']<2e-9 and data['actual_domain']>0
        write(out/'genuine-ring.json',data)
        write(out/'actual-spectra.json',dict(parent=measure(old.field,old.geometry),new=measure(f,g)))
    elif a.phase=='shoulder':
        shoulder_return(SimpleNamespace(center=work/'center',out=out,target=target),old,rec,cut,read(old.shoulder/'summary.json'))
        before=true_rim(old.field,old.shoulder);after=true_rim(f,out/'shoulder/dirichlet-001')
        write(out/'true-rim.json',dict(parent=before,actual=after,ring=sha(out/'genuine-ring.json'),measured=sha(out/'measured.json'),spectrum=sha(out/'actual-spectra.json')))
        write(out/'checkpoint.json',dict(complete=True,field=sha(f),target=TARGET,receipts={'true-rim.json':sha(out/'true-rim.json')}))
        import verify_earned_rim_ratio as ratio
        sys.argv=['verify_earned_rim_ratio.py','--field',str(f),'--geometry',str(g),'--shoulder',str(out/'shoulder/dirichlet-001'),'--paired-receipt',str(out/'true-rim.json'),'--out',str(out/'rational-rim.json')]
        ratio.main()
    else:physical_stage(a.phase,work,out,work/'center',target,old.field,old.native,QUAD,row,f,g,a.workers,work/'gram-axis-shoulder-factors')

if __name__=='__main__':
    if '--watch-rules' in sys.argv:watched_stage(Path(__file__))
    else:main()
