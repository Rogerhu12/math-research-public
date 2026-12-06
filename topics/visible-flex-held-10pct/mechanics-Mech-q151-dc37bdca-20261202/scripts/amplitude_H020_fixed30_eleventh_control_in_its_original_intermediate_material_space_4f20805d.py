"""Measure the intermediate H020 material response at the upper neighbor of the 30 degree energy valley."""
import amplitude_H010_fixed30_two_actual_intermediate_material_fields_4f20805d as middle
import amplitude_H020_fixed30_from_preserved_fields_in_own_material_space_4f20805d as producer

shared, require = middle.shared, middle.require
IDS = (11,)


def inputs(a, p, tmp):
    read = middle.translation.translated(middle.inputs, [
        ('radial.sha(Path(curve.__file__))', 'radial.sha(Path(physical_producer.__file__))'),
        ("('H010',.1,30)", "('H020',.2,30)"),
        ("(base['h_mm'],base['degree'])==(.1,30)", "(base['h_mm'],base['degree'])==(.2,30)"),
        ("fine['degree']==30 and fine['h_mm']==.1", "fine['degree']==30 and fine['h_mm']==.2")],
        IDS=IDS, physical_producer=producer)
    fields, base, plan = read(a,p,tmp)
    v = fields[11]
    fine = v['fine']
    require(fine['actual_field'] == p['accepted_fine_field'] and
            all(fine['measured_sources'][tag]['qualified'] for tag in middle.TAGS) and
            v['row']['x_sha256'] == p['original_x'] and
            base['old_reference'] == p['natural_reference'] and
            all(v['origin'][tag]['measured_original_source']['gradient_3045_sha256'] ==
                p['original_full_gradient'][tag] for tag in middle.TAGS),
            'Different valley neighbor, material gradient or stationary comparison field')
    return fields, base, plan


def run(a, p, tmp):
    solve = middle.translation.translated(middle.run, [
        ('curve.own_H010.owner.own_model(a,own,tmp)', 'shared.old_model(a,own,tmp)'),
        ('degree=30,h_mm=.1', 'degree=30,h_mm=.2'),
        ("'H010_fixed30_two_intermediate_material_responses.json'", "'H020_fixed30_i11_intermediate_material_response.json'")],
        IDS=IDS, inputs=inputs, restore=shared.held.native.bind(middle.restore,__file__=__file__))
    return solve(a,p,tmp)


if __name__=='__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()
