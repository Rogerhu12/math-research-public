"""Release the same two physical hands from a newly measured held source field."""
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from contact_F15_30deg_fine_4f20805d import check, digest, raw, save
from contact_source_releases_measured_4f20805d import sample_parent


def difference(old, fine):
    delta = abs(old - fine)
    return dict(coarse=float(old), fine=float(fine), absolute=float(delta),
                relative_to_fine=float(delta/abs(fine)) if fine != 0 else None)


def release_both(out, shell, experiment, contact, parameters, identity, mixed, high, rule,
                 guard, field, travel, held, prior, assumed):
    path = out/held['endpoint']
    check(digest(path)==held['last_field']['state_sha256'] and raw(field)==held['final']['x_sha256']
          and raw(travel)==held['final']['d_sha256'] and len(field)==831 and not np.any(travel),
          'Different actual higher-order held endpoint')
    def restore(i):
        check(i==144, 'Unexpected original return index')
        return field.copy(),travel.copy(),dict(stationary_on_fine_rule=True,actual=held['final'],
                                               endpoint=held['endpoint'],theta_deg=0.)
    def probe(axis):
        nt,order,cap={'radial_probe':(512,3,16),'angular_probe':(256,5,32)}[axis]
        return rule(nt,order,cap,0.)
    history=SimpleNamespace(out=out,restore=restore)
    summary=dict(held_endpoint=held['endpoint'],held_ritz_summary_sha256=digest(out/'ritz_summary.json'),
                 held_spectrum=held['spectrum_head'],held_source=held['source_axes'],completed=False,releases={})
    dest=out/'nested_release_summary.json'
    save(dest,summary)
    for hand,dimension in [('waist',825),('polar',831)]:
        guard()
        state=sample_parent(history,144,hand,shell,experiment,contact,parameters,identity,mixed,high,probe,guard)
        root=out/'release_source'/('144-'+hand)
        item=dict(stage=state['stage'],complete=state.get('complete',False),
                  source=state['origin'],progress_sha256=digest(root/'progress.json'))
        summary['releases'][hand]=item
        save(dest,summary)
        if not item['complete']:
            continue
        trial=state['attempts'][state['chosen']]
        files=[trial['state'],trial['lowest_mode']]
        for filename in files:
            check(Path(filename).name==filename and digest(root/filename)==filename.removesuffix('.npz'),
                  'Different release field or mode')
        with np.load(root/files[0],allow_pickle=False) as saved:
            x,extra=saved['x'],saved['extra']
            check(x.shape==(831,) and extra.shape==((6,) if hand=='polar' else (0,))
                  and raw(x)==state['observed']['x_sha256']==trial['x_sha256']
                  and raw(extra)==state['observed']['extra_sha256']==trial['extra_sha256'],'Different release owner')
        with np.load(root/files[1],allow_pickle=False) as saved:
            mode=saved['mode']
            check(mode.shape==(dimension,) and trial['spectrum']['dimension']==dimension and
                  np.isfinite(mode).all() and abs(np.linalg.norm(mode)-1)<1.e-8,'Wrong full release mode')
        old=prior[hand]['record'];fine=state['observed']
        item.update(final_state=files[0],lowest_mode=files[1],actual=fine,shape=state['shape'],
                    full_dimension=dimension,spectrum=state['spectrum_classification'],smallest=trial['spectrum']['smallest'],
                    orbit=trial['spectrum'].get('two_sphere_axis_orbit'),source_axes=state['source_axes'],
                    faces=state['fine_faces'],face_grid=state['face_grid'],face_radial=state['radial_faces'],
                    face_angular=state['angular_faces'],old_actual=old['observed'],old_spectrum=old['spectrum'],
                    old_face_grid=old['face_grid'],old_face_source=assumed['summary_sha256'])
        item['adjacent']={k:difference(old['observed'][k],fine[k]) for k in
                    ('amplitude_ratio','C_over_C0','total_potential_J','shell_J','membrane_J','bending_J')}
        item['adjacent']['finger_N']=[difference(c,f) for c,f in zip(old['observed']['finger_N'],fine['finger_N'],strict=True)]
        item['adjacent']['finger_travel_mm']=[difference(c,f) for c,f in zip(old['observed']['finger_travel_mm'],fine['finger_travel_mm'],strict=True)]
        if tuple(old['face_grid'])==tuple(item['face_grid']):
            item['matched_face_adjacent']={k:difference(v,item['faces'][k]) for k,v in old['faces'].items()}
        else:
            item['matched_face_adjacent']=None
        save(dest,summary)
    summary['completed']=all(v['complete'] for v in summary['releases'].values())
    save(dest,summary)
    return summary['completed']
