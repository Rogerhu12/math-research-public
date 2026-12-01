"""Bind an actually improved high-order annulus/shoulder pair to its new, complete nonlinear native problem."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import numpy as np

from e459_high_feedback import HERE, TAIL, bits, packet, read, require, ring_paths, sha, write


def execute(program, arguments):
    command=[sys.executable,'-u',str(program),*map(str,arguments)]
    print('HIGH_NATIVE_COMMAND',command,flush=True)
    return subprocess.run(command).returncode


def copy_bound(source, target):
    target.parent.mkdir(parents=True,exist_ok=True)
    if target.exists():
        require(sha(target)==sha(source),'Changed portable output '+str(target))
    else:
        shutil.copyfile(source,target)
        require(sha(target)==sha(source),'Failed copy '+str(target))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('generation','anchor-ring','prior-native','original-field','reference-binding','port','chord','factory','template','out','scratch','warm-script'):
        p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--prefix',type=Path,action='append',required=True)
    p.add_argument('--expected-prior-output',required=True,help='Published SHA-256 of the complete original previous F/J return')
    p.add_argument('--workers',type=int,default=3)
    p.add_argument('--span',type=int,default=16)
    a=p.parse_args()
    for key in vars(a):
        if isinstance(getattr(a,key),Path):setattr(a,key,getattr(a,key).resolve())
    home=a.generation;out=a.out;scratch=a.scratch
    out.mkdir(parents=True,exist_ok=True);scratch.mkdir(exist_ok=True,parents=True)
    h=read(home/'handoff.json')
    new_pair=h.get('selected')
    if not new_pair or new_pair.get('native_at_current_U') or not (h.get('trial',{}).get('strict_decrease') or h['status'].startswith('same-height corrected field')):
        write(out/'status.json',dict(new_native_required=False,original_handoff=sha(home/'handoff.json'),reason=h['status']))
        print('No changed, accepted high-order field requires native evaluation',flush=True);return
    ring=(home/new_pair['ring']).resolve();field_row,field,gg=ring_paths(ring)
    sm=packet((home/new_pair['packet']).resolve());order=field_row['modes'];g=field_row['metric']
    original,anchor,old_geom=ring_paths(a.anchor_ring)
    prev=a.prior_native;cut=prev/'jets/boundary.npz';prior_cut=read(cut.with_name('return.json'))
    prior_binding=read(prev/'binding.json')
    require(order in (40,42,48) and original['modes']==order==h['order']==sm['modes'] and
            g==original['metric']==h['metric']==sm['annular_metric']==prior_binding['annulus_geometry']
            and sha(gg)==sha(old_geom)==new_pair['geometry_sha256'] and sha(field)==new_pair['field_sha256']==sm['angular_source_field']
            and sha(anchor)==prior_binding['annulus_sha256']==field_row['anchor_field_sha256']==prior_cut['field']
            and prior_cut['verified'] and prior_cut['saved_root']==sha(prev/'verified/verified-state.npz')
            and prior_cut['boundary_sha256']==sha(cut)==field_row['native_boundary_sha256']
            and prior_cut['J_shape']==[3*order+2,order] and field_row['native_model']=='full affine response at named nonlinear anchor'
            and sm['raw_sha256']==new_pair['raw_sha256'] and sm['quintic_sha256']==new_pair['physical_sha256']
            and sha(ring/'history.json')==new_pair['history_sha256'],'Changed field, controls, previous genuine native endpoint or true shoulder')
    with np.load(field) as z,np.load(anchor) as az,np.load(cut) as cc:
        H=z['Hphysical'];U=z['y'][:order,0].copy()
        require(list(map(float.hex,map(float,H)))==field_row['target_height_hex']==new_pair['target_height_hex']
                and bits(H)==bits(sm['imposed_height']) and bits(cc['U'])==bits(az['y'][:order,0])==bits(prior_binding['normalized_U'])
                and bits(z['coefficients'])==bits(az['coefficients']) and z['x'][0]==az['x'][0] and z['x'][-1]==az['x'][-1],
                'Height, native anchor coordinates, radial cutoff or whole metric changed')
        same=bits(cc['U'])==bits(U)
    pp=read(prev/'status.json')
    require(pp['root_verified'] and pp['physical_metric']==g and pp['modes']==order and pp['annulus']==sha(anchor)
            and pp['original_output']==a.expected_prior_output==sha(prev/'original-wire/final.output')
            and pp['original_input']==sha(prev/'original-wire/final.input'),'Different published prior native')
    prior_outer_sha=None;failed_gate=None
    if pp['new_outer_dn_verified']:
        prior_outer=prev/'outer/outer-dn.npz';op=read(prior_outer.with_suffix('.json'))
        require(op['verified_nonlinear_deep'] and op['source_field']==sha(anchor) and op['endpoint_source']==sha(cut)
                and op['packet']==sha(prior_outer)==pp['outer_packet'],'Prior genuine endpoint packet required')
        prior_outer_sha=sha(prior_outer)
    else:
        failed_gate=home/'reentry.json';fg=read(failed_gate)
        require(h['status'].startswith('same-height corrected field') and h['reentry']==fg and fg['passed'] is False
                and fg['field']==sha(anchor) and fg['binding']==sha(prev/'binding.json') and fg['native_state']==prior_cut['saved_root']
                and fg['native_FJ']==pp['original_output'] and fg['native_input']==pp['original_input'] and fg['real_cut']==sha(cut)
                and fg['native_return']==sha(cut.with_name('return.json')) and fg['root_blocks']==pp['fresh_blocks']
                and list(map(float.hex,map(float,H)))==original['target_height_hex'] and h['inner_U_bits_changed']==(not same)
                and field_row['original_node_mid_boundary_residual']<3e-9,
                'A missing previous outer derivative only permits recovery at a verified same-H corrected ring')
    start=dict(handoff=sha(home/'handoff.json'),metric=g,modes=order,field=sha(field),geometry=sha(gg),
               history=sha(ring/'history.json'),shoulder=sm['raw_sha256'],physical=sm['quintic_sha256'],
               ancestor_field=sha(anchor),ancestor_cut=sha(cut),ancestor_outer=prior_outer_sha,ancestor_failed_reentry=sha(failed_gate) if failed_gate else None,
               ancestor_root=prior_cut['saved_root'],ancestor_FJ=a.expected_prior_output,ancestor_binding=sha(prev/'binding.json'),same_input_U=same,
               original_germ_field=sha(a.original_field),original_reference_binding=sha(a.reference_binding),
               port=sha(a.port),prefixes=[sha(pp) for pp in a.prefix],warm_source=sha(a.warm_script))
    inp=out/'request.json'
    if inp.exists():require(read(inp)==start,'Different signed work at this generation')
    else:write(inp,start)
    # Materialise the actual physical factory at this U; this performs no F/J evaluation.
    native=scratch/'actual-native-work'
    export=['--work',native,'--chord',a.chord,'--factory',a.factory,'--template',a.template,
            '--annulus',field,'--history',ring/'history.json','--geometry',gg,'--angular-port',a.port,'--angular-modes',order,
            '--angular-reference-binding',a.reference_binding,'--angular-field-angles',field_row['angles'],
            '--angular-anchor-field',anchor,'--angular-anchor-boundary',cut,'--angular-germ-reference-field',a.original_field,
            '--workers',a.workers,'--export-input-only']
    for pp in a.prefix:export.extend(['--angular-prefix-port',pp])
    if not (native/'initial-export.json').exists():
        require(execute(TAIL/'q151_native_dn.py',export)==0,'Original new native export failed')
    new_b=read(native/'binding.json')
    require(new_b['annulus_sha256']==sha(field) and new_b['annulus_geometry']==g and bits(new_b['normalized_U'])==bits(U)
            and new_b['angular_validation']['annular_anchor_field_sha256']==sha(anchor)
            and new_b['angular_validation']['annular_endpoint_sha256']==sha(cut),'Different exported physical input')
    for f in ('binding.json','runtime.json','ready.json','initial-export.json'):copy_bound(native/f,out/f)
    copy_bound(native/'native/native-manifest.json',out/'native-manifest.json')
    state=out/'verified';archive=out/'original-wire';archive.mkdir(exist_ok=True)
    final=out/'warm-final-wire';final.mkdir(exist_ok=True)
    def verified():
        files=(state/'verified-state.npz',state/'node-tangents.npz',state/'history.json',
               archive/'final.input',archive/'final.output')
        if not all(f.is_file() for f in files):return False
        hist=read(files[2])[-1];rname=archive/'final.parallel.json';same_proof=out/'equal-U-original-replay.json'
        require(hist['fresh_jacobian'] and max(hist['blocks'].values())<1e-9 and min(hist['A'],hist['D'])>0
                and hist['output_sha256']==sha(files[4]),'Different original F/J')
        if rname.is_file():
            par=read(rname)
            require(par['success'] and par['with_jacobian'] and par['all_original_stage_payloads_verified']
                    and par['original_input']['sha256']==sha(files[3]) and par['complete_output']['sha256']==sha(files[4]),
                    'Incomplete current original parallel-stage return')
        else:
            require(same and same_proof.is_file(),'Missing initial provenance for full F/J')
            proof=read(same_proof)
            require(proof['previous_binding']==sha(prev/'binding.json') and proof['new_binding']==sha(native/'binding.json')
                    and proof['original_input']==sha(files[3]) and proof['original_output']==sha(files[4])
                    and proof['full_tangent']==sha(files[1]),'Inconsistent authenticated equal-U replay')
        with files[3].open('rb') as f:token=f.read(108)[44:108].decode('ascii')
        with np.load(files[0]) as st,np.load(files[1]) as tang:
            require(st['states'].shape==(1153,2*order) and tang['state_tangent'].shape==(1153,2*order,order)
                    and tang['input_fingerprint'].item()==token==hist['input_fingerprint']
                    and np.array_equal(tang['state_tangent'][0,order:],st['graph']),'Incomplete native all-node response')
        return True
    def transfer():
        for src,target in [('004.input','final.input'),('004.output','final.output'),('004.output.parallel.json','final.parallel.json')]:
            f=final/src
            if f.exists() and not (archive/target).exists():os.replace(f,archive/target)
    if (final/'004.output.parallel.json').is_file() and not (state/'node-tangents.npz').is_file():
        # Recover an already completed expensive all-stage F/J without running any original stage again.
        sys.path.insert(0,str(TAIL))
        from q151_bound_native import bound_batch
        from q151_affine_deep_warm import wire_signature
        prior_stage=read(final/'004.output.parallel.json')
        require(prior_stage['success'] and prior_stage['all_original_stage_payloads_verified'] and
                prior_stage['complete_output']['sha256']==sha(final/'004.output') and
                prior_stage['original_input']['sha256']==sha(final/'004.input'),'Interrupted final wire is not complete')
        batch=bound_batch(native,state,scratch)
        exact=None
        for f in sorted(state.glob('accepted-*.npz'),reverse=True):
            if not f.with_suffix('.json').is_file():continue
            meta=read(f.with_suffix('.json'))
            if meta.get('new_binding')!=sha(native/'binding.json') or meta.get('state')!=sha(f):continue
            with np.load(f) as af:
                if wire_signature(batch,af['states'])[0]==prior_stage['original_input']['sha256']:
                    exact=f;break
        require(exact is not None,'Completed F/J lacks its matching accepted all-node state')
        require(execute(TAIL/'q151_bound_native.py',['--work',native,'--root',state,'--state',exact,'--wire',final,
                    '--blocks',scratch/'already-complete-stages','--expected-input-sha',prior_stage['original_input']['sha256']])==0,
                'The original saved F/J failed all-node root recovery')
    if (state/'verified-state.npz').is_file() and (state/'node-tangents.npz').is_file() and (final/'004.output.parallel.json').is_file():transfer()
    if same and not verified():
        # The nonlinear mathematical input is identical. Rebind every static
        # stage byte, evaluate every original stored row, and replay the full
        # all-node tangent with the new independently exported factory.
        sys.path.insert(0,str(TAIL))
        from q151_bound_native import bound_batch
        from q151_affine_deep_warm import first_binding, wire_signature, prior_tangent
        old=prev/'verified';oldwire=prev/'original-wire'
        cfg=read(native/'binding.json')
        for key in ('h','physical_ri','physical_w','actual_graph','angular_modes','template','graph','computational_H'):
            require(cfg[key]==prior_binding[key],'Equal-U input changes '+key)
        b=bound_batch(native,out,scratch);first_binding(native,b)
        with np.load(old/'verified-state.npz') as f,np.load(old/'node-tangents.npz') as tr:
            Y=f['states'];T=tr['state_tangent']
            original_input,token=wire_signature(b,Y)
            last=read(old/'history.json')[-1];prior_output=sha(oldwire/'final.output')
            require(original_input==sha(oldwire/'final.input') and token==last['input_fingerprint']==tr['input_fingerprint'].item()
                    and last['fresh_jacobian'] and last['output_sha256']==prior_output,
                    'New physical coordinates do not reproduce the original final wire byte-for-byte')
            b.first_output=oldwire/'final.output'
            b.record=dict(payload_token=token,input={'sha256':original_input},output={'sha256':prior_output})
            value=b.run(Y,True,True)
            require(value['blocks']==last['blocks'] and min(value['A'],value['D'])>0
                    and np.array_equal(T[0,order:],f['graph']),'Original nonlinear rows or graph differ')
            back=prior_tangent(b,value['J'],T)
        state.mkdir(exist_ok=True)
        for name in ('verified-state.npz','node-tangents.npz','history.json'):copy_bound(old/name,state/name)
        copy_bound(oldwire/'final.input',archive/'final.input');copy_bound(oldwire/'final.output',archive/'final.output')
        if (oldwire/'final.parallel.json').is_file():copy_bound(oldwire/'final.parallel.json',archive/'final.parallel.json')
        write(out/'equal-U-original-replay.json',dict(previous_binding=sha(prev/'binding.json'),new_binding=sha(native/'binding.json'),
              original_input=original_input,original_output=prior_output,full_tangent=sha(state/'node-tangents.npz'),
              recomputed_original_blocks=value['blocks'],all_node_tangent_backward=back))
        require(verified(),'Identical physical native did not rebind')
    if not verified():
        # Preserve the expensive final wire even if the later jet or outer job hits its wall clock.
        trial_count=0
        while (scratch/('working-wire-'+str(trial_count))).exists() or (out/('previous-warm-%03d'%trial_count)).exists():
            trial_count+=1
        wire=scratch/('working-wire-'+str(trial_count));wire.mkdir()
        if not (wire/'final').exists():(wire/'final').symlink_to(final,target_is_directory=True)
        resume=[]
        if state.exists():
            candidates=[q for q in sorted(state.glob('accepted-*.npz')) if q.with_suffix('.json').is_file()
                        and read(q.with_suffix('.json')).get('new_binding')==sha(native/'binding.json')
                        and read(q.with_suffix('.json')).get('state')==sha(q)]
            prevstate=out/('previous-warm-%03d'%trial_count);state.rename(prevstate)
            if candidates:resume=['--resume-state',prevstate/candidates[-1].name]
        cmd=['--work',native,'--prior-work',prev,'--prior-root',prev/'verified','--prior-output',prev/'original-wire/final.output',
             '--prior-boundary',cut,'--prior-angular-status',prev/'status.json','--expected-angular-output',a.expected_prior_output,'--out',state,'--wire',wire,'--workers',a.workers,'--span',a.span,*resume]
        if failed_gate is not None:cmd.extend(['--prior-verified-cut-only',failed_gate])
        require(execute(a.warm_script,cmd)==0,'New native continuation returned no complete F/J')
        transfer()
        require(verified(),'New original F/J or all-mode response missing from the portable return')
    jr=out/'jets/return.json';jet=out/'jets/boundary.npz'
    if not jr.exists():
        require(execute(TAIL/'q151_binary_jets.py',['--work',native,'--root',state,'--out',out/'jets','--audit-block',24])==0,'Full trajectory and physical cut pending')
    j=read(jr)
    require(j['verified'] and j['saved_root']==sha(state/'verified-state.npz') and j['field']==sha(field)
            and j['metric']==g and j['J_shape']==[3*order+2,order] and j['boundary_sha256']==sha(jet),'New cap cut identity failed')
    status=dict(new_native_required=True,root_verified=True,physical_metric=g,modes=order,annulus=sha(field),new_outer_dn_verified=False,
                fresh_blocks=j['root_blocks'],actual_native_boundary=sha(jet),original_input=sha(archive/'final.input'),
                original_output=sha(archive/'final.output'),saved_root=j['saved_root'],actual_inner_min_A=j['min_A'],actual_inner_min_D=j['min_D'])
    write(out/'status.json',status)
    dest=out/'outer'
    if not (dest/'outer-dn.json').exists():
        ret=execute(TAIL/'q151_outer_implicit_dn.py',['--field',field,'--history',ring/'history.json','--geometry',gg,'--boundary',jet,
            '--affine-native-binding',native/'binding.json','--angles',field_row['angles'],'--node-nullspace','--dn-batch',8,'--out',dest])
        if ret:
            status.update(outer_exit=ret,follow='Re-evaluate the same fixed H annulus at the fresh cut; the original native is preserved.')
            write(out/'status.json',status);return
    rr=read(dest/'outer-dn.json')
    require(rr['verified_nonlinear_deep'] and rr['packet']==sha(dest/'outer-dn.npz') and rr['endpoint_source']==sha(jet)
            and rr['source_field']==sha(field) and rr['J_shape']==[3*order+2,order] and rr['relative_backward_error']<1e-11,'Unbound new full exterior variation')
    status.update(new_outer_dn_verified=True,outer_packet=rr['packet'],outer_row_residual=rr['root_original_determinant_max'],outer_backward=rr['relative_backward_error'])
    write(out/'status.json',status);print('NEW_HIGH_NATIVE',json.dumps(status),flush=True)

if __name__=='__main__':main()
