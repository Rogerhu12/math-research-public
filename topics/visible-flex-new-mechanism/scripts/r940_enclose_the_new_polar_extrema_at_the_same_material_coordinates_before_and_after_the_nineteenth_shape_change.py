"""Turn newly retained polar contacts into position-only witnesses on each of two different complete spheres."""
import json
import sys
from pathlib import Path

import numpy as np
from complete_frozen_world import CompoundedCarrier,read
from open_orbit_green import OrbitFields
from joined_material import member
from side_chord_intervals import World,box,choose_feet,decimal_endpoint,dot,radius
from true_polar_intervals import Pole
from curved_pressure_exchange import sample_metrics


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root,cfg['parent_member'])) as f:base={k:f[k] for k in f.files}
    raw=CompoundedCarrier(base,base)
    for j in range(1,5):
        q=read(root,cfg['end_archive'],f'accepted-single-model-three-screen-step-{j:02d}.npz')
        raw.orbits.append((OrbitFields(q['centers'],q['radii'],q['components']),q['c']))
    archived=read(root,cfg['nineteenth_archive'],'accepted-recovered-Riesz-five-price-nineteenth-world-map.npz')
    drec=json.loads(member(root/str(cfg['side_proof_archive']),'eighteenth-directed-position-only-four-neighbour-and-antipode-witnesses.json').read_text())
    st=max(drec['diameter_lower_witness'],key=lambda q:q['D_lower'])['material']
    report={}
    def save():(out/'two-new-polar-witnesses-on-each-actual-physical-sphere.json').write_text(json.dumps(report,indent=2))
    for number,name in [(18,'eighteenth-new-outer-cap-contacts-in-true-cartesian-pole-material.npz'),
                        (19,'nineteenth-top-contacts-in-actual-pole-coordinates.npz')]:
        if number==19:
            raw.orbits.append((OrbitFields(archived['centers'],archived['radii'],archived['components']),archived['c']))
        points=read(root,cfg['nineteenth_archive'],name)
        pole=Pole(base,raw.orbits)
        # The 18-side input was already enclosed, so only the changed 19-side opposite pair is new.
        if number==18:
            dlo=drec['D_lower_times_1e12']
        else:
            side=World(base,raw.orbits,base);x=side.point(*st);dlo=decimal_endpoint(2*dot(x,x).sqrt(),False)
        rep=dict(d_lower_times_1e12=dlo,registered_side=st,tests=[])
        report[number]=rep
        order=np.argsort(-sample_metrics(points['W6'])[1])
        for ii in order[:2]:
            xy=points['polar_xy'][ii]
            w=points['W6'][ii];X=pole(*xy)
            err=max(abs(float(a)-b) for a,b in zip(X,w[0]))
            if err>4e-10:raise ArithmeticError(('wrong retained physical jets',number,xy,w[0],box(X)))
            for h in (.0001,.00004,.000015):
                feet=choose_feet(xy,w,h);Q=[pole(*p) for p in feet]
                rhi=radius(X,Q)
                rep['tests'].append(dict(center=xy.tolist(),world=box(X),h=h,r_upper_times_1e12=rhi,
                                         neighbours=feet.tolist(),enclosed_world_neighbours=list(map(box,Q))))
                save()
        hi=min(t['r_upper_times_1e12'] for t in rep['tests'])
        rep.update(upper_radius_units=hi,diameter_window_units=[dlo,10*hi],strictly_ruled_out=dlo>10*hi)
        save();print('DIRECTED_REAL_POLAR_CONTACT_BEFORE_OR_AFTER_THE_SPATIAL_STEP',number,dlo,hi,10*hi-dlo,flush=True)


if __name__=='__main__':main()
