"""Use four saved endpoint boxes and one true curvature to test both global orientations."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from flint import arb,ctx
import r939_bound_the_complete_diameter_change_of_a_moving_periodic_ruled_band_and_test_two_actual_closed_returns as band


def run(cfg,old,out):
    ctx.prec=150
    summary=(old/'summary.json').read_bytes()
    if hashlib.sha256(summary).hexdigest()!=cfg['band_summary_sha']:raise ValueError('wrong endpoint certificate')
    data=json.loads(summary)
    scale=arb(data['endpoints'][0]['scale'][0]).union(arb(data['endpoints'][0]['scale'][1]))
    boxes=np.load(old/'compact-directed-position-boxes.npy')
    par=list(map(band.exact,cfg['compact']))
    width=band.exact(cfg['half_width']);demand=band.exact('0.18')
    def point(station,side):
        i=station*cfg['end_bins']//512
        z=boxes[2*i+(side==1)]
        X=[(arb(int(lo))/cfg['xy_scale']).union(arb(int(hi))/cfg['xy_scale']) for lo,hi in z]
        d,p,h,j=band.directors(par,scale,arb.pi()*station/256)
        speed=band.norm(p);e=[g/speed for g in p];f=band.cross(d,e)
        r=side*width
        N=[(r*v-u)/(1+r*r).sqrt() for u,v in zip(e,f)]
        return X,N
    rows=[]
    for sign,i,si,j,sj in ((-1,249,-1,7,1),(1,378,1,134,-1)):
        x,n=point(i,si);y,m=point(j,sj)
        D=[a-b for a,b in zip(x,y)];V=[sign*(a-b) for a,b in zip(n,m)]
        c=band.dot(D,V);g=64-band.dot(V,V);d=band.dot(D,D)
        root=(c+(c*c+g*d).sqrt())/g
        clearance=band.norm([a+demand*b for a,b in zip(D,V)])-8*demand
        if not(root>demand and clearance>0):raise ValueError('orientation not excluded')
        rows.append(dict(sign=sign,marks=[[i,si],[j,sj]],rolling_radius_lower=str(root.lower()),violation_at_point_18=str(clearance.lower())))
    i=293
    d,p,h,j=band.directors(par,scale,arb.pi()*i/256)
    k=band.dot(band.cross(d,p),h)/band.norm(p)**3
    B=(abs(k)+(k*k+4).sqrt())/2
    cap=1/B
    if not cap<demand:raise ValueError('chosen principal-curvature witness insufficient')
    res=dict(orientations=rows,center_mark=[i,0],principal_curvature_lower=str(B.lower()),largest_reach_upper=str(cap.upper()),old_position_boxes=4,new_position_integrals=0)
    (out/'summary.json').write_text(json.dumps(res,indent=2)+'\n')
    print('TWO_ORIENTATIONS_GLOBAL_CLOSURE_EXCLUSION',json.dumps(res),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
