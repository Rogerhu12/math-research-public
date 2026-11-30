"""Read the two measured weighted-harmonic Cartesian changes from their own 42-step branch."""
from io import BytesIO
from pathlib import PurePosixPath
from zipfile import ZipFile
from hashlib import sha256
import json
import numpy as np
from r885_complete_named_scientific_operands import raw,sha
from r935_read_the_three_complete_cylindrical_layers_for_harmonic_recovery import receive
from r935_cylindrical_radius_and_two_periodic_closure_equations import Table
from r935_spatial_layers_from_cartesian_cylinder_chart_reconstructions import Basis,Shape


def restored(F,c,files):
    S,budget,prior=receive(F,c,*files[:4]);m=c['harmonic_parent'];path=files[4];start=sha(raw(S.tag()))
    if path.stat().st_size!=m['size'] or sha256(path.read_bytes()).hexdigest()!=m['sha256']:raise ValueError('different weighted shell archive')
    with ZipFile(path) as z:
        names=[p for p in z.namelist() if PurePosixPath(p).name=='summary.json']
        if len(names)!=1:raise ValueError('missing harmonic record')
        a=json.loads(z.read(names[0]));prefix=PurePosixPath(names[0]).parent
        if (a['material']!=F.tag() or a['parent']!=prior['scene'] or a['baseline']!=start or
            len(a['accepted'])!=m['accepts'] or len(a['trials'])!=m['trials'] or
            [sum(a['calls'].values()),sum(a['costs'].values())]!=m['charged']):
            raise ValueError('different weighted material or actual input')
        for h in a['accepted']:
            if h['parent']!=sha(raw(S.tag())):raise ValueError('changed preceding weighted layer')
            tables=[]
            for name in h['tables']:
                pp=PurePosixPath(name)
                if pp.is_absolute() or '..' in pp.parts:raise ValueError('invalid table path')
                with np.load(BytesIO(z.read(str(prefix/pp))),allow_pickle=False) as v:tables.append(Table(v['y'],v['c']))
            S=Shape(S,Basis(c['interior_knots'],tables),h['coefficients'])
            if sha(raw(S.tag()))!=h['scene']:raise ValueError('changed actual harmonic coefficients')
    if a['scene']!=sha(raw(S.tag())) or a['held'][-1]['scene']!=a['scene']:raise ValueError('wrong weighted independent terminal read')
    prev=prior['prior']
    history=[a['held'][-1]['actual']['peak'],prior['held']['peak'],prev['original_observations']['peak'],
             prev['previous']['physical'],prev['previous']['source']['previous_independent_peaks']]
    receipt=dict(scene=a['scene'],input_count=m['charged'],archive=m,steps=[
            [r['trial']['model'],r['trial']['fraction']] for r in a['accepted']])
    print('RESTORED_WEIGHTED_HARMONIC_42',receipt,flush=True)
    return S,budget,list({sha(raw(h)):h for h in history}.values()),receipt
