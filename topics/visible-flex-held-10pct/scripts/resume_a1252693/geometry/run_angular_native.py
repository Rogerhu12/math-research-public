"""Recompute the entire native high-angular subsystem at the actual U of a selected ring and bind the returned physical jets."""
import argparse
import json
import os
from pathlib import Path
import shutil
import sys

import numpy as np
from run_angular_refinement import BASE,BASE_FIELD,CASES,TAIL,digest,read,rules,run,unique,write


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,required=True)
    p.add_argument('--branch',choices=CASES,required=True);p.add_argument('--modes',type=int,choices=(40,42,48),required=True)
    a=p.parse_args();r=a.root.resolve();m=a.modes;g=CASES[a.branch][0];path=r/('angular-'+a.branch);stage=path/f'm{m}'
    out=r/'actual-native';out.mkdir();selected=stage/'selected.json'
    if not selected.exists():
        write(out/'status.json',dict(physical_metric=g,modes=m,root_verified=False,reason='No bound annulus and shoulder pair at this angular order'))
        return
    sel=read(selected);field=path/sel['field'];ring=field.parent
    h=read(ring/'final.json');assert h['metric']==sel['metric']==g and sel['field_sha256']==digest(field) and h['modes']==m
    orig=r/'design/replay/field-021.npz';assert digest(orig)==BASE_FIELD
    original_anchor=r/'complete-deep/jets09341/boundary.npz';ref=r/'complete-deep/native09341/binding.json'
    cfg=r/'template';port=r/'graphs'/f'm{m}'/'linear-port.json'
    prefixes=[r/'design/port32/linear-port.json',*[r/'graphs'/f'm{o}'/'linear-port.json' for o in (40,42) if o<m]]
    cmd=[sys.executable,'-u'];work=r/'native-hi';root=out/'verified';wire=r/'wires';wire.mkdir()
    def call(script,args):return run([*cmd,TAIL/script,*args],r)
    args=['--work',work,'--chord',r/'source-work/chord-source','--factory',r/'factory/bundle/topics/visible-flexible-closed-surface',
          '--template',cfg,'--annulus',field,'--history',ring/'history.json','--geometry',ring/h['geometry'],
          '--angular-port',port,'--angular-modes',m,'--angular-reference-binding',ref,'--angular-field-angles',h['angles'],
          '--angular-anchor-field',orig,'--angular-anchor-boundary',original_anchor,'--workers',3,'--export-input-only']
    for z in prefixes:args+=['--angular-prefix-port',z]
    if g!=BASE:args+=['--angular-germ-reference-field',orig]
    assert call('q151_native_dn.py',args)==0
    b=read(work/'binding.json');assert b['annulus_sha256']==digest(field) and b['annulus_geometry']==g and len(b['normalized_U'])==m
    with np.load(field) as f:
        assert np.asarray(b['normalized_U'],dtype='<f8').tobytes()==np.asarray(f['y'][:m,0],dtype='<f8').tobytes()
    for item in ('binding.json','runtime.json','ready.json','initial-export.json'):
        shutil.copyfile(work/item,out/item)
    shutil.copyfile(work/'native/native-manifest.json',out/'native-manifest.json')
    inp=work/'native-fields/0001-jac-input.bin';first=wire/'first.output'
    assert call('q151_resume_batch.py',['--work',work,'--input',inp,'--output',first,'--blocks',r/'native-blocks','--workers',3,'--span',12])==0
    assert call('q151_binary_shooting.py',['--work',work,'--out',root,'--first-output',first,'--wire-dir',wire,'--graph-qr','--all-tangents'])==0
    row=read(root/'history.json')[-1];assert row['fresh_jacobian'] and max(row['blocks'].values())<1e-9 and min(row['A'],row['D'])>0
    def bound_input(p):
        with p.open('rb') as handle:
            header=handle.read(108)
        return len(header)==108 and header[44:108].decode('ascii')==row['input_fingerprint']
    final_in=unique(q for q in [inp,*wire.glob('*.input')] if bound_input(q))
    final_out=unique(q for q in wire.glob('*.output') if digest(q)==row['output_sha256'])
    saved=out/'original-wire';saved.mkdir()
    shutil.copyfile(final_in,saved/'final.input');shutil.copyfile(final_out,saved/'final.output')
    side=final_out.with_suffix('.output.parallel.json')
    if side.exists():shutil.copyfile(side,saved/'final.parallel.json')
    assert call('q151_binary_jets.py',['--work',work,'--root',root,'--out',out/'jets','--audit-block',24])==0
    jet=out/'jets/boundary.npz';jr=read(jet.with_name('return.json'))
    assert jr['verified'] and jr['J_shape']==[3*m+2,m] and jr['field']==digest(field) and jr['metric']==g and jr['boundary_sha256']==digest(jet)
    args=['--field',field,'--geometry',ring/h['geometry'],'--history',ring/'history.json','--boundary',jet,
          '--angles',h['angles'],'--node-nullspace','--dn-batch',8,'--out',out/'outer']
    if g!=BASE:args+=['--affine-native-binding',work/'binding.json']
    code=call('q151_outer_implicit_dn.py',args)
    status=dict(physical_metric=g,modes=m,root_verified=True,annulus=digest(field),original_input=digest(final_in),
                original_output=digest(final_out),actual_native_boundary=digest(jet),new_outer_dn_verified=code==0,
                fresh_blocks=row['blocks'],actual_inner_min_A=row['A'],actual_inner_min_D=row['D'])
    if code==0:
        o=read(out/'outer/outer-dn.json');assert o['verified_nonlinear_deep'] and o['source_field']==digest(field) and o['metric']==g
        status.update(outer_packet=o['packet'],outer_row_residual=o['root_original_determinant_max'],outer_backward=o['relative_backward_error'])
    write(out/'status.json',status);print('ACTUAL_HIGH_NATIVE',json.dumps(status),flush=True);rules(r)

if __name__=='__main__':main()
