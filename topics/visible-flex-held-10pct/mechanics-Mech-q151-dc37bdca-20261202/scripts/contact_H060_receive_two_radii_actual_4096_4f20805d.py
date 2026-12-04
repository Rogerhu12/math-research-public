"""Read the two actual saved 4185-direction pressure states from the official signed run artifact."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile
import numpy as np
from contact_F15_30deg_fine_4f20805d import check,digest,raw,save
from contact_source_path_inputs_4f20805d import member,raw_arrays
from contact_H060_two_radii_continue_actual_4096_4f20805d import read_budget_state


def receive(plan,manifest,archive):
    reg=plan['actual'];p,s=read_budget_state(reg,None,verified=(manifest,archive))
    r=json.loads(manifest.read_bytes());fields=[]
    with ZipFile(archive) as z:
        stage=json.loads(member(z,r,'nested_reference.json'));fail=json.loads(member(z,r,'failure_small.json'))
        for name,shape in (('B',(72,72)),('C',(4113,72)),('shell_work',(72,))):
            ref=stage['arrays'][name];arr=raw_arrays(z,r,ref['path'])['values']
            check(arr.shape==shape and raw(arr)==ref['raw_sha256'] and reg['joined_arrays'][ref['path']]==ref['npz_sha256'],
                  'Different captured natural border or original virtual work')
        for state in (p['previous'],p['state_sha256']):
            key='states/'+state+'.npz';arr=raw_arrays(z,r,key);m=json.loads(arr['metadata'].item());obs=m['observed']
            check(r['outputs'][key]['sha256']==state and m['model_contract']==p['model_contract'] and
                  raw(arr['x'])==obs['x_sha256']==m['x_sha256'] and arr['x'].shape==(4191,) and m['rule']=='g5t4096' and
                  np.array_equal(arr['d'],np.zeros(2)) and raw(arr['d'])==m['d_sha256']==obs['d_sha256'] and
                  obs['proper_pose'] and obs['constraint_residual']<1e-7,'Changed actual accepted pressure iterate')
            fields.append(dict(state_member=key,sha256=state,observed=obs))
        check(fields[-1]['observed']==p['observed'] and fields[1]['observed']['total_potential_J']<=fields[0]['observed']['total_potential_J'],
              'Different final accepted source state')
    return dict(official=reg,measured_source=s['source'],old_dimensions=s['old_dimensions'],new_dimensions=s['new_dimensions'],
                contact=s['contact'],old_loaded_spectrum=s['old_spectrum'],initial=s['initial'],retained_work_inf=s['first_4149_inf'],
                additional_work_inf=s['added_36_inf'],initial_shell_traversals=s['initial_full_shell_traversals'],accepted_states=fields,
                natural_border_arrays=stage['arrays'],stop=dict(error=fail['error'],message=fail['message']),
                complete_new_equilibrium=False,complete_new_spectrum=False,complete_new_same_grid_peaks=False,
                scope='The saved coefficient vectors are accepted descent iterates. The final full source residual exceeds 2e-5. The pointwise strain extrema here come from integration, before an independent matched peak read.')


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','official-manifest','zip','out'):ap.add_argument('--'+name,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True);a=ap.parse_args()
    check(digest(a.plan)==a.plan_sha256,'Different signed source plan')
    a.out.parent.mkdir(exist_ok=True,parents=True);save(a.out,receive(json.loads(a.plan.read_bytes()),a.official_manifest,a.zip))
