"""Complete the geometric tests of the saved integer matrix-chord worlds."""
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import os
import time
import numpy as np
from flint import ctx
import returned_matrix_chord_worlds as model

OUT = 'directed_geometry_of_saved_matrix_chords_with_representable_diameter_arguments.json'
PAR = 'accepted_saved_integer_matrix_chord_world_with_its_own_diameter_and_focal_cover.npz'
RUN = 49001380294
ZIP = '91e25bfd4099cb6f717e9b2094e60d258ec0372517ffd3db9d977c6e9b4ef5c7'

def certificate_cap(raw, parent):
    unit = 10**12
    ceil = -((-raw.numerator*unit)//raw.denominator)
    fixed = min(parent, Fraction(ceil,unit))
    if not raw <= fixed <= parent or max(fixed.numerator,fixed.denominator) >= 2**53:
        raise ArithmeticError('initial diameter range or exact binary64 integer arguments failed')
    return fixed

def main():
    ctx.prec = 210
    p = Path('previous')
    out = Path('world')
    out.mkdir(exist_ok=True)
    src = json.loads((p/model.OUT).read_text())
    donor = model.donor
    law = donor.law
    parent = json.loads((p/model.NEW_REPORT).read_text())
    orig = json.loads((p/law.parent.OUT).read_text())
    if (src['source'],src['archive']) != (model.NEW_RUN,model.NEW_ZIP) or src['finished'] or src['selected'] is not None or len(src['candidates']) != 21:
        raise ValueError('expected the saved twenty-one actual candidates before the first c4reach slab')
    if parent['selected'] != 2 or not parent['finished']:
        raise ValueError('changed physical donor')
    row = parent['trials'][2]
    if set(row['tube']['certified_slabs']) != set(range(435)) or row['tube']['remaining_box_counts'] != [0,0]:
        raise ValueError('incomplete inherited donor')
    C = Fraction(*row['endpoint']['D_rational'])
    if C != Fraction(2586851178169,10**12):
        raise ValueError('different initial diameter bound')
    with np.load(p/model.NEW_PARAMS,allow_pickle=False) as z, np.load(p/donor.PARAMETERS,allow_pickle=False) as parent_arrays:
        K = z['controls']
        if int(z['choice']) != 2 or hashlib.sha256(K.tobytes()).hexdigest() != str(z['world_sha256'].item()) or not np.array_equal(K,donor.new_array(parent_arrays['controls'],z['nodes'],z['coefficients'])):
            raise ValueError('integer donor mismatch')
        meta = {key:z[key] for key in ('clock','spatial_denominator','reference_controls','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product')}
        if int(z['unit']) != donor.UNIT or not np.array_equal(z['shifts'],donor.SHIFTS):
            raise ValueError('different integral shift reconstruction')
        if int(meta['spatial_denominator']) != int(parent_arrays['spatial_denominator'])*donor.UNIT:
            raise ValueError('integer-shift numerator and physical unit do not agree')
        for key in ('clock','reference_controls','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product'):
            if not np.array_equal(meta[key],parent_arrays[key]):
                raise ValueError('different frozen material data: '+key)
    d = int(meta['spatial_denominator'])
    nodes = src['nodes']
    if nodes[0]!=0 or sorted(set(nodes))!=nodes or src['shifts'] != model.SHIFTS.tolist():
        raise ValueError('changed knot labels or material shifts')
    law.DEN = d
    cert = law.parent.certified
    cover = law.parent.cover
    cert.DEN = d
    cover.DEN = d
    cert.prepare()
    info = dict(source=RUN,archive=ZIP,finished=False,selected=None,trials=[])
    def save():
        (out/OUT).write_text(json.dumps(info))
    stop = int(os.environ['BOUR_SCIENCE_START']) + 308*60
    baseline = max(src['baseline']['peak'],max(v[1] for v in src['baseline_rays']))
    for idx,item in sorted(enumerate(src['candidates']),key=lambda pair:pair[1]['peak']):
        if item['peak'] >= baseline-1.e-8 or not item['endpoint']['valid']:
            continue
        coefficients = np.asarray(item['coefficients'],dtype=np.int64)
        original_first = coefficients[0].copy()
        raw, _, paid = model.initial_price(K[0],d,C,coefficients[0])
        if not np.array_equal(coefficients[0],original_first) or raw != Fraction(*item['endpoint']['D_rational']) or paid != Fraction(item['initial_chord_budget']):
            raise ValueError('the saved physical initial net or its diameter was not recovered')
        cap = certificate_cap(raw,C)
        Y = model.world(K,nodes,coefficients)
        endpoint = law.endpoints(Y,orig,cap)
        data = dict(candidate=idx,directed_diameter=str(cap),raw_diameter=str(raw),endpoint=endpoint,previous_finite_peak=item['peak'],sha256=hashlib.sha256(Y.tobytes(order='C')).hexdigest())
        info['trials'].append(data)
        save()
        if not endpoint['valid']:
            continue
        changed = set(k for k in nodes if not np.array_equal(Y[k],K[k]))
        inherited = {k:0 for k in range(435) if k not in changed and k+1 not in changed}
        tube = dict(inherited=inherited)
        data['tube'] = tube
        first = [min(434,int(v[0])) for v in item['spectrum']['arg']]
        print('restored matrix-chord physical array and upward initial bound',idx,str(raw),str(cap),len(inherited),flush=True)
        if not donor.movie.geometry(cover,Y,endpoint,inherited,first,stop,tube,save,'saved-chord-'+str(idx)):
            if time.time() >= stop-50:
                break
            continue
        info['selected'] = idx
        np.savez_compressed(out/PAR,controls=Y,nodes=nodes,coefficients=coefficients,shifts=model.SHIFTS,unit=model.UNIT,choice=idx,world_sha256=data['sha256'],**meta)
        break
    info['finished'] = True
    save()
    print('selected saved matrix-chord torus after all its changing geometry',info['selected'],flush=True)

if __name__ == '__main__':
    main()
