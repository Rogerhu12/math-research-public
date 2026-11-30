"""Recover the genuine H13 Cartesian displacement and use H12's stationary cap parameters as a separate proposal."""
import json
from hashlib import sha256
from zipfile import ZipFile

import numpy as np

from r885_complete_named_scientific_operands import raw,sha
from r935_read_the_complete_marked_waist_before_integrated_height_steps import receive
from r935_fit_all_gauss_frame_jets_and_read_the_complete_retimed_shell import Basis,Shape


def summary(path,meta):
    if path.stat().st_size!=meta['size'] or sha256(path.read_bytes()).hexdigest()!=meta['sha256']:
        raise ValueError('different saved geometric archive')
    with ZipFile(path) as z:
        f=[p for p in z.namelist() if p.rsplit('/',1)[-1]=='summary.json']
        if len(f)!=1:raise ValueError('missing unique terminal shape')
        a=json.loads(z.read(f[0]))
    if [sum(a['calls'].values()),sum(a['costs'].values())]!=meta['charged'] or len(a['accepted'])!=meta['accepts'] or len(a['trials'])!=meta['trials']:
        raise ValueError('terminal counts differ')
    return a


def restore(F,c,files):
    parent,budget,old=receive(F,c,*files[:4])
    a=summary(files[4],c['gauss_parent']);b=summary(files[5],c['separate_cap_run'])
    if a['material']!=F.tag() or b['material']!=F.tag() or a['prior_scene']!=old['scene'] or b['upstream']!=old['scene']:
        raise ValueError('the two spatial inputs have different source or material')
    basis=Basis(*c['original_empty_spline']);shape=Shape(parent,basis,np.zeros((basis.raw.size,3)))
    for item in a['accepted']:
        basis=Basis(*item['basis']);shape=Shape(shape,basis,item['coeff'])
        if sha(raw(shape.tag()))!=item['scene']:raise ValueError('different registered Cartesian parent')
    if a['scene']!=sha(raw(shape.tag())) or a['held'][-1]['scene']!=a['scene'] or b['held'][-1]['scene']!=b['scene']:
        raise ValueError('terminal independent observation does not belong to saved shape')
    q=np.asarray(b['q'],float);h0=a['held'][-1]['whole']['peak']
    history=[h0,old['held']['peak'],old['source']['original_observations']['peak'],
             old['source']['previous']['physical'],old['source']['previous']['source']['previous_independent_peaks']]
    print('RETAINED_DISTINCT_45_AND_47',a['scene'],b['scene'],a['accepted'][-1]['trial']['scale'],
          [r['signed']['peak'] for r in a['rounds'] if 'signed' in r],q.tolist(),flush=True)
    return shape,budget,list({sha(raw(x)):x for x in history}.values()),q,dict(shape=a['scene'],cap_donor=b['scene'],
        parent45=c['gauss_parent'],cap47=c['separate_cap_run'],cap_coefficients=q.tolist(),source_waist=old['scene'])
