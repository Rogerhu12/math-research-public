"""Regenerate the compact original-ring 30-degree K81 center receipt from the official two source stages."""
import argparse
import hashlib
import json
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]
CASE='fold-source-a30-original-48ring-K65-to-K81-G3-G5'
RUN='47161130215'
PAIR='8b459ebce65f7e809eb147bb1099518aaac7a8e417835223c4e9b07abbed507c'
MANIFEST='5d43b64622d6778fe982d4bd29f7c46ea2d00a969e10ac9c51808e3cdc594271'
EXPECTED='feaeb29b4cdb401e71509e15d9b9796fa34b20d1e9ecc45a7df902426ad9d797'
OBS=('all_fixed_coefficients','fixed_section_lambda_min','force_N','relaxed_radial_force_N','k_N_per_mm',
     'projected_inf','energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def locked(path,sha):
    data=path.read_bytes()
    if digest(data)!=sha:raise ValueError('Changed source '+str(path))
    return json.loads(data)


def generate(base):
    root=base/'results'/'runs'/RUN/('extension-1-'+CASE)
    mf=locked(root/'run.json',MANIFEST)
    members=mf['outputs']
    pair=locked(root/'output/rule_pair.json',PAIR)
    if not (str(mf['run_id'])==RUN and mf['case']==CASE and mf['solver_step']=='success'
            and members['rule_pair.json']['sha256']==PAIR and pair['angle_deg']==30 and pair['target_K']==81
            and pair['original_control_grid']==[48,128,21,5] and pair['all_complete_fixed_sections_positive']):
        raise ValueError('Different angle, grid, section or source producer')
    producer=dict(run=RUN,case=CASE,job=144448674132,artifact=15764348841,archive_bytes=216003478,
        archive_sha256='58ce12985468d2501ae6a84a2aa0e10890e56e5ffdc4d0a9b2791fc695f61714',
        producer_sha=mf['source_sha'],entry_sha256=mf['script_sha256'],manifest_sha256=MANIFEST,pair_sha256=PAIR)
    states={}
    for order,count in ((3,328),(5,556)):
        label='G'+str(order);v=pair['centers'][label]
        folder=Path(v['checkpoint_file']).parent.parent
        pointer=str(folder/'progress.json');index=str(folder/'states/blocks/full_section/index.json')
        m=locked(root/'output'/pointer,v['progress_sha256'])
        cov=m['source_block_coverage']['full_section']
        o=m['latest_observation']
        signed=members[v['checkpoint_file']]
        if not (m['status']==v['status']=='solved' and m['mode']=='fold' and m['order']==order and
            m['K']==81 and m['M']==5 and o['fixed_section_minimum_resolved'] and
            m['checkpoint_sha256']==v['checkpoint_sha256']==signed['sha256'] and
            m['x_sha256']==v['x_sha256']==signed['npy_raw_payload_sha256']['x.npy'] and
            v['progress_sha256']==members[pointer]['sha256'] and cov['index_sha256']==members[index]['sha256'] and
            cov['completed_blocks']==count and o['all_fixed_coefficients']==2680 and
            all(v[k]==m[k] for k in ('h_mm','C_mm')) and all(o[k]==v['observation'][k] for k in OBS)):
            raise ValueError('Stage identity, full section or included observations changed '+label)
        states[label]=dict(h_mm=v['h_mm'],C_mm=v['C_mm'],x_sha256=v['x_sha256'],member=v['checkpoint_file'],
            npz_sha256=v['checkpoint_sha256'],G_progress_sha256=v['progress_sha256'],
            full_H_index_sha256=cov['index_sha256'],source_blocks=count,**{k:o[k] for k in OBS})
    result=dict(production=producer,angle_deg=30,M=5,same_original_grid=pair['original_control_grid'],
        source_plan_sha256=pair['source_plan_sha256'],measurement_level_K=81,source_equilibria=states,
        same_x_on_both_source_rules=pair['same_field_G3_G5'],same_original_ring_K65_K81=pair['same_ring_K65_K81'],
        h_adjacent_2pct=pair['h_only_adjacent_2pct'],source_center_h_adjacent_2pct=pair['source_center_h_adjacent_2pct'],
        K81_side_points_measured=pair['source_side_brackets_verified'],independent_angular_order_verified=False,
        checkpoint_vectors_reopened=False)
    data=(json.dumps(result,indent=2,ensure_ascii=False)+'\n').encode()
    if digest(data)!=EXPECTED:raise ValueError('Regenerated receipt differs from the measured version')
    return data


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=BASE)
    p.add_argument('--out',type=Path,default=BASE/'results/free_shell_fold_a30_original48_K81_actual_center_received_4f20805d.json')
    a=p.parse_args()
    a.out.write_bytes(generate(a.base))
    print(EXPECTED,a.out)
