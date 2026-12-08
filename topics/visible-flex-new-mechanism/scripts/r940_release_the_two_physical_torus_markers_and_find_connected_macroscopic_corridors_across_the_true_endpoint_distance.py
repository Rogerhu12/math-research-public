"""Measure complete material corridors after freeing the two physical marker positions."""
from fractions import Fraction as F
from pathlib import Path
import json, math
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import dijkstra
from flint import ctx
import r940_change_both_actual_torus_endpoint_shapes_at_their_parabolic_curves_and_price_the_entire_negative_curvature_mass as phys
old=phys.previous

class Moved:
    def __init__(self,world,save,i,step):
        self.base=world;self.s=step;self.w=float(save['width'])
        self.fields=tuple(save[q+str(i)] for q in ('centers','normals','tangents'))
        self.co=save['coeff'+str(i)]
    def world(self,p):
        w=self.base.world(p)
        if self.s:w+=self.s*(phys.values(w,self.fields,self.w)@self.co)
        return w
def graph(obj,n,m):
    j=np.arange(n*m).reshape(n,m);base=j.ravel()
    dots={(i,j):phys.sample(obj,old.points(n,m,i/2,j/2)) for i in (0,1) for j in (0,1)}
    xy=dots[0,0][:,0];row=[];col=[];cost=[]
    for du in range(0,5):
        for dv in range(-4,5):
            if (du==0 and dv<=0) or math.gcd(du,dv)!=1:continue
            idx=np.roll(j,(-du,-dv),(0,1)).ravel()
            half=np.roll(j,(-int(du//2),-int(dv//2)),(0,1)).ravel()
            T=dots[du%2,dv%2][half,1:3]
            v=np.array([du/n,dv/m])
            speed=lambda A:np.linalg.norm(np.einsum('i,pij->pj',v,A),axis=1)
            w=(speed(dots[0,0][:,1:3])+4*speed(T)+speed(dots[0,0][idx,1:3]))/6
            row.extend((base,idx));col.extend((idx,base));cost.extend((w,w))
    return xy,sparse.csr_matrix((np.concatenate(cost),(np.concatenate(row),np.concatenate(col))),shape=(n*m,n*m))
def sources(n,m,reg):
    a=np.arange(n*m).reshape(n,m)
    pinned=np.round(reg*[n,m]).astype(int)%[n,m]
    return np.unique(np.r_[a[::8,::6].ravel(),a[pinned[:,0],pinned[:,1]]])
def initial_candidates(src,d,X):
    chord=np.linalg.norm(X[src,None]-X[None,:],axis=2)
    out=[]
    for center in np.arange(10,27,.15):
        eligible=abs(d-center)<.076
        if not eligible.any():continue
        shadow=np.where(eligible,chord,np.inf);i,j=np.unravel_index(shadow.argmin(),shadow.shape)
        out.append((float(chord[i,j]),float(d[i,j]),int(src[i]),int(j)))
    return out
def path_line(a):
    # Return the full connected grid run containing x along a single UV
    # fiber, preserving periodic wrap and the chosen chord superlevel.
    ok=np.flatnonzero(a)
    if not len(ok):return []
    if a.all():return [np.arange(len(a))]
    start=int(np.flatnonzero(~a)[0])
    v=(np.arange(len(a))+start)%len(a)
    tr=np.r_[False,a[v],False]
    l=np.where(~tr[:-1]&tr[1:])[0];r=np.where(tr[:-1]&~tr[1:])[0]
    return [v[i:j] for i,j in zip(l,r) if j-i>=3]
def optimize(x0,g0,s0,x1,g1,s1,n,m):
    d0=dijkstra(g0,indices=s0);d1=dijkstra(g1,indices=s1)
    opts=initial_candidates(s0,d0,x0)
    best=[];grid=np.arange(n*m).reshape(n,m)
    # Only endpoints in this connected graph interval are used to bracket the
    # continuous true distance. The final proof checks each entire interval.
    for i,src in enumerate(s1):
        chord=np.linalg.norm(x1-x1[src],axis=1)
        for axis in (0,1):
            for line in (grid if axis==0 else grid.T):
                if chord[line].max()<7.45:continue
                for cutoff in np.arange(7.35,10.56,.13):
                    for segment in path_line(chord[line]>=cutoff):
                        q=line[segment];lo=q[d1[i,q].argmin()];hi=q[d1[i,q].argmax()]
                        L,H=d1[i,lo],d1[i,hi]
                        for c0,target,A,B in opts:
                            slack=min(target-L,H-target)
                            macro=(cutoff-c0)/2
                            if slack<=.03 or macro<2.85:continue
                            # Preserve material displacement room while making
                            # the independent lower/upper endpoint proofs easy.
                            val=min(slack,4*(macro-.3*9.5379))+.015*macro
                            if len(best)>=24 and val<=best[-1][0]:continue
                            ids=np.where(q==lo)[0][0],np.where(q==hi)[0][0]
                            segment2=q[min(ids):max(ids)+1]
                            row=(float(val),dict(initial=[A,B],terminal_source=int(src),terminal_low=int(lo),terminal_high=int(hi),
                                corridor=segment2.tolist(),initial_chord=c0,target=target,short_terminal=L,long_terminal=H,
                                minimum_terminal_chord=float(chord[segment2].min()),macroscopic_half_difference=float((chord[segment2].min()-c0)/2)))
                            if any(v[1]['initial']==row[1]['initial'] and v[1]['terminal_source']==row[1]['terminal_source'] and v[1]['terminal_low']==row[1]['terminal_low'] and v[1]['terminal_high']==row[1]['terminal_high'] for v in best):continue
                            best.append(row);best.sort(key=lambda v:-v[0]);best=best[:24]
    return best
def main():
    ctx.prec=120;m=old.ray.FastMovie();a=np.load(next(Path('new-repair').rglob('true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz')))
    m.anchor=a['world_centers'];m.direction=a['world_directions'];co=a['coef']
    C=tuple(a[j][-1] for j in ('focal_centers','focal_normals','focal_tangents'))
    ob=[old.Endpoint(m,np.zeros_like(co),None,F(0)),old.Endpoint(m,co,(C,a['repair_proposal'][-1]),F(1))]
    saved=np.load(next(Path('fresh-curvature').rglob('released-endpoint-parabolic-shape-controls.npz')))
    chk=json.loads(next(Path('fresh-curvature').rglob('true-endpoint-curvature-transfer-and-physical-prices.json')).read_text())['checks']
    trials=[]
    for initial in (v for v in chk if v['t']==0 and v['step']>0):
        for terminal in (v for v in chk if v['t']==1 and v['step']>0):
            margin=min(initial['focal'],initial['rolling'],terminal['focal'],terminal['rolling'])-.1*initial['D']
            trials.append((margin>0,abs(initial['negative_mass']-terminal['negative_mass']),[initial['step'],terminal['step']]))
    ok,_,chosen=min(trials,key=lambda v:(not v[0],v[1]))
    n,b=112,60;z=old.points(n,b,0,0)
    pools=[];props=[]
    for j in range(2):
        x,g=graph(Moved(ob[j],saved,j,chosen[j]),n,b)
        pins=m.registered(F(j),old.joint.marks)[2]
        pools.extend((x,g,sources(n,b,pins)))
    best=optimize(*pools,n,b)
    for value,r in best:
        for k in ('initial','terminal_source','terminal_low','terminal_high','corridor'):r[k+'_uv']=z[r[k]].tolist()
        props.append([value,r])
    out=dict(shape_step=chosen,accepted_endpoint_geometry_sample=bool(ok),resolution=[n,b],selected=props)
    Path('released-two-mark-geodesic-corridors.json').write_text(json.dumps(out,indent=2))
    print('RESULT '+json.dumps(dict(shape_step=chosen,geometry=bool(ok),candidates=len(props),best=props[0] if props else None),separators=(',',':')),flush=True)
if __name__=='__main__':main()
