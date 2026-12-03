"""Receive newly returned D150 K25 and original 30/45-degree fold archives without field evaluation."""
import argparse
import gzip
import hashlib
import io
import json
import math
from pathlib import Path
import subprocess
import tempfile
from zipfile import ZipFile

import numpy as np
import returned_H040_K25_and_A30_K21_4f20805d as earlier

dual=earlier.dual
BASE=earlier.BASE
audit=earlier.audit
reception=earlier.reception
original_manifest=earlier.original_manifest
source_objects=earlier.source_objects
ANGLES=dual.ANGLES
COUNTS=dual.COUNTS
METRICS=dual.METRICS


def ring_curves(native, reader, scale,expected,compact,kind):
    c0=native["C0_mm"]
    extrema={"saved_vs_native_ring_max_mm":0., "q0_vs_native_ring_max_mm":0.}
    audit.require(abs(c0-expected)<1e-8 and native["scale"]==scale and native["stationarity_gate"]==2e-5,
                  "Returned D150 material ring, size or stationarity gate changed")
    states=native["states"]
    if kind=="cycle":
        wanted=[("forward",i*2.5) for i in range(73)]+[("return",i*2.5) for i in range(72,-1,-1)]
        audit.require([(s["branch"],s["degree"]) for s in states]==wanted,"Incomplete 2.5 degree phase histories")
    else:
        for deg in ANGLES:
            for branch in ("from-full","from-revolution"):
                seq=[s for s in states if s["degree"]==deg and s["branch"]==branch]
                audit.require([s["index"] for s in seq]==list(range(25)),"Missing fixed-amplitude history")
                for i,s in enumerate(seq):
                    wanted=(24-i if branch=="from-full" else i)/24
                    audit.require(abs(s["C_over_C0"]-wanted)<=1e-8 and abs(s["target_mm"]-c0*wanted)<=1e-8,
                                  "Mismatched signed material control")
    for i,(s,r) in enumerate(zip(states,reader["records"],strict=True)):
        strict_measures=[audit.measures(r[key]) for key in ("coarse","fine")]
        audit.require(all(set(m)==METRICS and all(math.isfinite(x) for x in m.values()) for m in strict_measures),
                      "Expected finite membrane, bending, total and six strain extrema")
        audit.require(all(math.isfinite(v) for v in (s["projected_gradient"],r["projected_gradient_fine"]["projected_inf"])),
                      "Nonfinite native or readback projected residual")
        for label in ("controls_coarse","controls_fine"):
            ctl=r[label]
            saved=np.asarray(ctl["saved_ring_C_S_mm"])
            true=np.asarray(ctl["native_ring_C_S_mm"])
            q0=np.asarray(ctl["q0_C_S_mm"])
            audit.require(all(v.shape==(2,) and np.isfinite(v).all() for v in (saved,true,q0)) and
                          np.max(abs(saved-[s["C_mm"],s["S_mm"]]))<=1e-8,"Signed readback ring identity")
            difference=float(np.max(abs(saved-true)))
            audit.require(difference<=1e-8+1e-8*np.max(abs(saved)),"Native ring did not reproduce saved C,S")
            extrema["saved_vs_native_ring_max_mm"]=max(extrema["saved_vs_native_ring_max_mm"],difference)
            extrema["q0_vs_native_ring_max_mm"]=max(extrema["q0_vs_native_ring_max_mm"],float(np.max(abs(q0-true))))
        lo,hi=strict_measures
        compact.append(dict(kind=kind,ordinal=i,branch=s["branch"],degree=s["degree"],C_over_C0=s["C_over_C0"],
            native_membrane_J=s["membrane_J"],native_bending_J=s["bending_J"],
            fine_membrane_J=hi["membrane_J"],fine_bending_J=hi["bending_J"],native_mid_abs=s["mid_abs"],
            native_surface_abs=s["surface_abs"],native_reaction_N_or_torque_Nm=
                 s["amplitude_reaction_N"] if kind=="amplitude" else s["torque_Nm"],
            fine_projected_inf=r["projected_gradient_fine"]["projected_inf"]))
    return extrema


