"""A finite Cartesian step in current principal coordinates, with full-shell trial measurements."""
import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog

def corner_rows(mesh,q,tau,hot):
    row,packet=mesh.sample(q,1.,tau)
    Y,normal,G,_,eig,axes,k,balls,X,_=packet
    rough=tau*np.max(abs(k),axis=1)
    labels=np.unique(np.r_[np.argsort(-rough)[:hot],np.argsort(-np.max(abs(eig-1),axis=1))[:hot//2],
                           [v for z in balls[:8] for v in z[1:3]]])
    a=axes[labels].transpose(0,2,1)
    tangent=Y[labels,1:3];B=mesh.b[labels]
    T=a@tangent
    raw=tau*Y[labels,3:];gamma=raw@np.linalg.solve(G[labels],tangent).transpose(0,2,1)
    cov=raw-gamma@tangent
    covb=tau*B[:,3:]-gamma@B[:,1:3]
    def quad(i,j):
        v,w=a[:,i],a[:,j]
        return np.stack((v[:,0]*w[:,0],v[:,0]*w[:,1]+v[:,1]*w[:,0],v[:,1]*w[:,1]),axis=1)
    c11,c12,c22=quad(0,0),quad(0,1),quad(1,1)
    corners=np.stack((c11+c12,c11-c12,c22+c12,c22-c12),axis=1)
    H=corners@cov
    dH=corners@covb
    # Linearized fixed-target principal stretches come from the actual reference g at these labels.
    v=packet[3][labels].transpose(0,2,1)
    refT=v@tangent;refB=v@B[:,1:3]
    guards=[]
    if mesh.phase>=.99999999:
        loc={tuple(l):i for i,l in enumerate(mesh.labels)}
        pairs=[(*mesh.ids[:2],np.linalg.norm(mesh.f[mesh.ids[0],0]-mesh.f[mesh.ids[1],0])+.3604),
               (*(loc[tuple(l)] for l in row['diameter']),.603)]
        for i,j,floor in pairs:
            d=X[j]-X[i];length=np.linalg.norm(d)
            if length<=0:raise ArithmeticError('zero protected chord')
            guards.append((mesh.b[j,0]-mesh.b[i,0],d/length,float(length-floor)))
    contact=[]
    for score,i,j,sg in balls[:hot]:
        d=X[j]-X[i]; ds=d@d; nd=normal[i]@d
        if ds<=0 or abs(nd)<=1.e-20 or score<.78:continue
        dual=np.linalg.solve(G[i],Y[i,1:3])
        jac=(mesh.b[j,0]-mesh.b[i,0])[:,None]*(normal[i]/nd-2*d/ds)[None,:]
        jac-=(d@dual.T@mesh.b[i,1:3])[:,None]*normal[i][None,:]/nd
        contact.append((score,score*jac))
    return H,dH,T,a@B[:,1:3],refT,refB,eig[labels],guards,contact

def cone_direction(meshes,q,tau,trust,hot,sweep,width):
    packets=[corner_rows(m,q,tau,hot) for m in meshes]
    nvar=q.shape[1]
    # Columns are chosen by independence of real first and covariant second jets.
    probe=np.vstack([np.vstack((dh.reshape(-1,nvar),dt.reshape(-1,nvar),
                   dg.reshape(-1,nvar))) for _,dh,_,dt,_,dg,_,_,_ in packets])
    _,_,piv=qr(probe,mode='economic',pivoting=True,check_finite=False)
    sel=np.unique(np.r_[piv[:width],np.arange(nvar-2,nvar)])
    n=len(sel); rho=(.94,.975,.915)[sweep%3]
    rows=[];rhs=[]
    def constraint(weights,vec,cap,cz=0.,ce=0.):
        rows.append(np.r_[np.multiply.outer(weights,vec).ravel(),cz,ce]);rhs.append(float(cap))
    for H,dH,T,dT,refT,refB,eig,guards,contact in packets:
        for i in range(len(eig)):
            for j in range(2):
                # The exact derivative of each signed Gram Rayleigh quotient at this input.
                for sign in (-1.,1.):
                    constraint(refB[i,j,sel],sign*2*refT[i,j],-sign*(eig[i,j]-1.),ce=-1.)
        for score,jac in contact:
            rows.append(np.r_[jac[sel].ravel(),-1.,0.]);rhs.append(-float(score))
        for b,e,slack in guards:
            constraint(b[sel],-e,slack)
    def separate(dx,first=False):
        before=len(rows);maxH=0.;minT=1.
        for H,dH,T,dT,*_ in packets:
            X=H+dH[:,:,sel]@dx
            lengths=np.linalg.norm(X,axis=2)
            maxH=max(maxH,float(lengths.max())/rho**2)
            for i,j in np.argwhere((lengths>1.e-12) if first else (lengths>rho*rho*last_z+2.e-6)):
                e=X[i,j]/lengths[i,j]
                constraint(dH[i,j,sel],e,-(H[i,j]@e),cz=-rho**2)
            B=T+dT[:,:,sel]@dx
            lock=T@B.transpose(0,2,1)
            value,vector=np.linalg.eigh((lock+lock.transpose(0,2,1))/2)
            minT=min(minT,float(value[:,0].min()))
            for i,j in np.argwhere((value<rho+1.e-7) if not first else np.ones_like(value,dtype=bool)):
                v=vector[i,:,j];tv=v@T[i]
                constraint((v@dT[i])[sel],-tv,tv@tv-rho)
        return len(rows)-before,maxH,minT
    last_z=0.;dx=np.zeros((n,3));separate(dx,True)
    cap=trust/np.sqrt(3.)
    obj=np.r_[np.zeros(3*n),1.,.43]
    reports=[]
    for it in range(5):
        fit=linprog(obj,A_ub=np.asarray(rows),b_ub=np.asarray(rhs),
                    bounds=[(-cap,cap)]*(3*n)+[(0,None),(0,None)],method='highs')
        if not fit.success:
            if not reports:raise ArithmeticError('finite curvature program: '+fit.message)
            break
        dx=fit.x[:3*n].reshape(n,3)
        last_z,eta=map(float,fit.x[-2:])
        extra,worst,least=separate(dx)
        reports.append(dict(cuts=len(rows),added=extra,predicted_maximum=last_z,
            affine_corner_norm_over_rho_squared=worst,minimum_symmetric_tangent=least,
            linear_gram_bound=eta))
        if not extra:break
    out=np.zeros_like(q);out[0,sel]=dx
    return out,dict(mode='four Cartesian curvature cones on two complete observed shells',rho=rho,
        scalar_basis=sel.tolist(),rounds=reports,full_grid_remeasurement_required=True)
