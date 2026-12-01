"""Finite convex contact, curvature and strain directions at a true spatial state of the reversed strong sphere."""
import numpy as np
from scipy.optimize import linprog

def coefficient_row(shape,world):
    return (shape[:,None]*world).ravel()

def dot_slope(B,world):
    return coefficient_row(B,world)

def cone_direction(meshes,q,t,tau,trust,sweep):
    packets=[]
    for m in meshes:
        m.select(t)
        row,p=m.sample(np.stack((q,np.zeros_like(q))),1.,tau)
        packets.append(p)
    # Include all nine true endpoint-coordinate fields and those earlier material
    # directions with the largest first-jet influence on the measured worst sites.
    prior=meshes[0].nvar-12
    strength=np.zeros(prior)
    for m,p in zip(meshes,packets,strict=True):
        y,n,G,dirs,lam,F,curv,balls,P,ns=p
        index=np.unique(np.r_[np.argsort(lam[:,0])[:8],np.argsort(-lam[:,-1])[:8],
                               np.argsort(-abs(curv).max(axis=1))[:8],[int(v[1]) for v in balls[:8]]])
        local=m.W[index]@m.b[index,1:3,:prior]
        strength+=np.linalg.norm(local,axis=(0,1))
    oldcols=np.argsort(-strength)[:14]
    wide=np.roll(np.arange(prior),-11*sweep)[:10]
    keep=np.unique(np.r_[oldcols,wide,np.arange(prior,prior+9)])
    psize=len(keep)
    pairs=[];bends=[];metric=[];immersed=[]
    for m,packet in zip(meshes,packets,strict=True):
        Y,n,G,dirs,lam,F,curv,ball,P,ns=packet
        B=m.b[:,:,keep]
        worst=np.unique(np.r_[np.argsort(lam[:,0])[:14],np.argsort(-lam[:,-1])[:14],
                               np.argsort(-abs(curv).max(axis=1))[:12]])
        for i in worst:
            T=m.W[i]@Y[i,1:3];bt=m.W[i]@B[i,1:3]
            u,_,v=np.linalg.svd(T,full_matrices=False);Q=u@v
            metric.append((T,bt,Q))
        marks=np.argsort(-abs(curv).max(axis=1))[:14]
        for i in marks:
            tangent=Y[i,1:3]
            W=F[i].T
            base=W@tangent
            db=W@B[i,1:3]
            # F has the two material unit principal directions as its columns.
            # Freeze the previous Christoffel compensation in this same chart.
            gamma=Y[i,3:6]@np.linalg.solve(tangent@tangent.T,tangent).T
            H=Y[i,3:6]-gamma@tangent
            dH=B[i,3:6]-gamma@B[i,1:3]
            blocks=H[[0,1,1,2]].reshape(2,2,3);dblocks=dH[[0,1,1,2]].reshape(2,2,psize)
            HH=np.einsum('ai,bj,ijd->abd',W,W,blocks)
            dHH=np.einsum('ai,bj,ijl->abl',W,W,dblocks)
            rho=.92
            immersed.append((base,db,base,rho))
            for z in range(2):
                for sign in (-1,1):
                    bends.append(((tau/rho**2)*(HH[z,z]+sign*HH[0,1]),(tau/rho**2)*(dHH[z,z]+sign*dHH[0,1])))
        take=set()
        for _,i,j,sg in ball[:16]:
            take.add((i,j));take.add((j,i))
        for i,j in take:
            if i==j:continue
            d=P[j]-P[i];sq=d@d
            # The entire observer retains unresolved and ultra-short material pairs.
            if sq<=1.e-12:continue
            T=Y[i,1:3];dual=np.linalg.solve(T@T.T,T@d)
            db=B[j,0]-B[i,0]
            residual=d-dual@T;dr=db-dual@B[i,1:3]
            pairs.append((2*tau*residual/sq,2*tau*dr/sq,2*dot_slope(db,d)/sq))
    return keep,metric,immersed,bends,pairs

def projected_step(meshes,q,t,tau,trust,sweep):
    keep,metric,immersed,bends,pairs=cone_direction(meshes,q,t,tau,trust,sweep)
    dim=len(keep)*3;count=dim+3
    def newcut(v,j,slack,intercept):
        g=np.zeros(count);g[:dim]=v
        if j>=0:g[dim+j]=-slack
        constraints.append(g);limits.append(intercept)
    constraints=[];limits=[];certificates=[]
    def separate(x,allrows=False):
        z=x[:dim].reshape(-1,3);eps=3.e-8;worst=0.
        for curv,b in bends:
            v=curv+b@z;m=np.linalg.norm(v)
            violation=m-1.-x[dim+1];worst=max(worst,violation)
            if m>0 and (violation>eps or allrows):
                a=v/m;newcut(dot_slope(b,a),1,1.,1.-curv@a)
        for r,b,dg in pairs:
            v=r+b@z;m=np.linalg.norm(v);support=1.+dg@z.ravel()
            violation=m-support-x[dim+2];worst=max(worst,violation,.8-support)
            if m>0 and (violation>eps or allrows):
                a=v/m;newcut(dot_slope(b,a)-dg,2,1.,1.-r@a)
            if .8>support+eps or allrows:newcut(-dg,-1,0.,.2)
        for base,b,Q in metric:
            U=base+b@z
            left,sv,right=np.linalg.svd(U,full_matrices=False)
            violation=sv[0]-1.-x[dim];worst=max(worst,violation)
            if violation>eps or allrows:
                a=left[:,0];e=right[0]
                newcut(dot_slope(a@b,e),0,1.,1.-(a@base)@e)
            S=U@Q.T;ev,vec=np.linalg.eigh((S+S.T)/2)
            violation=1.-ev[0]-x[dim];worst=max(worst,violation)
            if violation>eps or allrows:
                a=vec[:,0];e=a@Q
                newcut(-dot_slope(a@b,e),0,1.,(a@base)@e-1.)
        for base,b,Q,rho in immersed:
            U=base+b@z;A=U@Q.T
            ev,vec=np.linalg.eigh((A+A.T)/2)
            violation=rho-ev[0];worst=max(worst,violation)
            if violation>eps or allrows:
                a=vec[:,0];e=a@Q
                newcut(-dot_slope(a@b,e),-1,0.,(a@base)@e-rho)
        return float(worst)
    x=np.zeros(count)
    separate(x,True);target=np.r_[np.zeros(dim),1.3,1.,1.2]
    boxes=[(-trust/np.sqrt(3),trust/np.sqrt(3))]*dim+[(0.,None)]*3
    for _ in range(16):
        fit=linprog(target,A_ub=np.array(constraints),b_ub=np.array(limits),bounds=boxes,method='highs')
        if not fit.success:raise ArithmeticError('tangent cone model was not solved: '+fit.message)
        x=fit.x;gap=separate(x);certificates.append(gap)
        if gap<=3.e-8:break
    delta=np.zeros_like(q);delta[keep]=x[:dim].reshape(-1,3)
    return delta,dict(actual_material_rows=len(metric),immersion_rows=len(immersed),principal_vectors=len(bends),
        ordered_tangent_projection_pairs=len(pairs),separating_plane_count=len(constraints),
        numerical_cone_violations=certificates,three_additive_slacks=x[dim:].tolist(),
        certified_all_material_points=False)
