"""Receive signed, completed held cycles and compare the physical global quantities at both stored read grids."""
import argparse
from collections import Counter
import csv
import gzip
import io
import json
from pathlib import Path
import subprocess
import shutil
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
from contact_complete_small_4f20805d import check, publish, raw, sha, strict_global, summarize

ROOT = Path(__file__).resolve().parents[1]
MEMBERS = ('cycle.json', 'states.npz', 'readback.json.gz')


def physical_values(level):
    result = {k:float(level[k]) for k in ('membrane_J','bending_J','shell_J')}
    peaks = {k:float(v['strain']) for k,v in level['extrema'].items()}
    controlling = {}
    for face in ('middle','exterior','interior'):
        name = max((face+'_min',face+'_max'),key=lambda k:abs(peaks[k]))
        controlling[face]=name
        result[face+'_abs']=abs(peaks[name])
    for suffix,select in (('min',min),('max',max)):
        name = select(('exterior_'+suffix,'interior_'+suffix),key=lambda k:peaks[k])
        controlling['surface_'+suffix]=name
        result['surface_'+suffix]=peaks[name]
    check(all(np.isfinite(v) for v in result.values()), 'Non-finite physical quantities in signed readback')
    return result,controlling


def summarize_fields(work,out,origin):
    cycle=json.loads((work/'cycle.json').read_bytes())
    with gzip.open(work/'readback.json.gz','rt') as stream:
        rec=json.load(stream)
    check(rec['cycle_sha256']==sha(work/'cycle.json') and rec['state_archive_sha256']==sha(work/'states.npz')
          and rec['all_requested_fields_read'], 'Two-level readback is incomplete or changed')
    cases={(q['group'],q['index']):q for q in rec['records']}
    check(len(cases)==len(rec['records']), 'Repeated case in stored readback')
    rows=[]
    summaries={}
    with np.load(work/'states.npz',allow_pickle=False) as arch:
        check(json.loads(arch['metadata'].item())==cycle, 'Arrays and cycle metadata differ')
        for group,label,xkey,dkey in (('loaded','states','x','d'),('release','releases','release_x','release_d')):
            x,d=arch[xkey],arch[dkey]
            saved=cycle[label]
            check(len(saved)==len(x)==len(d), 'Mismatched saved fields')
            totals=Counter();legacy=Counter();failed_by_quantity=Counter();undefined_by_quantity=Counter()
            selector_switches=Counter();gated=0
            subsampled=Counter();native_failed=Counter();worst_read={};worst_native={}
            for i,native in enumerate(saved):
                f=cases[group,i]
                xsha=raw(x[i])
                check(xsha==f['coefficient_raw_sha256'] and np.array_equal(d[i],f['finger_travel_mm']),
                      'Coefficient/travel identity differs at '+group+str(i))
                lo,which0=physical_values(f['coarse']);hi,which1=physical_values(f['fine'])
                native_level={'membrane_J':native['membrane_J'],'bending_J':native['bending_J'],
                              'shell_J':native['membrane_J']+native['bending_J'],'extrema':{}}
                for name in ('middle_min','middle_max','exterior_min','exterior_max','interior_min','interior_max'):
                    native_level['extrema'][name]={'strain':native[name.replace('middle_','mid_')]}
                nv,_=physical_values(native_level)
                failed=[];undefined=[];nf=[]
                row=dict(group=group,index=i,theta_deg=native['theta_deg'],control=native.get('direction') if group=='loaded' else native['release'],
                         x_sha256=xsha,native_stationary=bool(native['stationary']),proper_pose=bool(native['proper_pose']))
                for k,v in hi.items():
                    row['coarse_'+k],row['fine_'+k]=lo[k],v
                    if v==0.:
                        undefined.append(k)
                    else:
                        for prior,dest,bad in ((lo[k],worst_read,failed),(nv[k],worst_native,nf)):
                            relative=abs(prior-v)/abs(v)
                            if relative>.02:
                                bad.append(k)
                            if k not in dest or relative>dest[k]['relative_to_fine']:
                                dest[k]=dict(index=i,coarser=prior,fine=v,relative_to_fine=relative)
                failed_by_quantity.update(failed);undefined_by_quantity.update(undefined)
                row['undefined_fine']=','.join(undefined);row['failed_physical']=','.join(failed)
                row['field_measurement']='failed' if failed else 'undefined_zero_fine' if undefined else 'passed'
                totals[row['field_measurement']]+=1
                row['native_to_fine_failed']=','.join(nf)
                subsampled['failed' if nf else 'undefined_zero_fine' if undefined else 'passed']+=1
                native_failed.update(nf)
                gated+=int(row['field_measurement']=='passed' and row['native_stationary'] and row['proper_pose'])
                row['producer_original_gate']=bool(f['passes_discrete_2pct'])
                row['all_signed_global'],_,_=strict_global(f)
                row['original_region_pass']=all(test['passes'] for rr in f['regional_comparison'].values() for test in rr.values())
                legacy.update({'producer_original_gate':int(row['producer_original_gate']),
                               'all_signed_global_'+row['all_signed_global']:1,'original_region_pass':int(row['original_region_pass'])})
                switched=[k for k,v in which0.items() if v!=which1[k]]
                selector_switches.update(switched)
                row['changed_controlling_sign_or_face']=','.join(switched)
                rows.append(row)
            summaries[group]=dict(count=len(saved),physical_same_field_2pct=dict(totals),
                                  physical_read_and_native_stationary_and_proper=gated,
                                  failures_by_quantity=dict(failed_by_quantity),
                                  undefined_fine_by_quantity=dict(undefined_by_quantity),
                                  original_diagnostics=dict(legacy),changed_controlling_extreme=dict(selector_switches),
                                  independent_coarse_fine_worst=worst_read,
                                  native_sampling_to_independent_fine=dict(status=dict(subsampled),failures_by_quantity=dict(native_failed),worst=worst_native))
    check(len(rows)==len(cases) and len(cycle['states'])==145, 'Need the complete recorded cycle and releases')
    tables={}
    for group in ('loaded','release'):
        buffer=io.StringIO(newline='')
        writer=csv.DictWriter(buffer,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader();writer.writerows(r for r in rows if r['group']==group)
        table=out/('held_physical_'+group+'.csv');publish(table,buffer.getvalue())
        tables[table.name]=sha(table)
    note=dict(schema='q151-physical-held-same-field-global-v1',received=origin,script_sha256=sha(__file__),
        archived_inputs={k:sha(work/k) for k in MEMBERS},table_sha256=tables,counts=summaries,
        legacy_summarizer_sha256=sha(ROOT/'scripts/contact_complete_small_4f20805d.py'),
        readback_levels=rec['levels'],
        scope='Two archived sampling levels evaluated at each identical coefficient field. Controls, penalty, Ritz-space, time stepping, and physical branch stability are separate checks. Von Mises was absent from these archived fields.',
        rules='For each field and each sampling level, reduce the two signed principal extrema to each physical face absolute peak. Also retain the most compressive and most tensile values across both faces. Differences are divided by abs(fine); zero denominators are reported separately.',
        new_integrals=0,new_equilibria=0)
    publish(out/'held_physical_readback.json',json.dumps(note,allow_nan=False,indent=2)+'\n')


def receive(config,out,cache,include_legacy):
    official=ROOT/config['receipt_path']
    check(sha(official)==config['receipt_sha256'],'Wrong official completed-cycle receipt')
    run=json.loads(official.read_bytes())
    check(str(run['run_id'])==str(config['run']) and run['source_sha']==config['source_sha'] and
          run['case']==config['case'] and run['solver_step']=='success','Wrong producer or unfinished run')
    archive=cache/(str(config['artifact_id'])+'.zip')
    if not archive.exists():
        subprocess.run([sys.executable,str(ROOT.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out',str(cache),str(config['artifact_id'])],check=True)
    check(sha(archive)==config['zip_sha256'],'Different official ZIP')
    out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(prefix='q151-held-receive-') as folder,ZipFile(archive) as z:
        work=Path(folder)
        for k in MEMBERS:
            signed=run['outputs'][k]
            check(z.getinfo(k).file_size==signed['bytes'],'Member length differs '+k)
            with z.open(k) as src,(work/k).open('wb') as dst:
                shutil.copyfileobj(src,dst)
            check(sha(work/k)==signed['sha256'],'Member SHA differs '+k)
        with np.load(work/'states.npz',allow_pickle=False) as arrays:
            signed=run['outputs']['states.npz']['npy_raw_payload_sha256']
            check({k+'.npy':raw(arrays[k]) for k in arrays.files}==signed,'Array member identity differs')
        if include_legacy:
            existing=('contact_held_complete_small.json','contact_held_complete_curve_small.csv')
            if all(k in run['outputs'] for k in existing):
                for k in existing:
                    expected=run['outputs'][k]
                    check(z.getinfo(k).file_size==expected['bytes']<100_000,'Wrong original compact member length')
                    (out/k).write_bytes(z.read(k))
                    check(sha(out/k)==expected['sha256'],'Original compact member SHA differs')
            else:
                small=summarize(work)
                for k in ('json','csv'):
                    shutil.copyfile(work/small[k],out/small[k])
                    check(sha(out/small[k])==small[k+'_sha256'],'Compact legacy output differs')
        summarize_fields(work,out,config)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):
        p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True)
    p.add_argument('--include-original-compact',action='store_true')
    a=p.parse_args()
    check(sha(a.plan)==a.plan_sha256,'Changed list of authentic physical producers')
    plan=json.loads(a.plan.read_bytes())
    cache=a.grid_dir/'signed-held-envelopes'
    cache.mkdir(parents=True,exist_ok=True)
    for case in plan['cases']:
        name=case['case']
        check('/' not in name and name not in ('.','..',''),'Unsafe case name')
        receive(case,a.out/name,cache,a.include_original_compact)


if __name__=='__main__':
    main()
