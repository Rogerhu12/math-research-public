"""Solve once per retained physical hemisphere and integrate every PL Green level interval exactly in t."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve


def hemisphere(z):
    W=z['world_six_global_rows'];poles=z['pole_six'][:,0,:]
    if W.ndim!=4 or W.shape[2:]!=(6,3):raise ValueError(('ordinary physical two-jets',W.shape))
    mid=(len(W)-1)//2;na=W.shape[1]
    if len(W)!=2*mid+1 or np.max(abs(W[mid,:,0,1]))>2e-7:raise ValueError('equatorial physical registration')
    sign=float(W[mid+1,:,0,1].mean()-W[mid-1,:,0,1].mean())
    if not sign:raise ValueError('upper hemisphere ambiguous')
    q=W[mid:,:,0] if sign>0 else W[mid::-1,:,0]
    ip=np.argmin(np.mean(np.linalg.norm(q[-1,None]-poles[:,None,:],axis=2),axis=1))
    V=np.vstack((q.reshape(-1,3),poles[ip]));nr=len(q)
    ids=np.arange(nr*na,dtype=np.int64).reshape(nr,na);a=ids[:-1];b=np.roll(a,-1,axis=1);d=ids[1:];c=np.roll(d,-1,axis=1)
    # Choose one physical triangulation and record it, including the polar fan.
    F=np.vstack((np.stack((a,b,c),axis=-1).reshape(-1,3),np.stack((a,c,d),axis=-1).reshape(-1,3),
                 np.stack((ids[-1],np.roll(ids[-1],-1),np.full(na,len(V)-1)),axis=-1)))
    return V,F,na,mid,int(ip),1 if sign>0 else -1


def solve(V,F,na):
    tri=V[F];v1=tri[:,1]-tri[:,0];v2=tri[:,2]-tri[:,0];cr=np.cross(v1,v2)
    size=np.linalg.norm(cr,axis=1);area=.5*size
    if not(np.all(size>0) and np.isfinite(size).all()):raise ArithmeticError('degenerate physical face')
    # The double-cross expression avoids subtracting close Gram products on long and thin faces.
    b=np.stack((np.cross(v1-v2,cr),np.cross(v2,cr),np.cross(cr,v1)),axis=1)/size[:,None,None]**2
    local=area[:,None,None]*(b@b.swapaxes(1,2))
    K=coo_matrix((local.ravel(),(np.repeat(F,3,axis=1).ravel(),np.tile(F,(1,3)).ravel())),shape=(len(V),len(V))).tocsc()
    u=np.zeros(len(V));rhs=np.zeros(len(V));rhs[-1]=2*np.pi
    u[na:]=spsolve(K[na:,na:],rhs[na:])
    residual=K@u-rhs
    grad=np.einsum('nki,nk->ni',b,u[F]-u[F][:,:1])
    report=dict(N=len(V),triangles=len(F),area=float(area.sum()),minimum_double_area=float(size.min()),outer_flux=float(-residual[:na].sum()),
         linear_residual=float(np.max(abs(residual[na:]))),min_interior_value=float(u[na:].min()),max_node=float(u.max()),pole_value=float(u[-1]))
    return u,np.linalg.norm(grad,axis=1),area,report


def dyadic_spans(ta,left,right,ia,ib,top,weight,ascending):
    # Nonnegative endpoint values on maximal dyadic subblocks avoid cancellation of huge opposing slopes.
    m=len(ta)-1;L=ia+m;R=ib+m;l0=ta[ia];l1=ta[ib]
    if np.any(l1<=l0):raise ArithmeticError('empty interval')
    def add(node,indices,span):
        base=(node-m//span)*span
        z0,z1=ta[base],ta[base+span];ds=l1[indices]-l0[indices]
        if ascending:
            w0=(z0-l0[indices])/ds;w1=(z1-l0[indices])/ds
        else:
            w0=(l1[indices]-z0)/ds;w1=(l1[indices]-z1)/ds
        x0=top[indices]*np.clip(w0,0,1);x1=top[indices]*np.clip(w1,0,1)
        for j in range(3):
            np.add.at(left[:,j],node,x0*weight[indices,j]);np.add.at(right[:,j],node,x1*weight[indices,j])
    h=1
    while np.any(L<R):
        a=np.flatnonzero((L<R)&((L&1)>0));add(L[a],a,h);L[a]+=1
        a=np.flatnonzero((L<R)&((R&1)>0));R[a]-=1;add(R[a],a,h)
        L//=2;R//=2;h*=2


def integrate(V,F,u,speed,area):
    levels,inds=np.unique(u,return_inverse=True);count=len(levels)-1;m=1<<(int(count)-1).bit_length()
    ta=np.pad(levels,(0,m-count),mode='edge');left=np.zeros((2*m,3));right=np.zeros_like(left)
    ids=inds[F];order=np.argsort(ids,axis=1,kind='stable');occ=np.arange(len(F))[:,None]
    K=ids[occ,order];Vf=V[F[occ,order]]
    lo,md,hi=K.T;good=hi>lo;flat_area=float(area[~good].sum());lo,md,hi=K[good].T;P=Vf[good]
    w=(levels[md]-levels[lo])/(levels[hi]-levels[lo])
    peak=np.linalg.norm(P[:,1]-(P[:,0]+w[:,None]*(P[:,2]-P[:,0])),axis=1)
    g=speed[good];wt=np.stack((np.ones(len(g)),g,1/g),axis=1)
    if not np.isfinite(wt).all():raise ArithmeticError('nonregular finite face')
    for i,j,asc in ((lo,md,True),(md,hi,False)):
        ok=j>i;dyadic_spans(ta,left,right,i[ok],j[ok],peak[ok],wt[ok],asc)
    n=1
    while n<m:
        block=m//n;J=np.arange(n);a=J*block;t0=ta[a];t1=ta[a+block];tm=ta[a+block//2]
        ratio=np.divide(tm-t0,t1-t0,out=np.zeros_like(tm),where=t1>t0)
        mid=(1-ratio[:,None])*left[n+J]+ratio[:,None]*right[n+J]
        left[2*n+2*J]+=left[n+J];right[2*n+2*J]+=mid
        left[2*n+2*J+1]+=mid;right[2*n+2*J+1]+=right[n+J];n*=2
    L0,F0,A0=left[m:m+count].T;L1,F1,A1=right[m:m+count].T
    dt=np.diff(levels);LL=dt*(L0**2+L0*L1+L1**2)/3
    FA=dt*(2*F0*A0+F0*A1+F1*A0+2*F1*A1)/6
    mass=dt*(A0+A1)/2;total=area.sum();keep=levels[:-1]>=0;positive=(FA-LL)[keep].sum()
    summary=dict(exact_PL_intervals=count,constant_face_area=flat_area,coarea_area=float(mass.sum()),
        exact_PL_raw_price=float(2*np.pi*total-LL[keep].sum()),exact_PL_positive_price=float(positive),area_on_negative_levels=float(mass[~keep].sum()),
        physical_fraction=float(positive/(2*np.pi*total)),minimum_integrated_CS=float(np.min(FA-LL)),
        total_length_square=float(LL.sum()),summed_area_error=float(abs(total-mass.sum()-flat_area)))
    if summary['summed_area_error']>1.e-7*max(1,total) or summary['minimum_integrated_CS']< -1.e-8:raise ArithmeticError(summary)
    for a,b in ((.05,.4),(.4,1.),(1.,2.),(2.,4.),(4.,7.)):
        ix=(levels[:-1]>=a)&(levels[1:]<=b)
        if np.any(ix):summary[f'flux_and_positive_{a}_{b}']=[float(np.mean((abs((F0+F1)[ix]/2-2*np.pi))*dt[ix])/np.mean(dt[ix])),float((FA-LL)[ix].sum())]
    return levels,left[m:m+count],right[m:m+count],summary


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    for j,name in enumerate(cfg['members']):
        folder=root/str(cfg['restore'][j]['artifact_id']);matches=list(folder.rglob(name))
        if len(matches)!=1:raise FileNotFoundError((str(folder),name,matches))
        path=matches[0]
        with np.load(path) as z:V,F,na,im,pole,side=hemisphere(z)
        u,g,A,d=solve(V,F,na);levels,left,right,r=integrate(V,F,u,g,A)
        d.update(r,member=name,cut_row=im,pole_id=pole,side=side,angular_stations=na)
        print("ONCE_SOLVED_COMPLETE_HEMISPHERE_WITH_ALL_LEVEL_INTERVALS",json.dumps(d,allow_nan=False),flush=True)
        np.savez_compressed(out/f'complete-physical-P1-hemisphere-and-all-Green-levels-{j}.npz',V=V,F=F,green=u,grad_norm=g,
             area=A,levels=levels,interval_left_length_flux_inverse=left,interval_right_length_flux_inverse=right,report=json.dumps(d))
        (out/f'full-level-price-{j}.json').write_text(json.dumps(d,indent=2)+'\n')


if __name__=='__main__':main()
