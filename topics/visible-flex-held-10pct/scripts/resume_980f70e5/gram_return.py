"""Reproduce the fixed physical target from its earned half-center columns, then continue its own native and shoulder."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import tarfile
from types import SimpleNamespace
import zipfile

import numpy as np
from guarded_secant_mixture import contract,sha
from fresh_joint_return import current_field,original_trace,shoulder_return
from fresh_return_pipeline import STAGES,checkpoint,physical_stage,watched_stage
from keep_return_design import unpack,read,write
from earned_shoulder import true_rim
from null_actual_spectrum import measure
from paid_keep_cap import package,inside
import affine_macro_solve as solver
from annulus_lobatto import assemble
from annulus_node_nullspace import correction
from annulus_quartic_step import quartic_step
from scaled_plane_quartic_step import PlaneStepper

TARGET='62e54b7018f1c53640836f01443b5d85d541e96671fd6c0b178ef6cbdd65cb1f'
DESIGN='bbbef90821a4a0d8e5521cd56e46130edad93b82dae89e2ca80c1af656af1061'
ARCHIVE='15612126769'
ZIP='a9aefb89e8d3b7fc7aeab295b50534975c71180271512262b1d022df3adb2ce9'
TAR='8381a5c3b5d10caa5becc7684d21aaeac6d6cb1b275e9ec4863976d70718bccc'
REPORT='28cd81c8fbb812653d94e0ce4a8ff083e6758a430344a615c42b2e9586aab2c6'
COLUMNS='b0451daaec3062697f4286c52bd0ed661dd0ba269bf9090b6bd9f438d4c8495e'
QUAD='1e1cccfe02196e8e51f28ec3166c7012930aa266221fb941beb4cdaeb93b2c3d'
REF='5b492b4ea5841b54020f457b5661c1e27235af301bb8a9b428c1d48e50ac47cf'
LINKS=dict(root='root-quad',native='native',outer='outer-quad',jets='jets-quad',**{'final-wire':'final-wire','independent-cut':'cut-quad'})

def restore_parent(work, parent_name, archive_name, zip_sha, tar_sha, report_sha):
    parent=work/parent_name;zipped=work/(archive_name+'.zip');staged=work/(archive_name+'-restore.tgz')
    assert sha(zipped)==zip_sha
    with zipfile.ZipFile(zipped) as z:
        report=z.read('checkpoint-columns.json')
        assert hashlib.sha256(report).hexdigest()==report_sha
        with z.open('checkpoint-columns.tgz') as src,staged.open('xb') as dst:shutil.copyfileobj(src,dst,1<<20)
    assert sha(staged)==tar_sha
    parent.mkdir(exist_ok=False);seen=set();links={}
    with tarfile.open(staged,'r|gz') as arc:
        for item in arc:
            name=inside(item.name);assert name not in seen;seen.add(name)
            dst=parent/name
            if item.isdir():dst.mkdir(exist_ok=True,parents=True);continue
            if item.issym():
                assert name.parent==Path('quad') and item.linkname=='../native/'+LINKS[name.name]
                links[name]=item.linkname;continue
            assert item.isfile()
            dst.parent.mkdir(parents=True,exist_ok=True)
            with arc.extractfile(item) as s,dst.open('xb') as d:shutil.copyfileobj(s,d,1<<20)
            dst.chmod(item.mode&0o777)
    assert len(links)==len(LINKS)
    for name,link in links.items():(parent/name).symlink_to(link)
    assert all((parent/'quad'/k).is_dir() for k in LINKS)
    assert report==(parent/'checkpoint-columns.json').read_bytes()
    h=json.loads(report);assert h['phase']=='columns' and h['original_root']=='/home/runner/work/_temp/'+parent_name
    for name,value in h['small_receipts'].items():assert sha(parent/inside(name))==value,name
    staged.unlink();zipped.unlink()

def restore_half(work):
    restore_parent(work,'earned-deep','half-paid',ZIP,TAR,REPORT)

def identity(parent,target,design):
    spec=read(target);record=read(design);assert sha(target)==TARGET and sha(design)==DESIGN and record['target_sha256']==TARGET
    assert sha(parent/'checkpoint-columns.json')==REPORT and sha(parent/'quad/result.json')==QUAD
    rec=read(parent/'columns/receipt.json');sel=read(parent/'selected-input.json');cols=parent/'columns'
    assert sha(cols/'receipt.json')==COLUMNS==record['source_45'] and rec['cases']==45 and rec['shape']==[98,45]
    row=next(r for r in read(parent/'annulus/history.json') if r['accepted'] and r['field_sha256']==sel['field'])
    assert row['fraction']==sel['fraction']==.5 and sha(parent/'selected-input.json')==record['center_selection']
    old=SimpleNamespace(field=parent/'annulus'/row['field'],geometry=parent/'annulus'/row['geometry'],native=parent/'quad',columns=cols,shoulder=parent/'shoulder/dirichlet-001')
    for f,k in ((old.field,'field'),(old.geometry,'geometry'),(old.native/'independent-cut/boundary.npz','true_cut'),(old.native/'outer/outer-dn.npz','actual_outer'),(old.shoulder/'state.npz','actual_shoulder'),(old.shoulder/'physical.npz','actual_shoulder_physical'),(cols/'all-node-tangents.npz','nodal_tangent_file'),(cols/'macro-columns.npz','guard_and_column_packet')):
        assert sha(f)==rec[k],str(f)
    assert rec['field']==spec['current_field']==record['actual_center'] and rec['metric']==spec['current_metric']
    assert rec['guard_and_column_packet']==spec['source_macro_columns']==record['source_columns'] and rec['true_cut']==record['source_cut']
    assert old.field.name=='field-001.npz'
    return old,rec

def ring(work,out,target,old,rec,design,*,previous_name='field-002.npz',target_sha=TARGET):
    assert sha(target)==target_sha==design['target_sha256']
    t=read(target);u=np.array([float.fromhex(v) for v in t['coefficients_hex']+t['target_height_hex']])
    xx,y,v,P=unpack(old.field)
    # Reproduce the original two-column contraction. Only its first column is used as a trial.
    previous=old.field.with_name(previous_name);assert sha(previous)==design['previous']
    xp,_,_,Pprev=unpack(previous);assert np.array_equal(xp,xx)
    directions=np.stack((u-P,Pprev-P),axis=1);nodes=old.columns/'all-node-tangents.npz'
    U=np.column_stack((y,v))+np.concatenate([contract(nodes,k,directions) for k in ('y_tangent','dy_tangent')],axis=1)[:,:,0]
    history=[];states=out/'raw-trials';states.mkdir(exist_ok=True)
    standard=solver.solve;cut=old.native/'independent-cut/boundary.npz'
    def fixed(md,x,guess,tolerance,iterations,stepper):
        if not np.array_equal(md.H,u[13:]):return standard(md,x,guess,tolerance,iterations,stepper)
        assert np.array_equal(x,xx);state=U;plane=PlaneStepper();norms=[]
        for iteration in range(iterations+1):
            F,D=assemble(md,x,state,1.);res=float(np.max(abs(F)));norms.append(res)
            filename=states/f'trial-{iteration:02d}.npz'
            np.savez_compressed(filename,x=x,y=state[:,:65].T,dy=state[:,65:].T,coefficients=u[:13],Hphysical=u[13:],source=rec['field'],target=target_sha,cut=rec['true_cut'],returned_F=res)
            history.append(dict(iteration=iteration,F=res,D=float(D),file=filename.name,sha256=sha(filename)))
            write(out/'original-steps.json',history)
            if D>0 and res<tolerance:return state,norms
            if iteration==iterations:break
            audit={};update=correction(md,x,state,1.,diagnostics=audit)
            search=quartic_step if iteration<2 else plane
            proposal,line=search(md,x,state,update,1.)
            history[-1].update(line=line,linear_check=audit);write(out/'original-steps.json',history)
            if proposal is None:break
            F1,D1=assemble(md,x,proposal,1.);assert D1>0 and F1@F1<F@F
            state=proposal
        raise ArithmeticError('Complete original physical target failed. All fixed-target trials are archived.')
    solver.solve=fixed
    base=work/'reference/replay';assert sha(base/'field-021.npz')==REF
    sys.argv=['affine_macro_solve.py','--field',str(base/'field-021.npz'),'--geometry',str(base/'geometry-021.json'),'--port',str(work/'reference/port32/linear-port.json'),'--restart',str(old.field),'--anchor-field',str(old.field),'--boundary',str(cut),'--target',str(target),'--out',str(out/'annulus'),'--angles','264','--step','1','--tol','2e-9','--min-step','1','--iterations','18','--max-attempts','2','--node-nullspace','--check-linear']
    solver.main()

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
        package(work,Path(os.environ['GITHUB_WORKSPACE']),'center');restore_half(work)
    old,rec=identity(work/'earned-deep',target,design);cut=old.native/'independent-cut/boundary.npz'
    if a.phase in ('restore','check'):return
    if a.phase=='ring':ring(work,out,target,old,rec,read(design))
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
    else:physical_stage(a.phase,work,out,work/'center',target,old.field,old.native,QUAD,row,f,g,a.workers,work/'gram-shoulder-factors')

if __name__=='__main__':
    if '--watch-rules' in sys.argv:watched_stage(Path(__file__))
    else:main()
