"""Continue the one measured 30-degree common-material state from its original position, gradient and inverse."""
import json
import shutil
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np
import amplitude_H010_low30_joint_material_relaxation_4f20805d as original
import amplitude_half_fields_original_BFGS_step_memory_4f20805d as memory
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archives
from amplitude_archived_canonical_material_frame_4f20805d import bind

radial, require = original.radial, original.require
ENTRY = Path(__file__)
PARAMETERS = ['parameters/amplitude_H010_one_low30_joint_field_from_actual_iteration95_4f20805d.json', '892bed0ac3134c7c4179d09d14fe3644b0233039a4c28b7e8cf377ff4bebed1d']


def read(a, spec):
    path = a.base/spec[0]
    require(radial.sha(path) == spec[1], 'Different registered source '+spec[0])
    return json.loads(path.read_bytes())


def recover(a, contract, tmp):
    if a.resume:
        return bind(original.restore,__file__=str(ENTRY))(a,contract,tmp)
    p = read(a, PARAMETERS)
    reg = read(a, p['original_archive_registration'])
    recorded = read(a, p['measured_state'])
    require(a.plan_sha == reg['producer_request'][1] and radial.sha(Path(original.__file__)) == reg['producer_entry'][1]
            and radial.sha(Path(archives.__file__)) == reg['archive_reader'][1] and
            recorded['archive_sha256'] == reg['archive_sha256'] and recorded['joint_contract'] == contract and
            recorded['progress_status'] == 'G3_iteration_budget' and not recorded['G3_valid'] and
            recorded['state']['iteration'] == 95 and recorded['numeric_checkpoint']['same_as_current_field']
            and recorded['numeric_checkpoint']['has_BFGS_inverse'] and recorded['comparison'] is None,
            'Different common-space point or numerical predecessor')
    archive = Path(tmp)/'one_low30_original.zip'
    archives.archive_download(reg,archive)
    with ZipFile(archive) as z:
        members = z.namelist()
        require(len(members) == len(set(members)), 'Duplicate numerical member')
        for name,reg_item in recorded['raw_identity'].items():
            data = z.read(name)
            require(len(data) == reg_item['bytes'] and archives.digest(data) == reg_item['sha256'],
                    'Different registered member '+name)
        for name in members:
            if name.endswith('/') or not (name in ('joint_identity.json','border.npz') or
                                          name.startswith(('point/','work/'))):
                continue
            rel=Path(name)
            require(not rel.is_absolute() and '..' not in rel.parts,'Invalid archived state path')
            target=a.out/rel
            target.parent.mkdir(parents=True,exist_ok=True)
            with z.open(name) as f, target.open('wb') as dest:
                shutil.copyfileobj(f,dest,4*1024*1024)
    archive.unlink()
    state = recorded['state']
    witness = recorded['witness']
    cache = recorded['numeric_checkpoint']
    require(radial.sha(a.out/state['member']) == state['npz_sha256'] and
            radial.sha(a.out/witness['file']) == witness['sha256'] and
            radial.sha(a.out/cache['npz']) == cache['sha256'] and
            radial.sha(a.out/'border.npz') == recorded['natural_border']['archive']['sha256'] and
            cache['owner']['physical_state_sha256'] == state['x_sha256'],
            'Different state, observed six jets, preconditioner or natural border')
    with np.load(a.out/cache['npz'],allow_pickle=False) as numeric:
        require(radial.digest(numeric['gradient']) == cache['gradient_sha256'] and
                radial.digest(numeric['inverse']) == cache['inverse_sha256'],'Changed actual saved numerical arrays')
    radial.save(a.out/'original_low30_iteration_95.json',dict(field=state,numerical_owner=cache['owner'],
                G3_projected_inf=recorded['G3']['projected_inf'],archive_sha256=reg['archive_sha256']))


def run(a, plan, tmp):
    config=read(a,PARAMETERS)
    require(radial.sha(Path(memory.__file__))==config['search_memory'][1] and
            radial.sha(Path(original.search.__file__))==memory.ORIGINAL,'Changed source-search program')
    # After a successful PCG step, keep using the last two ordinary BFGS step lengths
    # to decide if the next ordinary direction needs the existing source HVP.
    source=original.search
    first='        if j==2 or relative<=.25:'
    curvature=memory.change(source.krylov,first,
        "        if j==0 and .5<=alpha<=2.:\n"
        "            return None,log,'current G3 curvature supports the ordinary BFGS unit trial'\n"+first,{})
    trace="previous=[row['accepted_step'] for row in rec['history'][-4:] if 'accepted_step' in row]"
    adapter=memory.change(source.adapter,trace,"previous=ordinary_steps(rec['history'])",
                          dict(ordinary_steps=memory.ordinary_steps,krylov=curvature,__file__=__file__))
    search=SimpleNamespace(**dict(vars(source),adapter=adapter))
    return bind(original.run,restore=recover,search=search,__file__=__file__)(a,plan,tmp)


if __name__=='__main__':
    bind(original.joint.main,run=run)()
