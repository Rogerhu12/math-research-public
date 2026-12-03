"""Receive the H040/K25 paths and the original 30-degree/K21 fold. No shell evaluation is performed."""
import argparse
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import free_paths_H150_K25_dual_reception_4f20805d as dual

audit=dual.audit
reception=dual.reception
BASE=dual.BASE
REPO='Rogerhu12/math-research-public'


def source_objects(cfg,subdirectory):
    """Read immutable tree entries. Never request an original large file from the contents API."""
    directory=BASE/cfg['receipt_path']
    directory=directory.parent/subdirectory
    git_root=Path(subprocess.check_output(['git','-C',str(BASE),'rev-parse','--show-toplevel'],text=True).strip())
    rel=directory.relative_to(git_root).as_posix()
    pub=cfg['publication']
    cp=subprocess.run(['git','-C',str(git_root),'ls-tree','-z',pub+':'+rel],capture_output=True)
    if cp.returncode==0:
        result={}
        for f in cp.stdout.split(b'\0'):
            if f:
                prefix,name=f.split(b'\t',1)
                mode,kind,blob=prefix.split()
                if kind==b'blob':
                    result[name.decode()]=blob.decode()
        return result
    endpoint=f'repos/{REPO}/contents/{rel}?ref={pub}'
    # Both requested paths are directories with at most nine immediate output files.
    listing=subprocess.check_output(['gh','api',endpoint])
    entries=json.loads(listing)
    audit.require(isinstance(entries,list) and len(entries)<=32,'Expected only immutable directory metadata')
    return {x['name']:x['sha'] for x in entries if x['type']=='file'}


def original_manifest(cfg):
    path=BASE/cfg['receipt_path']
    raw=path.read_bytes()
    blob=source_objects(cfg,'')['run.json']
    audit.require(reception.blob(raw)==blob,'Current receipt differs from its immutable publication')
    m=json.loads(raw)
    audit.require(str(m['run_id'])==cfg['run'] and m['case']==cfg['case'] and
                  m['source_sha']==cfg['revision'] and m['solver_step']=='success','Wrong original production run')
    return raw,blob,m


def h040(cfg,plan,tmp,out):
    raw,blob,run=original_manifest(cfg)
    objects=source_objects(cfg,'output')
    nontop={n:r for n,r in run['outputs'].items() if not n.startswith('states/')}
    audit.require(set(nontop)==set(objects) and len(objects)==9,'Wrong immutable original output members')
    small=cfg['producer_status_sha256']
    audit.require(nontop['free_paths_run.json']['sha256']==small,'Unexpected small original path roster')
    cfg=dict(cfg,receipt_bytes=len(raw),receipt_git_blob=blob,
        output_members={n:dict(bytes=v['bytes'],git_blob_sha=objects[n],text_sha256=v['sha256']) for n,v in nontop.items()})
    arc=reception.archive_file(cfg,None,tmp)
    stage=tmp/'h040_stage'
    rh,m,checked,diag,curves,ring,space=dual.verified(cfg,plan,arc,stage)
    out.mkdir(parents=True,exist_ok=True)
    summary=out/'free_shell_H150_h040_K25_summary_4f20805d.json'
    subprocess.run(['node',str(BASE/'scripts/amplitude_case_summary_4f20805d.mjs'),str(stage/'run.json'),
        str(BASE/plan['reference']),str(summary),str(stage/'native.csv'),str(cfg['artifact_id']),cfg['artifact_sha256']],check=True)
    q=json.loads(summary.read_bytes())
    audit.require(q['case']==cfg['case'] and q['grid']==plan['grid'] and len(q['profiles'])==5 and
                  q['phase_cycle']['counts']==[73,73] and q['n_coeff']==space['n_coeff'],'Original curves summary differs')
    for k,c in checked.items():
        fine=q['independent_gates'][k]
        audit.require([fine[t] for t in ('count','native_stationary','fine_stationary','global_2pct','regional_2pct',
            'all_three_independent')]==[dual.COUNTS[k],*[c['counts'][j] for j in ('native_stationary','fine_stationary',
            'producer_global','producer_regional','producer_all_three')]],'Independent gate count differs')
    curves_file=out/'free_shell_H150_h040_K25_curves_4f20805d.csv'
    gates_file=out/'free_shell_H150_h040_K25_gates_4f20805d.csv'
    dual.write_csv(curves_file,curves)
    dual.write_csv(gates_file,diag)
    result=dict(schema='q151-H150-h040-K25-original-archive-reception-v1',actual_artifact=cfg['artifact_id'],
        archive_zip_sha256=cfg['artifact_sha256'],publication=cfg['publication'],source_sha=cfg['revision'],
        receipt_git_blob=blob,original_run_sha256=rh,source_member_sha256={n:v['sha256'] for n,v in nontop.items()},
        verified_members=len(m['outputs']),verified_npz=396,verified_npy_payloads=1188,verified_parent_links=396,
        verified_chains=11,original_registered_space=space,material_ring_replay=ring,paths=checked,
        thirty_degree_zero_minus_well_J=dual.zero_minus_well(checked),
        output_sha256={f.name:reception.digest(f) for f in (summary,curves_file,gates_file)},
        new_equilibria=0,new_field_integrations=0,physical_case_converged=False)
    f=out/'free_shell_H150_h040_K25_archive_audit_4f20805d.json'
    reception.write(f,result)
    return f


