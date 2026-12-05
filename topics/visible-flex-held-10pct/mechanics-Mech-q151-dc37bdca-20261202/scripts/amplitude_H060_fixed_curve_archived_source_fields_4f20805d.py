"""Recover the original H.6 fixed-C fields and complete, same-coefficient source gradients."""
from copy import copy
import csv
import hashlib
import io
import json
from pathlib import Path
import zipfile

import numpy as np

from read_H080_measured_return135_through_last_original_control_4f20805d import digest as array_digest
from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import archive_download, require
TARGETS = tuple(i for i in range(24) if i != 12)


def file_digest(path):
    check=hashlib.sha256()
    with Path(path).open('rb') as stream:
        for part in iter(lambda:stream.read(1024*1024),b''):
            check.update(part)
    return check.hexdigest()


def bound(a, spec):
    path, expected = spec
    file = a.base / path
    require(file_digest(file) == expected, 'Changed registered path ' + path)
    return file


def content(z, member, expected=None):
    require(not Path(member).is_absolute() and '..' not in Path(member).parts, 'Bad numerical member')
    data = z.read(member)
    if expected:
        require(hashlib.sha256(data).hexdigest() == expected, 'Changed source member ' + member)
    return data


def field(case, member, member_sha, raw_x_sha, contract, dimension):
    """Load one registered coefficient array without estimating a missing field."""
    with np.load(io.BytesIO(content(case,member,member_sha)),allow_pickle=False) as data:
        x=data['x'].copy()
        require(str(data['contract'])==contract and x.shape==(dimension,) and np.isfinite(x).all()
                and array_digest(x)==raw_x_sha,'Wrong coefficient owner or actual field '+member)
        return x


class OriginalCase:
    """Read a Git-mirrored diagnostic only when the producer omitted it from its numerical ZIP."""
    def __init__(self, archive, base, receipt):
        self.archive=archive
        self.names=set(archive.namelist())
        self.directory=base/'results'/'runs'/str(receipt['run'])/('extension-1-'+receipt['case'])
        self.manifest_sha=receipt['manifest_sha256']
        self.outputs=None

    def read(self, member):
        if member in self.names:
            return self.archive.read(member)
        if self.outputs is None:
            path=self.directory/'run.json'
            require(file_digest(path)==self.manifest_sha,'Different original field/source manifest')
            self.outputs=json.loads(path.read_bytes())['outputs']
        path=self.directory/'output'/member
        require(member in self.outputs and file_digest(path)==self.outputs[member]['sha256'],
                'Original ZIP and signed Git output do not supply '+member)
        return path.read_bytes()


def bank(z, folder, hashes, wanted, spec):
    """The producing batch sorts distinct (actual field hash, thickness) before writing its shards."""
    tag = 'G3' if folder == 'G3_originals' else 'G5'
    raw = content(z, folder + '/bank.json')
    index = json.loads(raw)
    inventory = json.loads(content(z, folder+'/observations.json'))
    ordered = sorted(set(hashes))
    total = 328 if tag == 'G3' else 556
    require(index['contract']==inventory['contract'] and inventory['complete']
            and inventory['completed_blocks']==index['completed_blocks']==total
            and inventory['order']==int(tag[1]) and inventory['distinct_x_and_thickness']==len(ordered),
            'Different field bank coverage or state ordering')
    saved = {}
    first = 0
    for shard in index['shards']:
        end = shard['stop']
        require(shard['start']==first and first<end<=len(ordered), 'Changed field bank shard range')
        member = folder+'/'+shard['file']
        if any(key in wanted for key in ordered[first:end]):
            with np.load(io.BytesIO(content(z,member,shard['sha256'])),allow_pickle=False) as data:
                require(data['gradient'].shape==(end-first,2985) and data['energies'].shape==(end-first,2)
                        and data['peaks'].shape==(end-first,3), 'Changed original source dimensions')
                for j,key in enumerate(ordered[first:end]):
                    if key not in wanted:
                        continue
                    g=data['gradient'][j].copy()
                    require(np.isfinite(g).all(), 'Nonfinite original physical gradient')
                    saved[key]=(g,dict(run=spec['run_id'],archive=spec['archive_id'],member=member,
                        sha256=shard['sha256'],bank_sha256=hashlib.sha256(raw).hexdigest(),
                        source_contract=index['contract'],x_sha256=key,g_sha256=array_digest(g),
                        row=j,blocks=total,energies_J=data['energies'][j].tolist()))
        first = end
    require(first==len(ordered),'Incomplete field bank')
    return saved


