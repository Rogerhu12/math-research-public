"""Compare the original H010 K25 M5 and M7 fixed-amplitude histories at their 100 common controls."""
import argparse
import csv
import gzip
import json
import math
import tempfile
from pathlib import Path
from zipfile import ZipFile

import returned_H040_K25_and_A30_K21_4f20805d as src

require=src.audit.require
sha=src.audit.sha
BASE=src.BASE
PRIMARY=('membrane_J','bending_J','total_J','middle_abs','surface_abs')


def complete_m7(cfg,tmp):
    raw,blob,m=src.original_manifest(cfg)
    require(len(raw)==cfg['receipt_bytes'] and sha(raw)==cfg['receipt_sha256'],
            'Native M7 receipt differs from the signed return')
    objects=src.source_objects(cfg,'output')
    members=m['outputs']
    archive=src.reception.archive_file(cfg,None,tmp)
    require(archive.stat().st_size==cfg['artifact_bytes'] and src.reception.digest(archive)==cfg['artifact_sha256'],
            'Returned M7 ZIP differs')
    with ZipFile(archive) as z:
        names=z.namelist()
        top={n for n in names if not n.startswith('states/')}
        require(len(names)==len(set(names)) and set(names)==set(members) and top==set(objects) and len(top)==5,
                'Wrong fixed-amplitude M7 output member set')
        for n in sorted(top):
            b=z.read(n)
            require(len(b)==members[n]['bytes'] and sha(b)==members[n]['sha256'] and src.reception.blob(b)==objects[n],
                    'Native M7 member differs from both immutable records: '+n)
        producer=json.loads(z.read('free_paths_run.json'))
        require(members['free_paths_run.json']['sha256']==cfg['producer_status_sha256'] and
                producer['status']=='completed' and producer['phase']=='done' and
                producer['source_revision']==cfg['revision'] and len(producer['paths'])==1,'Incomplete M7 path producer')
        entry,=producer['paths']
        name=entry['file']
        require(entry['kind']=='amplitude' and entry['states']==100,'Wrong M7 roster')
        check,_=src.audit.check_path(z,members,m,name,dict(size='H150',h_mm=.1,nr=64,nt=128,K=25,M=7))
        require([check[k] for k in ('checked_npz','checked_npy_payloads','checked_parent_links','independent_chains')]==
                [100,300,100,4] and check['readback_grids']=={'1':[64,128],'2':[128,256]},'M7 archive coverage')
        doc=json.loads(z.read(name))
        read=json.loads(gzip.decompress(z.read(name[:-5]+'-readback.json.gz')))
    receipt=dict(original_run_sha256=sha(raw),immutable_run_blob=blob,original_zip_sha256=cfg['artifact_sha256'],
        artifact=cfg['artifact_id'],publication=cfg['publication'],source_revision=cfg['revision'],
        source_member_sha256={n:members[n]['sha256'] for n in sorted(top)},native_spectrum_states=check['native_spectra_checked'],
        native_spectra_with_negative=check['native_checked_spectra_with_negative_modes'],gate_counts=check['counts'],
        verified_npz=100,verified_payloads=300,verified_links=100,verified_chains=4,
        checkpoint_signature=check['checkpoint_signature'])
    return doc,read,receipt


def prior_m5(plan):
    p=BASE/plan['previous_M5_parameter_path']
    require(src.reception.digest(p)==plan['previous_M5_parameter_sha256'],'Different already-received M5 case contract')
    cfg=json.loads(p.read_bytes())['cases']['h010']
    raw=(BASE/cfg['receipt_path']).read_bytes()
    require(len(raw)==cfg['receipt_bytes'] and src.reception.blob(raw)==cfg['receipt_git_blob'],'Different original M5 receipt')
    mf=json.loads(raw)
    require(mf['source_sha']==plan['revision'] and mf['case']==cfg['case'] and mf['solver_step']=='success','Original M5 source identity')
    name,=[n for n in cfg['output_members'] if '-amplitude-' in n and n.endswith('.json')]
    vals=[]
    hashes={}
    for n in (name,name[:-5]+'-readback.json.gz'):
        data=(BASE/cfg['receipt_path']).parent.joinpath('output',n).read_bytes()
        meta=cfg['output_members'][n]
        require(len(data)==meta['bytes'] and src.reception.blob(data)==meta['git_blob_sha'] and
                sha(data)==mf['outputs'][n]['sha256'],'Changed signed M5 path or fixed-field readback')
        vals.append(json.loads(gzip.decompress(data) if n.endswith('.gz') else data))
        hashes[n]=sha(data)
    return vals[0],vals[1],dict(prior_native_M5_archive_id=cfg['artifact_id'],prior_native_M5_archive_sha256=cfg['artifact_sha256'],
                      source_run_sha256=sha(raw),verified_summary_members=hashes)


