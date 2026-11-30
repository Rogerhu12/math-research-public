"""Squared-distance Darboux equations and exact two jets of an independent spherical direction field on R940C."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from r935_whole_core_sparse_cartesian_spline_differential import scaled
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import reference
from r940_common_center_support_and_inverse_radial_cartesian_shapes import normals
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def dotjets(A,B):
    def d(i,j):return np.sum(A[:,i]*B[:,j],axis=1)
    return np.stack((d(0,0),d(1,0)+d(0,1),d(2,0)+d(0,2),d(3,0)+2*d(1,1)+d(0,3),
        d(4,0)+d(1,2)+d(2,1)+d(0,4),d(5,0)+2*d(2,2)+d(0,5)),axis=1)


def power(a,e):
    if np.any(a[:,0]<=0):raise ValueError('squared radius or direction norm became nonpositive')
    u=a[:,0];d=e*u**(e-1);dd=e*(e-1)*u**(e-2)
    ret=d[:,None]*a;ret[:,0]=u**e;ret[:,3]+=dd*a[:,1]**2;ret[:,4]+=dd*a[:,1]*a[:,2];ret[:,5]+=dd*a[:,2]**2
    return ret


def times(a,B):
    S=a[:,0,None,None]*B;Y=B[:,0]
    for j in range(1,6):S[:,j]+=a[:,j,None]*Y
    S[:,3]+=2*a[:,1,None]*B[:,1];S[:,4]+=a[:,1,None]*B[:,2]+a[:,2,None]*B[:,1];S[:,5]+=2*a[:,2,None]*B[:,2]
    return S


class RadialDirection:
    def __init__(self,world,space,params,c):
        self.w=world;self.space=space;self.q=np.array(params,copy=True);self.c=np.array(c,copy=True)
    def six(self,k,t,p):
        y=self.w.six(k,t,p).copy();y[:,0]-=self.c
        j=np.stack([M@self.q for M in self.space.at(k,t,p)],axis=1)
        r=power(dotjets(y,y)+2*j[:,:,0],.5);v=y+j[:,:,1:];length=power(dotjets(v,v),-.5)
        ret=times(r,times(length,v));ret[:,0]+=self.c;return ret


def reference_data(k,t):
    Q=reference(k,t,np.zeros_like(t));r,rt,rr=Q[:,[0,1,3],0].T
    z,zt,zz=Q[:,[0,1,3],2].T;m=np.hypot(rt,zt);mt=(rt*rr+zt*zz)/m
    K=-(rr*m-rt*mt)/(r*m**3)
    return r,rt,m,mt,K


def covariant(S,g):
    r,rt,m,mt,K=g
    return np.stack((S[:,0],S[:,1]/m,S[:,2]/r,(S[:,3]-(mt/m)*S[:,1])/m**2,
        (S[:,4]-(rt/r)*S[:,2])/(m*r),(S[:,5]+r*rt/m**2*S[:,1])/r**2),axis=1)


def matrices(space,k,t,p,g):
    r,rt,m,mt,K=g
    X,T,P,A,B,C=space.at(k,t,p)
    return [X,scaled(T,1/m),scaled(P,1/r),scaled(A-scaled(T,mt/m),1/m**2),
            scaled(B-scaled(P,rt/r),1/(m*r)),scaled(C+scaled(T,r*rt/m**2),1/r**2)]


def quantities(y,c,gg,radius):
    a=y.copy();a[:,0]-=c;W=covariant(.5*dotjets(a,a),gg);val,wt,wp,b11,b12,b22=W.T
    b11,b22=b11-1,b22-1;bs=2*val-wt**2-wp**2
    Bs=np.stack((b11,b12,b12,b22),axis=1).reshape(-1,2,2);ev,dirs=np.linalg.eigh(Bs)
    e=b11*b22-b12**2-gg[-1]*bs;cone=radius**2*ev**2-bs[:,None]
    return W,Bs,bs,e,cone,ev,dirs


@measured('C_fixed_metric_scalar_residual_support_and_true_physical_support_separately_on_every_patch')
def diagnose(w,groups,c,r):
    result=[]
    for group in groups:
        branches=[]
        for k,t,p,g in group:
            Y=w.six(k,t,p);gg=reference_data(k,t);_,b,bs,e,cone,ev,V=quantities(Y,c,gg,r)
            hp=np.sum((Y[:,0]-c)*normals(Y,k),axis=1)
            index=lambda x:int(np.argmax(x))
            i=index(abs(e));j=index(np.max(cone,axis=1));d=index(-bs)
            branches.append(dict(patch=k,sites=len(t),true_min_physical_support=float(hp.min()),
                min_fixed_g_squared_support=float(bs[d]),minimum_material_label=[t[d],p[d]],
                maximum_squared_support_difference=float(np.max(abs(bs-hp**2))),scalar_rms=float(np.sqrt(np.mean(e*e))),
                max_scalar_error=float(abs(e[i])),scalar_peak=[t[i],p[i]],max_scalar_curvature_cone=float(cone.max()),
                cone_peak=[t[j],p[j]],fixed_g_support_excess=float(r*r-bs.min())))
        result.append(branches)
    return result


def adjrow(D,extra):return sparse.hstack((D,extra,extra,extra),format='csr')


@measured('C_joint_scalar_Darboux_actual_spherical_angular_spatial_Gram_and_curvature_directions')
def offers(w,sp,groups,c,radius):
    JE=[];E=[];JG=[];G=[];JC=[];C=[];params=sp.size
    for group in groups:
        for k,t,p,g in group:
            y=w.six(k,t,p);geo=reference_data(k,t);rr,rt,m,mt,K=geo;T=y[:,1:3]/np.sqrt(g)[:,:,None]
            W,B,bs,e,cone,ev,dirs=quantities(y,c,geo,radius)
            H=T@T.swapaxes(1,2);eta=np.max(abs(np.linalg.eigvalsh(H)-1),axis=1)
            ix=np.unique(np.r_[np.argsort(eta)[-85:],np.argsort(abs(e))[-65:],np.argsort(np.max(cone,axis=1))[-45:],
                np.argsort(bs)[:25],np.linspace(0,len(t)-1,min(85,len(t)),dtype=int)])
            y,t,p,g,W,B,bs,e,cone,ev,dirs,T,H=[z[ix] for z in (y,t,p,g,W,B,bs,e,cone,ev,dirs,T,H)]
            geo=tuple(z[ix] for z in geo);rr,rt,m,mt,K=geo
            X,dt,dp,htt,htp,hpp=matrices(sp,k,t,p,geo);O=sparse.csr_matrix(X.shape)
            dB2=2*(X-scaled(dt,W[:,1])-scaled(dp,W[:,2]))
            de=scaled(htt,B[:,1,1])+scaled(hpp,B[:,0,0])-scaled(htp,2*B[:,0,1])-scaled(dB2,K)
            # This normalization is fixed while constructing each linear direction.
            norm=1.+np.max(abs(ev),axis=1)**2+abs(K*bs)
            E.append(e/norm);JE.append(adjrow(scaled(de,1/norm),O))
            for j in (0,1):
                u,v=dirs[:,:,j].T
                ds=scaled(htt,u*u)+scaled(htp,2*u*v)+scaled(hpp,v*v)
                val=cone[:,j];J=scaled(ds,2*radius**2*ev[:,j])-dB2
                active=val>-.14
                if active.any():
                    JC.append(adjrow(J[active],O[active]));C.append(np.maximum(val[active]+.045,0))
            val=radius**2-bs;active=val>-.14
            if active.any():JC.append(adjrow(-dB2[active],O[active]));C.append(np.maximum(val[active]+.045,0))
            # At zero controls the spatial differential is (u/R) df + P dV plus
            # the actual derivatives of the old radial direction and tangent-plane projector.
            A=y[:,0]-c;R=np.linalg.norm(A,axis=1);u=A/R[:,None];proj=np.eye(3)-u[:,:,None]*u[:,None,:]
            dU=np.einsum('nij,nkj->nki',proj,T)/R[:,None,None]
            Ai=np.einsum('ni,nki->nk',u,T)
            stream=[]
            for j,D in ((0,dt),(1,dp)):
                dq=dU[:,j]/R[:,None]-u*Ai[:,j,None]/R[:,None]**2
                dP=-dU[:,j,:,None]*u[:,None,:]-u[:,:,None]*dU[:,j,None,:]
                stream.append((D,dq,dP))
            for aa,bb in ((0,0),(0,1),(1,1)):
                chunks=[]
                for target,der in ((aa,bb),(bb,aa)):
                    D,dq,dP=stream[der];v=T[:,target]
                    f=scaled(X,np.sum(v*dq,axis=1))+scaled(D,np.sum(v*u,axis=1)/R)
                    l=np.einsum('ni,nij->nj',v,dP);h=np.einsum('ni,nij->nj',v,proj)
                    chunks.append(sparse.hstack((f,*[scaled(X,l[:,q])+scaled(D,h[:,q]) for q in range(3)]),format='csr'))
                root=np.sqrt(2.) if aa!=bb else 1.
                JG.append(root*(chunks[0]+chunks[1]));G.append(root*(H[:,aa,bb]-(aa==bb)))
    JG=sparse.vstack(JG,format='csr');G=np.concatenate(G);JE=sparse.vstack(JE,format='csr');E=np.concatenate(E)
    if JC:JC=sparse.vstack(JC,format='csr');C=np.concatenate(C)
    else:JC=sparse.csr_matrix((0,4*params));C=np.empty(0)
    result=[];reports=[]
    for ew,cw in ((.22,.33),(.66,1.),(1.4,1.6),(.06,.5)):
        # A common parameter moves the actual squared radius and the true spherical direction independently.
        wg=(.20+np.minimum(3.,abs(G)/(np.mean(abs(G))+1e-9)))**.5/np.sqrt(len(G))
        we=ew/np.sqrt(len(E));wc=cw/np.sqrt(max(len(C),1))
        A=sparse.vstack((scaled(JG,wg),we*JE,wc*JC),format='csr');rhs=-np.r_[wg*G,we*E,wc*C]
        sol=lsmr(A,rhs,damp=.003,atol=3e-8,btol=3e-8,maxiter=420);co=sol[0].reshape(4,params).T
        scale=min(1.,.6/max(1.e-12,np.max(abs(co[:,0]))),.33/max(1.e-12,np.max(np.linalg.norm(co[:,1:],axis=1))))
        co=co*scale;result.append(co)
        reports.append(dict(scalar_weight=ew,cone_weight=cw,spatial_dof=4*params,scalar_rows=len(E),Gram_rows=len(G),
                            support_and_curvature_rows=len(C),lsmr_code=sol[1],iterations=sol[2],scale=scale,
                            original_norm=np.linalg.norm(rhs),model_norm=np.linalg.norm(A@co.T.ravel()-rhs)))
    return result,reports


@measured('C_symmetric_actual_scalar_and_spherical_Jacobian_check_on_the_reported_direction')
def check(world,space,co,c,groups,r):
    h=2e-4;plus=RadialDirection(world,space,h*co,c);minus=RadialDirection(world,space,-h*co,c)
    err=np.zeros(3);scale=np.ones(3)
    for group in groups:
        for k,t,p,g in group:
            ii=np.unique(np.linspace(0,len(t)-1,min(18,len(t)),dtype=int));t,p,g=t[ii],p[ii],g[ii]
            Y=world.six(k,t,p);P=plus.six(k,t,p);M=minus.six(k,t,p)
            geo=reference_data(k,t);K=geo[-1];W,B,bs,e,*_=quantities(Y,c,geo,r)
            ep=quantities(P,c,geo,r)[3];em=quantities(M,c,geo,r)[3]
            U=np.stack([z@co for z in space.at(k,t,p)],axis=1)
            f=covariant(U[:,:,0],geo);d2=2*(f[:,0]-np.sum(W[:,1:3]*f[:,1:3],axis=1))
            de=B[:,1,1]*f[:,3]-2*B[:,0,1]*f[:,4]+B[:,0,0]*f[:,5]-K*d2
            D=Y[:,0]-c;R=np.linalg.norm(D,axis=1);o=D/R[:,None];proj=np.eye(3)-o[:,:,None]*o[:,None,:]
            # Differentiate X at the same original material labels.
            X=np.einsum('nij,nj->ni',proj,U[:,0,1:])+o*(U[:,0,0]/R)[:,None]
            dx=[]
            for a in (1,2):
                V=Y[:,a];oi=np.einsum('nij,nj->ni',proj,V)/R[:,None];ri=np.sum(o*V,axis=1)
                Pi=-oi[:,:,None]*o[:,None,:]-o[:,:,None]*oi[:,None,:]
                dx.append(np.einsum('nij,nj->ni',proj,U[:,a,1:])+np.einsum('nij,nj->ni',Pi,U[:,0,1:])+
                    (oi/R[:,None]-o*(ri/R**2)[:,None])*U[:,0,0,None]+o*(U[:,a,0]/R)[:,None])
            Jacobian=np.stack(dx,axis=1)/np.sqrt(g)[:,:,None];T=Y[:,1:3]/np.sqrt(g)[:,:,None]
            dG=Jacobian@T.swapaxes(1,2)+T@Jacobian.swapaxes(1,2)
            TP=P[:,1:3]/np.sqrt(g)[:,:,None];TM=M[:,1:3]/np.sqrt(g)[:,:,None]
            actual=[(P[:,0]-M[:,0])/(2*h),(ep-em)/(2*h),(TP@TP.swapaxes(1,2)-TM@TM.swapaxes(1,2))/(2*h)]
            for j,(a,d) in enumerate(zip(actual,(X,de,dG),strict=True)):
                err[j]=max(err[j],np.max(abs(a-d)));scale[j]=max(scale[j],np.max(abs(a)),np.max(abs(d)))
    return dict(position=err[0]/scale[0],scalar=err[1]/scale[1],three_Gram=err[2]/scale[2],maximum=max(err/scale),step=h)
