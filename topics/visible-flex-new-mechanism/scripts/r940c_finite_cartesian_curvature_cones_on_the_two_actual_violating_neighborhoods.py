"""Finite Cartesian curvature cones on both failing regions of the retained C shell."""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from r935_whole_core_sparse_cartesian_spline_differential import scaled
from r940b_distributed_Gauss_two_jet_and_complete_normal_circle_spatial_projection import Field,macro_rows
from r940c_shared_material_space_over_both_upper_joins_and_the_entire_constricted_sleeve import SurfaceSpace,end
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import reference,target
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def coordinate_rows(mats,vec):
    return sparse.hstack([scaled(mats,vec[:,j]) for j in range(3)],format='csr')


def cuts_for_space(iteration):
    us=np.array([.30,.34,.375,.4,.42,7/16,.455,.48,.52,.56,.62])
    ts=np.array([3.45,3.74,4.44,4.55,4.61,4.65,4.671875,4.7,4.74,4.8])
    xx=[np.linspace(0,end(),18+2*iteration)]
    for k,y in [('upper',us),('tube',ts)]:
        A=reference(k,y,np.zeros_like(y))[:,0];xx.append(A[:,0]-1.15+1.24-A[:,2])
    return np.unique(np.concatenate(xx))


def pockets():
    out=[]
    for kind,t,phi in [
        ('upper',np.linspace(.27,.64,75),2*np.pi*np.arange(151)/151),
        ('tube',np.linspace(4.51,4.79,71),2*np.pi*np.arange(97)/97),
        ('tube',np.linspace(3.50,3.94,35),np.linspace(.55,1.20,49))]:
        if kind=='upper':t=np.unique(np.r_[t,.35,.45,7/16])
        else:t=np.unique(np.r_[t,4.671875]) if t[0]>4. else t
        a,b=np.meshgrid(t,np.unique(np.r_[phi,0.,3.618601823849141]),indexing='ij')
        a,b=a.ravel(),b.ravel();out.append((kind,a,b,target(kind,a,b)))
    return out


def normal_rows(w,sp,groups):
    E=[];J=[];N=[];P=[];verts=[];tang=[];rays=[];order=[];selection=[]
    for group in groups:
        for k,t,p,g in group:
            Y=w.six(k,t,p);T=Y[:,1:3];G=T@T.swapaxes(1,2)
            Li=np.linalg.inv(np.linalg.cholesky(G));n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
            d2=Y[:,[3,4,4,5]].reshape(-1,2,2,3)
            II=np.einsum('ni,nabi->nab',n,d2);K,U=np.linalg.eigh(Li@II@Li.swapaxes(1,2))
            A=T/np.sqrt(g)[:,:,None];ev,V=np.linalg.eigh(A@A.swapaxes(1,2));cur=np.max(abs(K),axis=1)
            ids=np.unique(np.r_[np.argsort(cur)[-90:],np.argsort(np.max(abs(ev-1),axis=1))[-88:],
                                np.linspace(0,len(t)-1,min(60,len(t)),dtype=int)])
            selection.append(dict(part=k,selected=len(ids),curvature0=float(cur[ids].max()),
                                  metric0=float(np.max(abs(ev[ids]-1)))))
            Y,T,g,Li,n,d2,K,U,ev,V,t,p=[z[ids] for z in (Y,T,g,Li,n,d2,K,U,ev,V,t,p)]
            Pm,At,Ap,Att,Atp,App=sp.at(k,t,p)
            for j in range(2):
                v=V[:,:,j]/np.sqrt(g);a,b=v.T
                M=scaled(At,a)+scaled(Ap,b);Tv=np.einsum('ni,nij->nj',v,T)
                E.append(ev[:,j]-1);J.append(coordinate_rows(M,2*Tv))
            # v has the two old principal unit directions as columns.
            v=Li.swapaxes(1,2)@U;old=np.einsum('nki,nkj->nij',v,T)
            Ginv=Li.swapaxes(1,2)@Li
            dp=[];dc=[]
            for j,l in ((0,0),(0,1),(1,1)):
                a,b=v[:,:,j].T;c,d=v[:,:,l].T
                H=scaled(Att,a*c)+scaled(Atp,a*d+b*c)+scaled(App,b*d)
                Yvv=np.einsum('na,nb,nabc->nc',v[:,:,j],v[:,:,l],d2)
                gamma=np.einsum('nij,njk,nk->ni',Ginv,T,Yvv)
                H=H-scaled(At,gamma[:,0])-scaled(Ap,gamma[:,1])
                dp.append(H);dc.append(np.sum(n*Yvv,axis=1)[:,None]*n)
            for j,l,sign in ((0,1,1),(0,1,-1),(2,1,1),(2,1,-1)):
                verts.append(dc[j]+sign*dc[l]);rays.append(dp[j]+sign*dp[l])
            tang.append(old);P.append(scaled(At,v[:,0,0])+scaled(Ap,v[:,1,0]))
            N.append(scaled(At,v[:,0,1])+scaled(Ap,v[:,1,1]))
            order.extend([(k,float(t[q]),float(p[q])) for q in range(len(ids))])
    return dict(e=np.concatenate(E),J=sparse.vstack(J).tocsr(),h=np.vstack(verts),L=sparse.vstack(rays).tocsr(),
                frame=np.vstack(tang),d1=sparse.vstack(P).tocsr(),d2=sparse.vstack(N).tocsr(),selection=selection,labels=order)


