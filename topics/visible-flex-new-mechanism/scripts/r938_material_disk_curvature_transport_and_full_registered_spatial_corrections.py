"""A joint Cartesian and material-section step on the graded sphere on the fixed weak metric."""
import numpy as np
from scipy.sparse import csr_matrix,vstack,diags
from scipy.sparse.linalg import lsmr
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import dot,norm

def root_rotation_columns(basis,tangents,normal,inv,rot,sv,vt):
    dual=np.linalg.solve(tangents@tangents.T,tangents)
    j=len(basis[0]);dframe=np.zeros((j,3,3,3))
    dframe[:,:,0,:]=basis[1,:,None,None]*np.eye(3)
    dframe[:,:,1,:]=basis[2,:,None,None]*np.eye(3)
    dframe[:,:,2,:]=-normal[None,:,None]*(basis[1:3].T@dual)[:,None,:]
    z=rot.T@(inv@dframe)
    skew=z-np.swapaxes(z,-1,-2)
    omega=(vt@skew@vt.T)/(sv[:,None]+sv[None,:])
    return rot@vt.T@omega@vt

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
            for deficit,jacobian in mesh.loop_derivatives:
                add('signed Gauss polygon area on a single material disk',jacobian[None],
                    np.array([deficit]),1.9/np.sqrt(max(1,len(mesh.loop_derivatives))),t)
            for index,(root,ids,rotation,sv,vt,inv,ny,X,dp,U0,dt) in enumerate(mesh.corner_data):
                dR=root_rotation_columns(b[root],Y[root,1:3],ny,inv,rotation,sv,vt)
                tip=mesh.ids[1] if index<2 else mesh.ids[0]
                rel=mesh.f[tip,0]-mesh.f[root,0]
                error=Y[tip,0]-Y[root,0]-rel@rotation
                length=np.linalg.norm(error)
                if length>.001:
                    e=error/length
                    JJ=(b[tip,0]-b[root,0])[:,None]*e-np.einsum('x,jkxy,y->jk',rel,dR,e,optimize=True)
                    add('physical material tip beyond each positive-curvature root',
                        JJ[None]/.105,[max(0.,length-.0021)/.105],2.6,t)
                for mode in (-1,0,1):
                    values=dp if mode<0 else dt[:,mode]
                    lengths=np.linalg.norm(values,axis=1)
                    target=.0089 if mode<0 else .102
                    order=np.argsort(-lengths)[:hot]
                    live=order[lengths[order]>target*.6]
                    if not len(live):continue
                    e=values[live]/lengths[live,None]
                    if mode<0:
                        first=b[ids[live],0]-b[root,0]
                        raw=X[live];scale=1./.105
                    else:
                        first=np.einsum('ni,nij->nj',mesh.W[ids[live],mode],b[ids[live],1:3])
                        raw=U0[live,mode];scale=1.
                    JJ=first[:,:,None]*e[:,None,:]-np.einsum('ix,jkxy,iy->ijk',raw,dR,e,optimize=True)
                    add('actual anchored polar frame of independently moving positive-curvature corner',
                        scale*JJ,scale*np.maximum(lengths[live]-target,0.),
                        (1.75 if mode<0 else .95)/np.sqrt(len(live)),t)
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
            # K times material area is an intrinsic density; its current derivative uses the same actual XYZ six-jet.
            qi=mesh.quad;Wq=mesh.weights;density,area,nq,form=mesh.density(Y);ref=mesh.refdensity
            Lt,Mt,Nt=form.T
            st=(Nt[:,None]*Y[qi,3]+Lt[:,None]*Y[qi,5]-2*Mt[:,None]*Y[qi,4])/area[:,None]
            d0=dual[qi,0];d1=dual[qi,1]
            gauss_terms={1:-dot(st,d0)[:,None]*nq-density[:,None]*d0,
                         2:-dot(st,d1)[:,None]*nq-density[:,None]*d1,
                         3:(Nt/area)[:,None]*nq,4:(-2*Mt/area)[:,None]*nq,5:(Lt/area)[:,None]*nq}
            err=density-ref;sc=1+abs(ref)+abs(density)
            ix=np.argsort(-abs(err)/sc)[:2*hot]
            add('actual signed Gaussian curvature density',joint(qi[ix],{k:v[ix] for k,v in gauss_terms.items()})
                /sc[ix,None,None],err[ix]/sc[ix],1.45/np.sqrt(len(ix)),t)
            neg=np.sum(Wq*np.maximum(-density,0.));target=np.sum(Wq*np.maximum(-ref,0.))
            active=np.where(density<0)[0]
            if len(active):
                # Contract the quadrature nodes before forming the single global matrix row.
                JJ=np.zeros((nvar,3))
                for ix in np.array_split(active,max(1,(len(active)+79)//80)):
                    JJ-=np.einsum('n,nkj->kj',Wq[ix],joint(qi[ix],{k:v[ix] for k,v in gauss_terms.items()}))
                add('total negative Gaussian curvature at the reference quadrature',JJ[None]/(1+target),
                    np.array([(neg-target)/(1+target)]),1.55,t)
            for face,observed,reference in zip(range(6),*r['six_measured_negative_curvature_masses_and_initial']):
                ids=np.flatnonzero((mesh.neg_faces==face)&(density<0.))
                if not len(ids):continue
                JJ=np.zeros((nvar,3))
                for sub in np.array_split(ids,max(1,(len(ids)+63)//64)):
                    JJ-=np.einsum('n,nkd->kd',Wq[sub],joint(qi[sub],{k:v[sub] for k,v in gauss_terms.items()}))
                sc=1.+reference
                add('localized excess negative Gaussian mass on the six actual material faces',
                    JJ[None]/sc,[(observed-reference)/sc],2.55,t)
            actual_area=float(Wq@area)
            areaJ=np.zeros((nvar,3))
            for sub in np.array_split(np.arange(len(qi)),max(1,(len(qi)+63)//64)):
                areaJ+=np.einsum('n,nkj->kj',Wq[sub]*area[sub],joint(qi[sub],{1:dual[qi[sub],0],2:dual[qi[sub],1]}))
            add('whole current and reference area on identical quadrature',areaJ[None]/mesh.ref_area,
                np.array([actual_area/mesh.ref_area-1.]),2.1,t)
            deficits=[]
            for i,j,length in mesh.transverse:
                d=P[j]-P[i];vlen=np.linalg.norm(d)
                if vlen>0:
                    deficits.append((vlen/length-1,i,j,length,d/vlen))
            deficits.sort(key=lambda z:z[0],reverse=True)
            live=[row for row in deficits[:hot] if row[0]>-.003]
            if live:
                JJ=[(b[j,0]-b[i,0])[:,None]*unit/length for val,i,j,length,unit in live]
                vv=[max(0.,val+.003) for val,i,j,length,unit in live]
                add('two-sided true flat-face material chord after the width change',np.stack(JJ),
                    np.array(vv),2.15/np.sqrt(len(vv)),t)
            for (i,j),want in zip((mesh.ids[:2],mesh.ids[2:4]),(.514,.349),strict=True):
                delta=P[j]-P[i];length=np.linalg.norm(delta)
                if 0.<length<want:
                    JJ=(mesh.b[j,0]-mesh.b[i,0])[:,None]*(delta/length)
                    add('increase collapsed chords of the two mobile caps and quarters',
                        JJ[None],np.array([length-want]),13.,t)
            if mesh.phase==1.:
                for parity,rms,JJ in mesh.registration_jets:
                    if rms<.312:
                        add('all registered material labels with fitted translation and orthogonal component '+str(parity),
                            JJ[None],np.array([min(0.,rms-.309)]),14.,t)
                diameter_ids=[mesh.lookup[tuple(k)] for k in r['diameter']]
                i,j=diameter_ids;delta=P[j]-P[i];ll=np.linalg.norm(delta)
                if ll>mesh.D0-.054:
                    JJ=(b[j,0]-b[i,0])[:,None]*delta/ll
                    add('true selected complete mesh diameter pair at the endpoint',
                        JJ[None],np.array([ll-mesh.D0+.054]),4.2,t)
            # The two polar labels have a long intrinsic distance even when their spatial chord is short.
            lengths=np.asarray(r['sampled_tip_to_tip_paths'])
            live=np.flatnonzero(lengths<1.02*mesh.cap_chord)
            if len(live):
                add('recover actual complete polar meridian lengths',mesh.path_jac[live]/mesh.cap_chord,
                    np.minimum(0.,lengths[live]/mesh.cap_chord-1.01),4.0/np.sqrt(len(live)),t)
            if r['D']<.505:
                ia,ib=[mesh.lookup[tuple(x)] for x in r['diameter']]
                v=P[ib]-P[ia];ll=np.linalg.norm(v)
                if ll>1.e-12:
                    J=(b[ib,0]-b[ia,0])[:,None]*v[None,:]/ll
                    add('recover global diameter in response to the area and tube bound',J[None],
                        np.array([ll-.505]),5.,t)
            ids=np.argsort(lam[:,0])[:2*hot]
            m=dirs[ids,0,0];v=dirs[ids,1,0]
            tangent=m[:,None]*T[ids]+v[:,None]*V[ids]
            zz=np.sqrt(lam[ids,0]);unit=tangent/zz[:,None]
            add('restore least stretch on both meshes',joint(ids,{1:m[:,None]*unit,2:v[:,None]*unit}),
                np.minimum(0.,zz-.92),3.3/np.sqrt(len(ids)),t)
            heights,source,tar=mesh.support(Y)
            ix=np.argsort(-heights)[:hot];ix=ix[heights[ix]>-.008]
            if len(ix):
                J=(b[source[ix],0]-b[tar[ix],0])[:,:,None]*mesh.directions[ix,None,:]
                add('two separate material maxima compared with entire separating rings',J, np.maximum(0.,heights[ix]+.004),
                    4./np.sqrt(len(ix)),t)
            # Geodesics on the initial upper and lower faces have exact known intrinsic length.
            paths=mesh.path_rows(P,Y,tau,True)
            chosen=sorted(paths,key=lambda z:z[0],reverse=True)[:2*hot]
            active=[v for v in chosen if v[0]>-.006]
            if active:
                add('true two-ended geodesic tangent and path debit',np.stack([v[-1] for v in active]),
                    np.array([max(0.,v[0]+.006) for v in active]),3.5/np.sqrt(len(active)),t)
            active=[v for v in sorted(paths,key=lambda z:z[1],reverse=True)[:2*hot] if v[1]>-.005]
            if active:
                JJ=[];ev=[]
                for z in active:
                    _,ex,lab,ref,leng,dedt,i,j,_=z
                    e=(P[j]-P[i])/leng
                    JJ.append((b[j,0]-b[i,0])[:,None]*e/ref);ev.append(max(0.,ex+.005))
                add('intrinsic length of actual symmetric material subarcs',np.stack(JJ),np.array(ev),
                    2.9/np.sqrt(len(active)),t)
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
