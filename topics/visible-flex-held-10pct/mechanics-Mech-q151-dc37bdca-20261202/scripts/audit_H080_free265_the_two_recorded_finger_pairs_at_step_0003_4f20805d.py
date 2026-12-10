"""Reproduce the saved and replayed 265 degree finger forces without a shell evaluation.

Run this file from any directory of the registered checkout. It reads only
the complete signed JSON observations. Live use additionally checks the
actual binary64 arrays, and never assigns a historical value to a new force.
"""
from hashlib import sha256
import json
from math import isfinite, ulp
from pathlib import Path
from struct import pack

BASE=Path(__file__).resolve().parents[1]
REPORT_629=["results/runs/48511871437/extension-1-H080-free265-resume-step-0003-and-1937-paired-tiles/output/search/registered_later_0003_replays/48511871437_1/readback.json",37540,"25cdfb982e92993ed6f91cda75f40640811b25f072b7675630273b60cb29b422"]
PARENT_626=["results/runs/48507721446/extension-1-read-H080-free265-after-second-parent-and-505-paired-tiles/output/actual_H080_neighbour_new_coordinates_field_and_material_searches.json",37938,"4bb263da5f8ff7aaa2dd6717a5cfabff4143160fd87322a4ab781cc6f56a5fb6"]
MATERIAL_626=["results/runs/48507721446/extension-1-read-H080-free265-after-second-parent-and-505-paired-tiles/output/H080_new_coordinate_material_0000.json",15699,"039066396cc0f394c227f9a982a8d3d7a604dccbdc6e4c7c6088df863ad5f0a5"]
UPDATES_626=["results/runs/48507721446/extension-1-read-H080-free265-after-second-parent-and-505-paired-tiles/output/H080_new_coordinate_accepted_0000.json",1605,"9ff80d970b1e22266b1f652a164110102b20f30dda9194cf20e328997e247233"]
SPEC=["parameters/H080_free265_registered_parent_0003_and_pending_material_4f20805d.json",1806,"d57f7675d237d9c64a3c136e4a29cf041a42a8dd0a5c7dbd0baccbe3d1c6a72a"]
OLD_PLAN=["parameters/contact_H080_free265_resume_step_0003_and_1937_paired_tiles_4f20805d.json",20063,"c96ee1262795cd69a1355a4f528a06235f2436265e42b4f06648b397ccb408f6"]
OLD_JOB=["parameters/contact_H080_free265_resume_step_0003_and_1937_paired_tiles_4f20805d_job.json",506,"ed22b612fd71130c5a69cec678d1f7e9feaa3658f0b3b50922c363befe1175b4"]
SOURCE_629='1c29cf59878a6d4833d7394d23a1a5803974afc6'
OLD_ANCHOR=["search/states/ffba45c5eaaffa29600ff6729999d80b331445ccb653b9147de73e8ac3295b95.npz",100500,"ffba45c5eaaffa29600ff6729999d80b331445ccb653b9147de73e8ac3295b95"]
KEY='registered_further_parent_0003'
FORCE_KEYS=('contact_travel_exact','travel_total_exact')
FIELDS={'material_traversals_unchanged','saved_shell_unchanged','travel_total_exact',
        'contact_travel_exact','replay_repeated_exact','contact_compatible','physical_compatible',
        'energy_compatible','energy_repeat_exact','original_pose','same_operator'}
SCHEMA='q151-H080-free265-exact-observed-two-finger-pairs-v1'


def require(value, message):
    if not value:
        raise ValueError(message)


def signed(ref):
    path,n,digest=ref
    body=(BASE/path).read_bytes()
    require(len(body)==n and sha256(body).hexdigest()==digest,'Different observation: '+path)
    return json.loads(body)


def pair(values):
    require(len(values)==2 and all(isfinite(v) for v in values),'Invalid two-finger array')
    return pack('<dd',*values)


def digest(values):
    return sha256(pair(values)).hexdigest()


def observed(doc,label,arrays=None):
    obs=doc[label+'_observation']
    actual=doc['force_payload']
    x=obs['x_sha256']
    d=obs['finger_travel_mm']
    gd=[-f for f in obs['finger_N']]
    total=obs['original_scale']['details']['travel_total']
    calculated=[gd[j]+d[j] for j in range(2)]  # 1 N/mm at the registered compliant fixture
    prefix='' if label=='saved' else label+'_'
    kct='gd' if not prefix else prefix+'contact_travel'
    kt=prefix+'travel'
    require(x==actual['x'] and obs['operator_identity']==doc['coordinates']['operator'] and
            digest(d)==obs['d_sha256']==actual['d'] and digest(gd)==actual[kct] and
            digest(total)==obs['travel_total']==actual[kt] and pair(calculated)==pair(total),
            'Different signed displacement, contact derivative or total derivative')
    if arrays is not None:
        for k,val in (('d',d),(kct,gd),(kt,total)):
            a=arrays[k]
            require(a.shape==(2,) and a.dtype.str=='<f8' and a.tobytes()==pair(val),
                    'Different force member: '+k)
    return dict(d_mm=d,gd_N=gd,total_N=total,d_raw=digest(d),
                gd_raw=digest(gd),total_raw=digest(total),
                d_binary64=[float(v).hex() for v in d],gd_binary64=[v.hex() for v in gd],
                total_binary64=[float(v).hex() for v in total])


