"""Reopen the material frame already measured at each angle before changing the shell thickness."""
from unittest.mock import patch

import fold_a30_K81_M11_connected_roots_with_the_measured_retained_coordinates_4f20805d as k81
import fold_a60_M11_actual_connected_pair_at_the_measured_wall_4f20805d as chord


def registered_frame(a, p, tmp):
    center = k81.original.route.center
    request = center.physical.verified(a, p['frame_registration'])
    k81.require(all(k81.radial.sha(a.base / name) == sha for name, sha in request['operators'].items()),
                'Different original material frame or solver')
    if p['degree'] == 30:
        own = k81.own
        receipt = own.original.checked(a, request['added_work'])
        measured = k81.document(a.base, receipt['inputs']['sources']['report'])
        test = '    require(len(add)==972 and np.array_equal(new[4][keep,:4648],old[4])'
        frames = own.adapter.translated(own.frames, [(test,
            '    old = stored_retained(a, old, new, keep, add)\n' + test)],
            stored_retained=lambda args, old, new, keep, add: k81.recover_retained(args, measured, old, new, keep, add))
        with patch.object(own, 'frames', frames):
            _, _, _, old, new, keep, add, _, _ = k81.original.archive.material_work(a, request, tmp)
        return dict(old=old, new=new, keep=keep, add=add, embed=own.space.angular.embed, chord_index=None,
                    solver=k81.original.material.source_factory, arrays=k81.original.material.template.full_arrays,
                    at_wall=center.at_wall)

    k81.require(p['degree'] == 60, 'Unregistered physical angle')
    _, _, old, new, keep, add, _, _ = chord.archive.work_and_frame(a, request, tmp)
    k81.require(a.chord_coordinate == p['original_affine_chord'], 'Different original affine section')
    def at_wall(args, model, h, contract):
        return chord.archive.frame.own.traced.wall.sampled_wall(args, model, h, contract, 'affine_M11_fold')
    return dict(old=old, new=new, keep=keep, add=add, embed=chord.archive.frame.natural.angular.embed, chord_index=-1,
                solver=chord.material.source_factory, arrays=chord.material.arrays, at_wall=at_wall)