def original_fields(a,p,tmp):
    import amplitude_H060_signed_L2_path_segments_4f20805d as producer
    radial=producer.radial
    with bound(a,p['curve_table']).open(newline='',encoding='utf8') as file:
        rows={int(row['i_from_full']):row for row in csv.DictReader(file) if int(row['angle_deg'])==30}
    require(sorted(rows)==list(range(25)) and all(abs(float(row['C_over_C0'])-(1-i/24))<1e-13
            for i,row in rows.items()),'Changed 30-degree amplitude schedule')
    wanted={rows[i]['x_sha256'] for i in TARGETS}
    fields, records = {}, {}
    forces={'G3':{},'G5':{}}
    source_sets=[]
    for spec in p['original_segments']:
        path=tmp/('original-'+str(spec['archive_id'])+'.zip')
        archive_download(spec,path)
        receipt=json.loads(bound(a,spec['receipt']).read_bytes())
        require(str(receipt['run'])==str(spec['run_id']) and receipt['producer']==spec['source_commit']
                and receipt['script_sha256']==file_digest(Path(producer.__file__))
                and receipt['summary_sha256']==spec['summary_sha256'],'Changed original field source')
        with zipfile.ZipFile(path) as archive:
            z=OriginalCase(archive,a.base,receipt)
            summary=json.loads(content(z,'path_segment_summary.json',receipt['summary_sha256']))
            states=summary['points']
            require(set(receipt['points'])<=set(states), 'Registered old field absent from producer summary')
            initial,final=[],[]
            for name, state in states.items():
                old=receipt['points'].get(name)
                progress=json.loads(content(z,'points/'+name+'/progress.json'))
                require(progress['field']==state['state'],'Changed producer field or progress record')
                original=progress['original']
                require(progress['embedded_K17']['old_K']==17 and progress['embedded_K17']['new_K']==90 and
                        progress['embedded_K17']['old_x_sha256']==original.get('corrected_K17_x_sha256',
                        original['original_x_sha256']), 'Changed actual pre-embedding source field')
                if old is not None:
                    require(state['state']['x_sha256']==old['x_sha256'] and state['sha256']==old['sha256']
                            and old['original_K17_x_sha256'] in
                                (original['original_x_sha256'],progress['embedded_K17']['old_x_sha256']),
                            'Changed original result, numerical field or source predictor')
                initial.append(progress['embedded_K17']['embed_x_sha256'])
                final.append(state['state']['x_sha256'])
                if not name.startswith('fixed_a30_down_i'):
                    continue
                i=int(name.split('_i')[-1])
                if i not in TARGETS:
                    continue
                require(old is not None,'Missing signed original point '+name)
                row=rows[i]
                d=json.loads(content(z,old['document'],old['sha256']))
                f=d['field']
                require(i not in fields and d['degree']==30 and d['h_mm']==.6 and d['L2_dimension']==2985
                        and d['original']['kind']=='amplitude' and d['original']['old_history']=='from-full'
                        and d['original']['index']==i and d['L2_source_qualified'] and d['original']['angle']==30
                        and f==state['state'] and f['x_sha256']==row['x_sha256']==old['x_sha256']
                        and f['member']==old['field_member'] and f['npz_sha256']==old['checkpoint_sha256']
                        and d['actual_previous_parent']['x_sha256']==old['actual_previous_x_sha256']
                        and abs(float(row['target_C_mm'])-d['target_mm'])<1e-12,
                        'Different measured same-control parent at '+name)
                fields[i]=field(z,f['member'],f['npz_sha256'],f['x_sha256'],d['node_contract'],2985)
                records[i]=dict(row=dict(degree=30,target_mm=d['target_mm']),original=d,
                    source=dict(archive=spec['archive_id'],document=old['document'],sha256=old['sha256'],
                                field=f,actual_previous_parent=d['actual_previous_parent'],
                                old_node_contract=d['node_contract']))
            source_sets.append((path,receipt,spec,initial,final))
    require(set(fields)==set(TARGETS),'Missing measured 30-degree parent')
    # The G3 bank contains zero-embedded K17 seeds, including seeds on an unrelated interrupted phase route.
    # A nonzero added radial coefficient rules out every such hit exactly, without requiring their ordering.
    k17_possible={array_digest(x) for x in fields.values()
                  if not np.any(x[:2970].reshape(11,90,3)[:,17:,:])}
    for path,receipt,spec,initial,final in source_sets:
        with zipfile.ZipFile(path) as archive:
            z=OriginalCase(archive,a.base,receipt)
            ordered_sources=[('G5','G5_corrected',final,wanted)]
            if k17_possible:
                inventory=json.loads(content(z,'G3_originals/observations.json'))
                if len(set(initial))!=inventory['distinct_x_and_thickness']:
                    # Off-route predictors can only affect a lookup if a requested final field actually lies
                    # in the K17 embedding. Recover every signed original seed to disambiguate the shard row.
                    manifest=z.directory/'run.json'
                    require(file_digest(manifest)==receipt['manifest_sha256'],'Wrong original seed owner')
                    argv=json.loads(manifest.read_bytes())['job']['args']
                    plan=a.base/argv[argv.index('--plan')+1]
                    require(file_digest(plan)==argv[argv.index('--plan-sha')+1],'Wrong original predictor request')
                    args=copy(a)
                    args.grid_dir=tmp/'original_field_grid'
                    rawroot=tmp/('predictor-identity-'+str(spec['archive_id']))
                    rawroot.mkdir(exist_ok=True)
                    _,_,nodes,_,_=producer.source.capture(args,json.loads(plan.read_bytes()),rawroot)
                    initial=[array_digest(node['seed']) for node in nodes.values()]
                ordered_sources.append(('G3','G3_originals',initial,k17_possible))
            for tag,folder,keys,lookups in ordered_sources:
                additions=bank(z,folder,keys,lookups,spec)
                for key,(g,identity) in additions.items():
                    if key in forces[tag]:
                        require(np.allclose(forces[tag][key][0],g,rtol=1e-8,atol=1e-10),
                                'Two original source banks disagree on the same field')
                    else:
                        forces[tag][key]=(g,identity)
        path.unlink()
    radial.save(a.out/'original_predictor_support.json',dict(total_requested=len(wanted),
        zero_K17_complement_candidate_hashes=sorted(k17_possible),actual_G3_hits=sorted(forces['G3']),
        actual_G5_hits=sorted(forces['G5']),source='nested.transfer embeds m-by-17-by-3 into m-by-90-by-3 with exact zeros'))
    require(set(fields)==set(TARGETS) and wanted<=set(forces['G5']),'Missing measured 30-degree field or G5 force')
    return rows,fields,records,forces