def local_ball_rows(w,sp,r):
    J=[];vals=[];sites=[]
    for k,t,p in [('upper',7/16,0.),('tube',4.671875,3.618601823849141)]:
        for dc in ((.0125,0.),(.025,0.),(.05,0.),(.0125,.035),(0.,.042)):
            for side in (-1.,1.):
                a=np.array([t]);b=np.array([p]);tt=a+side*dc[0];pp=b+side*dc[1]
                pairs=[(a,b,tt,pp),(tt,pp,a,b)]
                for ai,bi,aj,bj in pairs:
                    y=w.six(k,ai,bi)[0];z=w.six(k,aj,bj)[0];T=y[1:3]
                    n=np.cross(*T);n/=np.linalg.norm(n);G=T@T.T;d=z[0]-y[0];den=d@d
                    if den<=1e-18:continue
                    m0,mt,mp,*_=sp.at(k,ai,bi);m1=sp.at(k,aj,bj)[0];dm=m1-m0
                    aa,bb=np.linalg.solve(G,T@d);mN=aa*mt+bb*mp
                    for sign in (-1,1):
                        h=2*sign*r*(n@d)/den
                        if h<.68:continue
                        row=(coordinate_rows(dm,np.array([2*(sign*r*n-h*d)/den]))-
                             coordinate_rows(mN,np.array([2*sign*r*n/den])))
                        J.append(row);vals.append(h);sites.append((k,ai[0],bi[0],aj[0],bj[0],sign))
    n=3*sp.size
    return (sparse.vstack(J).tocsr() if J else sparse.csr_matrix((0,n))),np.array(vals),sites


def block(M,one,two):
    n=M.shape[0]
    return sparse.hstack((M,sparse.csr_matrix(np.full((n,1),one)),sparse.csr_matrix(np.full((n,1),two))),format='csr')


def cone_constraints(model,x,rho,tau,cap,excess,initial):
    co=x.reshape(3,-1).T
    h=model['h']+model['L']@co
    hs=np.linalg.norm(h,axis=1);ex=tau*hs/(rho*rho)-cap-excess
    take=np.where(ex>1e-6)[0]
    if initial:take=np.argsort(ex)[-min(700,len(ex)):]
    elif len(take)>400:take=take[np.argsort(ex[take])[-400:]]
    mats=[];rhs=[]
    if len(take):
        direction=h[take]/np.maximum(1e-20,hs[take])[:,None]
        row=coordinate_rows(model['L'][take],direction*tau/(rho*rho))
        mats.append(block(row,0.,-1.));rhs.append(cap-tau*np.sum(direction*model['h'][take],axis=1)/(rho*rho))
    d=np.stack((model['d1']@co,model['d2']@co),axis=1)
    M=model['frame']@d.swapaxes(1,2);M=.5*(M+M.swapaxes(1,2))
    ev,vec=np.linalg.eigh(M);loss=rho-1.-ev[:,0]
    take=np.where(loss>1e-7)[0]
    if len(take)>350:take=take[np.argsort(loss[take])[-350:]]
    if len(take):
        v=vec[take,:,0];M=scaled(model['d1'][take],v[:,0])+scaled(model['d2'][take],v[:,1])
        axis=np.einsum('ni,nij->nj',v,model['frame'][take])
        mats.append(block(coordinate_rows(M,-axis),0.,0.));rhs.append(np.full(len(take),1.-rho))
    return mats,rhs,dict(curvature_envelope_excess=float(max(0.,ex.max())),tangent_floor_defect=float(max(0.,loss.max())))


@measured('C_common_two_peak_finite_curvature_cones_and_actual_ordered_small_ball_rows')
def fit_cones(w,space,groups,geom):
    model=normal_rows(w,space,groups)
    geom0=dict(held=geom['held'],sampled_D=geom['D0']);macro,tags=macro_rows(w,space,groups[0],geom0)
    tau=geom['tau'];bj,b,labels=local_ball_rows(w,space,tau)
    n=3*space.size;e=model['e'];J=model['J'];fields=[];report=[]
    for radius,rho,weight in ((.045,.995,2.5),(.09,.982,1.2),(.15,.973,2.5),(.23,.96,4.)):
        cap=.98
        A=[block(J,-1.,0.),block(-J,-1.,0.),block(macro,0.,0.),block(bj,0.,-1.)]
        R=[-e,e,np.array([.55*max(0.,tags['retained_margin'])]),.995-b]
        x=np.zeros(n);debt=0.;diag=[];last=None
        for j in range(7):
            aa,rr,cr=cone_constraints(model,x,rho,tau,cap,debt,j==0)
            if j and not aa:break
            A.extend(aa);R.extend(rr)
            sol=linprog(np.r_[np.zeros(n),1.,weight],A_ub=sparse.vstack(A,format='csr'),b_ub=np.concatenate(R),
                        bounds=[(-radius,radius)]*n+[(0.,None),(0.,None)],method='highs')
            diag.append(dict(iteration=j,status=sol.message,**cr))
            if not sol.success:break
            x=sol.x[:n];debt=sol.x[-1];last=x.copy()
        if last is not None:
            _,_,cr=cone_constraints(model,last,rho,tau,cap,debt,False)
            fields.append(Field(space,last.reshape(3,space.size).T))
            report.append(dict(radius=radius,rho=rho,curvature_weight=weight,excess=debt,final_envelopes=cr,iterations=diag))
    return fields,dict(cases=report,chosen_labels=model['selection'],curvature_vectors=len(model['h']),old_local_ball_max=max(b,default=0.),
                       local_pairs=labels,macro=tags,spatial_dimension=n)
