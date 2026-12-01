"""An independent whole-space step on the fixed initial helical metric."""
import numpy as np
from scipy.sparse import csr_matrix,vstack,diags
from scipy.sparse.linalg import lsmr
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import dot,norm

def step(work,q,times,tau,reg,trust,hot):
    rows=[];rhs=[];classes={};nvar=work[0].nvar
    def add(name,D,v,weight,t):
        v=np.atleast_1d(v);D=np.asarray(D).reshape(len(v),nvar*3)
        A=np.concatenate((t*D,4*t*(1-t)*D),axis=1)
        if not np.isfinite(A).all() or not np.isfinite(v).all():raise ArithmeticError('nonfinite '+name)
        rows.append(csr_matrix(A*weight));rhs.append(v*weight);classes[name]=classes.get(name,0)+len(v)
    for mesh in work:
        for t in times:
            r,a=mesh.sample(q,t,tau);Y,n,G,dirs,lam,F,curv,balls,P,ns=a
            b=mesh.b;T,V,A,M,C=np.moveaxis(Y[:,1:],1,0);free=np.flatnonzero(np.any(b!=0,axis=(1,2)))
            D=mesh.contact_derivatives()
            def joint(idx,terms):
                v=np.zeros((len(idx),nvar,3))
                for k,w in terms.items():
                    v+=b[idx,k,:,None]*w[:,None,:]
                    v[:,-6:]+=np.einsum('njd,nd->nj',D[idx,k],w,optimize=True).reshape(len(idx),6,3)
                return v
            for ids,target,_ in mesh.cap_targets:
                select=np.unique(np.linspace(0,len(ids)-1,min(96,len(ids)),dtype=int))
                seen=ids[select]
                ideal=target[select]
                for component,d in enumerate(np.eye(3)):
                    direction=np.tile(d,(len(seen),1))
                    add('two independently mobile cap pose fields',joint(seen,{0:direction})/.105,
                        (Y[seen,0,component]-ideal[:,0,component])/.105,.62/np.sqrt(len(seen)),t)
                    for j in range(2):
                        weight=mesh.W[seen,j]
                        real=np.einsum('ni,ni->n',weight,Y[seen,1:3,component]-ideal[:,1:3,component])
                        add('cap tangents in a common fitted proper rigid frame',
                            joint(seen,{1:weight[:,0,None]*d,2:weight[:,1,None]*d}),
                            real,.84/np.sqrt(len(seen)),t)
            if mesh.phase==1.:
                i,j=mesh.ids[2:];delta_tip=P[j]-P[i];length=np.linalg.norm(delta_tip)
                val=r['genuine_material_pair_lower']-.284
                if val<.012 and length>0:
                    unit=delta_tip/length
                    JJ=-.5*(joint(np.array([j]),{0:unit[None]})-joint(np.array([i]),{0:unit[None]}))
                    add('registered two-cap material chord with both endpoints mobile',JJ,
                        np.array([min(0.,val-.005)]),14.,t)
            # True Frenet direction of every resolved measured curve. Freeze the discrete sign for differentiation.
            U,P0,acc,B,den,good,sg,delta=mesh.geodata
            active=np.flatnonzero(good)
            err=np.linalg.norm(delta[active],axis=1)
            pick=active[np.argsort(-err)[:2*hot]]
            coarse=active[np.unique(np.linspace(0,len(active)-1,min(400,len(active)),dtype=int))]
            def frenet_rows(ids,k):
                d=np.eye(3)[k]
                proj=(d-B[ids,k,None]*B[ids])*(sg[ids]/den[ids])[:,None]
                at=np.cross(acc[ids],proj);ac=np.cross(proj,P0[ids])
                terms={a:-mesh.PP[ids,a,None]*ac for a in range(1,6)}
                for a in (0,1):
                    terms[a+1]+=mesh.ax[ids,a,None]*d-mesh.tr[ids,a,None]*at
                return joint(mesh.side[ids],terms)
            for k in range(3):
                for ids,weight in ((pick,2.5),(coarse,1.10)):
                    add('normalized axial velocity equals the actual signed space-curve binormal',
                        frenet_rows(ids,k),delta[ids,k],weight/np.sqrt(len(ids)),t)
                for ring in mesh.ringrows:
                    if np.all(good[ring]):
                        add('complete latitude mean position derivative and signed binormal transport',
                            frenet_rows(ring,k).mean(axis=0)[None],np.array([delta[ring,k].mean()]),
                            1.2/np.sqrt(len(mesh.ringrows)),t)
            ids=mesh.side;Z=Y[ids,1:3]
            A0=np.einsum('ni,nid->nd',mesh.ax,Z);P0=np.einsum('ni,nid->nd',mesh.tr,Z)
            for tag,delta,vecA,vecP in (
                    ('helical axial relative Gram',dot(A0,A0)-1,2*A0,np.zeros_like(P0)),
                    ('helical material shear',dot(A0,P0),P0,A0),
                    ('circular material speed',dot(P0,P0)-1,np.zeros_like(A0),2*P0)):
                for rank,weight in ((np.arange(len(ids)),.83),(np.argsort(-abs(delta))[:hot],1.60)):
                    sel=ids[rank]
                    au=mesh.ax[rank];pv=mesh.tr[rank]
                    E0=au[:,0,None]*vecA[rank]+pv[:,0,None]*vecP[rank]
                    E1=au[:,1,None]*vecA[rank]+pv[:,1,None]*vecP[rank]
                    add(tag,joint(sel,{1:E0,2:E1}),delta[rank],weight/np.sqrt(len(sel)),t)
            Z=Y[mesh.side]
            P0=np.einsum('ni,nid->nd',mesh.tr,Z[:,1:3])
            U0=np.einsum('ni,nid->nd',mesh.ax,Z[:,1:3])
            PP=np.einsum('ni,nid->nd',mesh.PP,Z)
            for name,first,op in (('transverse material acceleration',P0,mesh.tr),
                                   ('transverse geodesic inside the sheared metric',U0,mesh.ax)):
                error=tau*np.sum(first*PP,axis=1)
                sel=np.argsort(-abs(error))[:2*hot]
                terms={k:tau*mesh.PP[sel,k,None]*first[sel] for k in range(1,6)}
                for k in range(2):terms[k+1]+=tau*op[sel,k,None]*PP[sel]
                add(name,joint(mesh.side[sel],terms),error[sel],.72/np.sqrt(len(sel)),t)
            dual=np.linalg.solve(G,Y[:,1:3])
            for j in range(2):
                err=lam[:,j]-1.;ii=free[np.argsort(-abs(err[free]))[:hot]]
                for ids,weight in ((ii,1.7/np.sqrt(len(ii))),(free,1./np.sqrt(len(free)))):
                    m=dirs[ids,0,j];a=dirs[ids,1,j];vv=m[:,None]*T[ids]+a[:,None]*V[ids]
                    add('relative metric eigenvalue',joint(ids,{1:2*m[:,None]*vv,2:2*a[:,None]*vv}),err[ids],weight,t)
                small=free[np.argsort(lam[free,j])[:hot]]
                sm=np.sqrt(lam[small,j])
                m=dirs[small,0,j];a=dirs[small,1,j];vv=(m[:,None]*T[small]+a[:,None]*V[small])/sm[:,None]
                add('actual least stretch',joint(small,{1:m[:,None]*vv,2:a[:,None]*vv}),np.minimum(sm-.65,0),2./np.sqrt(len(sm)),t)
                ids=free[np.argsort(-abs(curv[free,j]))[:hot]]
                bend=curv[ids,j];sel=abs(bend)*tau>.90;ids=ids[sel]
                if not len(ids):continue
                bend=curv[ids,j];m=F[ids,0,j];a=F[ids,1,j];nn=n[ids]
                h=m[:,None]**2*A[ids]+2*(m*a)[:,None]*M[ids]+a[:,None]**2*C[ids]
                vv=m[:,None]*T[ids]+a[:,None]*V[ids]
                J=joint(ids,{1:-dot(h,dual[ids,0])[:,None]*nn-2*(bend*m)[:,None]*vv,
                    2:-dot(h,dual[ids,1])[:,None]*nn-2*(bend*a)[:,None]*vv,
                    3:m[:,None]**2*nn,4:2*(m*a)[:,None]*nn,5:a[:,None]**2*nn})
                add('signed normalized principal curvature',J/bend[:,None,None],
                    np.log(np.maximum(abs(bend)*tau,1.e-12)),2.2/np.sqrt(len(ids)),t)
            contact=[];gap=[]
            for score,i,j,sg in balls:
                if score<=.90:continue
                if (i,j) in mesh.short.index:
                    J=mesh.short.row(i,j,ns,dual,D)
                    if np.any(J):
                        contact.append(J);gap.append(np.log(score))
                    continue
                d=P[j]-P[i];rr=d@d
                if rr<=0:continue
                # At the active worst branch differentiate log(2 tau |n.d| / |d|^2).
                v=ns[i]/(ns[i]@d)-2*d/rr
                J=joint(np.array([j]),{0:v[None]})[0]-joint(np.array([i]),{
                    0:v[None],1:((d@dual[i,0])*ns[i]/(ns[i]@d))[None],
                    2:((d@dual[i,1])*ns[i]/(ns[i]@d))[None]})[0]
                if np.any(J):
                    contact.append(J);gap.append(np.log(score))
            if gap:add('both signed source normal balls',np.array(contact),gap,2.4/np.sqrt(len(gap)),t)
            # D0 is fixed. There is no derivative of the separately held initial shell.
            ids=free
            add('spatial second derivative regularization',joint(ids,{3:np.tile([0.,0.,1.],(len(ids),1))}),
                np.zeros(len(ids)),.014/np.sqrt(len(ids)),t)
    A=vstack(rows,format='csr');v=np.concatenate(rhs)
    scale=1/np.maximum(.1,np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()+reg*reg))
    mat=vstack((A.multiply(scale),diags(reg*scale)),format='csr')
    ret=lsmr(mat,-np.r_[v,np.zeros(len(scale))],atol=2.e-7,btol=2.e-7,maxiter=240)
    dz=(ret[0]*scale).reshape(q.shape);dz/=max(1.,np.max(abs(dz))/trust)
    return dz,dict(row_classes=classes,rows=int(A.shape[0]),columns=int(A.shape[1]),nnz=int(A.nnz),iterations=int(ret[2]))
