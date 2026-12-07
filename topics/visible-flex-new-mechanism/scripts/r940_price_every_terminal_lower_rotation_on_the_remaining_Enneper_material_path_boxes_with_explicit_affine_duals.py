"""Price every proper lower rotation on the center boxes left by actual material paths."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation

import positions


def rows(p,u,pose,r,t,U,low,outer_count=2):
    H,N=positions.cloud(p,u,t)
    e,ctr,xy=positions.arrange(pose)
    S=np.arange(len(H)).reshape(len(p),len(u))
    ids=np.unique(np.r_[S[::3,::3].ravel(),S[-4:,::2].ravel()])
    Hu,Nu=H[ids],N[ids]
    pd,theta=np.meshgrid(p,u+t,indexing='ij');pd=pd.ravel()[ids];theta=theta.ravel()[ids]
    T=np.c_[np.cos(theta)-pd**2*np.cos(3*theta),np.sin(theta)+pd**2*np.sin(3*theta),2*pd*np.cos(2*theta)]/(1+pd**2)[:,None]
    Uu=np.cross(Nu,T)
    if abs((T*T).sum(1)-1).max()>1.e-12:raise ArithmeticError('upper frame')
    grid=[];lower=[];bound=[];sign=[]
    def append(h,q,b,s):
        grid.append(h);lower.append(np.broadcast_to(q,h.shape));bound.append(np.broadcast_to(b,(len(h),)));sign.append(np.full(len(h),s))
    blw=lambda val:2*r*np.sin(np.clip(val/(2*r),0,np.pi/2))
    # All four edge marks plus center retain individual path and bare-chord constraints.
    for j,b in enumerate(xy):
        append(H,b,U[j],-1);append(H,b,blw(positions.xi*low[j]),1)
    # An arbitrary proper matrix rotates both the lower in-plane directions and normal.
    bx,by=xy[0]/.12,xy[1]/.12
    for b in list(xy)+[.12*(bx*np.cos(v)+by*np.sin(v)) for v in (np.arange(4)+.5)*np.pi/2]:
        for ii,jj in ((1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)):
            append(Hu+ii*r*Nu,b-jj*r*e,(abs(ii)+abs(jj))*r,1)
    # Fixed tangent advances are valid in every neighboring center box and for every tested rotation.
    # The eight outgoing upper/lower directions span both tangent circles independently.
    A=[np.cos(v)*T+np.sin(v)*Uu for v in np.arange(8)*np.pi/4]
    B=[np.cos(v)*bx+np.sin(v)*by for v in np.arange(8)*np.pi/4]
    for j in (4,0,1,2,3):
        for a,l in ((.23,.23),(.36,.24),(.20,.36)):
            floor=blw(positions.xi*low[j,ids]-a-l)-(a*a+l*l)/(2*r)
            for v in A[::1 if j==4 else 2]:
                for w in B[::1 if j==4 else 2]:
                    append(Hu+a*v,xy[j]+l*w,floor,1)
    return np.vstack(grid),np.vstack(lower),np.concatenate(bound),np.concatenate(sign)


def check_center(x,delta,table,max_iter=23):
    H,v,length,sign=table
    h=H-x
    adjusted=np.where(sign>0,np.maximum(0.,length-delta),length+delta)
    rhs=sign*(np.einsum('ij,ij->i',h,h)+np.einsum('ij,ij->i',v,v)-adjusted**2)
    # For a lower bound of zero the distance inequality is automatic on SO(3).
    scales=1/(1+2*np.linalg.norm(h,axis=1)*np.linalg.norm(v,axis=1))
    rhs=rhs*scales
    weight=2*sign*scales
    active=[];cache=set();M=np.eye(3);sups=[];best=0.;certificate=None
    for iteration in range(max_iter):
        violation=weight*np.einsum('ij,ij->i',h,v@M.T)-rhs
        idx=np.argpartition(violation,-14)[-14:]
        for n in idx:
            if n not in cache:active.append(n);cache.add(n)
        # Every unit quaternion S gives -<M,S>≤1 on conv SO(3).
        left,sing,right=np.linalg.svd(M)
        diag=np.array([-1.,-1.,np.linalg.det(left@right)])
        S=(left*diag)@right
        if 1+(S*M).sum() < -1e-8:sups.append(-S.ravel())
        ids=np.array(active)
        V=(weight[ids,None,None]*h[ids,:,None]*v[ids,None,:]).reshape(-1,9)
        z=rhs[ids]
        if sups:
            V=np.vstack((V,sups));z=np.r_[z,np.ones(len(sups))]
        fit=linprog(np.r_[np.zeros(9),1.],A_ub=np.c_[V,-np.ones(len(V))],b_ub=z+2e-9,
                    bounds=[(-1,1)]*9+[(0,None)],method='highs')
        if not fit.success:raise ArithmeticError(fit.message)
        lam=np.maximum(0.,-fit.ineqlin.marginals)
        cert=float(-lam@(z+3e-9)-np.abs(lam@V).sum())
        if cert>best:
            best=cert;chosen=np.where(lam>1.e-11)[0]
            tags=np.r_[ids,-1-np.arange(len(sups))]
            certificate=dict(ids=tags[chosen].tolist(),dual=lam[chosen].tolist(),
                       S=np.array(sups).tolist(),lower_bound=cert,box_center=x.tolist(),radius=delta)
        if cert>2.e-7:return True,cert,certificate,M
        M=fit.x[:9].reshape(3,3)
        if violation.max()<1.e-8 and 1+(S*M).sum()>=-1.e-8:break
    return False,best,certificate,M


def main():
    decomp=__import__('itertools').product;pose=int(sys.argv[1]);out=Path('out');out.mkdir(exist_ok=True)
    saved=next(Path('fresh').rglob('direct-r0.5-phase0.70000-all-boxes.npz'))
    z=np.load(saved);p,u=z['p'],z['u'];centers=z['center'];half=float(z['half_width'])
    tab=rows(p,u,pose,.50,.70,z['upper'],z['initial_bare'])
    np.savez_compressed(out/'finite-rigid-affine-test-rows.npz',hard=tab[0],local=tab[1],length=tab[2],sign=tab[3],p=p,u=u)
    certs=[];rem=[];mats=[];minimum=np.inf;offset=np.array(list(decomp((-1.,1.),repeat=3)));counts=[]
    for depth in range(3):
        if not len(centers):break
        left=[];ms=[];pruned=0
        for x in centers:
            ok,g,cert,M=check_center(x,np.sqrt(3)*half+1.e-7,tab)
            if ok:
                certs.append(cert);minimum=min(g,minimum);pruned+=1
            else:left.append(x);ms.append(M)
        counts.append(dict(depth=depth,all=len(centers),pruned=pruned,remaining=len(left),half_width=half))
        print('ALL_ROTATIONS_ENCLOSURE',pose,json.dumps(counts[-1]),minimum,flush=True)
        rem=np.asarray(left).reshape(-1,3);mats=np.asarray(ms).reshape(-1,3,3)
        if not len(rem) or depth==2 or len(rem)>40:break
        half/=2;centers=(rem[:,None]+half*offset).reshape(-1,3)
    (out/'all-rigid-box-duals.json').write_text(json.dumps(certs))
    np.savez_compressed(out/'remaining-center-rotation-relaxations.npz',center=rem,mean_rotation=mats,half_width=half)
    (out/'whole-terminal-rigid-boxes.json').write_text(json.dumps(dict(counts=counts,minimum_dual=minimum if certs else None),indent=1))


if __name__=='__main__':main()
