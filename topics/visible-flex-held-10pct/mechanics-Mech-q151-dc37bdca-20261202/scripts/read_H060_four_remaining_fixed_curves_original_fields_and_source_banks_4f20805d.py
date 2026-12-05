"""Archive the 100 original H.6 fixed controls at 0, 45, 60 and 90 degrees."""
import argparse
import csv
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import amplitude_H060_fixed_curve_archived_source_fields_4f20805d as parent
import amplitude_H060_signed_L2_path_segments_4f20805d as segments
import amplitude_H060_fixed_zero_meeting_fields_4f20805d as zero
from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import archive_download, original, require


BASE = Path(__file__).resolve().parents[1]


def signed(a, spec):
    return json.loads(parent.bound(a,spec).read_bytes())


def remember(entries, x_hash, values, info, how):
    require(values.shape==(2985,) and np.isfinite(values).all(),'Different original coefficient count')
    if how == 'x':
        require(parent.array_digest(values)==x_hash,'Wrong Cartesian field')
    elif 'g_sha256' in info:
        require(parent.array_digest(values)==info['g_sha256'],'Wrong original source row')
    else:
        raise ValueError('Missing gradient identity')
    if x_hash in entries:
        previous,_=entries[x_hash]
        require(np.array_equal(previous,values) if how=='x' else
                np.allclose(previous,values,rtol=1e-8,atol=1e-10),'Two original records disagree at one field')
    else:
        entries[x_hash]=(values.copy(),info)


def paths(a,p):
    report=signed(a,p['summary'])
    require(report['csv_sha256']==p['fixed_table'][1] and report['C0_mm']>0 and p['h_mm']==.6 and
            p['degrees']==[0,45,60,90],'Different fixed-control study')
    with parent.bound(a,p['fixed_table']).open(encoding='utf8',newline='') as f:
        rows={(int(r['angle_deg']),int(r['i_from_full'])):r
              for r in csv.DictReader(f) if int(r['angle_deg']) in p['degrees']}
    require(set(rows)=={(d,i) for d in p['degrees'] for i in range(25)} and all(
            float(r['target_C_mm'])>=0 and abs(float(r['target_C_mm'])-report['C0_mm']*(1-i/24))<1e-10 and
            r['dual_rule_stationary']=='1' for (d,i),r in rows.items()),'Different original curve or controls')
    return rows, {s['tag']:s for s in report['sources']}


def typed_points(a,p,source,table,archive,blobs,found):
    tag=source['tag']
    receipt=signed(a,source['receipt'])
    require(int(receipt['run'])==source['run_id'] and receipt['producer']==source['source_commit'] and
            int(receipt.get('artifact_id',receipt.get('archive_id')))==source['archive_id'] and
            receipt.get('archive_sha256',receipt.get('ZIP_SHA256'))==source['archive_sha256'] and
            receipt['script_sha256']==parent.file_digest(Path(segments.__file__)) and
            receipt['summary_sha256']==source['summary_sha256'],'Different numerical segment')
    z=parent.OriginalCase(archive,a.base,receipt)
    summary=json.loads(parent.content(z,'path_segment_summary.json',receipt['summary_sha256']))
    states=summary['points']
    completed_hashes=[r['state']['x_sha256'] for r in states.values()]
    require(set(receipt['points'])<=set(states),'Original signed point not present in this segment')
    for (d,i),row in table.items():
        if row['origin']!=tag:
            continue
        label=f'fixed_a{d}_down_i{i}'
        old=receipt['points'][label]
        info=states[label]
        raw=parent.content(z,old['document'],old['sha256'])
        doc=json.loads(raw)
        f=doc['field']
        course=doc['original']
        parent_hash=doc['actual_previous_parent']['x_sha256']
        predecessor=table[d,i-1]['x_sha256'] if i else None
        require(f==info['state'] and info['sha256']==old['sha256'] and f['x_sha256']==old['x_sha256']==row['x_sha256']
                and old['field_member']==f['member'] and old['checkpoint_sha256']==f['npz_sha256']
                and old['actual_previous_x_sha256']==parent_hash and doc['degree']==d and
                (course['kind'],course['old_history'],course['angle'],course['index'])==('amplitude','from-full',d,i)
                and doc['h_mm']==.6 and doc['L2_dimension']==2985 and doc['L2_source_qualified'] and
                abs(float(row['target_C_mm'])-doc['target_mm'])<1e-12 and
                (row['parent_is_previous_i']!='1' or parent_hash==predecessor),'Changed original point or predecessor')
        x=parent.field(z,f['member'],f['npz_sha256'],f['x_sha256'],doc['node_contract'],2985)
        own=dict(archive=source['archive_id'],registered_member=f['member'],member_sha256=f['npz_sha256'],
                 document=old['document'],document_sha256=old['sha256'],contract=doc['node_contract'])
        remember(blobs['x'],f['x_sha256'],x,own,'x')
        found[d,i]=dict(source=tag,x=f['x_sha256'],source_document=own,
                        preceding_table_x=predecessor,actual_received_parent=doc['actual_previous_parent'],
                        parent_matches_preceding_table=bool(predecessor and predecessor==parent_hash))
    wanted={r['x_sha256'] for r in table.values()}
    # A miss in one numerical bank leaves already verified coefficient files usable.
    missing={}
    try:
        G5=parent.bank(z,'G5_corrected',completed_hashes,wanted,source)
    except (FileNotFoundError,KeyError,ValueError) as exc:
        G5={}
        missing['G5']=str(exc)
    for key,(value,owner) in G5.items():
        remember(blobs['G5'],key,value,owner,'G5')
    # An old predictor may be used only when fully identified on this archive's own row order.
    seeds=set()
    unattested=[]
    for label,item in states.items():
        name='points/'+label+'/progress.json'
        try:
            progress=json.loads(parent.content(z,name))
        except (FileNotFoundError,KeyError,ValueError):
            unattested.append(label)
            continue
        if 'embedded_K17' not in progress:
            unattested.append(label)
            continue
        info=progress['embedded_K17']
        if (info['old_K']!=17 or info['new_K']!=57 or progress.get('field')!=item['state'] or
                max(info['six_jet_relative'])>1.e-9 or info['ring_delta_mm']>1.e-9 or info['frame_delta']>1.e-8):
            unattested.append(label)
            continue
        seeds.add(info['embed_x_sha256'])
    matched=seeds & wanted
    count=None
    try:
        coverage=json.loads(parent.content(z,'G3_originals/observations.json'))
        count=coverage['distinct_x_and_thickness']
        if matched and len(seeds)==count:
            for key,(value,owner) in parent.bank(z,'G3_originals',seeds,matched,source).items():
                remember(blobs['G3'],key,value,owner,'G3')
    except (FileNotFoundError,KeyError,ValueError) as exc:
        missing['G3']=str(exc)
    return dict(tag=tag,archive=source['archive_id'],signed_points=len(receipt['points']),
                G5_rows=len(set(completed_hashes)),received_G5_hits=len(G5),
                known_G3_seed_ids=len(seeds),registered_G3_distinct=count,
                unverified_old_predictor_labels=unattested,unread_source_banks=missing,
                exact_G3_seed_matches=sorted(matched))


