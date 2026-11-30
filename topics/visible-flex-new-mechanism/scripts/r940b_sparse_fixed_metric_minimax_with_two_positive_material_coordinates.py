"""Simultaneous signed metric, physical curvature, and normal-circle rows on the recovered distributed R940B body."""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from r935_whole_core_sparse_cartesian_spline_differential import scaled
from r940b_full_latitude_length_centers_and_physical_second_derivatives import compose
from r940b_positive_latitude_graphs_and_real_normal_flux_transport import Space,area_graph_derivative
from r940b_distributed_Gauss_two_jet_and_complete_normal_circle_spatial_projection import flux_rows,macro_rows,flatten,Field
from r940b_measured_vector_area_and_its_true_Cartesian_spatial_derivative import build_flux
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class TwoMaps:
    def __init__(self,w,space,br,bp):
        self.w=w;self.s=space;self.br=np.asarray(br);self.bp=np.asarray(bp)
        a=self.bp.reshape(space.nrad,space.nang);k=np.arange(1,space.modes+1)
        self.angular_bound=float(np.max(np.hypot(a[:,1:1+space.modes],a[:,1+space.modes:])@k))
        if self.s.bound(self.br)>=.9 or self.angular_bound>=.9:raise ValueError('no strict analytic positive map derivative')
    def six(self,k,t,p):
        if k!='tube' or not (np.any(self.br) or np.any(self.bp)):return self.w.six(k,t,p)
        y,J,H=self.s.graph(self.br,t,p);s=self.s
        def g(i,j):return s.basis(y,p,i,j)@self.bp
        v=p+g(0,0);K=np.zeros_like(J);K[:,0,0]=1.;K[:,1,0]=g(1,0);K[:,1,1]=1+g(0,1)
        Q=np.zeros_like(H);Q[:,1,0,0]=g(2,0);Q[:,1,1,1]=g(0,2)
        Q[:,1,1,0]=Q[:,1,0,1]=g(1,1)
        return compose(compose(self.w.six(k,y,v),K,Q),J,H)


def gradient_rows(w,sp,gs,groups):
    value=[];gram=[];curv=[];krow=[];res=[]
    for group in groups:
        for k,t,p,g in group:
            if k!='tube':continue
            Y=w.six(k,t,p);T=Y[:,1:3];A=T/np.sqrt(g)[:,:,None];V=A@A.swapaxes(1,2)
            E,O=np.linalg.eigh(V);N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
            G=T@T.swapaxes(1,2);Li=np.linalg.inv(np.linalg.cholesky(G))
            second=Y[:,[3,4,4,5]].reshape(-1,2,2,3)
            II=np.einsum('ni,nabi->nab',N,second);S,Uk=np.linalg.eigh(Li@II@Li.swapaxes(1,2))
            ids=np.unique(np.r_[np.argsort(np.max(abs(E-1),axis=1))[-110:],
                np.argsort(np.max(abs(S),axis=1))[-40:],np.linspace(0,len(t)-1,min(35,len(t)),dtype=int)])
            Y,T,N,A,O,E,S,g,Li,Uk,t,p=[x[ids] for x in (Y,T,N,A,O,E,S,g,Li,Uk,t,p)]
            _,dt,dp,dtt,dtp,dpp=sp.at(k,t,p)
            s,st,ss=[gs.basis(t,p,i,j) for i,j in ((0,0),(1,0),(0,1))]
            second=Y[:,[3,4,4,5]].reshape(-1,2,2,3);G=T@T.swapaxes(1,2)
            for j in (0,1):
                uv=O[:,:,j]/np.sqrt(g);a,b=uv.T
                tang=np.einsum('ni,nij->nj',uv,T);M=scaled(dt,a)+scaled(dp,b)
                X=sparse.hstack([scaled(M,2*tang[:,c]) for c in range(3)],format='csr')
                def block(ti,tt,tp):
                    d2=a[:,None]*Y[:,tt]+b[:,None]*Y[:,tp]
                    return 2*(np.sum(tang*d2,axis=1)[:,None]*s+np.sum(tang*Y[:,ti],axis=1)[:,None]*(a[:,None]*st+b[:,None]*ss))
                gram.append(sparse.hstack((X,sparse.csr_matrix(block(1,3,4)),sparse.csr_matrix(block(2,4,5))),format='csr'))
                value.append(E[:,j]-1)
                # Physical principal derivatives use the original true chart irrespective of the new material map.
                uv=(Li.swapaxes(1,2)@Uk)[:,:,j];a,b=uv.T
                aa=a*a;ab=2*a*b;bb=b*b;kv=S[:,j]
                Xv=a[:,None]*T[:,0]+b[:,None]*T[:,1]
                Xvv=aa[:,None]*Y[:,3]+ab[:,None]*Y[:,4]+bb[:,None]*Y[:,5]
                gamma=np.einsum('nij,njk,nk->ni',np.linalg.inv(G),T,Xvv)
                H=scaled(dtt,aa)+scaled(dtp,ab)+scaled(dpp,bb)-scaled(dt,gamma[:,0])-scaled(dp,gamma[:,1])
                dU=scaled(dt,a)+scaled(dp,b)
                K=sparse.hstack([scaled(H,N[:,c])-scaled(dU,2*kv*Xv[:,c]) for c in range(3)],format='csr')
                curv.append(kv);krow.append(K)
            res.append([k,len(t)])
    return np.concatenate(value),sparse.vstack(gram,format='csr'),np.concatenate(curv),sparse.vstack(krow,format='csr'),res


