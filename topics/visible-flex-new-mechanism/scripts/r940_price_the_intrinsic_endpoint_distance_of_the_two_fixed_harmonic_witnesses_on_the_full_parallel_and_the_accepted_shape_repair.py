"""Initial and terminal intrinsic path upper bounds for the retained marked torus.

The endpoint locations are held fixed under the new material jet maps. A
rolling-ball path weight requires a validated reach bound for the matching
endpoint shape. For other proposed shapes the same calculation is recorded
only as a numerical estimate, pending their own reach proof.
"""
import json,time
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from flint import ctx
import r940_price_the_saved_three_step_torus_proposal_with_independent_physical_and_material_ray_parameters as ray

joint=ray.joint
ph=ray.ph
chart=ray.chart
import r940_repair_the_actual_coupled_torus_proposal_on_its_sharp_principal_contacts_with_joint_adjacent_time_curvature_loads as repair
R=.95379

def mesh_path(m,t,old,grid,k,correct=None):
    # Return physical raw labels of the two exact installed harmonic marks.
    # Their registered output is evaluated separately from the sampling net.
    Wm,mt,pmarks=m.registered(t,joint.marks)
    P=np.vstack((pmarks,grid))
    xyz=[]
    normals=[]
    prescale=ray.scales(m,t,old,np.zeros_like(old))[0.]
    def physical(pts):
        w=m.geo(t,pts)
        surf=w.copy()
        for j,c in ph.neighboring(t):
            if c and np.any(old[j]):
                surf+=c*(ph.columns(w,m.anchor[j],m.direction[j])@old[j])
        surf=prescale*surf
        if correct is not None:
            C,d=correct
            if np.any(d):surf+=repair.columns(surf,C)@d
        return surf
    sfinal=1.
    if correct is not None:
        agrid=chart.grid(99,57,(.339,.163))
        areas=np.concatenate([ph.areas(physical(g)) for g in np.array_split(agrid,6)])
        sfinal=np.sqrt(m.s.area/areas.mean())
    for pts in np.array_split(P,max(1,(len(P)+1023)//1024)):
        surf=physical(pts)
        xyz.append(sfinal*surf[:,0]);normals.append(ph.normals(surf))
    X=np.vstack(xyz)
    N=np.vstack(normals)
    u=X[1]-X[0];chord=np.linalg.norm(u);u/=chord
    angles=np.arcsin(np.clip(abs(N[:2]@u),0,1))
    tau=np.minimum(angles,chord/(2*R))
    tangent=chord+R*np.sum(tau-np.sin(angles)+np.sin(angles-tau))
    spheres=[]
    for sign in (1,-1):
        centers=X+sign*R*N
        delta0=X[0]-centers;delta1=X[1]-centers
        d0=np.linalg.norm(delta0,axis=1);d1=np.linalg.norm(delta1,axis=1)
        ok=np.flatnonzero((d0>R+.00001)&(d1>R+.00001))
        if not len(ok):continue
        a=d0[ok];b=d1[ok]
        theta=np.arccos(np.clip(np.einsum('pi,pi->p',delta0[ok],delta1[ok])/(a*b),-1.,1.))
        aa=np.arccos(R/a);bb=np.arccos(R/b)
        lower=np.where(theta>aa+bb,np.sqrt(a*a-R*R)+np.sqrt(b*b-R*R)+R*(theta-aa-bb),chord)
        mpos=lower.argmax()
        spheres.append(dict(lower=float(lower[mpos]),sign=sign,label=P[ok[mpos]].tolist(),
                          center=centers[ok[mpos]].tolist(),radii=[float(a[mpos]),float(b[mpos])]))
    tree=cKDTree(X)
    pairs=[]
    for at in range(0,len(P),2048):
        d,ids=tree.query(X[at:at+2048],k=k+1)
        i=np.broadcast_to(np.arange(at,at+len(d))[:,None],ids.shape)
        ok=(i!=ids)&(d<1.96*R)
        pairs.append(np.minimum(i[ok],ids[ok]).astype('int64')*len(P)+np.maximum(i[ok],ids[ok]))
    keys=np.unique(np.concatenate(pairs));i,j=keys//len(P),keys%len(P)
    d=np.linalg.norm(X[i]-X[j],axis=1)
    w=2*R*np.arcsin(d/(2*R))
    graph=csr_matrix((np.r_[w,w],(np.r_[i,j],np.r_[j,i])),shape=(len(P),len(P)))
    dd,pred=dijkstra(graph,indices=0,return_predecessors=True)
    if not np.isfinite(dd[1]):raise ArithmeticError("disconnected markers")
    path=[1]
    while path[-1]!=0:
        path.append(int(pred[path[-1]]))
    path=np.asarray(path[::-1])
    return dict(edge_count=len(keys),scalar=float(dd[1]),world_chord=float(np.linalg.norm(X[0]-X[1])),
                source_labels=P[path].tolist(),xyz=X[path].tolist(),tangent_lower=float(tangent),tangent_angles=angles.tolist(),spheres=spheres,
                individual_chords=np.linalg.norm(np.diff(X[path],axis=0),axis=1).tolist())

def main():
    ctx.prec=120;tic=time.monotonic()
    m=ray.FastMovie()
    saved=np.load(next(Path('joint-three').rglob('new-physical-torus-and-its-full-positive-material-shears-with-a-single-smooth-metric.npz')))
    m.anchor=saved['world_centers'];m.direction=saved['world_directions']
    old=saved['coef'];result=[];full={}
    returned=np.load(next(Path('new-repair').rglob('true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz')))
    if returned['selected_multiplier']!=1.:raise ArithmeticError('expected accepted full field')
    C=tuple(returned[j][-1] for j in ('focal_centers','focal_normals','focal_tangents'))
    correction=(C,returned['repair_proposal'][-1])
    for name,c in [('actual-area-normalized-parallel',np.zeros_like(old)),('four-step',old),('retained-three-step-after-curvature-repair',returned['coef'])]:
        # At t=0 all three inputs are physically identical.
        for t in (F(0),F(1)):
            if t==0 and name!='actual-area-normalized-parallel':continue
            for n,b,k in ((97,53,64),(151,83,96),(227,127,128)):
                z=chart.grid(n,b,(.347,.153));out=mesh_path(m,t,c,z,k,correction if name.startswith("retained-three") else None)
                tag=f'{name}-{t}-{n}';full[tag]=out
                result.append([name,str(t),n,b,k,out['edge_count'],out['scalar'],out['world_chord'],len(out['xyz']),out['tangent_lower'],max(v['lower'] for v in out['spheres'])])
                print('ANCHOR PATH',result[-1],flush=True)
    Path('two-literal-endpoint-harmonic-mark-paths-and-source-labels.json').write_text(json.dumps(dict(data=result,paths=full)))
    print('RESULT '+json.dumps(dict(data=result,seconds=time.monotonic()-tic),separators=(',',':')),flush=True)

if __name__=='__main__':main()