def anchors(a,p,table,tags,z,blobs,found):
    reg=p['anchors']
    targets={name:json.loads(parent.content(z,k+'_local_result.json',tags[name]['sha256']))
             for name,k in (('F','full90'),('Z','zero90'))}
    zero_plan=signed(a,p['anchor_registration'])
    signed_bank=zero_plan['zero']['documents']
    raw=parent.content(z,'states/fine_read.npz',signed_bank['states/fine_read.npz'])
    entry=json.loads(parent.content(z,'fine_bank.json',signed_bank['fine_bank.json']))
    names=[item['name'] for item in signed(a,reg['basis'])['cases']]
    accepted=signed(a,reg['accepted'])
    keys=[accepted['states'][n]['corrected']['x_sha256'] for n in names]
    require(set(names)=={'full90','well30','zero90'} and len(names)==3 and
            entry['contract']==zero.active.nested.signature(dict(source=accepted['contract'],fields=keys)) and
            entry['sha256']==signed_bank['states/fine_read.npz'],'Different original three-field source bank')
    ends={r['degree']:r for r in signed(a,p['terminal'])['terminal_connections']}
    with np.load(io.BytesIO(raw),allow_pickle=False) as bank:
        require(str(bank['contract'])==entry['contract'] and int(bank['completed'])==entry['completed']==556 and
                bank['gradients'].shape==(3,2985) and bank['totals'].shape==(3,2),
                'Different original G5 source coverage')
        for tag,n in [('F','full90'),('Z','zero90')]:
            doc=targets[tag]
            f=doc['field']
            x=parent.field(z,f['member'],f['npz_sha256'],f['x_sha256'],f['contract'],2985)
            k=names.index(n)
            g=bank['gradients'][k].copy()
            require(keys[k]==f['x_sha256'] and doc['two_complete_space_gradient_gates'] and
                    np.max(abs(bank['totals'][k]-[doc['G5'][s] for s in ('membrane_J','bending_J')]))<=1e-12,
                    'Wrong G5 force row at the signed full or zero endpoint')
            field_owner=dict(archive=reg['archive_id'],registered_member=f['member'],member_sha256=f['npz_sha256'],
                             document=n+'_local_result.json',document_sha256=tags[tag]['sha256'],contract=f['contract'])
            remember(blobs['x'],f['x_sha256'],x,field_owner,'x')
            owner=dict(archive=reg['archive_id'],member='states/fine_read.npz',sha256=entry['sha256'],
                       row=k,source_contract=entry['contract'],g_sha256=parent.array_digest(g),blocks=556)
            remember(blobs['G5'],f['x_sha256'],g,owner,'G5')
            for key,row in table.items():
                if row['origin']!=tag:
                    continue
                d,i=key
                require(row['x_sha256']==f['x_sha256'] and
                        ((tag=='F' and key==(90,0)) or (tag=='Z' and i==24 and
                         ends[d]['accepted_common']==f and ends[d]['sampled_meeting'] and
                         ends[d]['i23']['x_sha256']==table[d,23]['x_sha256'])),
                        'Different curve assignment at a common endpoint')
                found[key]=dict(source=tag,x=f['x_sha256'],source_document=field_owner)
                if tag=='Z':
                    found[key].update(preceding_table_x=table[d,23]['x_sha256'],
                        actual_independent_terminal=ends[d]['corrected_terminal_field'],
                        exact_common_coefficients=ends[d]['exact_coefficients'],
                        registered_common_to_corrected_mm=ends[d]['registered_common_to_corrected_mm'])
    key=(0,0)
    x=np.zeros(2985)
    xhash=parent.array_digest(x)
    r=table[key]
    require(r['origin']=='A' and r['x_sha256']==xhash and all(float(r[k])==0. for k in
            ('total_J','membrane_J','bending_J','C_reaction_N','S_constraint_reaction_N','torque_Nm',
             'quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')),
            'Different analytic natural endpoint')
    owner=dict(formula='undeformed natural field in the 2985-coordinate F15 chart')
    remember(blobs['x'],xhash,x,owner,'x')
    for tag in ('G3','G5'):
        remember(blobs[tag],xhash,x,dict(**owner,g_sha256=xhash),tag)
    found[key]=dict(source='A',x=xhash,analytic=True)


