"""Continue a measured, authenticated fractional shoulder and its genuine ring to fresh native physical directions."""
import argparse,hashlib,json,os,shutil,subprocess,sys,tarfile,zipfile
from pathlib import Path
from fresh_return_pipeline import digest,read,write,checkpoint,physical_stage,watched_stage
from paid_successor_return import identities
from paid_keep_cap import package,verify
from earned_shoulder import select,original_trace

def restore(work,out,token):
    assert digest(work/'shoulder-paid.zip')==token['zip']
    with zipfile.ZipFile(work/'shoulder-paid.zip') as arc:
        header=arc.read('checkpoint.json');tar=work/'shoulder-paid.tgz'
        with arc.open('earned-shoulder.tgz') as src,tar.open('wb') as dest:shutil.copyfileobj(src,dest)
    assert hashlib.sha256(header).hexdigest()==token['checkpoint'] and digest(tar)==token['inner']
    receipt=json.loads(header);assert receipt['archive']==token['inner'] and receipt['case']==token['case'] and receipt['complete']
    members=set()
    with tarfile.open(tar,'r|gz') as src:
        for m in src:
            rel=Path(m.name);assert not rel.is_absolute() and '..' not in rel.parts
            if m.isdir():continue
            assert m.isfile() and rel not in members;members.add(rel);dst=out/rel
            # Preserve this run's instruction checks and the preceding shoulder's independent checks.
            if rel==Path('rules-read-heads.txt'):dst=out/'source-rules-read-heads.txt'
            dst.parent.mkdir(exist_ok=True,parents=True)
            with src.extractfile(m) as f,dst.open('wb') as writer:shutil.copyfileobj(f,writer)
    assert len(members)==token['members']
    for name,h in receipt['receipts'].items():assert digest(out/('source-rules-read-heads.txt' if name=='rules-read-heads.txt' else name))==h
    return receipt

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('work','out','selector','target','lineage','design','sources'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--case',required=True);p.add_argument('--phase',choices=('restore','check','native','quad','single','bind','columns','archive'),required=True)
    p.add_argument('--checkpoint',choices=('native','quad','single','bind','columns'));p.add_argument('--workers',type=int,default=3);a=p.parse_args()
    work=a.work.resolve();out=a.out.resolve();out.mkdir(exist_ok=True,parents=True)
    sources=read(a.sources);token=sources['cases'][a.case];assert token['case']==a.case
    if a.phase=='archive':
        assert a.checkpoint
        extra=('checkpoint-ring.json','selected-input.json','true-rim.json','actual-spectra.json','earned-root-receipt.json','source-rules-read-heads.txt')
        if a.checkpoint=='native' and not (out/'native/original-root.json').is_file():
            extra+=('native/trials','native/warm-wire')
        checkpoint(out,a.checkpoint,target=digest(a.target),parent_artifact=token['artifact'],extra=extra)
        return
    if a.phase=='restore':
        for label in ('center','keep'):package(work,Path(os.environ['GITHUB_WORKSPACE']),label)
        verify(work,Path(os.environ['GITHUB_WORKSPACE']));restore(work,out,token)
    identity,old,rec,parent_shoulder=identities(work/'null-native',a.target,a.design,a.lineage)
    row,field,geom=select(out/'annulus',a.target,a.selector,a.case);selected=read(out/'selected-input.json')
    assert (selected['field'],selected['geometry'],selected['fraction'],selected['selector'])==(digest(field),digest(geom),row['fraction'],digest(a.selector))
    measured=read(out/'measured.json');rim=read(out/'true-rim.json')
    assert digest(out/'true-rim.json')==token['rim'] and digest(out/'measured.json')==token['measured']
    assert rim['selected']==selected and rim['actual']['field']==measured['field']==digest(field)==token['field']
    shoulder=out/'shoulder/dirichlet-001'
    assert rim['actual']['physical']==measured['physical']==digest(shoulder/'physical.npz')==token['physical'] and measured['raw']==digest(shoulder/'state.npz')
    assert row['anchor_field_sha256']==rec['field'] and row['native_boundary_sha256']==rec['true_cut']
    assert read(out/'actual-spectra.json')['new']['field']==digest(field)
    if a.phase in ('restore','check'):
        _,trace=original_trace(field,geom,old.native/'independent-cut/boundary.npz',old.field,rec)
        for key in ('field','geometry','metric','source_cut','source_anchor'):
            assert trace[key]==selected['original'][key]
        assert trace['actual_original_rows']<2e-9 and trace['actual_domain']>0
        write(out/'earned-root-receipt.json',dict(case=a.case,artifact=token['artifact'],source_job=token['job'],source_run=sources['run'],
             source_token=digest(a.sources),original_reassembly=trace,selector=digest(a.selector),target=digest(a.target),fraction=row['fraction'],field=digest(field),metric=row['metric'],
             actual_source_cut=rec['true_cut'],measured=token['measured'],physical=measured['physical']))
        return
    assert read(out/'earned-root-receipt.json')['field']==digest(field)
    physical_stage(a.phase,work,out,work/'center',a.target.resolve(),old.field,old.native,identity['parent_quad'],row,field,geom,a.workers,
                   work/'earned-shoulder-factors',earned_selector=a.selector.resolve(),earned_case=a.case)
    print('EARNED_ORIGINAL_NATIVE_STEP',a.phase,a.case,row['fraction'],digest(field),flush=True)

if __name__=='__main__':
    if '--watch-rules' in sys.argv:watched_stage(Path(__file__))
    else:main()
