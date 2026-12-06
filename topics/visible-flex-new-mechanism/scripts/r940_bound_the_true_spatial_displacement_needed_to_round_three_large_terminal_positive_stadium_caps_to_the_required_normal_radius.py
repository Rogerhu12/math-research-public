"""A directed lower bound on how far a thick surface must move from a realized positive cap.

Every witness uses only saved positions of genuine upper-material triangles.
The floating convex hull ranks potential witnesses. Each reported exclusion
is checked separately by an exact rational cover of all unit directions.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
import json
import numpy as np
from scipy.spatial import ConvexHull,QhullError

R=Q(94634,100000)
def norm(v):return np.linalg.norm(v,axis=-1)
def clearance(dx,delta):
    dd=norm(dx);bb=(dd+2*delta)**2/(2*float(R))+2*delta
    a=dx/bb[:,None]
    if len(a)<4:return 0.
    try:
        hull=ConvexHull(np.vstack([a,-a]))
    except QhullError:return 0.
    return float(np.min(-hull.equations[:,3]/norm(hull.equations[:,:3])))
def chords(x,i):
    d=x-x[i];dd=norm(d);ids=np.flatnonzero((dd>1.e-10)&(dd<2*float(R)))
    return d[ids],ids
def upper_root(v):
    scale=1<<120
    return Q(isqrt(v.numerator*scale**2//v.denominator)+1,scale)
def rational_box(x,i,delta,case,out):
    d,ids=chords(x,i);dd=norm(d);eps=float(delta);bn=(dd+2*eps)**2/(2*float(R))+2*eps
    fast=d/bn[:,None];origin=list(map(Q.from_float,x[i]));rows={}
    def real_d(k):
        if k not in rows:
            D=tuple(Q.from_float(v)-p for v,p in zip(x[ids[k]],origin));l=upper_root(sum(v*v for v in D))
            b=(l+2*delta)**2/(2*R)+2*delta
            rows[k]=(D,b)
        return rows[k]
    leaves=[];area=[Q(0)]*3;deep=0
    for ax in range(3):
        u,v=(ax+1)%3,(ax+2)%3
        cells=[(-1,-1,0)]
        while cells:
            a,b,lev=cells.pop();den=1<<lev
            # Root is [-1,1]^2. At level lev the integer endpoints differ by 2.
            A,B=Q(a,den),Q(b,den);C,D=Q(a+2,den),Q(b+2,den)
            c1,c2=float((A+C)/2),float((B+D)/2)
            best=np.abs(fast[:,ax]+fast[:,u]*c1+fast[:,v]*c2)
            hs=1+max(A*A,C*C)+max(B*B,D*D)
            ok=False
            for k in np.argsort(best)[-6:][::-1]:
                k=int(k);dr,bar=real_d(k)
                val=[dr[ax]+dr[u]*s+dr[v]*t for s in (A,C) for t in (B,D)]
                l=max(min(val),-max(val))
                if l>0 and l*l>bar*bar*hs:
                    leaves.append((ax,a,b,lev,int(ids[k])))
                    area[ax]+=(C-A)*(D-B);deep=max(deep,lev);ok=True;break
            if ok:continue
            if lev>=17 or len(leaves)>500000:raise ValueError('directed directional cover unresolved')
            cells.extend((2*a+da,2*b+db,lev+1) for da in (0,2) for db in (0,2))
    assert area==[4,4,4]
    save=dict(reference_vertex=i,radius=[R.numerator,R.denominator],delta=[delta.numerator,delta.denominator],
        upper_count=len(x),three_chart_area=[str(v) for v in area],max_depth=deep,leaves=leaves)
    (out/(case+'-all-directions.json')).write_text(json.dumps(save,separators=(',',':')))
    return dict(leaf_count=len(leaves),depth=deep,used_chords=len(set(k[-1] for k in leaves)),chart_areas=list(map(str,area)))
def case(path,out):
    dat=np.load(path);which=np.unique(dat['upper_faces']);x=dat['world_overlay_xyz'][which]
    name=path.name.split('-upper-rim-')[0]
    raw=[(clearance(chords(x,i)[0],0),i) for i in range(len(x))]
    hot=sorted(raw,reverse=True)[:42];info=dict(name=name,upper_points=len(x),zero_max=hot[0][0])
    if hot[0][0]<=1.000001:return info
    best=(0.,-1)
    for val,i in hot:
        if val<=1.:break
        d,_=chords(x,i);lo,hi=0.,.3
        for k in range(19):
            mid=(lo+hi)/2
            if clearance(d,mid)>1.:lo=mid
            else:hi=mid
        best=max(best,(lo,i))
    dmax,i=best;info['numerical_witness_margin']=dmax
    if i<0:return info
    delta=Q(int(dmax*.85*1.e7),10**7)
    for factor in [0.85,0.65,0.4,0.1,0.]:
        delta=Q(int(dmax*factor*1.e7),10**7)
        try:
            verify=rational_box(x,i,delta,name,out);break
        except ValueError:
            if factor==0:raise
    info.update(verify,verified_delta=float(delta),radius=float(R),
        witness_rank=i,world_vertex_id=int(which[i]),world_position=x[i].tolist())
    np.savez_compressed(out/(name+'-exact-dyadic-upper-cloud.npz'),world=x,original_id=which)
    return info
def main():
    out=Path('out');out.mkdir(exist_ok=True);rows=[]
    paths=sorted(Path('register').rglob('*n64*upper-rim-all-registration.npz'))
    if len(paths)!=3:raise ValueError('three original complete upper material overlays are required')
    for path in paths:
        r=case(path,out);rows.append(r);print('UPPER_CAP_REQUIRED_DISPLACEMENT',json.dumps(r),flush=True)
        (out/'three-genuinely-realized-positive-caps.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':main()
