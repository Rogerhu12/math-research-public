"""Read the actual retained three cylindrical spatial layers, then solve new whole-band boundary problems."""
from io import BytesIO
from pathlib import PurePosixPath
from zipfile import ZipFile
import hashlib
import json

import numpy as np

from r885_complete_named_scientific_operands import raw,sha
from r935_read_the_measured_local_witness_and_gram_spatial_controls import recover
from r935_release_all_arclength_waist_harmonics_on_the_same_metric import Surface
from r935_spatial_splines_across_the_long_shoulder_and_free_waist import WholeBasis
from r935_cylindrical_radius_and_two_periodic_closure_equations import Table
from r935_spatial_layers_from_cartesian_cylinder_chart_reconstructions import Basis,Shape


def receive(F,c,source,moment,spatial,archive):
    old,budget,prior=recover(F,c,source,moment,spatial)
    breaks=c['interior_knots'];modes=c['support_modes']
    waist=Surface(old,breaks,modes,.48,np.zeros(WholeBasis(breaks).count+1+2*len(modes)))
    b0=Basis(breaks,[]);S=Shape(waist,b0,np.zeros(b0.count))
    m=c['ode_parent']
    if archive.stat().st_size!=m['size'] or hashlib.sha256(archive.read_bytes()).hexdigest()!=m['sha256']:
        raise ValueError('different H11 complete shell')
    with ZipFile(archive) as z:
        names=[p for p in z.namelist() if PurePosixPath(p).name=='summary.json']
        if len(names)!=1:raise ValueError('missing unique whole coframe summary')
        prefix=PurePosixPath(names[0]).parent
        a=json.loads(z.read(names[0]));cost=[sum(a['calls'].values()),sum(a['costs'].values())]
        if a['baseline']!=sha(raw(S.tag())) or a['parent']!=prior['scene'] or a['material']!=F.tag():
            raise ValueError('changed cylindrical parent or frozen target')
        if cost!=m['charged'] or len(a['accepted'])!=m['accepts'] or len(a['trials'])!=m['trials']:
            raise ValueError('different actual cylindrical result')
        for row in a['accepted']:
            if row['parent']!=sha(raw(S.tag())):raise ValueError('changed cylindrical ancestor')
            tables=[]
            for p in row['tables']:
                path=PurePosixPath(p)
                if path.is_absolute() or '..' in path.parts:raise ValueError('invalid saved table name')
                with np.load(BytesIO(z.read(str(prefix/path))),allow_pickle=False) as data:
                    tables.append(Table(data['y'],data['c']))
            b=Basis(breaks,tables);S=Shape(S,b,row['coefficients'])
            if sha(raw(S.tag()))!=row['scene']:raise ValueError('changed Cartesian layer coefficients')
        scene=sha(raw(S.tag()))
        if scene!=a['scene'] or scene!=a['held'][-1]['scene']:raise ValueError('different measured final coframe shell')
        before=[dict(level=v['level'],direction=v['trial']['model'],fraction=v['trial']['fraction']) if 'level' in v else
                dict(direction=v['trial']['model'],fraction=v['trial']['fraction']) for v in a['accepted']]
        route=[]
        for level in a['history']:
            observed=[]
            for rr in level['radii']:
                x=rr['diagnostic']
                if 'physical' in x:
                    h=x['physical']['rings']
                    observed.append(dict(shape=rr['shape'],closure=max(abs(t['raw_angular_psi_defect']) for t in h),
                          angle_error=max(abs(t['actual_angular_rt_error']) for t in h),
                          signed_rms=x['signed_rms']))
                else:observed.append(dict(shape=rr['shape'],reason=x.get('reason'),regular=x['regular']['positive']))
            route.append(dict(level=level['level'],radii=observed))
    print('RECOVERED_ORIGINAL_ODE_ROUTES',before,route,flush=True)
    return S,budget,dict(scene=scene,prior=prior,held=a['held'][-1]['actual'],cost=cost,
                        inherited_true_spatial_steps=37+len(a['accepted']),accepted_cylinder_changes=before,
                        previous_cylindrical_closure=route)
