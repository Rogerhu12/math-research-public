"""Test which actual physical time gives a shorter initial diameter while maintaining both registered motion witnesses."""
from pathlib import Path
import json
import numpy as np
from scipy.spatial import ConvexHull,distance
import geometry as E
from density_mob import Family,grid
from mobius import image
from sections import signed_witness
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);fam=Family(p)
    spec=np.load(p/'physical-conformal-and-harmonic-translation-every-control.npz')
    tt=spec['times'];co=spec['coeff'];report=json.loads((p/'actual-physical-conformal-regional-area-controls-and-tube.json').read_text())
    rows=np.array(report[1]);basis=E.Basis(grid(87,97,.231).reshape(-1,2),81,89,0)
    z=grid(39,43,.187).reshape(-1,2);D=[];P=[];fields=[];fc=[]
    for t,bo,k,s in rows:
       c=np.array([np.interp(t,tt,a) for a in co.T]);X=fam.at(t)
       v=s*image(basis.jets(X)[:,0],c[:3]);ids=ConvexHull(v).vertices
       dd=distance.cdist(v[ids],v[ids]);i,j=np.unravel_index(dd.argmax(),dd.shape);D.append(dd[i,j]);P.append((ids[i],ids[j]));fc.append(bo)
       fields.append(s*image(E.Basis(z+c[3:],81,89,0).jets(X)[:,0],c[:3]))
    D=np.array(D);fc=np.array(fc);candidates=[];x=[]
    for i in np.argsort(D):
        if all(abs(rows[i,0]-rows[j,0])>.035 for j in candidates):candidates.append(int(i))
        if len(candidates)==6:break
    for i in candidates:
        for j in set([0,len(D)-1,int(D.argmax()),int(np.argmax(abs(rows[:,0]-rows[i,0])))]):
            if i==j:continue
            wit=[signed_witness(fields[i],fields[j],sg) for sg in (1,-1)]
            ray=[f['lower']/D[i] for f in wit];factor=fc.max()*D[i]/float(spec['diameter_cap'])
            x.append([float(rows[i,0]),float(rows[j,0]),float(D[i]),float(D[j]),ray,float(factor),int(i),int(j),wit])
    a=min(x,key=lambda r:(min(r[4])<.308,r[5],-min(r[4])))
    q=dict(input_times=len(rows),minimum_sampled_diameter=float(D.min()),maximum_sampled_diameter=float(D.max()),
           global_min_time=float(rows[D.argmin(),0]),global_max_time=float(rows[D.argmax(),0]),
           true_gauge_candidate=a[:8],extremal_all_time_focal=report[0]['maximum_ball_focal'])
    print('physical rebase with material and image-change witnesses',q,flush=True)
    np.savez_compressed(o/'actual-diameter-at-every-retained-canonical-world.npz',time=rows[:,0],diameter=D,extremal_points=np.array(P))
    (o/'candidate-physical-bases-and-registered-positions.json').write_text(json.dumps([q,x],default=lambda w:w.item()))
if __name__=='__main__':main()
