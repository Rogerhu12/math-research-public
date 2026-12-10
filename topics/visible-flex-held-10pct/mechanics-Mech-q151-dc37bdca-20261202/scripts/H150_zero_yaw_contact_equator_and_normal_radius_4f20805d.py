"""Read the actual natural equatorial support from the registered q151 tensor.

Compare support values and planar curvature to the original material jet map;
no equilibrium or material energy is evaluated here.
"""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import traceback

import numpy as np
import q151_geometry as geom

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]


def check(ok,s):
    if not ok:raise ValueError(s)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def run(a):
    p=json.loads(a.plan.read_bytes())
    check(digest(a.plan)==a.plan_sha256 and p['case']==os.environ['CASE'] and
          p['entry']==[HERE.relative_to(BASE).as_posix(),digest(HERE)] and
          p['geometry']==['scripts/q151_geometry.py',digest(Path(geom.__file__))],
          'Different signed natural geometry')
    a.out.mkdir(parents=True,exist_ok=True)
    record=dict(entry=p['entry'],plan=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256],
                run=os.environ['GITHUB_RUN_ID'],source=os.environ['GITHUB_SHA'],ready=False)
    try:
        g=geom.Q151Geometry.from_cache(a.cache)
        n=g.data['core_frequencies'].ravel()
        c=g.data['core_coefficients'].ravel()
        record.update(n=n.tolist(),c=c.tolist(),height=float(g.height),inputs=list(geom.SHA))
        check(np.array_equal(n,2*np.arange(1,21)) and c.shape==(20,) and
              abs(g.height-2.463835928967381)<1.e-11,'Different support order or height')
        rows=[]
        for N in (64,128,256):
            phi=np.arange(N)*2*np.pi/N
            ang=phi[:,None]*n[None,:]
            weight=(1-n*n)*c
            material=phi+np.sin(ang)@(weight/n)
            support=1+np.cos(ang)@c
            first=-np.sin(ang)@(n*c)
            radius=1+np.cos(ang)@weight
            normal=np.column_stack((np.cos(phi),np.sin(phi)))
            tangent=np.column_stack((-np.sin(phi),np.cos(phi)))
            point=normal*support[:,None]+tangent*first[:,None]
            jets=g.jets('shoulder',[0.],material,side=1,alpha=0.)
            errors=[float(np.max(np.abs(jets[j][0,:,:2]-truth))) for j,truth in
                    ((0,point),(2,tangent),(5,-normal/radius[:,None]))]
            rows.append(dict(size=N,point_tangent_second_errors=errors,radius_min=float(min(radius)),
                             height_error=float(np.max(np.abs(jets[0][0,:,2])))))
        record['comparisons']=rows
        record['ready']=all(max(r['point_tangent_second_errors']+[r['height_error']])<1.e-8
                            and r['radius_min']>0 for r in rows)
    except Exception as exc:
        record.update(error=str(exc),trace=traceback.format_exc()[-1300:])
        raise
    finally:
        (a.out/'actual_H150_zero_yaw_waist_support.json').write_text(
            json.dumps(record,allow_nan=False,indent=2)+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
