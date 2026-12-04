"""Read the accepted five-degree field, spectrum, phase work and banks from the signed #108 artifact."""
import argparse
import json
from pathlib import Path

from contact_F15_30deg_fine_4f20805d import BASE, check, digest, raw, save
from contact_H060_phase_path_first_node_4f20805d import first_node


def receive(plan_file, expected, folder):
    check(digest(plan_file) == expected, 'Different chronological continuation plan')
    plan = json.loads(plan_file.read_bytes())
    previous = plan['first_phase_plan']
    check(digest(BASE / previous['path']) == previous['sha256'], 'Different phase-prefix plan')
    source = plan['first_node']
    result = first_node(source, folder, json.loads((BASE / previous['path']).read_bytes()),
                        previous['sha256'], plan['implementations']['contact_H060_fixed_from_A_phase_prefix_4f20805d.py'])
    t = result['terminal']
    spectrum = result['spectrum']
    phase = result['summary']
    check(t['stage'] == 'complete' and t['spectrum_head']['classification'] == 'resolved_positive'
          and t['spectrum_sha256'] == source['spectrum_sha256'] and list(t['face']['grid']) == [96,512]
          and len(spectrum['sorted_eigenvalues']) == 4125 and min(spectrum['sorted_eigenvalues']) == spectrum['active_side_lowest']
          and all(axis['stationary'] for axis in t['source_axes'].values()), 'Different first equilibrium')
    return dict(registration=source, phase_prefix_plan=previous,
                first_node_reader=digest(first_node.__code__.co_filename),
                screen={key:{k:v[k] for k in ('state','index','theta_deg','original_x_sha256','original_d_sha256',
                         'added_phase_forces','added_force_inf','actual_new_residual','stationary','old_spectrum_reused')}
                        for key,v in result['screens'].items()},
                selected=phase['selected'], full_allowed=t['full_allowed'], final=t['final'],
                previous_same_control=t['initial'], adjacent_on_source_nodes=t['initial_to_final'],
                terminal_source_axes=t['source_axes'], face=t['face'], per_finger_world_force=t['per_finger_world_force'],
                signed_gradient_arrays={k:raw(v) for k,v in result['terms'].items()}, spectrum_head=t['spectrum_head'],
                face_scope='Surface extrema cover the full shell on 96 by 512 and retain the two same-field quadrature comparisons.',
                chronology_scope='Only the first five-degree state is an equilibrium in the enriched space. Ten degrees retains the earlier time-ordered state as a separate screen. Thirty degrees is a separately solved original parent at the same controls.')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for k in ('plan','archives','out'):
        cli.add_argument('--'+k, required=True, type=Path)
    cli.add_argument('--plan-sha256', required=True)
    args=cli.parse_args()
    save(args.out, receive(args.plan,args.plan_sha256,args.archives))
