"""Compare intrinsic ball-area excesses on the two actual torus endpoints."""
import json
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from flint import ctx
from scipy.spatial import cKDTree
import r940_construct_a_global_periodic_intrinsic_distance_calibration_at_the_two_actual_harmonic_markers_of_the_repaired_terminal_torus as old

def measure(ob,n,m):
    z=old.points(n,m,.5,.5);parts=[]
    for p in np.array_split(z,(len(z)+639)//640):
        w=ob.world(p);v=np.cross(w[:,1],w[:,2]);A=np.linalg.norm(v,axis=1);N=v/A[:,None]
        S=np.einsum('pki,pi->pk',w[:,3:],N)
        mass=(S[:,0]*S[:,2]-S[:,1]**2)/A
        parts.append(np.column_stack((w[:,0],A,mass)))
    a=np.vstack(parts);return a[:,:3],a[:,3],a[:,4]
def test(x,mass,area,t0,t1):
    neg=mass<0;pos=mass>=0
    d=np.empty(len(x))
    d[neg]=cKDTree(x[pos]).query(x[neg])[0];d[pos]=cKDTree(x[neg]).query(x[pos])[0]
    rows=[]
    for loss in [0.,.025,.05,.08,.10]:
        near=np.maximum(0,d-loss)
        for R in np.arange(.055,.405,.005):
            j=np.clip(near/R,0,1)
            f=j*j*(6-8*j+3*j*j)
            lower=(1-1.1*R**2/6)*np.maximum(-mass,0)@f/len(x)-(1+1.1*R**2/5)*np.maximum(mass,0)@(1-f)/len(x)
            e=.000001;L2=(1+e)/(1-e)
            ratio=L2**4*(1+t0*L2*R*R/5)
            ceiling=ratio*t1+12*(L2**2-1)*area/R**2
            rows.append([loss,R,lower,ceiling,lower-ceiling])
    return [max([a for a in rows if a[0]==loss],key=lambda a:a[4]) for loss in (0,.025,.05,.08,.10)],rows
def main():
    ctx.prec=128;m=old.ray.FastMovie()
    a=np.load(next(Path('new-repair').rglob('true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz')))
    m.anchor=a['world_centers'];m.direction=a['world_directions'];co=a['coef']
    C=tuple(a[j][-1] for j in ('focal_centers','focal_normals','focal_tangents'))
    start=old.Endpoint(m,np.zeros_like(co),None,F(0))
    end=old.Endpoint(m,co,(C,a['repair_proposal'][-1]),F(1))
    X,A,K=measure(start,384,160);Y,B,C=measure(end,127,67)
    result=[];full=[]
    for tend in [1.1,4.0,9.0]:
        for upper in [np.maximum(-C,0).mean(),21.35]:
            best,all_=test(X,K,A.mean(),tend,upper)
            result.append(dict(terminal_Klower=-tend,terminal_negative_upper=upper,best=best));full.append(all_)
    np.savez_compressed('physical-ball-curvature-mass-panels-and-interface-distances.npz',initial_X=X,initial_J=A,initial_KJ=K,terminal_Y=Y,terminal_J=B,terminal_KJ=C,prices=full)
    print('RESULT '+json.dumps(dict(initial_area=float(A.mean()),initial_mass=float(np.maximum(-K,0).mean()),values=result),separators=(',',':')),flush=True)
if __name__=='__main__':main()
