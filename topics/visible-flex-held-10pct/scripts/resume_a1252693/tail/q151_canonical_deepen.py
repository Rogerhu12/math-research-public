"""Resume a same-field, fixed-U core-depth comparison and its two canonical collars."""
import argparse
import json
from pathlib import Path
import numpy as np
from q151_canonical_collar import build,read,run,write,same_words
from q151_annulus import digest


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('native8','root8','boundary8','collar8','field','geometry','history','port8','port10','chord','factory','template','out'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--prefix10',type=Path,action='append',required=True)
    p.add_argument('--angles',type=int,default=264);p.add_argument('--workers',type=int,default=3)
    p.add_argument('--span',type=int,default=18);p.add_argument('--audit-block',type=int,default=48)
    a=p.parse_args();out=a.out.resolve();out.mkdir(parents=True,exist_ok=True)
    assert 1<=a.workers<=32 and a.span>0 and a.audit_block>0
    prev=read(a.collar8/'return.json');old=read(a.native8/'binding.json')
    meta=read(a.port10);m=meta['modes'];assert m in (32,40,42,44,48) and meta['depth']==10 and meta['stages']==1440
    assert prev['stages']==1152 and prev['depth']==8 and prev['modes']==m and prev['metric']==old['annulus_geometry']
    assert prev['field']==digest(a.field)==old['annulus_sha256'] and prev['source_state']==digest(a.root8/'verified-state.npz')
    assert prev['cut_boundary']==digest(a.boundary8) and prev['native_binding']==digest(a.native8/'binding.json')
    assert prev['developed']==digest(a.collar8/'developed.json') and prev['circle_provenance']==digest(a.collar8/'terminal/circle-source.json')
    signature=dict(field=digest(a.field),metric=prev['metric'],shorter_root=prev['source_state'],shorter_port=digest(a.port8),
                   longer_port=digest(a.port10),prefixes=[digest(q) for q in a.prefix10],shorter_collar=digest(a.collar8/'return.json'),
                   history=digest(a.history),full_geometry=digest(a.geometry),angles=a.angles)
    marker=out/'input.json'
    if marker.exists():assert read(marker)==signature
    else:write(marker,signature)
    # Preserve any interrupted original export. A fresh export never overwrites prior physics.
    dirs=sorted(out.glob('native10-*'))
    done=[w for w in dirs if (w/'initial-export.json').exists()]
    if done:w=done[-1]
    else:
        w=out/f'native10-{len(dirs):03d}'
        args=['--work',w,'--chord',a.chord,'--factory',a.factory,'--template',a.template,
              '--annulus',a.field,'--history',a.history,'--geometry',a.geometry,'--angular-modes',m,
              '--physical-depth',10,'--angular-port',a.port10,'--angular-reference-binding',a.native8/'binding.json',
              '--angular-field-port',a.port8,'--angular-field-angles',a.angles,'--depth-reference-port',a.port8,
              '--depth-reference-field',a.field,'--fixed-u-depth-boundary',a.boundary8,
              '--fixed-u-depth-root',a.root8/'verified-state.npz','--workers',a.workers,'--export-input-only']
        for q in a.prefix10:args+=['--angular-prefix-port',q]
        run('q151_native_dn.py',*args)
    bind=read(w/'binding.json');info=bind['angular_validation']
    assert info['schema']=='q151-same-annular-field-fixed-u-core-depth-v1' and info['shorter_depth_full_root']==prev['source_state']
    for k in ('h','physical_ri','physical_w','annulus_geometry','annulus_sha256','template'):
        assert old[k]==bind[k]
    for k in ('normalized_U','computational_H','height_physical'):assert same_words(old[k],bind[k])
    start=read(w/'initial-export.json');first=w/'native-fields/0001-jac-input.bin'
    assert start['authenticated_original_first_input']==digest(first) and start['physical_depth']==10
    wire=out/'first-wire';wire.mkdir(exist_ok=True);first_output=wire/'first.output'
    if not first_output.with_suffix('.output.parallel.json').exists():
        run('q151_resume_batch.py','--work',w,'--input',first,'--output',first_output,'--blocks',out/'first-original-blocks','--workers',a.workers,'--span',a.span)
    roots=sorted(out.glob('root10-*'));solved=[r for r in roots if (r/'verified-state.npz').exists()]
    if solved:b=solved[-1];fresh=out/('wires-'+b.name)
    else:
        b=out/f'root10-{len(roots):03d}';fresh=out/('wires-'+b.name)
        run('q151_binary_shooting.py','--work',w,'--out',b,'--wire-dir',fresh,'--first-output',first_output,'--graph-qr','--all-tangents')
    state=b/'verified-state.npz';last=read(b/'history.json')[-1]
    assert last['fresh_jacobian'] and last['norm']==max(last['blocks'].values())<1e-9 and min(last['A'],last['D'])>0
    jet=out/'jets10'
    if not (jet/'return.json').exists():
        run('q151_binary_jets.py','--work',w,'--root',b,'--out',jet,'--audit-block',a.audit_block)
    jr=read(jet/'return.json');assert jr['verified'] and jr['saved_root']==digest(state) and jr['field']==prev['field'] and 'audit' in jr
    cut=out/'independent-cut10'
    if not (cut/'return.json').exists():run('q151_bound_cut.py','--work',w,'--root',b,'--jets',jet,'--out',cut)
    # A root already accepted at the initial native evaluation has no later wire directory pair.
    if last['input_fingerprint']==start['token']:
        assert last['output_sha256']==digest(first_output)
        final_wires=wire
        link=wire/'first.input'
        if not link.exists():link.symlink_to(first.resolve())
    else:final_wires=fresh
    collar=out/'canonical10';second=build(w,b,cut/'boundary.npz',a.field,collar,wires=final_wires)
    run('q151_compare_depth.py','--old-work',a.native8,'--new-work',w,'--old-patch',a.collar8/'terminal',
        '--new-patch',collar/'terminal','--out',out/'shared-circles.json')
    assert prev['fixed_cuff']==second['fixed_cuff']
    with np.load(a.boundary8) as d8,np.load(cut/'boundary.npz') as d10:
        assert same_words(d8['U'],d10['U']) and d8['source_field'].item()==d10['source_field'].item()==prev['field']
        change={k:float(np.max(abs(d10[k]-d8[k]))) for k in ('P','J','physical_second')}
    report=dict(inputs=signature,core_root_8=prev['source_state'],core_root_10=second['source_state'],
                complete_core_residual_10=last['blocks'],actual_new_target_U=True,identical_material_cut_and_annular_field=True,
                fixed_cuff=prev['fixed_cuff'],native_10=w.name,root_10=b.name,wire_10=final_wires.name,
                physical_sampling_audit=jr['audit'],native_cut_change=change,
                terminal_metric_bounds=[prev['collar_metric'],second['collar_metric']],
                terminal_metric_bound_decreased=second['collar_metric']<prev['collar_metric'],
                terminal_hessian_bounds=[prev['collar_hessian'],second['collar_hessian']],
                terminal_K_bounds=[prev['collar_K'],second['collar_K']],shared_circle_packet=digest(out/'shared-circles.json'),
                scope='Both accepted original finite nonlinear cores and their local developed collars at one actual material input. No exterior annular solve at the new depth or global limit is asserted.')
    write(out/'return.json',report);print(json.dumps(report),flush=True)


if __name__=='__main__':main()
