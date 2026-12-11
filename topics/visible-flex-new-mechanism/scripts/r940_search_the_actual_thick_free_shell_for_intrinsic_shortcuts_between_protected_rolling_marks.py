"""Find actual marked cross-phase intrinsic shortcuts through the thick free rolling shell."""
from pathlib import Path
import json
import sys

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree, distance
from r940_change_the_free_gated_sphere_with_transverse_cartesian_fields_and_price_the_true_signed_two_foot_derivatives import sphere_grid
from r940_move_the_entire_free_material_sphere_by_a_positive_flow_and_carry_the_physical_offsets import AccurateSpatial, coordinate, gate_move, load_single, rotating, update


def hard_labels(pg):
    P=np.asarray(pg['material_vertices_ccw']);edge=np.roll(P,-1,axis=0)-P
    mid=P[12]+pg['mixed_midpoint']*edge[12]
    e=edge[12]/np.linalg.norm(edge[12]);n=np.array([e[1],-e[0]])
    pts=[.997*((1-t)*P+t*np.roll(P,-1,axis=0)) for t in np.linspace(0,1,13,endpoint=False)]
    cand=np.stack(np.meshgrid(np.linspace(-4.3,4.1,34),np.linspace(-3.4,3.4,29)),axis=-1).reshape(-1,2)
    inside=np.ones(len(cand),bool)
    for p,ed in zip(P,edge):
        q=cand-p;inside&=(ed[0]*q[:,1]-ed[1]*q[:,0])>.015*np.linalg.norm(ed)
    pts.append(cand[inside][::3])
    a=np.linspace(-.923,.063,43)
    for r in [3.665,3.89,4.15,4.275,4.305]:
        pts.append(np.stack([-r*np.cos(a),-r*np.sin(a)],axis=1))
    for eta in [-.002,0.,.002]:pts.append(mid+eta*np.linalg.norm(edge[12])*e+np.linspace(.005,.115,13)[:,None]*n)
    P1=np.array([pg['second_dent']['center_radius']*np.cos(-.43),pg['second_dent']['center_radius']*np.sin(-.43)])
    a=np.linspace(0,2*np.pi,31,endpoint=False);pts.extend([P1[None,:],P1+.3*np.stack([np.cos(a),np.sin(a)],axis=-1)])
    return np.vstack(pts)


def two_sided_world(src,pg,m,t,background,entries):
    formed=m@rotating(t*pg['phase']).T
    X=coordinate(src.c,formed)[0]+src.graph(m)[0]
    V,N,_=src.c.ray(background)
    # Reconstruct the true graph material on any background foot where a surgery could act.
    d=V-src.c.C3
    uv=d/np.linalg.norm(d,axis=1)[:,None]
    w,ok,*_=src.lookup(uv)
    old=w@rotating(-t*pg['phase']).T
    aux=src.graph(old)[0]
    ref=coordinate(src.c,w)[0]
    mod=np.linalg.norm(aux,axis=1)>1.e-12
    match=np.linalg.norm(ref-V,axis=1)<5.e-7
    # For the graph supports with nonzero heights positions must lie in the true local developed chart.
    valid=(~mod)|(ok&match)
    V[mod&valid]+=aux[mod&valid]
    arr=np.vstack([X,V])
    dummy=np.zeros((len(arr),3,2));arr,dummy=gate_move(arr,dummy,t)
    arr,dummy=update(arr,dummy,t,entries)
    return arr,np.r_[np.ones(len(X),bool),valid]


