"""Read the last saved free-annulus iterate and finish only its missing independent report."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile
import numpy as np
from r935_free_rotational_profile_on_an_annulus_between_two_actual_planar_ports import Rotor,signature
from r935_static_annulus_physical_shell_and_all_relative_cap_angles import Closed,measure
from r935_freeze_the_selected_static_rotor_metric_and_refine_the_complete_physical_family import Ledger,save,weld


def main(args):
    cfg=json.loads(args.config.read_text());zpath=args.archive
    if hashlib.sha256(zpath.read_bytes()).hexdigest()!=args.digest:raise ValueError('different parent artifact')
    with zipfile.ZipFile(zpath) as z:
        members=z.namelist()
        summary=next(k for k in members if k.rsplit('/',1)[-1]=='summary.json')
        old=json.loads(z.read(summary));meshes=[k for k in members if k.endswith('.ply')]
        if len(meshes)!=3:raise ValueError('three previous meshes required')
    if old.get('final') is not None:raise ValueError('unexpected completed independent payload')
    desc=old['reference']['descriptor'];target=old['reference']['sha256']
    if signature(desc)!=target or target!=args.target or desc['body']!=cfg['body']:raise ValueError('different fixed material')
    R=Rotor(cfg['body']);fixed=np.asarray([float.fromhex(x) for x in desc['coefficients_hex']])
    ac=[[x['accepted_controls'] for x in old[phase] if 'accepted_controls' in x] for phase in ('design','refinement')]
    if [len(x) for x in ac]!=[14,11] or not np.array_equal(ac[0][-1],fixed):raise ValueError('different retained physical history')
    q=np.asarray(ac[1][-1]);hold=Closed(R,cfg['validation']);book=Ledger()
    ts=np.asarray(cfg['validation_phases'])*np.pi
    obs=book.call('rebuild the missing independent report from the true last retained shape',lambda:measure(hold,q,fixed,ts,cfg)[0])
    seams=book.call('rebuild two missing port checks',lambda:weld(R,q))
    y=np.linspace(0.,1.,cfg['saved_radial_count'])
    M=book.call('rebuild the material radial display from the retained definition',lambda:R.frozen(y,fixed))
    out=args.output;out.mkdir(parents=True,exist_ok=True)
    current=dict(target=target,descriptor=desc,controls=q.tolist(),independent=obs,seams=seams,
                 radial_display=[y.tolist(),M.tolist()],accepted_design=len(ac[0]),accepted_refinement=len(ac[1]),
                 old_calls_through_last_saved_trial=old['calls'],old_exclusive_ns_through_last_saved_trial=old['exclusive_ns'],
                 recovered_meshes=meshes,new_calls=book.counts,new_exclusive_ns=book.ns,
                 samples_only=True,qualified=False,original_scientific_time_after_final_checkpoint_unknown=True)
    save(out/'retained.json',current)
    keys=['eta','D','k_tau','k_at','all_angle_squared_ball_min','ball_pair','registered_lower_over_sampled_D','metric_peak']
    print('RECOVERED_STATIC_ROTOR',target,'accepted',*[len(x) for x in ac],json.dumps({k:obs[k] for k in keys}),seams,
          'old fee through checkpoint',sum(old['calls'].values()),sum(old['exclusive_ns'].values()),
          'new recovery',sum(book.counts.values()),sum(book.ns.values()),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--archive',type=Path,required=True);ap.add_argument('--config',type=Path,required=True)
    ap.add_argument('--digest',required=True);ap.add_argument('--target',required=True);ap.add_argument('--output',type=Path,required=True)
    main(ap.parse_args())
