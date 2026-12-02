"""Replay the selected-contact footprint summary from its original small numerical readbacks.

From the mechanics directory run
    python scripts/contact_footprint_summary_4f20805d.py --out /tmp/footprint.json.gz

--prepare-from accepts the original raw-report directory. It also requires
frozen-<first nine SHA characters>/contact_geometry_4f20805d.py for each of
the two numerical kernels. Normal replay only needs the committed input bundle,
manifest, comparison helper and two original run.json receipts.
"""
import argparse
import gzip
from hashlib import sha256
import inspect
import json
from pathlib import Path

import extension_audit_4f20805d as audit


HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
OLD = 'e4b17527c6418b4132090bf9dd09dffb4cdc7afade2f6c3cd69f7bad25e63525'
NEW = '9aeb66a09be03eddc2c46935439f3a98a355e724cd9dbcfb932fc41465f6f072'
EXPECTED_JSON = 'd2e521ff30096291f7b3ea79e31c9511a435c2526ed73cafdf65dae87f855e32'
EXPECTED_GZIP = 'e4502723da6d620bcda910075a3e50a0bb706b8f417ab7482f90cef5d509f135'
INPUTS = {
    'fixed-R24.json': OLD, 'fixed-R48.json': OLD, 'fixed-R96.json': OLD,
    'compliant-R24.json': OLD, 'compliant-R48.json': OLD,
    'compliant-R96-verified.json': NEW, 'compliant-R48-fallback.json': NEW,
}


def hashed(data):
    return sha256(data).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False)+'\n').encode()


def compressed(data):
    # RFC 1952 OS=Unix reproduces the original Python 3.12 single-member header.
    output = bytearray(gzip.compress(data, compresslevel=9, mtime=0))
    output[9] = 3
    return bytes(output)


def put(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name+'.tmp')
    tmp.write_bytes(content)
    tmp.replace(path)


def prepare(directory):
    raw = {name:(directory/name).read_bytes().decode() for name in INPUTS}
    kernels = {h:(directory/('frozen-'+h[:9])/'contact_geometry_4f20805d.py').read_bytes().decode()
               for h in (OLD,NEW)}
    return dict(schema='q151-selected-footprint-inputs-v1',readbacks=raw,kernels=kernels)


def source_manifest(bundle, package, base):
    raw, kernels = package['readbacks'], package['kernels']
    audit.require(set(raw)==set(INPUTS) and set(kernels)=={OLD,NEW},'Unexpected report or kernel list')
    audit.require(all(hashed(text.encode())==h for h,text in kernels.items()),'Frozen numerical kernel differs')
    sources = {}
    for case in ('fixed','compliant'):
        rid,name,artifact,ziphash = audit.SOURCES['geometry-'+case]
        file = Path('results/runs')/rid/('extension-1-'+name)/'run.json'
        receipt = audit.doc(base/file)
        audit.require(receipt['run_id']==rid and receipt['case']==name,'Incorrect original run identity')
        sources[case] = dict(receipt=str(file),receipt_sha256=audit.digest(base/file),
            source_commit=receipt['source_sha'],archive_id=artifact,archive_sha256=ziphash,
            cycle_sha256=receipt['outputs']['cycle.json']['sha256'],
            states_sha256=receipt['outputs']['states.npz']['sha256'])
    return dict(schema='q151-selected-footprint-replay-v1',bundle_sha256=hashed(bundle),
        generator_filename=HERE.name,generator_sha256=audit.digest(HERE),
        comparison_source='extension_audit_4f20805d.py:geometry_comparison',
        comparison_function_sha256=hashed(inspect.getsource(audit.geometry_comparison).encode()),
        source_receipts=sources,selected_indices=list(audit.INDICES),raw_readbacks={
            n:dict(sha256=hashed(text.encode()),numerical_script_sha256=INPUTS[n]) for n,text in raw.items()},
        archived_kernels=sorted(kernels),output_json_sha256=EXPECTED_JSON,output_gzip_sha256=EXPECTED_GZIP,
        original_compression=dict(python='3.12.16',zlib='1.3.2',level=9,mtime=0,os_byte=3))