def single_obstacle(x,center,r):
    d=x-center;a=np.linalg.norm(d,axis=1)
    if np.any(a<r):return np.zeros((len(x),len(x)))
    u=d/a[:,None]
    angle=np.arccos(np.clip(u@u.T,-1,1))
    foot=np.sqrt(np.maximum(0.,a*a-r*r));beta=np.arccos(np.minimum(1.,r/a))
    arc=angle-beta[:,None]-beta[None,:]
    return np.where(arc>0,foot[:,None]+foot[None,:]+r*arc,distance.cdist(x,x))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());p4=Path(sys.argv[2]);pflow=Path(sys.argv[3])
    ws=json.loads(Path(sys.argv[4]).read_text())['waists'];pg=load_single(sys.argv[5]);out=Path(sys.argv[6]);out.mkdir(parents=True,exist_ok=True)
    entries=[(np.array(d['center']),d['radius'],np.array(d['matrix']),np.array(d['shift'])) for d in json.loads((p4/'changed/entire-physical-correction.json').read_text())['entries']]
    archive=np.load(pflow/'last-registered-16.npz');existing=archive['positions'][:,archive['valid']]
    times=archive['times'];r=cfg['reach'];m=hard_labels(pg);n=len(m);v=sphere_grid(cfg['directions'],.127)
    worlds=[];lows=[];origins=[];active=[]
    for it,t in enumerate(times):
        w=AccurateSpatial(ws[pg['waist']],pg,t)
        pts,valid=two_sided_world(w,pg,m,t,v,entries)
        pts=np.vstack([pts,existing[it]]);valid=np.r_[valid,np.ones(existing.shape[1],bool)]
        # The center disk of every protected external planar foot is untouched on this particular shell up to .013 inward, with all ambient changes <.001.
        # These candidates are searched separately; chord-only witnesses require none of these interior ball checks.
        Z=w.c.base(np.array([-pg['l'],0.,1.9]))[0];zl=np.column_stack([Z[:,0],np.zeros(3),Z[:,1]])
        center=[(i*zl[0]+j*zl[1]+(8-i-j)*zl[2])/8 for i in range(9) for j in range(9-i)]
        lower=distance.cdist(pts[:n],pts[:n])
        ball=lower.copy()
        for Q in center:ball=np.maximum(ball,single_obstacle(pts[:n],Q,cfg['ball_radius']))
        worlds.append(pts);active.append(valid);lows.append((lower,ball))
    best=[]
    for i,(pts,valid) in enumerate(zip(worlds,active)):
        ids=np.flatnonzero(valid);Y=pts[ids]
        z=cKDTree(Y).query_pairs(cfg['edge_limit'],output_type='ndarray')
        chord=np.linalg.norm(Y[z[:,1]]-Y[z[:,0]],axis=1)
        length=2*r*np.arcsin(np.minimum(1.,chord/(2*r)))+1.e-9
        graph=coo_matrix((np.r_[length,length],(np.r_[z[:,0],z[:,1]],np.r_[z[:,1],z[:,0]])),shape=(len(Y),len(Y))).tocsr()
        D,pred=dijkstra(graph,directed=False,indices=np.arange(n),return_predecessors=True)
        D=D[:,:n]
        for k in range(2):
            bestrow=None
            for j in range(len(times)):
                bound=lows[j][k]
                eps=np.where((bound>.6)&np.isfinite(D),(bound*bound-D*D)/np.maximum(1e-12,bound*bound+D*D),-np.inf)
                a,b=np.unravel_index(np.argmax(eps),eps.shape);score=float(eps[a,b])
                if bestrow is None or score>bestrow['epsilon']:
                    path=[int(b)]
                    while path[-1]!=a and path[-1]>=0:path.append(int(pred[a,path[-1]]))
                    path=ids[np.array(path[::-1])];bestrow=dict(lower_kind=['chord','candidate_inner_ball'][k],source_phase=float(times[i]),other_phase=float(times[j]),a=m[a].tolist(),b=m[b].tolist(),L=float(D[a,b]),lower=float(bound[a,b]),epsilon=score,addresses=path.tolist(),xyz=pts[path].tolist())
            best.append(bestrow);print(json.dumps({q:v for q,v in bestrow.items() if q!='xyz'}),flush=True)
    (out/'actual-world-shortcuts.json').write_text(json.dumps(best,indent=2))
    np.savez_compressed(out/'actual-marked-shortcut-resources.npz',material=m,core_ray=v,times=times,world=np.array(worlds),valid=np.array(active))
if __name__=='__main__':main()
