"""Read an actual R447 discovery archive and attach its own continuous bounds.

The optimized field is an input. This program performs no optimization and
does not serialize any generated tensor or certificate into Git.
"""
import argparse
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np


def local(name):
    path = Path(__file__).with_name(name + '.py')
    spec = spec_from_file_location(name, path)
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def observe(factory, exterior, reference, candidate, out, rad=256, angles=192,
            arc=4096, norm_angles=256, time_panels=4, directions=32):
    out.mkdir(parents=True, exist_ok=True)
    result = local('3f95_r262_frozen_native_angular_oscillation').prove(
        factory, exterior, reference, candidate, rad, angles, arc,
        norm_angles, time_panels, directions)
    rank = result['rank']
    if digest(candidate) != rank['discovery_archive']:
        raise ValueError('candidate changed after its continuous comparison')
    with np.load(candidate, allow_pickle=False) as z:
        if str(z['fixed_target_refinement'].item()) != 'false':
            raise ValueError('this entry observes the discovery input before freezing')
        c = z['c'].copy()
        if hashlib.sha256(np.ascontiguousarray(c, dtype='<f8').tobytes()).hexdigest() != rank['field']:
            raise ValueError('different actual correction after continuous comparison')
        payload = dict(archive=rank['discovery_archive'], spans=int(z['spans']),
                       modes=int(z['modes']), time_degree=int(z['time_degree']),
                       phase_end=float(z['phase_end']),
                       rotation_rate=float(z['basis_rotation_rate']),
                       root_outer=float(z['roots'][0]), coefficients=c.ravel().tolist())
    # The generated field JSON exists only in a disposable runner directory.
    # Only the bounded observation returned by the consumer is printed.
    with TemporaryDirectory(prefix='actual-r447-marker-', dir=out) as tmp:
        field_file, rank_file = Path(tmp)/'field.json', Path(tmp)/'rank.json'
        field_file.write_text(json.dumps(payload, allow_nan=False))
        rank_file.write_text(json.dumps(rank, allow_nan=False, sort_keys=True))
        child_env = {k:v for k,v in os.environ.items()
                     if k not in ('MR_TOKEN','PUBLIC_WRITE_TOKEN','GITHUB_TOKEN','GH_TOKEN')}
        command = ['node', str(Path(__file__).with_name('3f95_root_r447_mark_persistence.cjs')),
                   str(field_file), str(rank_file)]
        completed = subprocess.run(command, check=True, text=True,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=child_env)
        marks = json.loads(completed.stdout)
    if (marks['field'] != rank['field'] or
            marks['discovery_archive'] != rank['discovery_archive'] or
            marks['frozen_metric'] != rank['frozen_metric']):
        raise ValueError('marker consumer observed a different complete physical field')
    # The static C1 constants in this particular consumer belong to the
    # exact R452 native field. A genuine different discovery input still has
    # its own rank/Gram/mark results above, but no embedding proof from those
    # constants. Keep the low-level identity check intact and distinguish
    # an unavailable bound from a corrupt or mismatched physical archive.
    embedding_consumer = local('3f95_r262_r447_candidate_embedded')
    supported_native = (rank['native_physical'] == embedding_consumer.D.BASE and
                        rank['native_coefficient'] == embedding_consumer.D.OUTER)
    if not supported_native:
        embedding = dict(complete_embedded_family=False, bound_unresolved=True,
                         unsupported_native_static_bounds=True,
                         reason='R452 static embedding constants do not belong to this native field',
                         native=rank['native_physical'], native_coefficient=rank['native_coefficient'],
                         required_native=embedding_consumer.D.BASE,
                         required_native_coefficient=embedding_consumer.D.OUTER,
                         field=rank['field'], archive=rank['discovery_archive'],
                         metric=rank['frozen_metric'])
    else:
        try:
            embedding = embedding_consumer.certify(
                factory, exterior, reference, candidate, norm_angles, time_panels)
        except ArithmeticError as error:
            # A sufficient C1 estimate can be unresolved without proving
            # self-intersection. All identity failures remain fatal.
            embedding = dict(complete_embedded_family=False, bound_unresolved=True,
                             reason=str(error)[:600], field=rank['field'],
                             archive=rank['discovery_archive'], metric=rank['frozen_metric'])
    if (embedding['field'] != rank['field'] or
            embedding['archive'] != rank['discovery_archive'] or
            embedding['metric'] != rank['frozen_metric']):
        raise ValueError('C1 embedding consumer observed a different complete field')
    embedded = bool(embedding['complete_embedded_family'])
    different_images = bool(embedded and
        marks['positive_delta_E_if_complete_endpoint_images_embedded'])
    report = dict(stage='actual-selected-R447-complete-candidate-global-observations',
                  source=digest(__file__), candidate_archive=rank['discovery_archive'],
                  field=rank['field'], native_physical=rank['native_physical'],
                  frozen_metric=rank['frozen_metric'],
                  complete_fixed_metric_comparison=result,
                  four_mark_persistence_and_chords=marks,
                  optimization_performed_here=False,
                  complete_C1_embedding=embedding,
                  complete_embedded_family_proved_here=embedded,
                  positive_delta_E_proved_here=different_images,
                  endpoint_embedding_proved_here=embedded,
                  complete_normal_tube_proved_here=False,
                  solver_tolerance_convergence_proved_here=False)
    # This bounded result can be published by the existing result writer.
    # Its source archive stays under the user's generated-data storage rules.
    if len(json.dumps(report, allow_nan=False).encode()) > 40000:
        raise ArithmeticError('unexpectedly large bounded observation; do not publish arrays')
    return report


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    for key in ('factory','exterior','reference','candidate','out'):
        p.add_argument('--'+key,required=True,type=Path)
    for key,value in (('rad',256),('angles',192),('arc',4096),
                      ('norm-angles',256),('time-panels',4),('directions',32)):
        p.add_argument('--'+key,type=int,default=value)
    print(json.dumps(observe(**vars(p.parse_args())),sort_keys=True,allow_nan=False),flush=True)
