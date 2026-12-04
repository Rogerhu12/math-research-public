"""Correct physical shell states at the measured positions of four remaining face peaks."""
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import amplitude_archived_canonical_material_frame_4f20805d as binding
import amplitude_four_outstanding_face_peak_locations_4f20805d as locations
import amplitude_measured_local_peak_relaxation_4f20805d as relaxation

inputs = relaxation.inputs
radial, require, signed = inputs.radial, inputs.require, inputs.signed


def prepare(a, request, tmp):
    profile_plan = signed(a.base, *request['locations_plan'])
    receipt = signed(a.base, *request['location_receipt'])
    family, = [case for case in profile_plan['families'] if case['size'] == request['size']]
    owner = family['producer']
    require(owner == request['metric_owner'], 'Wrong coordinate or natural-matrix producer')
    prior = signed(a.base, *family['physical_plan'])
    source, = inputs.docs(a, owner, ['source.json'], tmp)
    previous, = inputs.docs(a, prior['field_owner'], ['source.json'], tmp)
    require(source['old_contract'] == previous['contract'] and source['size'] == family['size'],
            'Changed preceding physical space')
    _, parent, even = locations.model_pair(a, prior, source, previous, tmp)
    rules = [radial.RadialRule(parent._geom,*r) for r in radial.RULES]
    require(parent.size == request['parent_dimension'] and rules[1].meta == even.meta
            and [r.meta for r in rules] == source['radial_rules'],
            'Changed original coordinate system or material integration rule')
    rows = [r for r in receipt['rows'] if r['size'] == request['size']]
    expected = {(name,face) for name,faces in family['selected'].items() for face in faces}
    require({(r['field'],r['face']) for r in rows} == expected, 'Changed measured face selection')
    supports = [s['source_q'] for s in request['supports']]
    for r in rows:
        require(r['fine_relative_peak_difference'] >= .02 and
                all(any(b[0] <= q <= b[-1] for b in supports) for q in
                    (r['fine_peak']['q'],r['peak_absolute_pointwise_difference']['q'])),
                'Cubic support misses a measured physical location')
    extended, info = relaxation.border.appended(parent,request)
    known = locations.fields(a,owner,family['selected'],parent,tmp)
    items = {}
    for name,(doc,sha,coefficients,witness_error) in known.items():
        mapped = [r for r in rows if r['field'] == name]
        require(sha == family['point_sha256'][name] and doc['h_mm'] == request['h_mm']
                and all(r['point_sha256'][1] == sha and r['field_sha256'][1] == radial.digest(coefficients)
                        and doc['control'] == r['control'] for r in mapped),
                'Changed equilibrated field or fixed polar control')
        x, audit = relaxation.border.mer.embed(extended,coefficients,doc['control']['degree'])
        items[name] = dict(x=x,h=doc['h_mm'],row=doc['control'],document=doc,point=sha,
                           transfer=[dict(parent_witness=witness_error),audit])
    arrays = inputs.matrix(a,request,parent,rules,tmp)
    require(set(arrays) == {'direct'}, 'Expected the signed direct metric for this single thickness')
    model = inputs.paths.shared.geo.material(extended,request['h_mm'])
    info.update(actual_retained_dimension=parent.size,metric_parent_dimension=parent.size,
                measured_face_locations=rows)
    return model,rules,info,items,arrays,source


def solvers(a,prototype,h,components,retained_dimension):
    model = inputs.paths.shared.geo.material(prototype,h)
    parent = model.parent
    require(parent.size == retained_dimension == model.size - 132 and set(components) == {'direct'},
            'Wrong adjacent physical spaces')
    model._reference = components['direct']
    parent._reference = model._reference[np.ix_(model.parent_indices,model.parent_indices)]
    def register(shell):
        out = a.out/f'natural-gauge-{shell.size}-{h:g}.json'
        shell.whitener = lambda gauge=None: relaxation.border.whiten(shell,gauge,out,relaxation.write)
    register(model)
    register(parent)
    options = SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    return model,radial.PathSolver(model,options),radial.PathSolver(parent,options)


def solve(a, request, tmp):
    restore = binding.bind(relaxation.restore,__file__=__file__)
    correct = binding.bind(relaxation.correct_fields,make_solvers=solvers)
    run = binding.bind(relaxation.run, __file__=__file__, inputs=binding.proxy(inputs,prepare=prepare),
                       restore=restore, correct_fields=correct)
    run(a,request,tmp)


if __name__ == '__main__':
    binding.bind(relaxation.main,run=solve)()
