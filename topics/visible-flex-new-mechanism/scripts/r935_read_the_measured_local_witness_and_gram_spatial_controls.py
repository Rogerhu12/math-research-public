"""Recover the accepted sequence of measured local two-jet repairs without repeating the optimization."""
import hashlib
import json
from zipfile import ZipFile

import numpy as np

from r885_complete_named_scientific_operands import raw,sha
from r935_clamped_cartesian_two_jets_at_actual_curvature_and_witness_partners import Atlas
from r935_read_the_selected_retuned_moment_or_cauchy_body import selected
from r935_spatial_splines_across_the_long_shoulder_and_free_waist import SpatialSurface,WholeBasis


def recover(F,c,base,moments,spatial):
    parent,budget,prior=selected(F,c,base,moments)
    spec=c['local_parent']
    if spatial.stat().st_size!=spec['size'] or hashlib.sha256(spatial.read_bytes()).hexdigest()!=spec['sha256']:
        raise ValueError('different measured full two-jet repairs')
    with ZipFile(spatial) as z:
        paths=[p for p in z.namelist() if p.rsplit('/',1)[-1]=='summary.json']
        if len(paths)!=1:raise ValueError('missing full repair summary')
        state=json.loads(z.read(paths[0]))
    if state['material']!=F.tag() or state['source']['scene']!=prior['scene']:
        raise ValueError('wrong fixed metric or physical parent')
    B=WholeBasis(c['interior_knots']);shape=SpatialSurface(parent,B,np.zeros(B.count))
    for step in state['accepted']:
        local=Atlas.__new__(Atlas);local.old=B;local.offset=B.count;local.records=step['records']
        local.count=B.count+18*len(local.records)
        local.description=['actual local Cartesian two-jets v1',B.description,local.records]
        shape=SpatialSurface(shape,local,step['shape'])
        if sha(raw(shape.tag()))!=step['scene']:raise ValueError('changed measured spatial state')
    charged=[sum(state['calls'].values()),sum(state['costs'].values())]
    if len(state['accepted'])!=spec['accepts'] or charged!=spec['charged'] or state['checks'][-1]['scene']!=sha(raw(shape.tag())):
        raise ValueError('the completed spatial history differs')
    return shape,budget,dict(previous=prior,scene=sha(raw(shape.tag())),charged=charged,
                             accepted=len(state['accepted']),original_observations=state['checks'][-1]['actual'])