def receive_fold(cfg,tmp,out):
    raw,blob,run=original_manifest(cfg)
    arc=reception.archive_file(cfg,None,tmp)
    audit.require(arc.stat().st_size==cfg['artifact_bytes'] and reception.digest(arc)==cfg['artifact_sha256'],
                  'Original fold ZIP bytes or hash differ')
    obj=source_objects(cfg,'output')
    actual=run['outputs']
    verified={}
    serials=set()
    out.mkdir(parents=True,exist_ok=True)
    with ZipFile(arc) as z:
        names=z.namelist()
        audit.require(len(set(names))==len(names) and set(names)==set(actual),'Original fold member set differs')
        fraw=z.read('fold.json')
        doc=json.loads(fraw)
        audit.require(audit.sha(fraw)==cfg['fold_sha256']==actual['fold.json']['sha256'] and
            reception.blob(fraw)==obj['fold.json'] and doc['source_revision']==cfg['revision'] and
            str(doc['run_id'])==cfg['run'] and doc['grid']==[48,128,21,5] and doc['angle_deg']==30 and
            doc['bracket_verified'] and len(doc['side_checks'])==2,'Different published fold or bracket')
        fold=doc['fold']
        sides=doc['side_checks']
        unique=sorted(sides[0]['stationary_roots'],key=lambda r:r['C_over_C0'])
        audit.require(len(unique)==2 and not sides[1]['stationary_roots'] and
            sides[0]['min_reaction_N']<0<sides[1]['min_reaction_N'] and
            unique[0]['state']['radial_stiffness_N_per_mm']<0<unique[1]['state']['radial_stiffness_N_per_mm'] and
            all(t['state']['hessian_min']>1e-7 for t in unique) and fold['state']['hessian_min']>1e-7,
            'Native radial or section signatures do not match the reported bracket')
        def key(h,c,tangent):
            return round(h,12),round(c,12),tangent
        labels={key(fold['h_mm'],fold['C_over_C0'],True):('center',fold['state'])}
        for label,pt in zip(('lower_saddle','lower_minimum'),unique):
            labels[key(sides[0]['h_mm'],pt['C_over_C0'],True)]=(label,pt['state'])
        for label,part in zip(('lower_minimum_reaction','upper_minimum_reaction'),sides):
            labels[key(part['h_mm'],part['min_reaction_C_over_C0'],False)]=(label,part['min_reaction_N'])
        count=payloads=0
        signature=hashlib.sha256(json.dumps([doc['parameters'],doc['script_sha256'],doc['input_sha256']],
                                            sort_keys=True).encode()).hexdigest()[:20]
        for n in names:
            if n=='fold.json':
                continue
            buf=z.read(n)
            audit.require(len(buf)==actual[n]['bytes'] and audit.sha(buf)==actual[n]['sha256'],'Fold state bytes differ')
            with np.load(io.BytesIO(buf),allow_pickle=False) as a:
                k=tuple(json.loads(str(a['key'])))
                st=json.loads(str(a['record']))
                x=a['x']
                serial=int(a['order'])
                observed={v+'.npy':hashlib.sha256(np.ascontiguousarray(a[v]).tobytes()).hexdigest() for v in a.files}
                audit.require(observed==actual[n]['npy_raw_payload_sha256'] and set(a.files)=={'key','x','record','order'}
                    and x.shape==(708,) and np.isfinite(x).all() and st['stationary'] and serial not in serials,
                    'Different original state payload, serialization or stationarity')
                ident=hashlib.sha256(json.dumps(k).encode()).hexdigest()[:24]
                audit.require(n==f'states/{signature}/{ident}.npz','Original fold checkpoint signature differs')
                if k in labels:
                    lab,docval=labels[k]
                    if isinstance(docval,dict):
                        audit.require(st==docval,'Archived field and signed tangent record differ')
                    else:
                        audit.require(abs(st['amplitude_reaction_N']-docval)<=1e-12,'Reaction minimum record differs')
                    verified[lab]=dict(member=n,order=serial,h_mm=k[0],C_over_C0=k[1],tangent=k[2],
                        npz_sha256=actual[n]['sha256'],x_sha256=observed['x.npy'],g_inf=st['projected_gradient'],
                        C_mm=st['C_mm'],S_mm=st['S_mm'],radial_reaction_N=st['amplitude_reaction_N'],
                        radial_stiffness_N_per_mm=st.get('radial_stiffness_N_per_mm'),
                        fixed_section_lambda_min=st.get('hessian_min'),energy_J=st['total_J'])
                serials.add(serial)
                payloads+=len(a.files)
                count+=1
    audit.require(count==doc['local_section_samples'] and serials==set(range(1,count+1)) and len(verified)==5,
                  'Incomplete numerical sample sequence or missing true center / side fields')
    receipt=dict(schema='q151-alpha30-K21-original-fold-archive-reception-v1',original_run=cfg['run'],
        job_id=cfg['job_id'],archive_id=cfg['artifact_id'],archive_sha256=cfg['artifact_sha256'],publication=cfg['publication'],
        original_run_sha256=audit.sha(raw),original_run_git_blob=blob,original_fold_json_sha256=audit.sha(fraw),
        native_grid=doc['grid'],native_C0_mm=doc['C0_mm'],original_h_mm=fold['h_mm'],C_over_C0=fold['C_over_C0'],
        physical_source_sha=doc['source_revision'],original_operators=doc['script_sha256'],original_inputs=doc['input_sha256'],
        checked_samples=count,verified_npy_payloads=payloads,original_serial_sequence_contiguous=True,
        selected_actual_fields=verified,two_original_sides=doc['side_checks'],source_rule_checked=False,
        adjacent_space_convergence=False,global_exclusion_verified=False,new_equilibria=0,new_field_integrations=0)
    path=out/'fold_a30_K21_native_archive_received_4f20805d.json'
    reception.write(path,receipt)
    return path


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--plan',type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    a=p.parse_args()
    if not a.plan.is_absolute():
        a.plan=BASE/a.plan
    audit.require(reception.digest(a.plan)==a.plan_sha,'Different reception plan')
    plan=json.loads(a.plan.read_bytes())
    audit.require(reception.digest(BASE/plan['reference'])==plan['reference_sha256'] and
        all(reception.digest(BASE/k)==v for k,v in plan['reducers'].items()),'Reference or archive reducers changed')
    a.out.mkdir(parents=True,exist_ok=True)
    results={}
    with tempfile.TemporaryDirectory() as scratch:
        for label,func in (('h040',h040),('fold_a30',receive_fold)):
            try:
                cfg=plan[label]
                work=Path(scratch)/label
                work.mkdir()
                out=a.out/label
                file=func(cfg,plan,work,out) if label=='h040' else func(cfg,work,out)
                results[label]=dict(status='verified',file=str(file.relative_to(a.out)),sha256=reception.digest(file))
            except Exception as exc:
                results[label]=dict(status='failed',error=type(exc).__name__,message=str(exc))
            reception.write(a.out/'original_archive_reception.json',dict(cases=results,new_equilibria=0,new_field_integrations=0))
    if any(r['status']!='verified' for r in results.values()):
        raise SystemExit(1)


if __name__=='__main__':
    main()
