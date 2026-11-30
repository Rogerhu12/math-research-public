"""Read the measured H9 waist and retained H8 local spatial layers on the fixed retimed metric."""
import hashlib
import json
from zipfile import ZipFile

import numpy as np

from r885_complete_named_scientific_operands import raw,sha
from r935_read_the_measured_local_witness_and_gram_spatial_controls import recover
from r935_release_all_arclength_waist_harmonics_on_the_same_metric import Surface
from r935_spatial_splines_across_the_long_shoulder_and_free_waist import WholeBasis


def receive(F,c,base,moments,spatial,waist=None):
    parent,budget,prior=recover(F,c,base,moments,spatial)
    if waist is None:
        if c.get('waist_parent') is not None:raise ValueError('the selected source requires the measured complete waist archive')
        n=WholeBasis(c['interior_knots']).count+1+2*len(c['support_modes'])
        shape=Surface(parent,c['interior_knots'],c['support_modes'],c['extension_ends'][0],np.zeros(n))
        return shape,budget,dict(source=prior,scene=sha(raw(shape.tag())),held=prior['original_observations'],waist_accepts=0,
                                  description='the measured H8 spatial shell on the original waist')
    meta=c['waist_parent']
    if waist.stat().st_size!=meta['size'] or hashlib.sha256(waist.read_bytes()).hexdigest()!=meta['sha256']:
        raise ValueError('different complete waist archive')
    with ZipFile(waist) as z:
        ps=[p for p in z.namelist() if p.rsplit('/',1)[-1]=='summary.json']
        if len(ps)!=1:raise ValueError('missing the released waist parameter record')
        t=json.loads(z.read(ps[0]))
    if t['material']!=F.tag() or t['source']['scene']!=prior['scene']:
        raise ValueError('wrong waist parent or target metric')
    shape=Surface(parent,c['interior_knots'],c['support_modes'],t['extension'],t['q'])
    scene=sha(raw(shape.tag()));cost=[sum(t['calls'].values()),sum(t['costs'].values())]
    held=t['checks'][-1]
    # The saved terminal shape is identified by its complete output controls and acceptance record.
    # A budgeted job may finish a shape before the next independent read. Preserve the actual older read in that case.
    recent=next((x for x in reversed(t['checks']) if x['scene']==scene),None)
    if (meta['charged']!=cost or len(t['accepted'])!=meta['accepts'] or
        (recent is None and (not t['accepted'] or t['accepted'][-1]['scene']!=scene))):
        raise ValueError('changed terminal released waist')
    last=recent if recent is not None else held
    source_record=dict(scene=scene,all_terminal_controls=t['q'],terminal_registered_waist=shape.port.tolist(),
        full_support_modes=c['support_modes'],extension=t['extension'],total_rows=len(t['rounds']),
        selected_seed=t.get('selected_waist_seed'),signed_two_grid_errors=[r['max_error'] for r in t['rounds']],
        status=t['status'],terminal_error=t.get('terminal_error'),held_scene=last['scene'],held_is_current=recent is not None)
    print('RECOVERED_TRUE_NONCIRCULAR_WAIST',source_record,flush=True)
    return shape,budget,dict(source=prior,scene=scene,charged=cost,waist_accepts=len(t['accepted']),
                              original_record=source_record,last=t['status'],held=last['observation'])
