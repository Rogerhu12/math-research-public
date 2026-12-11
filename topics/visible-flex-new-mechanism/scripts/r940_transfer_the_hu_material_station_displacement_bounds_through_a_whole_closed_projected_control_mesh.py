"""Whole closed-surface macro test with uncertain actual vertices, positive reach and fixed rim."""
from pathlib import Path
from fractions import Fraction as Q
import sys,json,math
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from flint import arb,ctx
import r940_eliminate_the_full_sphere_of_terminal_displacement_directions_for_every_attained_initial_hu_cap_station as jets

ctx.prec=100
R=Q(27,100);K=jets.K2
def aa(x):
    x=Q(x)
    return arb(x.numerator)/x.denominator
def upper_tick(x,s):
    n=math.ceil(float((s*x).upper()))+1
    if not x<aa(Q(n,s)):raise ArithmeticError('outward tick')
    return n

def graph(X,xi):
    # int64 squared Euclidean chord, outward reference-position uncertainty,
    # and interval BLW cost for each short edge.
    scale=1<<25;dist_scale=1<<18;cost_scale=1<<28
    coord=np.rint(X*scale).astype(np.int64)
    if np.max(abs(coord))*2>1<<30:raise OverflowError('coordinate range')
    margin=math.ceil(float(2*xi*scale))+4 # covers two roundings in three world coordinates
    limit=.485
    nt=math.ceil(limit*dist_scale)+10
    ar=aa(R)
    cost=np.array([upper_tick(2*ar*(aa(Q(k,dist_scale))/(2*ar)).asin(),cost_scale) for k in range(nt+1)],np.int64)
    tree=cKDTree(X);ii=[];jj=[];ww=[]
    for k in range(0,len(X),200):
        ids=np.arange(k,min(k+200,len(X)))
        for u,vs in zip(ids,tree.query_ball_point(X[ids],.48)):
            vs=np.asarray(vs,int);vs=vs[vs!=u];d=X[vs]-X[u];dd=np.linalg.norm(d,axis=1)
            order=np.argsort(dd);d=d[order];vs=vs[order];dd=dd[order]
            sector=np.minimum(31,((np.arctan2(d[:,1],d[:,0])+np.pi)*32/(2*np.pi)).astype(int))
            band=np.searchsorted([.035,.07,.115,.18,.265,.355,.42],dd)
            _,ids1=np.unique(32*band+sector,return_index=True);v=vs[ids1]
            s=coord[v]-coord[u];d2=(s*s).sum(axis=1);h=np.sqrt(d2).astype(np.int64)+1
            if np.any(h*h<d2):raise ArithmeticError('integer chord upper')
            chord_ticks=((h+margin)*dist_scale+scale-1)//scale
            if np.any(chord_ticks>nt):raise ArithmeticError('interval arc domain')
            ii.extend([u]*len(v));jj.extend(v);ww.extend(cost[chord_ticks])
    mat=coo_matrix((np.asarray(ww,np.int64),(ii,jj)),shape=(len(X),len(X))).tocsr()
    return mat.maximum(mat.T),cost_scale

def triangles(q):
    rr=np.unique(q[:,0]);rings=[np.flatnonzero(q[:,0]==r) for r in rr]
    out=[]
    if len(rings[0])!=1:raise ValueError('one actual pole')
    for a,b in zip(rings[:-1],rings[1:]):
        if not np.all(np.diff(q[b,1])>0):raise ArithmeticError('ring order')
        for j in range(len(b)):
            k=(j+1)%len(b)
            if len(a)==1:out.append((a[0],b[j],b[k]))
            elif len(a)==len(b):out.extend(((a[j],b[j],b[k]),(a[j],b[k],a[k])))
            else:raise ArithmeticError('unmatched material rings')
    return np.array(out,int),rings[-1]