def select(doc,read):
    require(doc['status']=='complete_solver_grid' and read['complete'] and doc['stationarity_gate']==2e-5 and
            doc['kind']=='amplitude' and doc['size']=='H150' and doc['nr']==64 and doc['nt']==128 and doc['K']==25 and
            doc['h_mm']==.1 and doc['intervals']==24 and doc['scale']==1 and
            doc['checkpoint_signature']==read['request']['checkpoint_signature'] and
            {k:[v['nr'],v['nt']] for k,v in read['readback_grids'].items()}=={'1':[64,128],'2':[128,256]},
            'Unexpected original fixed controls or quadrature')
    records={}
    for n,r in zip(doc['states'],read['records'],strict=True):
        deg=n['degree']
        if deg not in (45,90):
            continue
        key=(int(deg),n['branch'],int(n['index']))
        require(key not in records and all(r[k]==n[k] for k in ('degree','branch','index','target_mm')),'Duplicated or unequal signed controls')
        wanted=(24-key[2] if key[1]=='from-full' else key[2])/24*doc['C0_mm']
        require(abs(wanted-n['C_mm'])<1e-7 and abs(n['target_mm']-wanted)<1e-9 and abs(n['S_mm'])<1e-7,
                'Different prescribed C or S')
        for label in ('controls_coarse','controls_fine'):
            ctl=r[label]
            require(max(abs(v-w) for v,w in zip(ctl['native_ring_C_S_mm'],(n['C_mm'],n['S_mm']),strict=True))<1e-7,
                    'Physical material-ring field differs from the registered control')
        records[key]=(n,r)
    require(set(records)=={(d,b,i) for d in (45,90) for b in ('from-full','from-revolution') for i in range(25)},
            'Missing or extra common M5/M7 history states')
    return records


def metrics(n,r,grid):
    if grid=='native':
        return dict(membrane_J=n['membrane_J'],bending_J=n['bending_J'],total_J=n['total_J'],middle_abs=n['mid_abs'],
            exterior_abs=max(abs(n['exterior_min']),abs(n['exterior_max'])),
            interior_abs=max(abs(n['interior_min']),abs(n['interior_max'])),surface_abs=n['surface_abs'],
            C_mm=n['C_mm'],reaction_N=n['amplitude_reaction_N'],torque_Nm=n['torque_Nm'])
    m=src.audit.measures(r[grid])
    peaks={face+'_abs':max(abs(m[face+'_min']),abs(m[face+'_max'])) for face in ('middle','exterior','interior')}
    return dict(membrane_J=m['membrane_J'],bending_J=m['bending_J'],total_J=m['shell_J'],
                **peaks,surface_abs=max(peaks['exterior_abs'],peaks['interior_abs']))


def signed_value(v):
    return '' if v is None else format(float(v),'.15g')