def inspect_three(doc,arrays=None):
    state,live,repeat=(observed(doc,k,arrays) for k in ('saved','live','repeated'))
    require(live==repeat and live['d_raw']==state['d_raw'],'Different repeated pair or trial displacement')
    diff=[b-a for a,b in zip(state['gd_N'],live['gd_N'])]
    dt=[b-a for a,b in zip(state['total_N'],live['total_N'])]
    require(pair(diff)==pair(dt) and
            pair(dt)==pair(doc['original_scale_difference']['details']['travel_total']) and
            doc['checks']['contact_travel_exact'] is (state['gd_raw']==live['gd_raw']) and
            doc['checks']['travel_total_exact'] is (state['total_raw']==live['total_raw']),
            'Different compensated residual, retained sign or exact comparison')
    return dict(saved=state,live=live,repeated=repeat,difference_N=dt,
                difference_in_saved_contact_spacings=[v/ulp(a) for v,a in zip(diff,state['gd_N'])],
                difference_in_saved_total_spacings=[v/ulp(a) for v,a in zip(dt,state['total_N'])])


def reference():
    doc=signed(REPORT_629)
    prior=signed(PARENT_626)
    spec=signed(SPEC)
    producer=doc['producer']
    require((producer['run_id'],producer['run_attempt'],producer['source_commit'],producer['degree'])==
            (48511871437,1,SOURCE_629,265) and producer['plan']==OLD_PLAN[::2] and
            producer['job']==OLD_JOB[::2] and doc['policy']==SPEC[::2] and
            doc['entry']==producer['entry']==signed(OLD_PLAN)['entry'] and
            signed(OLD_JOB)['name']==producer['case'] and
            prior['archive_read_complete'] is True and prior['original_archive']==spec['source']['archive'] and
            spec['source']['readback']==PARENT_626[::2] and spec['material_readback']==MATERIAL_626[::2] and
            spec['degree']==265 and spec['index']==3 and
            prior['current']['accepted_new_steps']==3 and
            prior['current']['source']==doc['anchor_state']==spec['state']==OLD_ANCHOR and
            prior['current']['actual']==doc['saved_observation'] and
            doc['saved_observation']['original_scale_stationary'] is False and
            doc['qualified'] is False and set(doc['checks'])==FIELDS and
            {k for k,v in doc['checks'].items() if v is not True}==set(FORCE_KEYS) and
            doc['material_traversals']==0 and doc['energy']['ordinary_difference_Nmm']==0.,
            'Different original 629 same-point evidence')
    row,=[v for v in signed(MATERIAL_626)['records'] if v['member']==spec['work']]
    require(row['done']==1937 and row['total']==4436 and row['owner']['index']==3 and
            row['owner']['parent']==OLD_ANCHOR[2] and row['owner']['operator']==doc['coordinates']['operator']
            and row['owner']['alphas']==[1.,.5],'Different retained work')
    r=inspect_three(doc)
    require(r['difference_N']==[2.**-48,0.] and
            r['difference_in_saved_contact_spacings']==[2.,0.] and
            r['difference_in_saved_total_spacings']==[524288.,0.],
            'Different two recorded pairs')
    return doc,dict(schema=SCHEMA,source_629=REPORT_629,source_626=PARENT_626,material_626=MATERIAL_626,
          original_state=OLD_ANCHOR,original_work=spec['work'],owner=row['owner'],done=row['done'],
          equation='gd = -finger_N; travel = gd + 1 N/mm * d in binary64; two signed components',
          exact_629_checks=doc['checks'],original_629_qualified=doc['qualified'],observations=r,
          new_material_integrations=0,scientific_acceptance=None)


def classify(doc,arrays):
    old,proof=reference()
    checks=doc['checks']
    require(doc['anchor_state']==OLD_ANCHOR and doc['coordinates']==old['coordinates'] and
            doc['saved_observation']==old['saved_observation'] and doc['policy']==old['policy'] and
            doc['producer']['degree']==265 and set(checks)==FIELDS and
            doc['qualified'] is all(checks.values()) and doc['saved_arrays_replaced'] is False and
            doc['original_trial_acceptance_unchanged'] is True and
            all(doc['force_payload'][k]==old['force_payload'][k] for k in
                ('x','d','gs','gc','gd','physical','travel')),'Different registered anchor')
    current=inspect_three(doc,arrays)
    known=proof['observations']
    require(current['saved']==known['saved'],'Different retained finger payload')
    # Exact joint membership: never combine components from different observations.
    which=('saved' if current['live']==known['saved'] else
           'replayed_629' if current['live']==known['live'] else None)
    ok=(which is not None and all(checks[k] is True for k in FIELDS.difference(FORCE_KEYS))
        and doc['material_traversals']==0
        and all(doc[k+'_observation']['original_scale_stationary'] is False for k in ('saved','live','repeated')))
    return dict(schema=SCHEMA,limited_to=OLD_ANCHOR,reference_629=REPORT_629,
                measured=current,matched_joint_record=which,exact_contact_and_total=all(checks[k] for k in FORCE_KEYS),
                original_qualification=doc['qualified'],resume_from_registered_parent=bool(ok),
                original_scientific_checks_retained=True,numerical_tolerance_added=False,
                purpose='Recover the exact pending physical pair at this one anchor only; no trial or equilibrium decision')


if __name__=='__main__':
    print(json.dumps(reference()[1],sort_keys=True,indent=2,allow_nan=False))
