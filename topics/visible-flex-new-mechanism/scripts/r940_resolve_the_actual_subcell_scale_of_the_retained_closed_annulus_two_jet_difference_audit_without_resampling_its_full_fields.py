"""Reuse the existing full-field receipt, testing only the offset difference probes at the subcell scales."""
import json
import sys
import time
from pathlib import Path
import numpy as np
import r940_recover_the_whole_shortened_common_metric_cylinder_and_both_smooth_boundary_circles_at_arbitrary_fixed_material_coordinates as core

def main(out):
    t=time.perf_counter();out.mkdir(exist_ok=True)
    saved=json.loads((Path(sys.argv[2])/'previous-full-fields-summary.json').read_text())
    assert saved['all_gram']<3e-13 and saved['arclength_and_intrinsic_geodesic_curvature']<3e-11
    assert saved['mirror']<3e-13 and saved['all_jet_fd']>=5e-5
    l=np.unique(np.r_[np.linspace(0,core.PERIOD,385,endpoint=False),0,core.LC,core.LC+core.L,core.LH,core.LH+core.H,.9,core.LH-.9])
    w=core.rim_width(l)[0];ll=np.repeat(l,13)[19::17]+.000181;yy=(w[:,None]*np.linspace(-1,1,13)).ravel()[19::17]-.000223
    scales=np.array([1.7e-6,8.5e-7,4.25e-7])
    mx=np.zeros(3);m4=np.zeros(2);m4loc=None;loc=None;fail=[];slope=[]
    for lam in saved['phases']:
        b=core.Body(lam);oracle=b.eval(ll,yy)
        for ds,du in ((1,0),(0,1)):
            truth=oracle[[1,3,4] if ds else [2,4,5]]
            values=[]
            for h in scales:
                values.append((b.eval(ll+h*ds,yy+h*du)[:3]-b.eval(ll-h*ds,yy-h*du)[:3])/(2*h))
            errors=[np.max(abs(d-truth),axis=(0,2)) for d in values]
            for j,err in enumerate(errors):
                i=int(np.argmax(err))
                if err[i]>mx[j]:
                    mx[j]=err[i]
                    if j==0:loc=[lam,ds,du,float(ll[i]),float(yy[i]),int(i)]
            for i in np.where(errors[0]>4.e-5)[0]:
                fail.append(dict(lam=lam,axis=[ds,du],l=float(ll[i]),y=float(yy[i]),errors=[float(v[i]) for v in errors]))
            for j in range(2):
                ex=(4*values[j+1]-values[j])/3
                er=np.max(abs(ex-truth),axis=(0,2));i=int(np.argmax(er))
                if er[i]>m4[j]:
                    m4[j]=er[i]
                    if j==0:m4loc=[lam,ds,du,float(ll[i]),float(yy[i]),int(i)]
    rec=dict(previous_fields_recomputed=0,previous_full_field_artifact=16014007322,first_maximum_location=loc,
        first_fourth_order_maximum_location=m4loc,steps=scales.tolist(),centered=mx.tolist(),fourth_order=m4.tolist(),
        near_threshold_probes=fail,retained_full_gram_error=saved['all_gram'],retained_rim_kg=saved['arclength_and_intrinsic_geodesic_curvature'],
        science_seconds=time.perf_counter()-t)
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n')
    print('SECOND_JET_MULTISCALE',json.dumps(rec),flush=True)
    assert abs(mx[0]-saved['all_jet_fd'])<1e-8 and mx[1]<5e-5 and mx[2]<5e-5 and max(m4)<5e-5
if __name__=='__main__':main(Path(sys.argv[3]))