def paths_payload(cfg, plan, arc, staged):
    raw=(BASE/cfg["receipt_path"]).read_bytes()
    audit.require(len(raw)==cfg["receipt_bytes"] and reception.blob(raw)==cfg["receipt_git_blob"],"Official run object")
    run=json.loads(raw)
    audit.require(str(run["run_id"])==plan["run"] and run["case"]==cfg["case"] and
                  run["source_sha"]==plan["revision"] and run["solver_step"]=="success","Effective case or source")
    audit.require(arc.stat().st_size==cfg["artifact_bytes"] and reception.digest(arc)==cfg["artifact_sha256"],"Full ZIP digest")
    manifest=run["outputs"]
    nonstate=cfg["output_members"]
    audit.require(len(manifest)==405 and {n for n in manifest if not n.startswith("states/")}==set(nonstate)
                  and len(nonstate)==9,"Missing a numerical or state member")
    (staged/"output").mkdir(parents=True)
    (staged/"run.json").write_bytes(raw)
    expected=dict(size=cfg["size"],h_mm=cfg["h_mm"],nr=64,nt=128,K=25,M=5)
    checked, rows, curves, ring, contracts, mapped={},[],[],{},{},set()
    with ZipFile(arc) as z:
        names=z.namelist()
        audit.require(len(names)==len(set(names)) and set(names)==set(manifest),"ZIP member set")
        for name,meta in nonstate.items():
            audit.require(Path(name).name==name,"Unexpected top-level name")
            data=z.read(name)
            sha=audit.sha(data)
            audit.require(len(data)==meta["bytes"]==manifest[name]["bytes"] and sha==manifest[name]["sha256"] and
                          reception.blob(data)==meta["git_blob_sha"] and sha==meta.get("text_sha256",sha),
                          "Archive, manifest, repository member or earlier small text mismatch: "+name)
            (staged/"output"/name).write_bytes(data)
        producer=json.loads(z.read("free_paths_run.json"))
        audit.require(producer["source_revision"]==plan["revision"] and producer["status"]=="completed" and
                      producer["phase"]=="done" and len(producer["paths"])==2,"Incomplete producer")
        for entry in producer["paths"]:
            k,n=entry["kind"],entry["file"]
            audit.require(k in COUNTS and k not in checked and n in nonstate and entry["states"]==COUNTS[k],"Path roster")
            doc=json.loads(z.read(n))
            reader=json.loads(gzip.decompress(z.read(n[:-5]+"-readback.json.gz")))
            result,diag=audit.check_path(z,manifest,run,n,expected)
            audit.require(result["kind"]==k and result["checked_npz"]==COUNTS[k] and
                          result["checked_npy_payloads"]==3*COUNTS[k] and result["checked_parent_links"]==COUNTS[k]
                          and result["independent_chains"]==(10 if k=="amplitude" else 1) and
                          result["readback_grids"]=={"1":[64,128],"2":[128,256]},"Independent coverage or grids")
            prefix="states/"+n[:-5]+"-checkpoints/"+doc["checkpoint_signature"][:16]+"/"
            members={f for f in manifest if f.startswith(prefix)}
            audit.require(len(members)==COUNTS[k] and mapped.isdisjoint(members),"Shared or missing state objects")
            mapped.update(members)
            contracts[k]={key:doc[key] for key in ("size","h_mm","scale","nr","nt","K","M","n_coeff","raw_angles_deg","C0_mm")}
            ring[k]=ring_curves(doc,reader,cfg["scale"],cfg["own_native_C0_check_mm"],curves,k)
            checked[k]=result
            rows.extend(diag)
    audit.require(mapped==set(manifest)-set(nonstate) and contracts["amplitude"]==contracts["cycle"],
                  "Unaccounted coefficients or distinct native spaces within one case")
    return audit.sha(raw),run,checked,rows,curves,ring,contracts["amplitude"]


