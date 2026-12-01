"""Build a positive physical cost and unrestricted metric repair from the actual full sphere and its two endpoint packets."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from r940b_spatial_hessians_and_two_alignment_components_on_a_large_material_swing import fixed_connection,symmetric_pull
from r940b_minimum_spatial_cost_for_labelled_motion_at_constant_endpoint_cross_covariance import Packet, centered
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def mat(a,v):
    return a[...,None]*v[...,None,:]


def weighted(H,b,J,r,weight,normalizer):
    J=J.reshape(-1,H.shape[0]);r=r.ravel()
    if len(J)!=len(r) or not len(r):return
    w=np.asarray(weight,float)
    # In a very distorted proposal scale both the physical residual and its row, keeping the original reported value.
    scale=np.broadcast_to(w,r.shape)/np.sqrt(normalizer)
    J=J*scale[:,None];r=r*scale
    H+=J.T@J;b+=J.T@r


@measured('R940B1_actual_metric_principal_curvature_short_contacts_and_positive_spatial_energy_on_all_retained_cap_states')
def metric_cost(model,records,D):
    n=3*model.count;H=np.zeros((n,n));b=np.zeros(n);stats=[]
    for t,Y,S,g,pairs,F in records:
        K=model.at_time(F,t)
        if t==0.:continue
        T=Y[:,1:3];h=T@T.swapaxes(1,2);nrm=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(nrm,axis=1)
        if min(area)<=0.:raise ArithmeticError('singular trial derivative on a physical cost row')
        nrm/=area[:,None];L=np.linalg.inv(np.linalg.cholesky(g));G=L@T;J=L@K[:,1:3]
        gram=G@G.swapaxes(1,2);r=(np.eye(2)[None]-gram)
        Jg=np.stack((2*mat(J[:,0],G[:,0]),np.sqrt(2.)*(mat(J[:,0],G[:,1])+mat(J[:,1],G[:,0])),
                     2*mat(J[:,1],G[:,1])),axis=1)
        residual=np.stack((r[:,0,0],np.sqrt(2.)*r[:,0,1],r[:,1,1]),axis=1)
        norm=len(records)*len(Y);weighted(H,b,Jg,residual,1./np.maximum(1.,abs(residual.ravel())),norm)
        Ly=np.linalg.inv(np.linalg.cholesky(h));Gamma=fixed_connection(Y,h)
        ii=np.einsum('nkd,nd->nk',Y[:,3:],nrm)
        cur=np.linalg.eigh(Ly@ii[:,(0,1,1,2)].reshape(-1,2,2)@Ly.swapaxes(1,2))
        k,U=cur;curvrows=[]
        for side in (0,1):
            v=(U[:,:,side,None].swapaxes(1,2)@Ly)[:,0]
            vv=np.column_stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2))
            s=np.einsum('ni,nij->nj',vv,K[:,3:]-Gamma@K[:,1:3])
            d=np.einsum('ni,nij->nj',v,K[:,1:3]);dY=np.einsum('ni,nij->nj',v,T)
            j=mat(s,nrm)-2*k[:,side,None,None]*mat(d,dY)
            w=.1*D*k[:,side];res=np.clip(w,-.90,.90)-w
            use=np.unique(np.r_[np.argsort(-abs(w))[:16],np.flatnonzero(abs(w)>.97)])
            weighted(H,b,.1*D*j[use],res[use],1.7/np.maximum(1.,abs(w[use])),len(records)*len(use))
            curvrows.append(float(max(abs(w))))
        # A whole spatial covariant-Hessian penalty gives a genuine coordinate cost even
        # where the normal and rolling rows have no positive error.
        K2=symmetric_pull(L)@(K[:,3:]-Gamma@K[:,1:3])
        scale=.016*D/np.sqrt(norm)
        rows=(scale*K2).reshape(-1,model.count)
        H+=np.kron(rows.T@rows,np.eye(3))
        if len(pairs):
            i,j=pairs.T;d=Y[j,0]-Y[i,0];ds=np.sum(d*d,axis=1)
            keep=ds>0;i=i[keep];j=j[keep];d=d[keep];ds=ds[keep]
            if len(i):
                u=np.linalg.solve(h[i],(T[i]@d[:,:,None]))[:,:,0]
                dv=K[j,0]-K[i,0];rr=dv-np.einsum('ni,nij->nj',u,K[i,1:3])
                dot=np.einsum('ni,ni->n',d,nrm[i]);zg=.2*D*dot/ds
                col=(.2*D*mat(rr,nrm[i])-2*zg[:,None,None]*mat(dv,d))/ds[:,None,None]
                active=np.unique(np.r_[np.argsort(-abs(zg))[:12],np.flatnonzero(abs(zg)>.92)])
                rb=np.clip(zg[active],-.90,.90)-zg[active]
                weighted(H,b,col[active],rb,1.2/np.maximum(1.,abs(zg[active])),len(records)*len(active))
        stats.append(dict(t=t,maximum_relative_metric=float(np.max(abs(np.linalg.eigvalsh(gram)-1.))),
                          maximum_curvature_product=max(curvrows)))
    scale=np.sqrt(np.maximum(np.diag(H),.008**2))
    reg=.028*scale;H.flat[::n+1]+=reg**2
    q=cho_solve(cho_factor(H,lower=True),b)
    return H,q,dict(time_rows=stats,relative_diagonal_regularization=.028,diagonal_floor=.008,
                    unrestricted_quadratic_cost=float(q@H@q))


@measured('R940B1_whole_material_packets_and_a_finite_variance_change_at_actual_registered_endpoints')
def proposals(H,q,x,y,other,k,groups,D):
    num=k.shape[1];Dxyz=(k[:,:,None,None]*np.eye(3)[None,None,:,:]).transpose(0,2,1,3).reshape(len(k),3,3*num)
    model_steps=[('unrestricted',q)]
    report=[];s0=len(x);measure=registration(x,y,20)
    menus=[('whole',np.arange(s0),np.ones(s0)/s0)]
    c=np.unique(np.concatenate(groups))
    menus.append(('both_complete_cap_packets',c,np.ones(len(c))/len(c)))
    w=np.zeros(s0)
    for branch in measure['components']:
        w[np.asarray(branch['indices'],int)]+=.5*np.asarray(branch['weights'])
    ids=np.flatnonzero(w>0.)
    menus.append(('balanced_support_of_both_rigid_parities',ids,w[ids]))
    for name,ids,w in menus:
        P=Packet(x[ids],Dxyz[ids],w,H)
        for seed_name,advance in (('parent',0.*q),('full_metric_repair',q)):
            center=y[ids]+np.einsum('nij,j->ni',Dxyz[ids],advance)
            xc=centered(x[ids],P.w);yc=centered(center,P.w);oc=centered(other[ids],P.w)
            cross=xc.T@(P.w[:,None]*yc);dc=xc.T@(P.w[:,None]*(oc-yc))
            transfers=[('zero',np.zeros(9))]
            if name in ('both_complete_cap_packets','balanced_support_of_both_rigid_parities'):
                transfers.extend([('partway_to_other_physical_cap',(.55*dc).ravel()),
                                  ('other_physical_cap',dc.ravel()),('attenuate_measured_cross_covariance',(-.20*cross).ravel())])
            for tr,delta in transfers:
                qc,transfer=P.transfer(delta);shifted=center+np.einsum('nij,j->ni',Dxyz[ids],qc)
                for ratio in ((.095,.215,.305) if tr=='zero' else (.305,)):
                    sides,info=P.proposals(shifted,ratio*D)
                    report.append(dict(group=name,seed=seed_name,transfer=tr,transferred_cross_covariance=transfer,
                                       ratio=ratio,weights=w,ids=ids,solve=info))
                    for side,v in sides:
                        if side!='already_attained' or np.any(qc):
                            model_steps.append((name+'_'+seed_name+'_'+tr+'_'+str(ratio)+'_'+side,advance+qc+v))
    return model_steps,report
