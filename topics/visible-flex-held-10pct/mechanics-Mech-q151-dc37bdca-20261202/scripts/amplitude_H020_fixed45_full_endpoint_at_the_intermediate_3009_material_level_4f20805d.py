"""Measure the intermediate 3009-coordinate field at the H020/45 full endpoint."""
from pathlib import Path

import amplitude_H020_fixed45_full_endpoint_from_its_measured_80th_field_4f20805d as producer
import amplitude_H020_fixed60_full_endpoint_at_the_intermediate_3009_material_level_4f20805d as middle

previous, shared = middle.previous, middle.shared


def inputs(a, p, tmp):
    # The preserved source bank contains the original i0 and i24 rows. The fine field is used only for comparison.
    read = previous.translation.translated(middle.inputs, [
        ("('H020',.2,60)", "('H020',.2,45)"),
        ("==(.2,60)", "==(.2,45)"),
        ("fine['degree']==60", "fine['degree']==45"),
        ("controls=dict(degree=60,target_mm=", "controls=dict(degree=45,target_mm=")],
        owner=producer)
    return read(a, p, tmp)


def run(a, p, tmp):
    previous.require(previous.radial.sha(Path(middle.__file__)) == p['endpoint_solver'] and
                     previous.radial.sha(Path(previous.__file__)) == p['intermediate_solver'],
                     'Different intermediate material solver or source registration')
    solve = previous.translation.translated(previous.run, [
        ('curve.own_H010.owner.own_model(a,own,tmp)', 'shared.old_model(a,own,tmp)'),
        ('off,A=model.projected_equator(np.deg2rad(30.));D=solver.control(30,True)[6]',
         'off,A=model.projected_equator(np.deg2rad(45.));D=solver.control(45,True)[6]'),
        ('degree=30,h_mm=.1','degree=45,h_mm=.2'),
        ("'H010_fixed30_two_intermediate_material_responses.json'", "'H020_fixed45_full_intermediate_material_response.json'")],
        IDS=(0,), inputs=inputs, restore=shared.held.native.bind(previous.restore,__file__=__file__))
    return solve(a,p,tmp)


if __name__=='__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()
