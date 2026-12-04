"""Load each registered synchronous first-turn state and the separate second-turn state at the largest measured same-angle displacement."""
import json
import numpy as np

from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_measured_native_phase_groups_4f20805d import actual_native as first_turn
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def actual_native(plan,folder):
    parents,states,donor=first_turn(plan,folder)
    sel=BASE/plan['measured_selection'];check(digest(sel)==plan['selection_sha256'],'Different signed two-turn selection')
    cases=json.loads(sel.read_bytes())['cases']
    for fi in plan['fixtures']:
        o=cases[fi]['second_representative'];source=cases[fi]['second_source'];i=o['index']
        same=states[fi+'-'+str(i)]
        run,pack=archive(source,folder)
        with pack as z:
            path=o['member'];a=raw_arrays(z,run,path);x,d=a['x'],a['d'];rec=json.loads(a['record'].item())
            s=json.loads(member(z,run,'native_second_cycle_summary.json'))
        owner=rec['owner'];row=rec['current'];shape=rec['comparison']['six_jet_material_weighted_rms']
        check(s['continuing_fixture']==fi and run['outputs'][path]['sha256']==o['member_sha256'] and
              owner['physical_first_zip']==cases[fi]['native_source']['zip_sha256'] and
              owner['fixture']==fi and owner['index']==row['index']==same['origin']['index']==i and owner['previous_state']==o['predecessor'] and
              owner['theta_deg']==row['theta_deg']==same['origin']['theta_deg']==o['theta_deg'] and
              raw(x)==rec['x_sha256']==o['x_sha256'] and raw(d)==rec['d_sha256']==o['d_sha256'] and
              raw(same['x'])==o['corresponding_first_x_sha256'] and raw(same['d'])==o['corresponding_first_d_sha256'] and
              np.array_equal(d,[v['center_travel_mm'] for v in row['fingers']]) and
              shape==o['six_jet_component_RMS'] and shape[0]==o['same_index_world_material_RMS_mm'] and
              x.shape==(627,) and d.shape==(2,) and row['stationary'] and row['proper_pose'],'Wrong actual second-turn field '+fi)
        states[fi+'-second-'+str(i)]=dict(x=x,d=d,origin=o,fixture=fi,original=row,source_archive=source)
    return parents,states,donor