def save(a,table,blobs,found,cases,complete=False):
    summary=dict(registered_controls=len(table),received_controls=len(found),complete_field_coverage=complete,
                 work_type='original field and force recovery',new_equilibria=0,new_source_integrations=0,
                 segment_records=cases,curves={},unique_arrays={})
    for label,values in blobs.items():
        keys=sorted(values)
        vector=np.stack([values[k][0] for k in keys]) if keys else np.empty((0,2985))
        name=a.out/('original_'+label+'.npz')
        temporary=name.with_suffix('.part')
        with temporary.open('wb') as f:
            np.savez_compressed(f,x_sha256=np.array(keys,dtype='S64'),values=vector)
        temporary.replace(name)
        summary['unique_arrays'][label]=dict(member=name.name,sha256=parent.file_digest(name),count=len(keys))
    rows_by_quantity=dict((k,{x:i for i,x in enumerate(sorted(v))}) for k,v in blobs.items())
    for d in (0,45,60,90):
        rows=[]
        for i in range(25):
            r=table[d,i]
            rec=dict(index=i,target_C_mm=float(r['target_C_mm']),registered_x=r['x_sha256'],received=found.get((d,i)))
            rec['arrays']={}
            for label,container in blobs.items():
                key=r['x_sha256']
                if key not in container:
                    rec['arrays'][label]=None
                    continue
                vector,owner=container[key]
                rec['arrays'][label]=dict(row=rows_by_quantity[label][key],array_sha256=parent.array_digest(vector),owner=owner)
            rows.append(rec)
        out=a.out/f'original_curve_{d}.json'
        out.write_text(json.dumps(rows,indent=2,allow_nan=False)+'\n')
        summary['curves'][str(d)]=dict(member=out.name,sha256=parent.file_digest(out),
            received_fields=sum(r['received'] is not None for r in rows),
            G3=sum(r['arrays']['G3'] is not None for r in rows),G5=sum(r['arrays']['G5'] is not None for r in rows))
    (a.out/'original_four_curve_inventory.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n')


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--plan',required=True,type=Path)
    ap.add_argument('--plan-sha',required=True)
    ap.add_argument('--out',required=True,type=Path)
    ap.add_argument('--grid-dir',required=True,type=Path)
    a=ap.parse_args()
    a.base=BASE
    p=json.loads(original(a.plan,a.plan_sha))
    require(all(parent.file_digest(BASE/k)==v for k,v in p['operators'].items()),'Different original readers')
    table,tags=paths(a,p)
    blobs={k:{} for k in ('x','G3','G5')};found={};cases=[]
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        for spec in [*p['segments'],p['anchors']]:
            path=Path(tmp)/(str(spec['archive_id'])+'.zip')
            archive_download(spec,path)
            try:
                with ZipFile(path) as ar:
                    if spec is p['anchors']:
                        anchors(a,p,table,tags,ar,blobs,found)
                    else:
                        tag=spec['tag']
                        require(spec['receipt']==[tags[tag]['path'],tags[tag]['sha256']],'Wrong original segment')
                        cases.append(typed_points(a,p,spec,table,ar,blobs,found))
            finally:
                save(a,table,blobs,found,cases)
                path.unlink()
    require(set(found)==set(table),'Not every requested field was recovered')
    save(a,table,blobs,found,cases,complete=True)


if __name__=='__main__':
    main()
