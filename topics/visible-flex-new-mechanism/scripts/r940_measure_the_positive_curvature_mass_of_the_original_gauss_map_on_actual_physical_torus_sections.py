"""Measure registered-invariant positive curvature mass on the true raw physical time sections."""
import json
from pathlib import Path
import numpy as np
from actual_focal_samples import approx
from affine_conformal_rows import rational_jets
from interval_material_anchors import exact_parameter
from actual_integrated_conormal_change import Parent
from joint_first_and_later_torus_odd_supports import report
from initial_normal_support_cover import main as initial_cover


def sample_mass(K,b,shape,phase):
    nx,ny=shape
    u,v=np.meshgrid((np.arange(nx)+phase)/nx,(np.arange(ny)+1-phase)/ny,indexing='ij')
    q=np.column_stack((u.ravel(),v.ravel()))
    parts=[]
    for local in np.array_split(q,(len(q)+719)//720):
        X=rational_jets(approx(K,local),b)
        n=np.cross(X[:,1],X[:,2]);j=np.linalg.norm(n,axis=1);n/=j[:,None]
        B=(X[:,3:]@n[:,:,None])[:,:,0]
        f=(B[:,0]*B[:,2]-B[:,1]**2)/j
        parts.append(f)
    w=np.concatenate(parts).reshape(nx,ny)
    plus=np.maximum(w,0).mean();minus=np.maximum(-w,0).mean()
    return [float(plus),float(minus),float(w.mean()),float(w.min()),float(w.max())]


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    A=Parent(p,expected=48532695219);source=A.rec['source_world']
    if A.B.bound['sha256']!='606f2fb442a8e88dfe4db5540ae2be9c0d0500c8f2a55261d7db7d120976e658' or A.h>=0:
        raise ArithmeticError('unexpected original Gauss map')
    ids=sorted(set([0,1,48,96,140,164,192,230,292,328,len(A.ts)-1]))
    result=[]
    for j in ids:
        b=np.array(list(map(float,exact_parameter(A.B.g['maps'],float(A.ts[j])))))
        values=[sample_mass(A.B.K[j],b,s,a) for s,a in [((103,107),.417),((241,251),.619)]]
        result.append([j,float(A.ts[j]),*values])
    pp=np.array([row[-1][0] for row in result]);i,j=np.argsort(pp)[[0,-1]]
    print('positive curvature mass on actual raw torus sections',result,'largest measured difference',result[i][0],result[j][0],float(pp[j]-pp[i]),flush=True)
    report(o,'positive_gaussian_curvature_mass_on_eleven_true_parent_time_sections_of_the_regular_odd_support_torus.json',
           dict(source=source,parent=A.B.bound,columns=['positive_mass','negative_mass','signed_mass','minimum','maximum'],
                grids=[[103,107],[241,251]],sections=result,measured_extrema=[result[i][0],result[j][0]],
                scope='Two independent numerical quadratures of the immutable signed curvature density; directed mass comparison remains open.'))
    initial_cover()


if __name__=='__main__':main()