def summarize(package, manifest):
    result = dict(scope='Frozen L1 equilibria. Local footprint and pressure integration across refinements; no equilibrium re-solve or cycle acceptance.',cases={})
    for case,source in manifest['source_receipts'].items():
        versions = {}
        def load(name):
            doc = json.loads(package['readbacks'][name])
            actual = {Path(p).name:h for p,h in doc['input_and_script_sha256'].items()}
            audit.require(actual == {'cycle.json':source['cycle_sha256'],'states.npz':source['states_sha256'],
                'contact_geometry_4f20805d.py':INPUTS[name]},'Original input hashes differ in '+name)
            for row in doc['states']:
                for pad in row['fingers']:
                    has_primary = 'peak_primary_optimizer_success' in pad['local_contact_geometry']
                    audit.require(has_primary==(INPUTS[name]==NEW),'Numerical kernel schema differs in '+name)
            versions[name] = manifest['raw_readbacks'][name]
            return doc['states']
        levels=[]
        for n in (24,48,96):
            suffix = '-verified' if n==96 and case=='compliant' else ''
            states = load(f'{case}-R{n}{suffix}.json')
            audit.require([s['index'] for s in states]==list(audit.INDICES),'Wrong selected phases')
            levels.append(states)
        extra = None
        if case=='compliant':
            fix, = load('compliant-R48-fallback.json')
            audit.require(fix['index']==levels[1][1]['index']==1,'Wrong secondary-check source')
            before = levels[1][1]['fingers'][1]['local_contact_geometry']
            after = fix['fingers'][1]['local_contact_geometry']
            audit.require(not before['peak_optimizer_success'] and after['gradient_newton_fallback']['verified'],
                          'Recorded secondary peak check differs')
            extra = dict(index=1,pad=2,primary=before,verified=after)
            levels[1][1] = fix
        lo, hi = [audit.geometry_comparison(*pair) for pair in (levels[:2],levels[1:])]
        for comparison in (lo,hi):
            rows = comparison['pads']
            comparison['maximum_resolved_relative_difference'] = {
                k:max(p['doubled_grid'][k]['relative'] or 0 for p in rows) for k in comparison['quiet_floors']}
            comparison['all_local_fields_within_gate'] = all(p['window_and_peak_verified'] and
                all(t['passes'] for t in p['doubled_grid'].values()) for p in rows)
        fine = [dict(index=s['index'],theta_deg=s['theta_deg'],direction=s['direction'],pad=j+1,
                     **{k:v for k,v in pad.items() if k!='local_contact_geometry'})
                for s in levels[-1] for j,pad in enumerate(s['fingers'])]
        rid,key,_,_ = audit.SOURCES['geometry-'+case]
        result['cases'][case] = dict(fine_local_sections=fine,case=key,run_id=rid,
            **{k:v for k,v in source.items() if k!='receipt'},raw_readbacks=versions,
            pad_peak_secondary_check=extra,n24_to_n48=lo,n48_to_n96=hi)
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=BASE)
    p.add_argument('--bundle',type=Path,default=BASE/'results/contact_footprint_inputs_4f20805d.json.gz')
    p.add_argument('--manifest',type=Path,default=BASE/'results/contact_footprint_manifest_4f20805d.json')
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--prepare-from',type=Path,help='write a bundle and manifest from original raw reports and frozen source')
    a = p.parse_args()
    if a.prepare_from:
        package = prepare(a.prepare_from)
        bundle = compressed(canonical(package))
    else:
        bundle = a.bundle.read_bytes()
        package = json.loads(gzip.decompress(bundle))
    manifest = source_manifest(bundle,package,a.base)
    if not a.prepare_from:
        audit.require(audit.doc(a.manifest)==manifest,'Input bundle, source receipt or code differs from the manifest')
    raw = canonical(summarize(package,manifest))
    out = compressed(raw)
    audit.require(hashed(raw)==EXPECTED_JSON,'Replayed numerical JSON differs from the frozen summary')
    audit.require(hashed(out)==EXPECTED_GZIP,'Gzip bytes differ; use the compressor version in the manifest')
    if a.prepare_from:
        put(a.bundle,bundle)
        put(a.manifest,(json.dumps(manifest,sort_keys=True,indent=2)+'\n').encode())
    put(a.out,out)
    print(f'{hashed(out)}  {a.out}')


if __name__=='__main__':
    main()
