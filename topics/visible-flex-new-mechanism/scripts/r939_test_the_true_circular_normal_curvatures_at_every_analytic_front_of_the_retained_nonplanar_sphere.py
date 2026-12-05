"""Test each analytic interface of one restored reference immersion at true material angles."""
import json
import sys
from pathlib import Path

import numpy as np
from flint import arb, arb_mat
import r939_bound_the_full_endpoint_areas_and_spatial_volumes_of_the_actual_nonplanar_spheres_from_rectangular_vector_moments as m


def main():
    cfg=json.load(open(sys.argv[1]))
    raw=np.load('previous/recover.npz')['control']
    assert len(raw)==171
    pieces=m.make_pieces()
    angles=[2*m.PI*j/17 for j in range(17)]
    primitives=arb_mat([[2*sum((k*(v-u)).sin()/k for k in range(1,8))/17 for u in angles] for v in angles])
    derivatives=arb_mat([[-2*sum(k*(k*(v-u)).sin() for k in range(1,8))/17 for u in angles] for v in angles])
    result=[]
    for i,pc in enumerate(pieces):
        for x in ([0,1] if i==len(pieces)-1 else [0]):
            field=m.Field(pc,raw,0)
            angle,da,p,w=field.data(arb(x));e=[];de=[]
            for u in angles:
                y=[-u.sin(),u.cos(),arb(0)]
                d=[arb(0)]*3
                for k,j in [(3,0),(4,2)]:
                    y,d=m.rotate(y,d,k,angle[j:j+2],da[j:j+2],((k*u).cos(),(k*u).sin()))
                e.append(y);de.append(d)
            Q=primitives*arb_mat(e)*m.A;Qs=primitives*arb_mat(de)*m.A
            Quu=derivatives*arb_mat(e)*m.A
            row=[]
            for j in range(17):
                q=[Q[j,k] for k in range(3)]
                v=[z+y+Qs[j,k] for k,(z,y) in enumerate(zip(p,m.cross(w,q)))]
                qu=[m.A*y for y in e[j]]
                n=m.cross(qu,v)
                measure=m.dot([Quu[j,k] for k in range(3)],n)/(m.dot(n,n).sqrt()*m.A**2)
                row.append(measure)
            best=max(range(17),key=lambda j:float(abs(row[j]).lower()))
            assert abs(row[best]).lower()>0
            result.append(dict(s=str(pc['l']+x*pc['d']),angle=best,normal_curvature=str(row[best]),
                               all_witnesses=[str(y) for y in row]))
    minimum=min(abs(arb(v['normal_curvature'])).lower() for v in result)
    report=dict(interfaces=len(result),minimum_pointwise_witness=str(minimum),rows=result,
                archived_coefficients=cfg['previous_archive_sha256'])
    (Path(sys.argv[2])/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print('ANALYTIC_INTERFACE_WITNESSES',len(result),str(minimum),flush=True)

if __name__=='__main__':main()
