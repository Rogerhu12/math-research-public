"""Audit official q151 free-path state ancestry and independently sampled field receipts.

Pass --receipt RUN/run.json once for coverage or twice for a point-matched
comparison. If a large summary is available only in its Actions artifact, use
--output-dir EXTRACTED_DIR for that run. Both source receipts remain authoritative.
"""
import argparse
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path


def require(value, reason):
    if not value:
        raise ValueError(reason)


def digest(buf):
    return hashlib.sha256(buf).hexdigest()


def checked(root, name, outputs):
    buf = (root/name).read_bytes()
    require(len(buf)==outputs[name]['bytes'] and digest(buf)==outputs[name]['sha256'],
            'Official output bytes differ: '+name)
    return json.loads(gzip.decompress(buf) if name.endswith('.gz') else buf)


def node(row, kind, natural):
    angle = round(row['degree'],7)
    if kind=='amplitude':
        return (row['branch'],angle,round(row['target_mm']/natural,8))
    return (row['branch'],angle)


def scalar_fields(view):
    return {**{k:view[k] for k in ('membrane_J','bending_J','shell_J')},
            **{k:hit['strain'] for k,hit in view['extrema'].items()}}


def change(x,y,k):
    scale = max(abs(x),abs(y))
    floor = 1.e-6 if k.endswith('_J') else 2.e-5
    diff = abs(x-y)
    return dict(coarse=x,fine=y,absolute=diff,relative=diff/scale if scale>floor else None,
                passed=diff<=(.02*scale if scale>floor else floor))


def raw_string(s):
    # The producer uses scalar NumPy strings, with little-endian UTF-32 payloads.
    return digest(s.encode('utf-32-le'))


def ancestry(doc, name, outputs):
    sig = doc['checkpoint_signature']
    stem = Path(name).stem.removesuffix('-'+sig[:12])
    prefix = 'states/'+stem+'-checkpoints/'+sig[:16]+'/'
    filemap = {p[len(prefix):]:v for p,v in outputs.items() if p.startswith(prefix)}
    require(len(filemap)==len(doc['states']),'Official checkpoint count differs: '+name)
    source = doc['provenance']
    contract = [source['input_sha256'],source['script_sha256'],source['parameter_sha256'],
                source['settings'],source['numpy']]
    require(digest(json.dumps(contract,sort_keys=True).encode())==sig,'Invalid path signature')
    parents, result = {}, []
    for row in doc['states']:
        b, a, idx = row['branch'],row['degree'],row['index']
        filename = f'{b}-{a:g}-{idx}.npz'
        entry = filemap[filename]
        payload = entry['npy_raw_payload_sha256']
        key = (b,a) if doc['kind']=='amplitude' else 'continuous-cycle'
        initial = f'initial-{b}-{a:g}' if doc['kind']=='amplitude' else 'natural-A'
        parent = parents.get(key,initial)
        require(raw_string(parent)==payload['parent.npy'],'Parent mismatch: '+filename)
        require(raw_string(json.dumps(row,allow_nan=False))==payload['record.npy'],'State record mismatch: '+filename)
        parents[key] = payload['x.npy']
        result.append((filename,parent,entry['sha256'],payload['x.npy']))
    return result


