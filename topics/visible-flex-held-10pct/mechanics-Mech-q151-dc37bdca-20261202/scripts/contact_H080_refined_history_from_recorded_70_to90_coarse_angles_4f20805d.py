"""Follow the measured 70–90 degree H080 branch using the original stored coarse controls."""
import argparse
from hashlib import sha256
import inspect
import json
from pathlib import Path
import subprocess
import traceback
from unittest.mock import patch

import contact_H080_soft_sync_actual70_to90_step2p5_4f20805d as previous

HERE=Path(__file__).resolve()
check=previous.check


def run(a):
    check(previous.digest(a.segment)==a.segment_sha256,'Changed fine-segment registration')
    plan=json.loads(a.segment.read_bytes())
    reference=plan['original_stop']
    path=previous.chronology.previous.BASE/reference['path']
    raw=(path.read_bytes() if path.is_file() else subprocess.run(
        ['git','show',reference['publication']+':./'+reference['path']],
        cwd=previous.chronology.previous.BASE,check=True,stdout=subprocess.PIPE).stdout)
    check(len(raw)==reference['bytes'] and sha256(raw).hexdigest()==reference['sha256'],
          'Different original angle-check diagnostic')
    stop=json.loads(raw)
    check(stop['segment_sha256']==plan['previous_segment'] and stop['root70']==plan['root70']
          and stop['fine_nodes']==[] and stop['local_pointer'] is None and
          stop['failures']['failure_held_angle_refinement.json']['message']=='Different original coarse ancestry or actual state',
          'The original refined history stopped at a different state')
    # The source archive and its formal readback retain the original binary64 angles.
    # The coarse physical producer itself uses |theta_deg - 5*i| < 1e-10.
    body=inspect.getsource(previous.segment)
    edits=[
        ("row['theta_deg']==doc['theta_deg']==5.*i",
         "row['theta_deg']==doc['theta_deg']==p['coarse_source_degrees'][i] and abs(doc['theta_deg']-5.*i)<1e-10"),
        ("    accepted=original['accepted']", "    from contact_639_same_control_measured_material_secant_4f20805d import with_material_secants,keep_step_audit\n"
         "    correct=with_material_secants(correct)\n    accepted=original['accepted']"),
        ('            def log(row):','            def log(row):\n                keep_step_audit(work,i,row)')]
    for old,new in edits:
        check(body.count(old)==1,'Changed original refined history')
        body=body.replace(old,new)
    segment_scope=dict(previous.segment.__globals__)
    exec(compile(body,str(HERE)+'::same_source_angles','exec'),segment_scope)
    search=previous.chronology.install_search
    install_body=inspect.getsource(search)
    anchor='    from contact_639_previous_accepted_G5_material_4f20805d import install as carry'
    replace='    from contact_639_original_gap_armijo_contact_energy_bound_4f20805d import install as carry'
    check(install_body.count(anchor)==1,'Changed original post-freeze search installation')
    scope=dict(search.__globals__)
    exec(compile(install_body.replace(anchor,replace),str(HERE)+'::original_material_search','exec'),scope)

    def configure(stack,args,registration):
        scope['install_search'](stack,args,registration)
        from contact_639_current_contact_on_chronological_chord_4f20805d import install_chord
        install_chord(stack)

    with patch.object(previous,'HERE',HERE),patch.object(previous,'segment',segment_scope['segment']), \
         patch.object(previous.chronology,'install_search',configure):
        return previous.run(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('registration','resume','segment','cache','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    for key in ('registration','resume','segment'):parser.add_argument('--'+key+'-sha256',required=True)
    parser.add_argument('--segment-resume',type=Path);parser.add_argument('--segment-resume-sha256')
    parser.add_argument('--through-index',type=int,default=144,choices=(144,))
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4);parser.add_argument('--minutes',type=float,default=270.)
    a=parser.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        previous.chronology.previous.shared.save(a.out/'failure_held_angle_refinement.json',dict(
            type=type(exc).__name__,message=str(exc)[:500],trace=traceback.format_exc()[-4500:]))
        raise
