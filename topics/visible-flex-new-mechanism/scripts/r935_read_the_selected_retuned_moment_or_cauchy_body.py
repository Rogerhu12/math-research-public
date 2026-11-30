"""Read the selected physical controls of one completed retimed branch for a new spatial solve."""
import hashlib
import json
from io import BytesIO
from zipfile import ZipFile

import numpy as np

from r885_complete_named_scientific_operands import raw,sha
from r935_solve_the_differentiated_meridional_endpoint_moments import recover
from r935_spatial_splines_across_the_long_shoulder_and_free_waist import SpatialSurface,WholeBasis


def selected(F,config,baseline,branch):
    parent,budget,prior=recover(baseline,F,config)
    donor=config.get('branch_parent')
    if donor is None:return parent,budget,prior
    if (branch.stat().st_size!=donor['size'] or hashlib.sha256(branch.read_bytes()).hexdigest()!=donor['sha256']):
        raise ValueError('source branch archive differs')
    with ZipFile(branch) as z:
        def read(base):
            paths=[p for p in z.namelist() if p.rsplit('/',1)[-1]==base]
            if len(paths)!=1:raise ValueError('missing actual scientific field '+base)
            return z.read(paths[0])
        state=json.loads(read('summary.json'))
        if state['material']!=F.tag():raise ValueError('different fixed material')
        last=state['checks'][-1]
        if donor['kind']=='implicit':
            from r935_implicit_spatial_direction_and_speed_changes_with_two_true_rims import DirectionFamily,Surface
            if state['parent']['scene']!=prior['scene']:
                raise ValueError('endpoint moment parent scene differs')
            family=DirectionFamily(parent,state['moment_mesh']);shape=Surface(family,state['q'])
            with np.load(BytesIO(read('shared-physical-position-controls.npz')),allow_pickle=False) as p:
                if not np.array_equal(shape.q,p['q']):raise ValueError('different saved endpoint controls')
                fields=p['angular_radial_position_jet'].copy()
            nr,na,_=family.mesh
            if fields.shape!=(nr+1,na//2+1,3,1,3) or not np.isfinite(fields).all():
                raise ValueError('incomplete original position field')
            shape._store[False]=(fields,state['terminal_closure'])
        elif donor['kind']=='shooting':
            from r935_cauchy_shooting_relative_to_the_actual_retimed_circles import candidate
            opt=state['selection'];source=parent
            if state['source']['scene']!=prior['scene']:raise ValueError('whole-ring shooting parent differs')
            if opt['option'] is not None:
                recipe=opt['option']['shoot'];key=sha(raw(recipe))
                data=state['computed_full_ring_routes'][key]
                with np.load(BytesIO(read('whole-cauchy-'+key+'.npz')),allow_pickle=False) as p:
                    values={k:p[k].copy() for k in p.files}
                values['info']=data;parent._cauchy_visits={key:values}
                source=candidate(parent,opt['option'],opt['amplitude'])
            shape=SpatialSurface(source,WholeBasis(config['interior_knots']),last['shape'])
        else:
            raise ValueError('unrecognized spatial source type')
    scene=sha(raw(shape.tag()))
    charged=[sum(state['calls'].values()),sum(state['costs'].values())]
    if (last['scene']!=scene or len(state['accepted'])!=donor['accepts'] or charged!=donor['charged']):
        raise ValueError('different measured terminal spatial state')
    return shape,budget,dict(source=prior,scene=scene,branch=donor['kind'],branch_accepted=donor['accepts'],
                              branch_charged=charged,physical=last['observations']['peak'])
