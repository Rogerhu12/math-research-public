"""Whole-sphere upper distances and Schur lower chord gates for registered hard shoulder labels."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.distance import pdist, squareform
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
cfg=json.loads(Path(sys.argv[1]).read_text())
path=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
r=.925
first=np.load(path/'whole-racetrack-closed-sphere-0.npz')
Y=first['whole_vertices'];y=first['upper_wall_y'];s=first['s'];n=len(s)
rings=(len(Y)-2)//n;middle=rings//2;half=first['upper_wall_six'].shape[0]
hrows=np.array([np.argmin(abs(y-yy)) for yy in (0.,.125,.25,.4,.55,.65,.75)])
hrows=np.unique(np.r_[middle-hrows,middle+hrows])
hard=(hrows[:,None]*n+np.arange(0,n,cfg['hard_angular_stride'])[None,:]).ravel()
def thin(x,step):
    keys=np.floor(x/step).astype('int32')
    return np.unique(keys,axis=0,return_index=True)[1]
ids=np.unique(np.r_[hard,thin(Y,.057),len(Y)-1,len(Y)-2])
V=Y[ids];nh=np.searchsorted(ids,hard)
pairs=cKDTree(V).query_pairs(.39,output_type='ndarray')
wide=thin(V,.223);b=wide[cKDTree(V[wide]).query_pairs(1.29,output_type='ndarray')]
p=np.unique(np.sort(np.vstack([pairs,b]),axis=1),axis=0)
ds=np.linalg.norm(V[p[:,1]]-V[p[:,0]],axis=1)
# Every arc price is a genuine on-surface path upper for the exact vertices, from full reference reach.
cost=2*r*np.arcsin(ds/(2*r));graph=coo_matrix((cost,(p[:,0],p[:,1])),shape=(len(V),len(V))).tocsr()
dmax=None;dmin=None;phys=[]
for i in range(9):
    z=np.load(path/f'whole-racetrack-closed-sphere-{i}.npz')['whole_vertices'][hard]
    phys.append(z);d=squareform(pdist(z));dmax=d if dmax is None else np.maximum(d,dmax)
    dmin=d if dmin is None else np.minimum(d,dmin)
xi=np.sqrt((1-.000001)/(1+.000001))
d0=squareform(pdist(phys[0]));blow=2*r*np.sin(np.minimum(np.pi/2,xi*dmax/(2*r)))
u=np.zeros_like(d0)
for start in range(0,len(hard),24):
    keep=nh[start:start+24]
    u[start:start+len(keep)]=dijkstra(graph,directed=False,indices=keep)[:,nh]
if not np.isfinite(u).all():raise ValueError('unconnected gate graph')
res=dmax*xi-u
tr=np.triu(np.ones_like(u,dtype=bool),1)
far=tr&(dmax>2*r);extended=tr&(res>1e-7)
top=np.argpartition(np.where(far,res,-np.inf).ravel(),-24)[-24:]
top=sorted([np.unravel_index(x,res.shape) for x in top],key=lambda ab:-res[ab])
rr=[];pp={}
for rank,(a,b) in enumerate(top):
    _,pred=dijkstra(graph,directed=False,indices=nh[a],return_predecessors=True)
    walk=[nh[b]]
    while walk[-1]!=nh[a]:walk.append(pred[walk[-1]])
    verts=V[walk[::-1]]
    rr.append(dict(hard_a=int(a),hard_b=int(b),full_a=int(hard[a]),full_b=int(hard[b]),d0=float(d0[a,b]),
                   combined_max_chord=float(dmax[a,b]),intrinsic_upper=float(u[a,b]),world_walk_count=len(verts),
                   future_minus_initial_upper=float(res[a,b])))
    pp[f'walk_{rank}']=verts
np.savez_compressed(out/'whole-initial-geometry-and-all-registered-hard-chord-gates.npz',
                    hard_ids=hard,actual_hard_world=phys,initial_intrinsic_upper=u,dmax=dmax,dmin=dmin,
                    schur_lower=blow,chosen_graph_world_ids=ids,graph_edges=p,graph_costs=cost,**pp)
report=dict(whole_vertices=len(Y),graph_vertices=len(V),graph_edges=len(p),hard=len(hard),
            clips=int(extended.sum()),far_worst=rr[0],all_schur_excess=float((blow-dmin)[tr].max()),
            largest_chord_over_upper=float(res[tr].max()),note='Measured fields and path candidates; continuous exclusion requires directed endpoint data.')
(out/'complete-shortest-path-gates.json').write_text(json.dumps(dict(report=report,top=rr),indent=2))
print('entire new reference metric gate',report,flush=True)
