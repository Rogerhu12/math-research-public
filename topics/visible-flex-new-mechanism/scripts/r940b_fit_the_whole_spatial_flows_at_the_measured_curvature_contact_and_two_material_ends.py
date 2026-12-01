"""Fit integrable spatial changes to simultaneous Gram, measured normal and material equations."""
import numpy as np
from scipy.linalg import solve
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940b_spatial_rotations_in_round_shells_and_two_curvature_normal_shears_on_the_true_pose_return import all_six


def normal_data(Y):
    T=Y[:,1:3]
    G=T@T.swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(G))
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    B=np.einsum('nid,nd->ni',Y[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
    eig,U=np.linalg.eigh(L@B@L.swapaxes(1,2))
    return T,G,L,n,eig,U


def solve_actual(Ys,F,model,items,times,h,X,D,pairs,base):
    L=np.linalg.inv(np.linalg.cholesky(h));q=len(base);H=np.zeros((q,q));rhs=np.zeros(q)
    tau=.1*D;stats=[]
    def add(target,J,wt):
        R=np.asarray(target).reshape(-1)*wt
        A=np.asarray(J).reshape(-1,q)*wt
        H[:]+=A.T@A
        rhs[:]+=A.T@R
    for t,Y0 in zip(times,Ys):
        Y,J=all_six(Y0,F,model,items,t,base,True);T,G,P,n,k,U=normal_data(Y)
        Z=L@T;g=Z@Z.swapaxes(1,2);dt=J[:,1:3]
        dz=np.einsum('nuv,nvdp->nudp',L,dt)
        dgram=np.einsum('nud,nvdp->nuvp',Z,dz)
        dgram+=dgram.swapaxes(1,2).copy();err=np.eye(2)[None]-g
        add(err,dgram,1./np.sqrt(len(Y)))
        norm=np.max(abs(np.linalg.eigvalsh(err)),axis=1);ids=np.argsort(norm)[-10:]
        add(err[ids],dgram[ids],1.8/np.sqrt(len(ids)))
        for j in (0,1):
            raw=tau*k[:,j];ii=np.argsort(abs(raw))[-12:];ii=ii[abs(raw[ii])>.84]
            if not len(ii):continue
            a=(U[ii,:,j,None].swapaxes(1,2)@P[ii])[:,0]
            c=np.column_stack((a[:,0]**2,2*a[:,0]*a[:,1],a[:,1]**2))
            d2=np.einsum('ni,nid->nd',c,Y[ii,3:])
            Gamma=np.linalg.solve(G[ii],(T[ii]@d2[:,:,None]))[:,:,0]
            jt=np.einsum('ni,nidp->ndp',a,J[ii,1:3]);tan=np.einsum('ni,nid->nd',a,T[ii])
            dII=np.einsum('nd,ndp->np',n[ii],np.einsum('ni,nidp->ndp',c,J[ii,3:])
                       -np.einsum('ni,nidp->ndp',Gamma,J[ii,1:3]))
            dk=tau*(dII-2*k[ii,j,None]*np.einsum('nd,ndp->np',tan,jt))
            add(np.clip(raw[ii],-.86,.86)-raw[ii],dk,1.45/np.sqrt(len(ii)))
        if len(pairs):
            i,j=pairs.T
            d=Y[j,0]-Y[i,0];sq=np.einsum('nd,nd->n',d,d)
            nd=np.einsum('nd,nd->n',n[i],d);dd=J[j,0]-J[i,0]
            dnd=np.einsum('nd,ndp->np',n[i],dd)
            cov=np.linalg.solve(G[i],T[i]@d[:,:,None])[:,:,0]
            dnd-=np.einsum('nd,ndp->np',n[i],np.einsum('ni,nidp->ndp',cov,J[i,1:3]))
            for sign in (-1,1):
                val=(2*tau*sign*nd-sq)/tau**2
                ix=np.argsort(val)[-12:];ix=ix[val[ix]>-.002]
                if len(ix):
                    slope=(2*tau*sign*dnd[ix]-2*np.einsum('nd,ndp->np',d[ix],dd[ix]))/tau**2
                    add(-.002-val[ix],slope,2./np.sqrt(len(ix)))
        info=dict(time=float(t),gram=float(norm.max()),curvature=float(np.max(tau*abs(k))))
        if t==1.:
            reg=registration(X[:,0],Y[:,0],rounds=10)
            for comp in reg['components']:
                ix=np.asarray(comp['indices'],int);w=np.asarray(comp['weights']);w=w/w.sum()
                xx=X[ix,0]-w@X[ix,0];yy=Y[ix,0]-w@Y[ix,0]
                delta=yy-xx@np.asarray(comp['rotation']).T
                lower=np.sqrt(max(0.,comp['lower_squared']))
                if 1.e-10<lower<.313*D:
                    slope=np.einsum('n,nd,ndp->p',w,delta,J[ix,0])/(lower*D)
                    add(.313-lower/D,slope,4.)
            info['material_lower_over_sample_D']=reg['lower']/D
        stats.append(info)
    steps=[]
    for name,ids in [('volume',np.arange(2*len(items))),('all_positions',np.arange(q))]:
        N=H[np.ix_(ids,ids)];scale=np.maximum(.04,np.sqrt(np.maximum(0.,np.diag(N))))
        ans=solve(N/scale[:,None]/scale[None,:]+.055**2*np.eye(len(ids)),rhs[ids]/scale,assume_a='pos')/scale
        delta=np.zeros(q);delta[ids]=ans;delta*=min(1.,.68/max(1.e-12,np.max(abs(delta))))
        steps.append((name,delta))
    return steps,stats