def compare(out,lo,hi):
    results={}
    bygrid={g:[] for g in ('native','coarse','fine')}
    targets=sorted(lo)
    for grid,table in bygrid.items():
        counters={}
        groups={}
        for key in targets:
            n5,r5=lo[key]
            n7,r7=hi[key]
            require(abs(n5['target_mm']-n7['target_mm'])<=1e-9,'Different material target on the two grids')
            common=dict(degree=key[0],branch=key[1],index=key[2],target_mm=n7['target_mm'])
            if grid=='native':
                gl=[n['projected_gradient'] for n in (n5,n7)]
                common.update(M5_negative_modes=n5['negative_modes'],M7_negative_modes=n7['negative_modes'],
                              M5_fixed_lambda_min=n5['hessian_min'],M7_fixed_lambda_min=n7['hessian_min'])
            else:
                gl=[r['projected_gradient_'+grid]['projected_inf'] for r in (r5,r7)]
            common.update(M5_projected_inf=gl[0],M7_projected_inf=gl[1])
            row=dict(common)
            v5=metrics(n5,r5,grid)
            v7=metrics(n7,r7,grid)
            labels=[]
            undefined={}
            for name,a in v5.items():
                b=v7[name]
                require(math.isfinite(a) and math.isfinite(b),'Nonfinite original field')
                delta=abs(a-b)
                rel=delta/abs(b) if b else None
                row.update({name+'_M5':signed_value(a),name+'_M7':signed_value(b),name+'_relative':signed_value(rel)})
                if rel is None:
                    undefined[name]=delta
                hit=counters.setdefault(name,dict(count=0,passed_2pct=0,zero_denominator=0,largest_relative=None,largest_absolute=0.))
                hit['count']+=1
                hit['zero_denominator']+=int(rel is None)
                hit['largest_absolute']=max(hit['largest_absolute'],delta)
                if rel is not None:
                    hit['passed_2pct']+=int(rel<=.02)
                    if hit['largest_relative'] is None or rel>hit['largest_relative']['value']:
                        hit['largest_relative']=dict(value=rel,degree=key[0],branch=key[1],index=key[2])
                if name in PRIMARY:
                    labels.append(rel is not None and rel<=.02)
            row['zero_denominator_absolute_difference']=json.dumps(undefined,separators=(',',':')) if undefined else ''
            stats=groups.setdefault(str(key[0])+'/'+key[1],dict(states=0,both_stationary=0,five_energies_strains_pass=0,
                five_energies_strains_and_both_stationary=0))
            pair_stationary=all(v<=2e-5 for v in gl)
            stats['states']+=1
            stats['both_stationary']+=int(pair_stationary)
            stats['five_energies_strains_pass']+=int(all(labels))
            stats['five_energies_strains_and_both_stationary']+=int(all(labels) and pair_stationary)
            # M7-minus-M5 remains reconstructible at zero with the two raw values.
            table.append(row)
        name='M5_M7_'+grid+'_common_amplitudes.csv'
        with (out/name).open('w',newline='') as f:
            csvout=csv.DictWriter(f,fieldnames=list(table[0]))
            csvout.writeheader()
            csvout.writerows(table)
        results[grid]=dict(count=100,by_metric=counters,by_angle_and_history=groups,file=name,sha256=src.reception.digest(out/name))
    return results


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--plan',type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    if not a.plan.is_absolute():
        a.plan=BASE/a.plan
    require(src.reception.digest(a.plan)==a.plan_sha,'Different original angular reception plan')
    plan=json.loads(a.plan.read_bytes())
    a.out.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        d7,r7,p7=complete_m7(plan['M7'],Path(tmp))
        d5,r5,p5=prior_m5(plan)
    shared=('size','scale','h_mm','nr','nt','K','raw_angles_deg')
    require(all(d5[k]==d7[k] for k in shared) and [d5['M'],d7['M']]==[5,7] and
            abs(d7['C0_mm']-d5['C0_mm'])<=1e-9 and
            all(d5['provenance'][k]==d7['provenance'][k] for k in ('input_sha256','script_sha256','source_revision')) and
            d7['n_coeff']-d5['n_coeff']==4*25*3,'Different original native material or phase spaces')
    actual=compare(a.out,select(d5,r5),select(d7,r7))
    out=dict(schema='q151-original-H010-K25-45-90-M5-to-M7-v1',h_mm=.1,K=25,M=[5,7],
        native_grid=[64,128],M5_C0_mm=d5['C0_mm'],M7_C0_mm=d7['C0_mm'],five_joint_metrics=list(PRIMARY),controls_deg=[45,90],snapshots_deg=d7['raw_angles_deg'],
        independent_readback_grids={'coarse':[64,128],'fine':[128,256]},M7=p7,M5=p5,
        comparisons=actual,coefficient_counts=[d5['n_coeff'],d7['n_coeff']],new_equilibria=0,new_field_integrations=0,
        scope='Two original K25 histories under fixed material C and S, sampled on matching original readback grids. Space comparisons at each control and both residuals are separate. Native reactions and endpoint spectra were saved only on the solver grid. The source855 and 48-ring alpha5 cases require their own evidence.')
    src.reception.write(a.out/'M5_M7_original_angular_comparison.json',out)


if __name__=='__main__':
    main()
