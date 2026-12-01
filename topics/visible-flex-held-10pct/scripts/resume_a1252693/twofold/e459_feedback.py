"""Rebind a measured e459 field to its actual microscopic kernel and take one fixed-metric Newton generation."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time

import numpy as np
from shoulder_dirichlet import read_tail

HERE=Path(__file__).resolve().parent
GEO=HERE.parent/'geometry'
TAIL=HERE.parent/'tail'
sys.path[:0]=[str(GEO),str(TAIL)]
from affine_macro_model import BASE,PORT,install_background,metric_key,specification
from annulus_lobatto import Annulus,assemble,fl,Q,R,W


def read(path):
    return json.loads(path.read_text())


def write(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(path.suffix+'.part')
    tmp.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n')
    tmp.replace(path)


def digest(path):
    with path.open('rb') as fh:
        return hashlib.file_digest(fh,'sha256').hexdigest()


def bits(a):
    return np.asarray(a,dtype='<f8').tobytes()


def run(ledger,label,tool,*args,allow_failure=False,mirror=None):
    cmd=[sys.executable,'-u',str(tool),*map(str,args)]
    ledger.parent.mkdir(parents=True,exist_ok=True)
    with ledger.open('a') as f:
        f.write(json.dumps(dict(step=label,source=digest(tool),argv=cmd,event='start'))+'\n')
    if mirror is None:
        p=subprocess.run(cmd)
    else:
        source,dest=mirror
        with subprocess.Popen(cmd) as p:
            copied=False
            while p.poll() is None:
                if not copied and source.is_file() and source.stat().st_size:
                    copy_file(source,dest);copied=True
                time.sleep(.25)
        if source.is_file():copy_file(source,dest)
    with ledger.open('a') as f:
        f.write(json.dumps(dict(step=label,returncode=p.returncode,event='finish'))+'\n')
    if p.returncode and not allow_failure:raise subprocess.CalledProcessError(p.returncode,cmd)
    return p.returncode


def copy_file(source,target):
    target.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(source,target)
    if digest(target)!=digest(source):raise IOError('A portable scientific input changed while copying')


def current_field(ring,target):
    final=read(ring/'final.json');history=read(ring/'history.json');t=read(target)
    field=ring/final['field'];geometry=ring/final['geometry'];g=read(geometry)
    with np.load(field) as z:
        h=z['Hphysical'];c=z['coefficients']
        if not(final in history and final['fraction']==1 and final['accepted'] and final['modes']==len(h)==32
               and digest(field)==final['field_sha256'] and digest(target)==final['target_sha256']
               and digest(geometry)==final['geometry_file_sha256'] and g==specification(g['log_bernstein'],c)
               and metric_key(g)==final['fixed_full_geometry']==final['metric']==z['geometry'].item()
               and [float(i).hex() for i in h]==t['target_height_hex']==final['target_height_hex']
               and [float(i).hex() for i in c]==t['coefficients_hex']==final['coefficients_hex']):
            raise ValueError('Actual annular field differs from its signed target or complete metric')
    return final,field,geometry


def sign(root,files):
    return {str(p.relative_to(root)):digest(p) for p in files}


def verify(root,manifest):
    for name,value in manifest.items():
        p=(root/name).resolve()
        if not p.is_relative_to(root) or digest(p)!=value:raise ValueError('An input file differs from the manifest: '+name)


def fresh_gate(field,geometry,row,jets,native_binding):
    rec=read(jets/'return.json');binding=read(native_binding)
    with np.load(field) as z,np.load(jets/'boundary.npz') as cut:
        m=row['modes'];t=z['x'];y=z['y'].T;v=z['dy'].T;H=z['Hphysical'];coef=z['coefficients']
        if not(rec['verified'] and rec['boundary_sha256']==digest(jets/'boundary.npz')
               and cut['source_field'].item()==rec['field']==binding['annulus_sha256']==digest(field)
               and cut['geometry'].item()==rec['metric']==binding['annulus_geometry']==row['metric']
               and bits(cut['U'])==bits(y[0,:m])==bits(binding['normalized_U'])
               and rec['J_shape']==[3*m+2,m] and max(rec['root_blocks'].values())<1e-9 and min(rec['min_A'],rec['min_D'])>0):
            raise ValueError('New physical deep cut and accepted ring are not at the identical actual U')
        g=read(geometry);fl.RO=Q(1,100000)
        cells=[(Q(l),Q(r),list(map(Q,c))) for l,r,c in g['log_bernstein']]
        model=Annulus(fl.numerical(cells),H,np.zeros(m),row['angles'])
        model.U0,model.P0,model.J0=cut['U'],cut['P'],cut['J']
        install_background(model,coef)
        residual,domain=assemble(model,t,np.c_[y,v],1.)
        err=float(np.max(abs(residual)));A0=model.background(t[:1])[2][0]
        dp=float(model.wi*np.max(abs(y[0,m:]-cut['P'])))
        d2=float(np.max(abs(model.wi/model.ri*(v[0,m:]+A0*y[0,m:])-cut['physical_second'])))
    if not np.isfinite([err,domain,dp,d2]).all():raise ValueError('Nonfinite original equation or physical radial cut')
    return dict(residual=err,min_domain=float(domain),physical_inner_slope=dp,physical_inner_second=d2,
                accepted=bool(err<3e-9 and domain>0 and dp<3e-9 and d2<3e-9),
                field=digest(field),geometry=row['metric'],cut=rec['boundary_sha256'],binding=digest(native_binding))


def files_in(folder):
    return [p for p in folder.rglob('*') if p.is_file()]


def contract(a):
    return dict(version=2,base=digest(a.design/'replay/field-021.npz'),port=digest(a.design/'port32/linear-port.json'),
                shoulder_tolerance=a.shoulder_tol,ring_tolerance=a.ring_tol,stride=a.stride,maximum_nodes=a.max_nodes,
                fractions=[float(v) for v in a.fractions.split(',')],finite_slope_tolerance=a.finite_slope_tol)


def milestone(a,label,items):
    state_path=a.out/'progress.json'
    state=read(state_path) if state_path.exists() else dict(contract=contract(a),completed={})
    state['completed'][label]=sign(a.out,items)
    state['last_completed']=label
    write(state_path,state)


def valid(a,label):
    saved=a.out/'progress.json'
    if not saved.is_file():return False
    state=read(saved)
    if state['contract']!=contract(a):raise ValueError('The interrupted job used different fixed numerical controls')
    dep=state['completed'].get(label)
    if dep is None:return False
    verify(a.out,dep)
    return True


def displaced(path):
    if not path.exists():return None
    i=0
    while (dst:=path.with_name(path.name+f'.interrupted-{i}')).exists():i+=1
    path.rename(dst);return dst


def park_field(field,target):
    target.mkdir(exist_ok=True,parents=True)
    copy_file(field,target/field.name)
    copy_file(field.parent/'history.json',target/'history.json')


def snapshot_seed(a,ring,target,seed,prior):
    home=a.out/'input';home.mkdir()
    rr,field,geo=current_field(ring,target)
    for f in (field,geo,ring/'history.json',ring/'final.json'):copy_file(f,home/'ring'/f.name)
    copy_file(target,home/'target.json')
    for k in ('summary.json','physical.npz','state.npz'):copy_file(seed/k,home/'seed'/k)
    if (seed.parent/'regular-port-48.json').exists():copy_file(seed.parent/'regular-port-48.json',home/'regular-port-48.json')
    old=home/'prior';pp=portable(old);park_field(prior['field'],old/'anchor')
    for name in ('binding.json','runtime.json','ready.json'):copy_file(prior['work']/name,pp['work']/name)
    for name in ('verified-state.npz','node-tangents.npz','history.json'):copy_file(prior['root']/name,pp['root']/name)
    for src,dst in ((prior['output'],pp['output']),
                    (prior['output'].with_suffix('.input'),pp['output'].with_suffix('.input')),
                    (prior['output'].with_suffix('.output.parallel.json'),pp['output'].with_suffix('.output.parallel.json')),
                    (prior['boundary'],pp['boundary']),(prior['boundary'].with_name('return.json'),pp['boundary'].with_name('return.json'))):
        copy_file(src,dst)
    write(home/'input.json',dict(anchor_field=prior['field'].name,current_field=field.name))
    milestone(a,'bound-initial-sources',files_in(home)+[a.out/'chosen.json'])


def from_snapshot(a):
    if not valid(a,'bound-initial-sources'):raise ValueError('The portable initial evidence is incomplete')
    home=a.out/'input';old=home/'prior';pp=portable(old)
    pp['field']=old/'anchor'/read(home/'input.json')['anchor_field']
    return home/'ring',home/'target.json',home/'seed',pp


def paid_root(stage):
    root=stage/'root';wire=stage/'portable-wire'
    required=[root/n for n in ('warm-source.json','verified-state.npz','node-tangents.npz','history.json')]
    required += [wire/n for n in ('004.input','004.output','004.output.parallel.json')]
    if not all(p.is_file() for p in required):return None
    hist=read(root/'history.json')[-1];call=read(wire/'004.output.parallel.json');source=read(root/'warm-source.json')
    if not (source['new_binding']==digest(stage/'portable-native/binding.json') and hist['fresh_jacobian']
            and max(hist['blocks'].values())<1e-9 and min(hist['A'],hist['D'])>0
            and call['success'] and call['with_jacobian'] and call['all_original_stage_payloads_verified']
            and call['complete_output']['sha256']==hist['output_sha256']==digest(wire/'004.output')
            and call['original_input']['sha256']==digest(wire/'004.input')):
        raise ValueError('Interrupted native completion has inconsistent original equation evidence')
    with np.load(root/'verified-state.npz') as z,np.load(root/'node-tangents.npz') as t:
        if not(z['states'].shape==(1153,64) and t['state_tangent'].shape==(1153,64,32)
                and t['input_fingerprint'].item()==hist['input_fingerprint'] and float(z['linear_backward_error'])<1e-11
                and np.array_equal(t['state_tangent'][0,32:],z['graph'])):raise ValueError('Invalid recovered full root or variational field')
    return required


def portable(root):
    return dict(work=root/'portable-native',root=root/'root',output=root/'portable-wire/004.output',
                boundary=root/'jets/boundary.npz')


def fresh(a,ledger,stage,working,ring,target,prior,base,port):
    row,field,geometry=current_field(ring,target)
    native=working/'native';wire=working/'wire';jets=stage/'jets';cut=stage/'independent-cut';src=stage/'portable-native'
    name=stage.name
    current=portable(stage);current['field']=field
    if valid(a,name+'/reentry'):
        data=fresh_gate(field,geometry,row,jets,src/'binding.json')
        if data!=read(stage/'reentry.json'):raise ValueError('A saved original cut re-entry changed')
        return row,data,current
    def export():
        if native.exists():return
        run(ledger,'exact native input',TAIL/'q151_native_dn.py','--work',native,'--chord',a.chord,'--factory',a.factory,
            '--template',a.template,'--annulus',field,'--geometry',geometry,'--history',ring/'history.json','--angular-port',port,
            '--affine-base-field',base,'--affine-target',target,'--affine-anchor-field',prior['field'],
            '--affine-anchor-boundary',prior['boundary'],'--affine-anchor-binding',prior['work']/'binding.json',
            '--workers',a.workers,'--export-input-only')
        if valid(a,name+'/input'):
            if read(native/'binding.json')!=read(src/'binding.json'):raise ValueError('Restored new-height input differs')
        else:
            for leaf in ('binding.json','runtime.json','ready.json','initial-export.json','native/native-manifest.json'):
                copy_file(native/leaf,src/leaf)
            milestone(a,name+'/input',files_in(src))
    if not valid(a,name+'/all-node-root'):
        export()
        finished=paid_root(stage)
        if finished is None:
            old=displaced(stage/'root');displaced(stage/'portable-wire')
            dest=stage/'portable-wire';dest.mkdir();wire.mkdir(parents=True,exist_ok=True)
            (wire/'final').symlink_to(dest,target_is_directory=True)
            opts=[]
            if old:
                saved=sorted(old.glob('accepted-*.npz'))
                for f in reversed(saved):
                    if not f.with_suffix('.json').exists():continue
                    z=read(f.with_suffix('.json'))
                    if z['new_binding']==digest(src/'binding.json') and z['state']==digest(f):
                        opts=['--resume-state',f];break
            run(ledger,'fresh original all-node deep shooting',TAIL/'q151_affine_deep_warm.py','--work',native,'--prior-work',prior['work'],
                '--prior-root',prior['root'],'--prior-output',prior['output'],'--prior-boundary',prior['boundary'],
                '--out',stage/'root','--wire',wire,'--workers',a.workers,'--span',a.span,*opts)
            finished=paid_root(stage)
            if finished is None:raise ValueError('The declared fresh native solution lacks the complete actual return')
        milestone(a,name+'/all-node-root',finished)
    if not valid(a,name+'/jets'):
        if not (jets/'return.json').is_file() or not (stage/'audited-cut-driver.mjs').is_file():
            export();jets.mkdir(exist_ok=True)
            run(ledger,'fresh physical jets and trajectory',TAIL/'q151_binary_jets.py','--work',native,'--root',stage/'root','--out',jets,'--audit-block',40,mirror=(native/'native/scripts/q151-verified-cut.mjs',stage/'audited-cut-driver.mjs'))
        jr=read(jets/'return.json')
        if not (jr['saved_root']==digest(stage/'root/verified-state.npz') and jr['field']==digest(field)
                and jr['metric']==row['metric'] and jr['verified'] and jr['boundary_sha256']==digest(jets/'boundary.npz')):
            raise ValueError('A saved all-node trajectory belongs to a different current field')
        milestone(a,name+'/jets',files_in(jets)+[stage/'audited-cut-driver.mjs'])
    if not valid(a,name+'/independent-cut'):
        if not (cut/'return.json').is_file():
            export();driver=native/'native/scripts/q151-verified-cut.mjs'
            if not driver.is_file():
                # Recreate this runner's native import paths; the verified prior per-span audit files are reused.
                previous=digest(jets/'boundary.npz')
                run(ledger,'restore native driver at current installation',TAIL/'q151_binary_jets.py','--work',native,'--root',stage/'root','--out',jets,'--audit-block',40)
                if digest(jets/'boundary.npz')!=previous:raise ValueError('Restored physical cut changed')
            copy_file(driver,stage/'independent-cut-driver.mjs')
            run(ledger,'independent original cut',TAIL/'q151_bound_cut.py','--work',native,'--root',stage/'root','--jets',jets,'--out',cut)
        cr=read(cut/'return.json')
        if not (cr['verified_nonlinear_deep'] and cr['field']==digest(field) and cr['saved_root']==digest(stage/'root/verified-state.npz')
                and cr['verified_source']==digest(stage/'independent-cut-driver.mjs') and cr['boundary_sha256']==digest(cut/'boundary.npz')==digest(jets/'boundary.npz')):
            raise ValueError('Independent physical native cut differs')
        milestone(a,name+'/independent-cut',files_in(cut)+[stage/'independent-cut-driver.mjs'])
    info=fresh_gate(field,geometry,row,jets,src/'binding.json');write(stage/'reentry.json',info)
    milestone(a,name+'/reentry',[stage/'reentry.json',jets/'boundary.npz',jets/'return.json',src/'binding.json',stage/'root/verified-state.npz'])
    return row,info,current


def reenter_shoulder(a,ledger,source_seed,ring,target,boundary,out,tol,allow_failure=False):
    return run(ledger,'complete current shoulder and R139 readback',HERE/'e459_follow_shoulder.py',
               '--source',a.source,'--seed',source_seed,'--annulus',ring,'--target',target,'--port',a.design/'port32/linear-port.json',
               '--boundary',boundary,'--out',out,'--tol',tol,'--stride',a.stride,'--max-nodes',a.max_nodes,allow_failure=allow_failure)


def solve_ring(a,ledger,ring,target,anchor,height_source,out,step,sub,allow_failure=False):
    args=['--field',a.design/'replay/field-021.npz','--geometry',a.design/'replay/geometry-021.json',
          '--port',a.design/'port32/linear-port.json','--target',target,'--restart',height_source,'--anchor-field',anchor['field'],
          '--boundary',anchor['boundary'],'--out',out,'--step',step,'--tol',a.ring_tol,'--angles',read(ring/'final.json')['angles'],
          '--sub',sub,'--node-nullspace','--check-linear']
    return run(ledger,'actual fixed-metric annular Newton',GEO/'affine_macro_solve.py',*args,allow_failure=allow_failure)


def score(joint):
    return (float(joint['slope_gap'])+abs(float(joint['mean_slope_gap'])),float(joint['second_gap']),-float(joint['G']))


def prepare(a,ledger):
    if a.resume:
        prev=a.resume;record=read(prev/'generation.json');verify(prev,record['scientific_sources'])
        candidates=record['accepted_fractions']
        if a.fraction is not None:candidates=[r for r in candidates if r['fraction']==a.fraction]
        if not candidates:raise ValueError('No completed requested previous-generation candidate')
        selected=min(candidates,key=lambda x:(x['nonconstant_slope_max'],score(read(prev/x['joint']/'joint-readback.json'))))
        anchor=portable(prev/record['native_generation']);anchor['field']=prev/record['anchor_field']
        target=prev/selected['target'];ring=prev/selected['ring'];seed=prev/record['anchor_shoulder']
        if read(seed/'summary.json')['raw_sha256']!=read(target)['source_shoulder']:raise ValueError('Different previous-generation shoulder seed')
        write(a.out/'chosen.json',dict(mode='previous-generation',fraction=selected['fraction'],evidence=selected))
        return ring,target,seed,anchor
    checked=a.out/'source-candidates.json'
    run(ledger,'verify returned candidates',HERE/'e459_returned_candidates.py','--joint-artifact',a.joint_artifact,'--out',checked)
    candidates=read(checked)
    if a.fraction is not None:candidates=[r for r in candidates if r['fraction']==a.fraction]
    if not candidates:raise ValueError('No completed requested upstream candidate')
    def actual(r):return read(a.joint_artifact/r['proofs']['joint']['path'])
    chosen=min(candidates,key=lambda r:score(actual(r)));proofs=chosen['proofs'];q=a.prior_deep
    verify(q,read(q/'complete-column-sha256.json'))
    ring=(a.joint_artifact/proofs['history']['path']).parent;target=a.joint_artifact/proofs['target']['path']
    seed=a.initial_shoulder;anchor=dict(field=a.design/'replay/field-021.npz',work=q/'native09341',root=q/'bound09341',
                                         output=q/'bound-wires/004.output',boundary=q/'jets09341/boundary.npz')
    if digest(seed/'state.npz')!=read(target)['source_shoulder']:raise ValueError('First proposal requires its actual original shoulder seed')
    write(a.out/'chosen.json',dict(mode='original-return',fraction=chosen['fraction'],evidence=chosen))
    return ring,target,seed,anchor


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('source','design','chord','factory','template','out','scratch'):
        p.add_argument('--'+key,type=Path,required=True)
    for key in ('prior-deep','joint-artifact','initial-shoulder'):
        p.add_argument('--'+key,type=Path)
    p.add_argument('--resume',type=Path)
    p.add_argument('--fraction',type=float)
    p.add_argument('--finite-slope-tol',type=float,default=2e-9)
    p.add_argument('--fractions',default='.25,.5,1')
    p.add_argument('--feedback-rounds',type=int,default=3)
    p.add_argument('--workers',type=int,default=4);p.add_argument('--span',type=int,default=24)
    p.add_argument('--ring-tol',type=float,default=3e-10);p.add_argument('--shoulder-tol',type=float,default=2e-8)
    p.add_argument('--stride',type=int,default=3);p.add_argument('--max-nodes',type=int,default=4000)
    a=p.parse_args()
    for k in ('source','design','prior_deep','joint_artifact','initial_shoulder','chord','factory','template','out','scratch','resume'):
        if getattr(a,k) is not None:setattr(a,k,getattr(a,k).resolve())
    if not a.resume and not all((a.prior_deep,a.joint_artifact,a.initial_shoulder)):
        p.error('Initial generation requires --prior-deep, --joint-artifact and its --initial-shoulder')
    if a.finite_slope_tol<=0:raise ValueError('Require a positive stated finite-dimensional tolerance')
    if a.feedback_rounds<1 or a.feedback_rounds>12 or not 0<a.ring_tol<3e-9:raise ValueError('Invalid finite feedback controls')
    xs=[float(v) for v in a.fractions.split(',')]
    if not xs or not all(0<v<=1 for v in xs):raise ValueError('Invalid fixed-metric step fractions')
    a.out.mkdir(parents=True,exist_ok=False);a.scratch.mkdir(parents=True,exist_ok=False)
    partial=a.resume is not None and not (a.resume/'generation.json').is_file()
    if partial:
        if a.resume==a.out or not (a.resume/'progress.json').is_file():raise ValueError('Restore into a new directory from an authenticated progress return')
        shutil.copytree(a.resume,a.out,dirs_exist_ok=True)
        if read(a.out/'progress.json')['contract']!=contract(a):raise ValueError('Interrupted fixed numerical controls have changed')
        for proof in read(a.out/'progress.json')['completed'].values():verify(a.out,proof)
    ledger=a.out/'calls.jsonl';base=a.design/'replay/field-021.npz';port=a.design/'port32/linear-port.json'
    if digest(port)!=PORT or digest(base)!='5b492b4ea5841b54020f457b5661c1e27235af301bb8a9b428c1d48e50ac47cf':
        raise ValueError('Incorrect e459 base field or zero-height port')
    if not partial:
        ring,target,seed,prior=prepare(a,ledger);snapshot_seed(a,ring,target,seed,prior)
    ring,target,seed,prior=from_snapshot(a)
    if not digest(seed/'state.npz')==read(target)['source_shoulder']:raise ValueError('Target does not name its chosen source shoulder')
    for k in range(a.feedback_rounds):
        stage=a.out/f'deep-{k:02d}';stage.mkdir(exist_ok=True);working=a.scratch/f'deep-{k:02d}';working.mkdir()
        row,check,anchor=fresh(a,ledger,stage,working,ring,target,prior,base,port)
        field=anchor['field'];geometry=ring/row['geometry']
        if check['accepted']:break
        if k+1==a.feedback_rounds:raise ArithmeticError('Current native and annulus still miss the finite original common-cut gates after the saved feedback rounds')
        newring=a.out/f'rebound-{k:02d}';sub=2 if k or check['residual']<a.ring_tol else 1
        if not valid(a,newring.name):
            if not (newring/'final.json').exists():
                displaced(newring);solve_ring(a,ledger,ring,target,anchor,field,newring,1,sub)
            current_field(newring,target);milestone(a,newring.name,files_in(newring))
        rr,nf,ng=current_field(newring,target)
        if rr['metric']!=row['metric'] or digest(ng)!=digest(geometry):raise ValueError('Deep feedback changed the physical metric')
        rebound_joint=a.out/f'rebound-joint-{k:02d}'
        if not valid(a,rebound_joint.name):
            if not (rebound_joint/'joint-readback.json').is_file():
                displaced(rebound_joint);reenter_shoulder(a,ledger,seed,newring,target,anchor['boundary'],rebound_joint,a.shoulder_tol)
            milestone(a,rebound_joint.name,files_in(rebound_joint))
        rebound=read(rebound_joint/'joint-readback.json')
        if rebound['new_deep_endpoint_evaluated'] or rebound['annular_field']!=digest(nf):
            raise ValueError('The new actual annulus was not identified as an affine-anchor shoulder readback')
        prior=anchor;ring=newring
    outer=stage/'outer';binding=anchor['work']/'binding.json'
    if not valid(a,stage.name+'/outer'):
        if not (outer/'outer-dn.json').is_file():
            displaced(outer)
            run(ledger,'all 32 current angular DN columns',TAIL/'q151_outer_implicit_dn.py','--field',field,'--history',ring/'history.json',
                '--geometry',geometry,'--boundary',anchor['boundary'],'--affine-native-binding',binding,'--angles',row['angles'],'--out',outer)
        op=read_tail(outer/'outer-dn.npz');orp=read(outer/'outer-dn.json')
        if not (op['verified_deep'] and op['field'].item()==digest(field) and op['metric'].item()==row['metric']
                and op['inner_boundary'].item()==digest(anchor['boundary']) and orp['affine_native_binding']==digest(binding)
                and orp['root_original_determinant_max']<3e-9 and orp['relative_backward_error']<1e-11):raise ValueError('Inconsistent paid outer Jacobian')
        milestone(a,stage.name+'/outer',files_in(outer))
    current=a.out/'anchor-joint'
    if not valid(a,'current-joint'):
        if not (current/'joint-readback.json').is_file():
            displaced(current);reenter_shoulder(a,ledger,seed,ring,target,anchor['boundary'],current,a.shoulder_tol)
        milestone(a,'current-joint',files_in(current))
    j=read(current/'joint-readback.json');packet=current/'dirichlet-001'
    if not (j['new_deep_endpoint_evaluated'] and j['annular_field']==digest(field) and j['complete_metric']==row['metric']
            and j['new_shoulder']==digest(packet/'state.npz') and j['new_physical']==digest(packet/'physical.npz')):
        raise ValueError('Deep-current shoulder did not reproduce this actual input')
    if not valid(a,'turning'):
        run(ledger,'current full-angle turning balance',HERE/'e459_turning_balance.py','--source',a.source,'--packet',packet,
            '--tail',outer/'outer-dn.npz','--angles','4096,8192,16384','--out',current/'turning-balance.json')
        milestone(a,'turning',[current/'turning-balance.json'])
    parked=a.out/'anchor-ring';parked.mkdir(exist_ok=True)
    for path in (field,geometry,ring/'history.json',ring/'final.json'):copy_file(path,parked/path.name)
    stored_field=parked/field.name;anchor['field']=stored_field
    mode0=float(j['nonconstant_slope_max'])
    def finish(status,accepted,all_steps):
        paths=[p for p in a.out.rglob('*') if p.is_file() and 'factor-scratch' not in p.parts and p.name!='generation.json']
        rec=dict(status=status,metric=row['metric'],anchor_field=str(stored_field.relative_to(a.out)),anchor_shoulder=str(packet.relative_to(a.out)),
                 native_generation=str(stage.relative_to(a.out)),anchor_G=j['G'],current_new_deep_at_actual_U=True,
                 finite_slope_tolerance=a.finite_slope_tol,anchor_nonconstant_slope_max=mode0,actual_whole_slope=j['slope_gap'],
                 actual_mean_slope=j['mean_slope_gap'],actual_second=j['second_gap'],full_C2_verified=False,
                 accepted_fractions=accepted,actual_fraction_attempts=all_steps,scientific_sources=sign(a.out,paths))
        write(a.out/'generation.json',rec)
    if mode0<=a.finite_slope_tol:
        finish('finite angular equations meet tolerance; advance angular order with all low and high H free',[],[]);return
    direction=a.out/'direction';full_fractions=xs+[v for v in (.125,.0625) if v not in xs]
    if not valid(a,'current-direction'):
        if not (direction/'fixed-metric-direction.json').is_file():
            displaced(direction)
            run(ledger,'frozen metric all angular Newton direction',HERE/'e459_frozen_newton.py','--source',a.source,'--joint',current,
                '--annulus',parked,'--base-field',base,'--port',port,'--boundary',anchor['boundary'],'--verified-outer',outer/'outer-dn.npz',
                '--native-binding',binding,'--out',direction,'--factor-work',a.scratch/'factors',
                '--fractions',','.join(map(str,full_fractions)))
        dc=read(direction/'fixed-metric-direction.json')
        if not(dc['true_current_deep'] and dc['fixed_complete_metric']==row['metric'] and dc['current_G']==j['G']
               and dc['original_linear_residual']<5e-10):raise ValueError('Incorrect frozen angular-direction identity')
        milestone(a,'current-direction',files_in(direction))
    accepted=[];outcomes=[];attemptfile=a.out/'fraction-attempts.json'
    old_steps={r['fraction']:r for r in read(attemptfile)} if attemptfile.is_file() else {}
    for ordinal,next_target in enumerate(sorted(direction.glob('target-*.json'))):
        fraction=read(next_target)['fraction']
        if ordinal>=len(xs) and accepted:break
        if all(read(next_target)['target_height_hex']==row['target_height_hex'] for next_target in sorted(direction.glob('target-*.json'))):
            finish('no representable height displacement at the current finite order; advance angular order or correct the residual model',[],outcomes);return
        label=next_target.stem;item=a.out/'fractions'/label;item.mkdir(exist_ok=True,parents=True)
        if read(next_target)['source_shoulder']!=j['new_shoulder']:raise ValueError('Different shoulder at the base of this Newton direction')
        rr=item/'ring';jj=item/'joint'
        if valid(a,'fraction/'+label):
            outcome=read(item/'attempt.json')
        else:
            code=0
            if not (rr/'final.json').is_file():
                displaced(rr);code=solve_ring(a,ledger,parked,next_target,anchor,stored_field,rr,min(.25,fraction),1,allow_failure=True)
            if not code:
                nr,nf,ng=current_field(rr,next_target)
                if nr['metric']!=row['metric'] or digest(ng)!=digest(geometry):raise ValueError('Angular Newton changed the frozen metric')
                if not (jj/'joint-readback.json').is_file():
                    displaced(jj);code=reenter_shoulder(a,ledger,packet,rr,next_target,anchor['boundary'],jj,a.shoulder_tol,allow_failure=True)
            outcome=dict(fraction=fraction,returncode=code,target=str(next_target.relative_to(a.out)),
                         ring=str(rr.relative_to(a.out)),joint=str(jj.relative_to(a.out)))
            if not code:
                ret=read(jj/'joint-readback.json');same=bool(ret['new_deep_endpoint_evaluated'])
                if ret['annular_field']!=digest(nf) or ret['complete_metric']!=row['metric'] or (same and digest(nf)!=digest(stored_field)):
                    raise ValueError('The new fraction has inconsistent microscopic field identity')
                val=float(ret['nonconstant_slope_max'])
                outcome.update(G=ret['G'],slope_gap=ret['slope_gap'],mean_slope_gap=ret['mean_slope_gap'],second_gap=ret['second_gap'],
                               raw=ret['new_shoulder'],physical=ret['new_physical'],annulus=ret['annular_field'],nonconstant_slope_max=val,
                               strict_mode_descent=val<mode0,finite_order_tolerance_met=val<=a.finite_slope_tol,
                               actual_fractional_roots=True,fresh_at_fraction=same)
            write(item/'attempt.json',outcome)
            old_steps[fraction]=outcome;write(attemptfile,list(old_steps.values()))
            milestone(a,'fraction/'+label,files_in(item)+[next_target])
        if outcome.get('strict_mode_descent'):accepted.append(outcome.copy())
        outcomes.append(outcome)
    if accepted:
        finish('actual decreasing finite corrections available; reevaluate new microscopic U at the preferred corrected root',accepted,outcomes)
    else:
        finish('no tested fraction improved the actual finite nonconstant modes; preserve direction for a different corrector',[],outcomes)




if __name__=='__main__':
    main()
