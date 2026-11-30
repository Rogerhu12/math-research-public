"""A joint Cartesian and material-section step on the graded sphere on the fixed weak metric."""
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
            def joint(idx,terms):
                v=np.zeros((len(idx),nvar,3))
                for k,w in terms.items():v+=b[idx,k,:,None]*w[:,None,:]
                return v
            # The graded seed preserves the metric restricted to two horizontal-layer tangents.
            # Use its actual relative Gram rows after each physical correction. At a point constraint
            # the position may be fixed while its two tangents or curvatures still have free columns.
            v=(mesh.W@mesh.dh[...,None])[:,:,0]
            vn=np.linalg.norm(v,axis=1)
            ids=np.flatnonzero((vn>1.e-9)&np.any(b[:,1:3]!=0,axis=(1,2)))
            if len(ids):
                u=v[ids]/vn[ids,None];z=np.column_stack((-u[:,1],u[:,0]))
                first=np.einsum('nij,ni->nj',mesh.W[ids],u)
                second=np.einsum('nij,ni->nj',mesh.W[ids],z)
                A1=np.einsum('ni,nij->nj',first,Y[ids,1:3]);A2=np.einsum('ni,nij->nj',second,Y[ids,1:3])
                de1=dot(A1,A1)-1;de2=dot(A2,A2)-1;df=dot(A1,A2)
                for key,error,x1,x2 in (
                    ('length transverse to a horizontal material level',de1,2*first[:,0,None]*A1,2*first[:,1,None]*A1),
                    ('length along a full horizontal material section',de2,2*second[:,0,None]*A2,2*second[:,1,None]*A2),
                    ('cross product of orthogonal material directions',df,
                     first[:,0,None]*A2+second[:,0,None]*A1,first[:,1,None]*A2+second[:,1,None]*A1)):
                    for sel,weight in ((np.arange(len(ids)),.85),(np.argsort(-abs(error))[:hot],1.35)):
                        add(key,joint(ids[sel],{1:x1[sel],2:x2[sel]}),error[sel],weight/np.sqrt(len(sel)),t)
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
            support=[];defect=[]
            for length,cap,i,j,u,offset in mesh.ring_read(P,tau):
                if length<.99*cap or length<=0:continue
                e=(P[j]-P[i])/length
                support.append((b[j,0]-b[i,0])[:,None]*e[None,:]/cap)
                defect.append(max(0.,length/cap-.99))
            if support:
                add('transverse closed geodesic diameter at the target reach',np.array(support),
                    np.array(defect),2.1/np.sqrt(len(defect)),t)
            Xu,Xp,Xpp=mesh.geodesic(Y)
            from r938_the_complete_translating_turn_and_its_longitudinal_material_inverse import theta
            gid=mesh.gids;scale=1+mesh.material[gid,0,2]*theta(mesh.material[gid,0,0])[1]
            def geodesic_row(select,c,d,left):
                bb=b[gid[select]]
                slope=np.einsum('ns,nsk->nk',left[select],bb)
                second=np.einsum('ns,nsk->nk',mesh.PP[select],bb)
                return slope[:,:,None]*c[select,None,:]+second[:,:,None]*d[select,None,:]
            for indicator,first,jets,den in (
                ('unit transverse tangent and acceleration',Xp,mesh.P,np.ones_like(scale)),
                ('axial tangent and transverse geodesic acceleration',Xu,mesh.U,scale)):
                value=tau*np.sum(first*Xpp,axis=1)/den
                sel=np.argsort(-abs(value))[:hot]
                JJ=geodesic_row(sel,Xpp,first,jets)*(tau/den[sel])[:,None,None]
                add(indicator,JJ,value[sel],.58/np.sqrt(len(sel)),t)
            support=[];defect=[]
            for length,cap,i,j,k,l,u in mesh.midpoint_row(P,tau):
                if length<=.96*cap or length<=1.e-12:continue
                direction=(P[i]+P[j]-P[k]-P[l])/(2*length)
                support.append((b[i,0]+b[j,0]-b[k,0]-b[l,0])[:,None]*direction/(2*cap))
                defect.append(length/cap-.96)
            if support:
                add('diameter of opposite geodesic midpoints',np.array(support),np.array(defect),1.7/np.sqrt(len(support)),t)
            i=mesh.route_i;j=mesh.route_j;delta=P[j]-P[i]
            lengths=np.linalg.norm(delta,axis=1);s=mesh.route_bound;bad=lengths/s-1.
            ids=np.argsort(-bad)[:2*hot];ids=ids[(bad[ids]>-.012)&(lengths[ids]>1.e-10)]
            if len(ids):
                direction=delta[ids]/(lengths[ids]*s[ids])[:,None]
                JJ=(b[j[ids],0]-b[i[ids],0])[:,:,None]*direction[:,None,:]
                add('two-tail chords through the shorter inner material arc',JJ,
                    np.maximum(0.,bad[ids]+.009),3.0/np.sqrt(len(ids)),t)
            if mesh.phase>.99999999:
                i,j=mesh.ids[2:];delta=P[j]-P[i];ll=np.linalg.norm(delta)
                if 1.e-8<ll<.607:
                    JJ=(b[j,0]-b[i,0])[:,None]*delta[None,:]/ll
                    add('positive final image diameter above the proven initial diameter',JJ[None],
                        np.array([ll-.607]),3.6,t)
            contact=[];gap=[]
            for score,i,j,sg in balls:
                if score<=.90:continue
                d=P[j]-P[i];rr=d@d
                if rr<=0:continue
                # At the active worst branch differentiate log(2 tau |n.d| / |d|^2).
                v=ns[i]/(ns[i]@d)-2*d/rr
                J=np.zeros((nvar,3))
                if j<len(b):J+=b[j,0,:,None]*v
                if i<len(b):
                    J-=b[i,0,:,None]*v
                    J-=(b[i,1]*(d@dual[i,0])+b[i,2]*(d@dual[i,1]))[:,None]*ns[i]/(ns[i]@d)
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
