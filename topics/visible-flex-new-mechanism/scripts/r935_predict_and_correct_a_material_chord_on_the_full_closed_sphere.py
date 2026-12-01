"""Predict and correct actual material positions along a prescribed witness separation."""
import numpy as np
from r935_continue_the_witness_chord_in_a_common_rigid_frame import INCREMENT


def tangent_model(mesh,W,t,q,limit,initial,flat_weight):
    # Each spatial coefficient moves a genuine 3-vector; avoid materializing a full four-index shape Jacobian.
    X,V,B=W.bundle(mesh.u[:-2],mesh.p[:-2]);L=mesh.inv
    base=np.einsum('nab,nbd->nad',L,X[:,1:3])
    v=np.einsum('nab,nbd->nad',L,(V+B@q.reshape(W.rank,3))[:,1:3])
    Wb=np.einsum('nab,nbk->nak',L,B[:,1:3])
    A=base+t*v
    eig,U=np.linalg.eigh(A@A.swapaxes(1,2));debt=abs(eig-1).max(axis=1)
    ids=np.unique(np.r_[np.linspace(0,len(A)-1,limit,dtype=int),np.argsort(debt)[-limit//2:]])
    T=A[ids];D=t*Wb[ids];g=T@T.swapaxes(1,2)-np.eye(2)
    val=[];jac=[]
    def add_gram(R,V0,P,weight):
        for i,j,f in [(0,0,1.),(0,1,np.sqrt(2.)),(1,1,1.)]:
            val.append(weight*f*R[:,i,j]);jac.append(weight*f*(
                P[:,i,:,None]*V0[:,j,None,:]+P[:,j,:,None]*V0[:,i,None,:]).reshape(len(R),-1))
    add_gram(g,T,D,1.)
    # Include the two true spectral eigenvectors at strong material points.
    worst=np.argsort(abs(eig-1).max(axis=1))[-18:]
    for i in worst:
        k=np.argmax(abs(eig[i]-1));w=U[i,:,k];rug=w@A[i]
        val.append(np.array([2.*(eig[i,k]-1)]))
        jac.append((4*t*np.outer(w@Wb[i],rug)).reshape(1,-1))
    flat=None
    if initial:
        dg=v[ids]@base[ids].swapaxes(1,2)+base[ids]@v[ids].swapaxes(1,2)
        add_gram(dg,base[ids],Wb[ids],.25*t)
        flat,rows=W.first_flat(mesh,q,12,True)
        for det,grad in rows:
            # det Hess is the coefficient of the first nonzero Gaussian-curvature order, per unit chord.
            f=flat_weight*t*np.sqrt(limit/len(rows))
            val.append(np.array([f*det]));jac.append((f*grad)[None,:])
    return np.concatenate(val),np.vstack(jac),flat


def propose(W,t,q,grids,physical,cfg,first):
    values=[];cols=[];linear=[]
    for g,(obs,rows) in zip(grids,physical):
        r,J,ind=tangent_model(g,W,t,q,cfg['tangent_labels'],first,cfg['flat_weight'])
        values.append(r);cols.append(J);linear.append(ind)
        for key,rv,j in rows:
            if key=='metric':factor=2.8
            elif key=='curvature':factor=2.5
            elif key=='ball':factor=9.
            elif key=='chord':factor=2.5
            else:continue
            if rv>0.:
                values.append(np.array([factor*rv]));cols.append(factor*j[None,:])
    r=np.concatenate(values);J=np.vstack(cols)
    scale=np.maximum(np.linalg.norm(J,axis=0),t*.12)
    A=J/scale;normal=A.T@A;rhs=A.T@r;directions=[]
    for ridge in cfg['ridges']:
        z=-np.linalg.solve(normal+ridge*np.eye(len(q)),rhs)/scale
        size=np.linalg.norm(z)
        if not np.isfinite(size) or size==0.:continue
        z*=min(1.,cfg['correction_l2']/size,cfg['correction_max']/np.max(abs(z)))
        directions.append((f'whole-sphere normal equations ridge {ridge:g}',z))
    return directions,dict(model_rms=float(np.sqrt(np.mean(r*r))),flat=linear)


def pole_report(W,q,t,need,tau):
    u=np.repeat([0.,5.],3);p=np.tile([0.,np.pi/2,np.pi/4],2)
    def frames(Z):
        Z=Z.reshape(2,3,6,3);T=Z[:,:2,1].copy();T[1]*=-1
        cp=np.cross(T[:,0],T[:,1]);n=cp/np.linalg.norm(cp,axis=1)[:,None];n[1]*=-1
        huu,hvv=Z[:,0,3],Z[:,1,3]
        H=np.stack((huu,Z[:,2,3]-(huu+hvv)*.5,hvv),axis=1)
        g=T@T.swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(g))
        ii=np.einsum('nd,nid->ni',n,H)[:,[0,1,1,2]].reshape(-1,2,2)
        k,U=np.linalg.eigh(L@ii@L.swapaxes(1,2))
        return g,L,k,U,T,n,H
    _,L0,*_=frames(W.six(u,p,0.,q))
    if need:Z,J=W.six(u,p,t,q,True)
    else:Z=W.six(u,p,t,q)
    g,L,k,E,T,N,H=frames(Z)
    eig,U=np.linalg.eigh(L0@g@L0.swapaxes(1,2));rows=[]
    if need:
        J=J.reshape(2,3,6,3,W.dim)
        JT=J[:,:2,1].copy();JT[1]*=-1
        JH=np.stack((J[:,0,3],J[:,2,3]-(J[:,0,3]+J[:,1,3])*.5,J[:,1,3]),axis=1)
        for i in range(2):
            for j in range(2):
                a=U[i,:,j]@L0[i];val=eig[i,j]-1
                grad=2*(a@T[i])@np.einsum('a,adk->dk',a,JT[i])
                rows.append(('metric',float(abs(val)),np.sign(val)*grad))
                a=E[i,:,j]@L[i];h=np.array([a[0]**2,2*a[0]*a[1],a[1]**2])
                gamma=np.linalg.solve(g[i],T[i]@(h@H[i]))
                dh=N[i]@(np.einsum('a,adk->dk',h,JH[i])-np.einsum('a,adk->dk',gamma,JT[i]))
                dg=2*(a@T[i])@np.einsum('a,adk->dk',a,JT[i])
                rows.append(('curvature',float(tau*abs(k[i,j])-1),tau*np.sign(k[i,j])*(dh-k[i,j]*dg)))
    return dict(relative_eigenvalues=eig.tolist(),principal_curvatures=k.tolist(),eta=float(abs(eig-1).max()),
                absolute_curvature_peak=float(abs(k).max())),rows


def blend(ta,qa,tb,qb,w):
    t=(1-w)*ta+w*tb
    return t,((1-w)*ta*qa+w*tb*qb)/t if t>0 else qa*0.


def all_segment_grams(W,mesh,ta,qa,tb,qb,num):
    L=mesh.inv;u,p=mesh.u[:-2],mesh.p[:-2]
    A=L@W.six(u,p,ta,qa)[:,1:3];B=L@W.six(u,p,tb,qb)[:,1:3]
    # This is a bound at every retained regular material node for every interpolation time.
    # Split the temporal span to reduce the singular-value lower allowance.
    pu=np.array([0.,0.,5.,5.]);pp=np.array([0.,np.pi/2,0.,np.pi/2])
    def polar(t,q):
        T=W.six(pu,pp,t,q)[:,1].reshape(2,2,3).copy();T[1]*=-1;return T
    base=polar(0.,qa);lp=np.linalg.inv(np.linalg.cholesky(base@base.swapaxes(1,2)))
    A=np.concatenate((A,lp@polar(ta,qa)));B=np.concatenate((B,lp@polar(tb,qb)))
    diff=B-A;op=np.linalg.svd(diff,compute_uv=False)[:,0]
    allowance=(op/(2*num))**2;lower=np.full(len(A),np.inf);upper=np.zeros(len(A))
    prev=np.linalg.eigvalsh(A@A.swapaxes(1,2))
    for i in range(1,num+1):
        T=A+diff*(i/num);spec=np.linalg.eigvalsh(T@T.swapaxes(1,2))
        lower=np.minimum(lower,np.minimum(prev[:,0],spec[:,0])-allowance)
        upper=np.maximum(upper,np.maximum(prev[:,1],spec[:,1]));prev=spec
    debt=np.maximum(1-lower,upper-1);i=int(np.argmax(debt))
    return dict(finite_material_all_interpolation_times_upper=float(debt[i]),worst=mesh.location(i),
                lower_at_worst=float(lower[i]),upper_at_worst=float(upper[i]),
                directions=len(A),polar_charts_included=True,ordered_temporal_parts=num,continuous_material_qualification=False)