def angle_flux(flux,gs):
    t,p=np.meshgrid(flux.nodes,2*np.pi*np.arange(flux.order)/flux.order,indexing='ij')
    s=gs.basis(t.ravel(),p.ravel()).reshape(*t.shape,gs.size)
    y=flux.y;T,P,TP,PP=(y[:,:,k] for k in (1,2,4,5));J=np.cross(T,P);ar=np.linalg.norm(J,axis=2)
    N=J/ar[:,:,None];Jp=np.cross(TP,P)+np.cross(T,PP);Np=(Jp-N*np.sum(N*Jp,axis=2)[:,:,None])/ar[:,:,None]
    k=len(flux.edges);d=np.einsum('npi,npb->nib',Np[k:],s[k:])/flux.order
    z=d.reshape(len(flux.weights),-1,3,gs.size);weighted=2*np.pi*np.sum(flux.weights[:,:,None,None]*z,axis=1)
    return -np.concatenate((np.zeros_like(weighted[:1]),np.cumsum(weighted,axis=0))).reshape(-1,gs.size)


@measured('B_global_sparse_signed_minimax_LP_for_spatial_and_two_independent_positive_coordinates')
def offers(w,sp,gs,groups,geom):
    e,J,k,K,sel=gradient_rows(w,sp,gs,groups);ns=3*sp.size;mg=2*gs.size;nc=ns+mg
    flux=build_flux(w,[],65);f,F,fd=flux_rows(flux,sp)
    Fx=sparse.hstack((F,sparse.csr_matrix(area_graph_derivative(flux,gs)),sparse.csr_matrix(angle_flux(flux,gs))),format='csr')
    mac,tags=macro_rows(w,sp,groups[0],geom);mac=sparse.hstack((mac,sparse.csr_matrix((1,mg))),format='csr')
    K=sparse.hstack((K,sparse.csr_matrix((len(k),mg))),format='csr')
    zero=lambda n:sparse.csr_matrix((n,1))
    def extra(A,b,c):return sparse.hstack((A,sparse.csr_matrix(np.full((A.shape[0],1),b)),sparse.csr_matrix(np.full((A.shape[0],1),c))),format='csr')
    M=sparse.vstack((extra(J,-1,0),extra(-J,-1,0),extra(Fx,0,-1),extra(-Fx,0,-1),extra(K,0,0),extra(-K,0,0),extra(mac,0,0)),format='csr')
    bound=.985/geom['tau'];rhs=np.r_[-e,e,-f,f,bound-k,bound+k,.65*max(0.,tags['retained_margin'])]
    out=[];reports=[]
    for radius,aw in ((.065,.0),(.12,.07),(.22,.16),(.32,.35)):
        c=np.r_[np.zeros(nc),1.,aw+1e-9]
        sol=linprog(c,A_ub=M,b_ub=rhs,bounds=[(-radius,radius)]*ns+
            [(-.45*radius,.45*radius)]*mg+[(0,None),(0,None)],method='highs')
        rec=dict(spatial_box=radius,area_weight=aw,status=sol.message);reports.append(rec)
        if not sol.success:continue
        a=sol.x[:ns].reshape(3,sp.size).T;b=sol.x[ns:ns+gs.size];d=sol.x[ns+gs.size:nc]
        ang=d.reshape(gs.nrad,gs.nang);freq=np.arange(1,gs.modes+1)
        ab=float(np.max(np.hypot(ang[:,1:1+gs.modes],ang[:,1+gs.modes:])@freq))
        alpha=min(1.,.82/max(1e-9,gs.bound(b),ab));a*=alpha;b*=alpha;d*=alpha
        rec.update(predicted_eta=sol.x[-2],predicted_area_worst=sol.x[-1],scale=alpha)
        out.append((a,b,d,rec))
    return out,dict(selected=sel,area89_parent_comparison=False,area65=flux.value([],True),spatial_FD=fd,
                    macro=tags,linear_rows=M.shape[0],Cartesian_dof=ns,material_dof=mg,records=reports)