def receive_paths(cfg,plan,tmp,out):
    raw,blob,run=original_manifest(cfg)
    objects=source_objects(cfg,'output')
    nontop={n:r for n,r in run['outputs'].items() if not n.startswith('states/')}
    audit.require(set(nontop)==set(objects) and len(objects)==9,'Wrong immutable original output members')
    small=cfg['producer_status_sha256']
    audit.require(nontop['free_paths_run.json']['sha256']==small,'Unexpected small original path roster')
    cfg=dict(cfg,receipt_bytes=len(raw),receipt_git_blob=blob,
        output_members={n:dict(bytes=v['bytes'],git_blob_sha=objects[n],text_sha256=v['sha256']) for n,v in nontop.items()})
    arc=reception.archive_file(cfg,None,tmp)
    stage=tmp/'path_stage'
    rh,m,checked,diag,curves,ring,space=paths_payload(cfg,plan,arc,stage)
    out.mkdir(parents=True,exist_ok=True)
    summary=out/'free_shell_D150_h060_K25_summary_4f20805d.json'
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
    curves_file=out/'free_shell_D150_h060_K25_curves_4f20805d.csv'
    gates_file=out/'free_shell_D150_h060_K25_gates_4f20805d.csv'
    dual.write_csv(curves_file,curves)
    dual.write_csv(gates_file,diag)
    result=dict(schema='q151-D150-h060-K25-original-archive-reception-v1',actual_artifact=cfg['artifact_id'],
        archive_zip_sha256=cfg['artifact_sha256'],publication=cfg['publication'],source_sha=cfg['revision'],
        receipt_git_blob=blob,original_run_sha256=rh,source_member_sha256={n:v['sha256'] for n,v in nontop.items()},
        verified_members=len(m['outputs']),verified_npz=396,verified_npy_payloads=1188,verified_parent_links=396,
        verified_chains=11,original_registered_space=space,material_ring_replay=ring,paths=checked,
        thirty_degree_zero_minus_well_J=dual.zero_minus_well(checked),
        output_sha256={f.name:reception.digest(f) for f in (summary,curves_file,gates_file)},
        new_equilibria=0,new_field_integrations=0,physical_case_converged=False)
    f=out/'free_shell_D150_h060_K25_archive_audit_4f20805d.json'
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
            str(doc['run_id'])==cfg['run'] and doc['grid']==cfg['grid'] and doc['angle_deg']==cfg['degree'] and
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
                    and x.shape==(3*cfg['grid'][2]*(2*cfg['grid'][3]+1)+15,) and np.isfinite(x).all() and st['stationary'] and serial not in serials,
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
    audit.require(count==doc['local_section_samples']==cfg['samples'] and serials==set(range(1,count+1)) and len(verified)==5,
                  'Incomplete numerical sample sequence or missing true center / side fields')
    receipt=dict(schema='q151-selected-original-fold-archive-reception-v1',original_case=cfg['case'],angle_deg=cfg['degree'],original_run=cfg['run'],
        job_id=cfg['job_id'],archive_id=cfg['artifact_id'],archive_sha256=cfg['artifact_sha256'],publication=cfg['publication'],
        original_run_sha256=audit.sha(raw),original_run_git_blob=blob,original_fold_json_sha256=audit.sha(fraw),
        native_grid=doc['grid'],native_C0_mm=doc['C0_mm'],original_h_mm=fold['h_mm'],C_over_C0=fold['C_over_C0'],
        physical_source_sha=doc['source_revision'],original_operators=doc['script_sha256'],original_inputs=doc['input_sha256'],
        checked_samples=count,verified_npy_payloads=payloads,original_serial_sequence_contiguous=True,
        selected_actual_fields=verified,two_original_sides=doc['side_checks'],source_rule_checked=False,
        adjacent_space_convergence=False,global_exclusion_verified=False,new_equilibria=0,new_field_integrations=0)
    path=out/(cfg['case'].replace('-','_')+'_native_archive_received_4f20805d.json')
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
    audit.require(reception.digest(a.plan)==a.plan_sha,'Different frozen return list')
    plan=json.loads(a.plan.read_bytes())
    audit.require(reception.digest(BASE/plan['reference'])==plan['reference_sha256'] and
                  all(reception.digest(BASE/k)==v for k,v in plan['reducers'].items()),'Reference or original reader changed')
    a.out.mkdir(parents=True,exist_ok=True)
    records={}
    with tempfile.TemporaryDirectory() as folder:
        for cfg in plan['cases']:
            tag=cfg['case']
            try:
                audit.require(tag not in records,'Repeated numerical return')
                work=Path(folder)/tag
                work.mkdir()
                if cfg['kind']=='paths':
                    audit.require(tag=='free-all-D150-h060-K25' and cfg['size']=='D150' and cfg['h_mm']==.6 and
                                  0<cfg['scale']<1,'Wrong signed size normalization')
                    out=receive_paths(cfg,plan,work,a.out/tag)
                else:
                    audit.require(cfg['kind']=='fold' and tag==f"fold-a{cfg['degree']}-K{cfg['grid'][2]}"
                        and cfg['grid'] in ([48,128,21,5],[64,128,25,5]),'Wrong original fold control or grid')
                    out=receive_fold(cfg,work,a.out/tag)
                records[tag]=dict(verified=True,receipt=str(out.relative_to(a.out)),sha256=reception.digest(out))
            except Exception as e:
                records[tag]=dict(verified=False,exception=type(e).__name__,reason=str(e))
            reception.write(a.out/'selected_new_returns.json',dict(cases=records,new_field_integrations=0,new_equilibria=0))
    if not all(row['verified'] for row in records.values()):
        raise SystemExit(1)


if __name__=='__main__':
    main()
