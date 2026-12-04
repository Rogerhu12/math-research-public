"""Recover complete held physical pairs at immutable working and material coordinates."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from flint import ctx

import r938_measure_nonlocal_material_stretch_by_separating_the_ends_of_true_spatial_chords_on_the_full_fixed_polar_annulus as chords
import r938_build_the_full_positive_radius_world_at_both_new_meridians_using_transverse_curvature_at_constant_physical_height as profiles
import r938_continue_the_full_larger_negative_shoulder_to_half_arclength_and_replace_the_retired_flat_polar_reference as extended


def main(cfg,directory,out):
    ctx.prec=128
    config=cfg['operator']
    with np.load(directory/config['parent_world']['name']) as z:
        data={k:z[k] for k in ('parameters','hard_left','hard_right','heading_knots','heading_controls','radius_knots','weights')}
        model=extended.Radius(profiles.Model(data),float(z['extension']),float(z['hyperbolic_q']),float(z['return_at']))
    b,q,h,H,L=data['parameters'][:5]
    doc=dict(heights=H,material_length=L,relative_metric_allowance=1e-6,objects=[])
    for source in config['worlds']:
        path=directory/source['name']
        with path.open('rb') as f:
            assert path.stat().st_size==source['bytes'] and hashlib.file_digest(f,'sha256').hexdigest()==source['sha256']
        with np.load(path) as z:
            if 'material_x_jet' in z:
                x,u=z['working_x'],z['working_u'];p,v=z['material_x_jet'][0],z['material_u_jet'][0]
                X=z['working_six'][0]
                assert np.max(abs(X-z['material_six'][0]))<1e-12
            else:
                x,u=z['material_x'],z['material_u'];p,v=x,u
                X=z['material_six'][0]
        rows=[]
        for r in config['radii']:
            if r<.35:assert 2*H>=10*r
            row=chords.read(model,x,u,X,p,v,r,1e-6,config)
            rows.append(row)
            print('NONLOCAL_POLAR_CHORD',source['name'],json.dumps(row,allow_nan=False),flush=True)
        doc['objects'].append(dict(source=source,readings=rows))
        (out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    return doc

if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