def main(inp,out):
    store=np.load(next(Path(inp).rglob('initial-hu-cap-net-and-all-hard-rim-distance-bounds.npz')))
    X=store['xyz'];q=store['material'];idx=store['anchors'];xi=Q(2,1000000)
    mat,scale=graph(X,xi);L=dijkstra(mat,directed=False,indices=idx).T
    if np.max(L)>=2**50 or not np.all(L==np.rint(L)):raise ArithmeticError('integer arc path accumulation')
    L=L/scale;np.seterr(all='raise')
    faces,rim=triangles(q);A=aa(R);k=aa(K).sqrt();pos=np.rint(X*(1<<26)).astype(np.int64)
    bound=np.zeros(len(X));residual=[];Dmax=0
    for t in faces:
        coords=pos[t];diff=coords-np.roll(coords,1,axis=0)
        d2=int(np.max((diff*diff).sum(axis=1)))
        di=(math.isqrt(d2)+1)/float(1<<26);D=aa(Q(di)+2*xi+Q(2,1<<26))
        mu=D/arb(3).sqrt();h=mu**2/(A+(A**2-mu**2).sqrt());z=(D+h)/(2*A);v=D/(2*A*k)
        if not z<1 or not v<1:raise ArithmeticError('triangular patch leaves the reach tube')
        cp=z.asin()/z;cm=v.sin()/(k*v)
        excess=h+((k*cp*h)**2+((k*cp)**2-cm**2)*mu**2).sqrt()
        ticks=upper_tick(excess,1000000);bound[t]=np.maximum(bound[t],ticks);residual.append(ticks);Dmax=max(Dmax,float(D.upper()))
    small=np.rint(810000-bound-1).astype(int)
    # The fixed 160-sector boundary and the inscribed polygon bound a thin strip in the same plane.
    gap=2*aa(Q(106,100))*(arb.pi()/320).sin()+aa(2*xi)
    strip=(1+k)*2*A*(gap/A).asin()
    if not strip<aa(Q(1,5)):raise ArithmeticError('the fixed rim ribbon exceeds its displacement budget')
    if min(X[:,2])<.25 or max(abs(X[rim,2]-.315))>1e-8:raise ArithmeticError('winding hemisphere test')
    A0=[[Q(float(t)) for t in x] for x in X[idx]]
    out=Path(out);out.mkdir(exist_ok=True,parents=True);rows=[]
    for floor in (Q(278,1000),Q(27,100)):
        failed=[];boxes=0
        for i in range(len(X)):
            # Replace both exact initial label and exact anchor by their stored positions.
            # Increasing the length by 2xi is conservative because K >= 1.
            true_floor=min(floor,Q(float(X[i,2]))-xi)
            C,H=jets.halfspaces(X[i],A0,L[i]+float(2*xi)+2**-44,Q(int(small[i]),1000000),true_floor-xi)
            ok,n,e=jets.exclude(C,H);boxes+=n
            if not ok:failed.append(i)
        bad_faces=int(np.isin(faces,failed).any(axis=1).sum())
        row=dict(height=float(floor),coordinate_allowance=float(xi),vertices=len(X),faces=len(faces),max_edge=Dmax,
             largest_interpolation_excess=max(residual)/1000000,minimum_node_threshold=float(small.min())/1000000,
             winding_test_point=[1.08,0,0],smallest_sample_height=float(X[:,2].min()),boundary_upper=float(strip.upper()),
             rejected_directions_nodes=len(X)-len(failed),unresolved_faces=bad_faces,unresolved_nodes=len(failed),
             samples=q[failed[:8]].tolist(),tested_integer_boxes=boxes,
             maximum_reconstructed_path_inflation=float(np.max(L-store['distances'])))
        rows.append(row);print('COMPLETE PROJECTED HU CAP TRIANGLES CONDITIONAL ON THE POSITION ENCLOSURES',row,flush=True)
        (out/'closed-surface-material-displacements-through-the-nearest-point-projection.json').write_text(json.dumps(rows,indent=2))
        np.savez_compressed(out/('projected-hu-cap-faces-and-unresolved-nodes-%d.npz'%round(float(floor)*1000)),
                        faces=faces,threshold_per_node=small,interpolation_ticks=residual,unresolved=failed)
if __name__=='__main__':main(*sys.argv[1:])
