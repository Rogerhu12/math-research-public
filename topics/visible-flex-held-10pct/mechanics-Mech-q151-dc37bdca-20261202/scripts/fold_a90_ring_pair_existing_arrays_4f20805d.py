"""Load the signed K65 physical operators and a previously saved natural metric for an adjunct ring observation."""
import argparse
import hashlib
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace

import amplitude_multithickness_registered_sweeps_4f20805d as saved
import amplitude_nested_spectrum_4f20805d as archive
import fold_K65_angular_saved_inputs_4f20805d as inputs
import fold_a90_K65_same_field_ring_observations_4f20805d as ring
import fold_source_center_4f20805d as fold

radial=ring.radial
require=ring.need


def signed(base,entry):
    path=base/entry['path']
    require(radial.sha(path)==entry['sha256'],'Changed signed material reference '+entry['path'])
    return json.loads(path.read_bytes())


def metric(a,spec,tmp,model):
    run,att,case,_,_=spec['producer'].split('/')
    file=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    raw=file.read_bytes()
    sha=hashlib.sha256(raw).hexdigest()
    if 'manifest_sha256' in spec:
        require(sha==spec['manifest_sha256'],'Changed existing reference-matrix manifest')
    else:
        obj=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
        require(len(raw)==spec['manifest_bytes'] and obj==spec['manifest_git_blob_sha1'],'Wrong existing reference Git object')
    m=json.loads(raw)
    require(m['case']==case and str(m['run_id'])==run and m['source_sha']==spec['source_sha'] and
            m['script_sha256']==spec['entry_sha256'],'Unrecognized native metric publisher')
    prefix='reference_matrices/'+spec['identity']+'/'
    names=[n for n in m['outputs'] if n.startswith(prefix)]
    proof,pointer=archive.fetch_members(a,spec['producer'],names+['source_restore.json'],tmp)
    require(pointer['members'][prefix+'index.json']==spec['index_sha256'] and
            pointer['members']['source_restore.json']==spec['material_replay_sha256'],'Changed native-matrix identity')
    r=json.loads((proof/'source_restore.json').read_bytes())
    mats,audit=saved.take_metric(proof,spec['identity'],model.size)
    H=mats['direct']
    require(set(mats)=={'direct'} and radial.digest(H)==r['native_reference_sha256']==spec['matrix_sha256'] and
            r['reference_thickness_mm']==audit['reference_h_mm']==a.fold_plan['seed_h_mm'] and
            r['native_metric_three_action_relative']<=1e-8,'Wrong physical reference origin or verified matrix')
    return H,dict(spec,verified_manifest_sha256=sha,source_reference_replay_relative=r['native_metric_three_action_relative'])


def run(a,p,tmp):
    angular=signed(a.base,p['physical_64_source'])
    a.fold_plan=signed(a.base,dict(path=angular['fold_plan'],sha256=angular['fold_plan_sha256']))
    a.plan_sha=angular['fold_plan_sha256']
    require(a.fold_plan['angle_deg']==90 and a.fold_plan['original_grid']==[64,128,25,5] and
            angular['K']==65 and angular['original_ring']==[64,128] and
            all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),'Wrong retained physical shell or ring reader')
    parents=inputs.recover(a,angular,tmp)
    proof48=p['other_original_measurement']
    other=signed(a.base,proof48)
    require(other['original_ring_q']==p['q48'] and parents[5]['m']['original_ring_q']==p['q64'],
            'The two authenticated latitudes differ from this requested comparison')
    base=fold.FreeShell(a.cache,*a.fold_plan['original_grid'],a.fold_plan['seed_h_mm'],grid_dir=a.grid_dir/'original64')
    model=fold.nested_shell(base,65)
    model._geom=fold.Q151Geometry.from_cache(a.cache)
    H,origin=metric(a,p['existing_H0'],tmp,model)
    model._reference=H
    solver=fold.PathSolver(model,SimpleNamespace(stationarity=2e-5,maxiter=0))
    report=ring.evaluate(model,solver,parents,other,proof48,origin)
    report['source_control_reference']=p['physical_64_source']
    report['request_sha256']=a.request_sha
    radial.save(a.out/'same_field_two_original_material_rings.json',report)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for n in ('cache','grid-dir','out','request'):
        parser.add_argument('--'+n,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=parser.parse_args()
    if not a.request.is_absolute():a.request=a.base/a.request
    require(radial.sha(a.request)==a.request_sha,'Changed comparison request')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
        run(a,json.loads(a.request.read_bytes()),Path(tmp))
