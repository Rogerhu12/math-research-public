"""Evaluate the actual positions and both normal centers at three archived complete B poses."""
import json
import io
import zipfile
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree, ConvexHull, distance
import bend
import released
import richer


def axes_frame(D,S,w,clock,mat,nr,nq):
    portions=[]
    for side,knots in enumerate((bend.source.xk,bend.source.yk)):
        raw=(np.arange(nr)+.5)*knots[-1]/nr
        if side:raw=raw[::-1]
        if clock in (0.,1.):
            P=bend.positions(side,raw,nq,*mat[int(clock)],clock)[0]
        else:P=released.middle_world(side,raw,nq,mat)[0]
        portions.append(P)
    base=np.concatenate(portions)
    corr=[]
    for si,(s,ww) in enumerate(zip(S,(w[:S[0].size],w[S[0].size:]))):
        P=np.zeros_like(base);dr,da=s.apply(D,ww)
        for h,m,B,sl in s.spec:
            phase=m*D['q']
            ac=np.sin(phase) if h==1 else np.cos(phase)
            P[:,:,h]+=(s.B(D['d'])@B@ww[sl])[:,None]*ac
        if si==0:
            pp=[]
            for side,knots in enumerate((bend.source.xk,bend.source.yk)):
                raw=(np.arange(nr)+.5)*knots[-1]/nr
                if side:raw=raw[::-1]
                pp.append(s.evaluate(side,raw,nq)[0]@ww[s.local_size:])
            P+=np.concatenate(pp)
        corr.append((P,dr,da))
    world=[];normal=[];labels=[]
    for sign in (1,-1):
        positions=base+corr[0][0]+sign*corr[1][0]
        tangent=D['e']+corr[0][1]+sign*corr[1][1]
        angular=D['f']+corr[0][2]+sign*corr[1][2]
        N=np.cross(tangent,angular);N/=np.linalg.norm(N,axis=2)[:,:,None]
        for sx,sy in ((1,1),(-1,1),(-1,-1),(1,-1)):
            co=np.array([sx,sy,sign])
            # Avoid doubled copies of material feet on the quadrant edges.
            sel=np.arange(nq)
            if sx<0:sel=sel[sel!=nq-1]
            if sy<0:sel=sel[sel!=0]
            world.append((positions[:,sel,:]*co).reshape(-1,3))
            normal.append((N[:,sel,:]*co).reshape(-1,3))
            dd,qq=np.meshgrid(D['d'],D['q'][sel],indexing='ij')
            labels.append(np.stack([dd,np.arctan2(sy*np.sin(qq),sx*np.cos(qq)),0*dd+sign],axis=2).reshape(-1,3))
    return np.concatenate(world),np.concatenate(normal),np.concatenate(labels)


def best_pair(P,N,labels,upper):
    tree=cKDTree(P);inc=upper
    result=None;near=upper;far=upper
    # |p-q| >= 4R clears opposite R-centers. Search a slightly wider fixed
    # world neighborhood to retain the best failing or near-active examples.
    for i in range(0,len(P),48):
        end=min(i+48,len(P))
        pools=tree.query_ball_point(P[i:end],4*upper,return_sorted=True)
        for j,pool in enumerate(pools,i):
            g=np.array([k for k in pool if k>j],dtype=int)
            if not len(g):continue
            d=P[g]-P[j];n=N[g]-N[j]
            u=np.sum(d*d,axis=1);v=np.sum(n*n,axis=1)
            t=np.abs(np.sum(d*(N[g]+N[j]),axis=1))
            rad=u/np.maximum(np.sqrt(u*v+t*t)+t,1e-100)
            jmin=rad.argmin()
            if rad[jmin]<inc:
                k=g[jmin];inc=rad[jmin]
                result=dict(feet=[labels[j].tolist(),labels[k].tolist()],chord=np.sqrt(u[jmin]),normal_change=np.sqrt(v[jmin]),r=inc)
            loc=u<.25**2
            if loc.any():near=min(near,rad[loc].min())
            if (~loc).any():far=min(far,rad[~loc].min())
    return dict(all=result,short_chords=near,chords_at_least_quarter=far)


def main():
    with zipfile.ZipFile('prior.zip') as z:
        with np.load(io.BytesIO(z.read('B-common-diameter-rails.npz'))) as data:
            w=data['w'];nr=int(data['nr']);m=int(data['modes']);clock=data['clock']
    mat=[(bend.source.load_inputs(),a) for a in bend.source.raw_layers()]
    S=[richer.EnrichedSpace(nr,m,False,mat[0][0]),bend.Space(nr,m,True)]
    out=[]
    for grid in (26,39):
        nq=grid+1
        ds=released.datasets(grid,nq,mat,clock)
        for j,(t,D) in enumerate(zip(clock,ds)):
            P,N,L=axes_frame(D,S,w[j],t,mat,grid,nq)
            hull=P[ConvexHull(P).vertices]
            diam=max(distance.cdist(hull[i:i+96],hull).max() for i in range(0,len(hull),96))
            r=best_pair(P,N,L,.36)
            rec=dict(grid=grid,time=float(t),feet=len(P),sampled_diameter=diam,center_test=r)
            print('ALL_REAL_B_CENTERS',json.dumps(rec),flush=True);out.append(rec)
            Path('B-real-center-pairs.json').write_text(json.dumps(out,indent=2))

if __name__=='__main__':
    main()