def analyze(path, outputs, name, source_sha):
    doc = checked(path,name,outputs)
    signed = ancestry(doc,name,outputs)
    require(doc['provenance']['source_revision']==source_sha,'Path source differs from the official receipt')
    rows = doc['states']
    kind = doc['kind']
    summary = dict(kind=kind,size=doc['size'],h_mm=doc['h_mm'],source_status=doc['status'],
        grid=[doc[k] for k in ('nr','nt','K','M')],enrichment_angles_deg=doc['raw_angles_deg'],
        C0_mm=doc['C0_mm'],path_sha256=outputs[name]['sha256'],checkpoint_signature=doc['checkpoint_signature'],
        geometry_sha256=doc['provenance']['input_sha256'],states_with_verified_record_and_parent=len(signed),
        native_stationarity_failures=sum(not r['stationary'] for r in rows),
        native_spectra_unchecked=sum(r['negative_modes'] is None for r in rows),
        native_detected_saddles=sum(bool(r['negative_modes']) for r in rows),states_read_back=0,
        entire_path_read_back=False,all_read_fields_within_tests=False,stationarity_gate=doc['stationarity_gate'])
    rbname = str(Path(name).with_suffix(''))+'-readback.json.gz'
    independent = {}
    if rbname not in outputs:
        return summary,independent
    read = checked(path,rbname,outputs)
    require(read['kind']==kind and read['request']['path_sha256']==summary['path_sha256'] and
            read['request']['checkpoint_signature']==doc['checkpoint_signature'],'Readback refers to a different path')
    require(read['producer_states']==len(rows),'Readback count differs')
    requested = read['request']['indices']
    ordinals = [r['ordinal'] for r in read['records']]
    require(len(ordinals)==len(set(ordinals)) and set(ordinals)<=set(requested),'Duplicated or unexpected readback state')
    if read['complete']:
        require(set(ordinals)==set(requested),'Requested state missing from completed readback')
    counts = Counter()
    worst = {}
    for r in read['records']:
        i = r['ordinal']
        row = rows[i]
        require((r['filename'],r['parent'],r['npz_sha256'],r['x_sha256'])==signed[i],
                f'Incorrect official coefficient/checkpoint hash at {kind} ordinal {i}')
        key = node(row,kind,doc['C0_mm'])
        require(key not in independent and (r['branch'],r['degree'],r['index'],r['target_mm'])==
                (row['branch'],row['degree'],row['index'],row['target_mm']),'Independent readback has wrong native controls')
        lo,hi = scalar_fields(r['coarse']),scalar_fields(r['fine'])
        require(lo.keys()==hi.keys() and len(hi)==9,'Energy/face extrema field coverage differs')
        tests = {k:change(v,hi[k],k) for k,v in lo.items()}
        for field,t in tests.items():
            counts['failed_'+field]+=int(not t['passed'])
            if field not in worst or t['absolute']>worst[field]['absolute']:
                worst[field]=dict(node=key,**t)
        g = r['projected_gradient_fine']
        passed = None if g is None else g['projected_inf']<=doc['stationarity_gate']
        require(all(t['passed'] for t in tests.values())==r['global_2pct'] and
                (not r['failed_regional_metrics'])==r['regional_2pct'] and
                passed==r['fine_residual_within_native_gate'],'Stored fixed-field gate flags disagree')
        ctrl = r['controls_fine']
        require(max(abs(a-b) for a,b in zip(ctrl['native_ring_C_S_mm'],[row['C_mm'],row['S_mm']],strict=True))<=1.e-7,
                'Saved material ring C/S disagrees with the reconstructed ring')
        counts['global_failed']+=int(not r['global_2pct'])
        counts['regional_failed']+=int(not r['regional_2pct'])
        counts['fine_residual_failed']+=int(passed is False)
        counts['fine_residual_unassessed']+=int(passed is None)
        if g is not None and ('fine_residual' not in worst or g['projected_inf']>worst['fine_residual']['value']):
            worst['fine_residual']=dict(node=key,value=g['projected_inf'],native=row['projected_gradient'])
        independent[key]=hi
    complete=bool(read['complete'] and set(ordinals)==set(range(len(rows))))
    summary.update(readback_sha256=outputs[rbname]['sha256'],required_ordinals=len(requested),
        requested_ordinals_finished=read['complete'],states_read_back=len(ordinals),entire_path_read_back=complete,
        field_counts=dict(counts),largest_field_differences_by_absolute_value=worst,
        all_read_fields_within_tests=bool(complete and not any(counts.values())),
        regional_data_scope='Failure names and flags retained by the producer; global quantities are recomputed.',
        fine_quadrature=read.get('readback_grids',{}).get('2'))
    return summary,independent


def run(receipt,root):
    r=json.loads(receipt.read_bytes())
    outputs=r['outputs']
    names=sorted(p for p in outputs if Path(p).name.startswith(('4f20805d-amplitude-','4f20805d-cycle-')) and p.endswith('.json'))
    require(names,'No producer path JSON was receipted; inspect the job status')
    fields,records={},{}
    for p in names:
        s,states=analyze(root,outputs,p,r['source_sha'])
        kind=s['kind']
        require(kind not in fields,'Multiple source histories of one kind require a separate receipt')
        fields[kind],records[kind]=s,states
    return dict(case=r['case'],run_id=r['run_id'],solver_step=r['solver_step'],source_sha=r['source_sha'],
                receipt_sha256=digest(receipt.read_bytes()),paths=fields),records


def pairs(reports,all_states):
    results={}
    for kind in sorted(reports[0]['paths'].keys() & reports[1]['paths'].keys()):
        a,b=[r['paths'][kind] for r in reports]
        require((a['size'],a['h_mm'],a['geometry_sha256'])==(b['size'],b['h_mm'],b['geometry_sha256']),
                'Source case or geometry differs')
        x,y=[r[kind] for r in all_states]
        common=sorted(x.keys() & y.keys())
        tally=Counter()
        worst={}
        for key in common:
            for k,v in x[key].items():
                t=change(v,y[key][k],k)
                tally[k]+=int(not t['passed'])
                if t['relative'] is not None and (k not in worst or t['relative']>worst[k]['relative']):
                    worst[k]=dict(node=key,**t)
        results[kind]=dict(common_count=len(common),only_first=len(x.keys()-y.keys()),only_second=len(y.keys()-x.keys()),
            all_common_fields_pass=bool(common and not any(tally.values())),failed_counts=dict(tally),
            worst_resolved_relative=worst,first_grid=a['grid'],second_grid=b['grid'],
            same_path_source=a['path_sha256']==b['path_sha256'])
    return results


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--receipt',action='append',required=True,type=Path)
    p.add_argument('--output-dir',action='append',type=Path)
    p.add_argument('--out',required=True,type=Path)
    a=p.parse_args()
    roots=a.output_dir or [r.parent/'output' for r in a.receipt]
    if len(a.receipt)>2 or len(roots)!=len(a.receipt):
        p.error('Supply one or two receipts and one output directory per receipt')
    reports,states=zip(*(run(p,r) for p,r in zip(a.receipt,roots)))
    data=dict(schema='q151-independent-free-path-audit-v1',source_sha256=digest(Path(__file__).read_bytes()),
        runs=reports,scope='Checks on recorded frozen states. Path step coverage, stability and branch agreement require separate decisions.',
        field_tolerances=dict(resolved_relative=.02,energy_quiet_J=1e-6,strain_quiet=2e-5))
    if len(reports)==2:
        data['matched_independent_fields']=pairs(reports,states)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    tmp=a.out.with_suffix('.tmp')
    tmp.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
    tmp.replace(a.out)


if __name__=='__main__':
    main()
