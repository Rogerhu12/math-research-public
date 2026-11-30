"""Time-dependent ambient positive frames on a non-affine physical keyframe path with a fixed first embedding."""
from math import comb
from itertools import product
import numpy as np
from scipy.optimize import linprog
from r940_sparse_five_material_label_chords_for_two_changing_endpoints import five_material_chord
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


BASIS=np.array([np.diag(row) for row in np.eye(3)]+[
    np.outer(np.eye(3)[i],np.eye(3)[j])+np.outer(np.eye(3)[j],np.eye(3)[i]) for i,j in ((0,1),(0,2),(1,2))])
EYE=np.eye(3)


def to_matrix(p):return np.einsum('...k,kij->...ij',p,BASIS)+EYE


def sqrt_matrix(p):
    d,V=np.linalg.eigh(p)
    if np.min(d)<=0 or not np.isfinite(d).all():raise ArithmeticError('ambient positive frame left the positive cone')
    return (V*np.sqrt(d))@V.T


def vec(a,b):return np.einsum('...i,kij,...j->...k',a,BASIS,b)


def bernstein(tangents,frames):
    """Four complete 2x2 Gram controls, using the same polynomial parameter for the positions and P."""
    return [sum(tangents[i]@frames[j]@tangents[l].swapaxes(-2,-1) for i,j,l in product(range(2),repeat=3)
                if i+j+l==k)/comb(3,k) for k in range(4)]


def bernstein_row(tangents,a,b,k,i,v,site):
    uv=[np.einsum('ni,nij->nj',v,t[site]) for t in tangents]
    c=np.zeros((len(site),6));d=np.zeros_like(c)
    for n,j,l in product(range(2),repeat=3):
        if n+j+l!=k:continue
        z=vec(uv[n],uv[l])/comb(3,k);h=(a,b)[j];c+=(1-h)*z;d+=h*z
    return c,d


def step_info(count,t):
    i=min(count-2,int(t*(count-1)));z=t*(count-1)-i;u=z**3*(10+z*(-15+6*z))
    return i,u


@measured('B11_complete_five_material_force_and_curvature_regularized_nonaffine_response')
def shape_offer(a,nodes,scale,D):
    """One further real non-affine field. Its minimum derivative energy gives the selected five labels leverage."""
    from scipy.linalg import cho_factor,cho_solve
    from r940b_rigid_free_cartesian_modes_and_quadratic_acceleration_on_the_physical_B11_metric import block
    end=a.Y+a.delta(nodes[-1]*scale)
    hit,diag=five_material_chord(a.Y[:,0],end[:,0])
    if hit is None:return scale*nodes,dict(used=False,fits=diag)
    use=hit['indices'];w=hit['weights'];u=hit['direction'];B=a.B
    C=a.L@end[:,1:3];U=a.L@np.stack(B[1:3],axis=1)
    J=np.vstack((2*block(U[:,0],C[:,0]),2*block(U[:,1],C[:,1]),
                 np.sqrt(2)*(block(U[:,0],C[:,1])+block(U[:,1],C[:,0]))))
    T=a.Y[:,1:3];h=a.h;acc=a.Y[:,3:]
    Gamma=np.linalg.solve(h,T@acc.swapaxes(1,2)).swapaxes(1,2)
    H=np.stack(B[3:],axis=1)-Gamma@np.stack(B[1:3],axis=1)
    H=H[:,[0,1,1,2]].reshape(len(T),2,2,-1)
    H=np.einsum('nai,nbj,nijm->nabm',a.L,a.L,H).reshape(-1,B[0].shape[1])
    BB=B[0];m=BB.shape[1];n=len(T)
    cov=(.018*D)**2*(H.T@H)/n+2.e-5*(BB.T@BB)/n+1.e-7*np.eye(m)
    metric=J.T@J/n+np.kron(np.eye(3),cov)
    row=np.concatenate([v*(w@(BB[use]-BB[use[0]])) for v in u])
    v=cho_solve(cho_factor(metric),row);slope=float(row@v)
    if slope<=1.e-14:return scale*nodes,dict(used=False,reason='zero signed response',witness=hit)
    delta=v.reshape(3,m).T/slope;size=float(np.linalg.norm(BB@delta,axis=1).max())
    amount=min(.025*D,.095*D/max(size,1.e-25))
    # The first node stays strictly fixed, including all material derivatives.
    ramp=np.linspace(0.,1.,len(nodes))**2
    res=scale*nodes+ramp[:,None,None]*amount*delta[None,:,:]
    return res,dict(used=True,terminal_gain=amount,scalar_derivative=slope,peak_per_gain=size,
                    material_indices=a.ids[use],witness=hit,fits=diag)


class Fit:
    @measured('B11_true_time_Bernstein_Gram_and_both_sided_physical_frame_supports')
    def __init__(self,atlases,nodes,contacts,D):
        self.n=len(nodes);self.D=D;self.blocks=[]
        self.info=[];self.views=[]
        for a,pairs in zip(atlases,contacts,strict=True):
            y=np.stack([a.Y+a.delta(q) for q in nodes]);self.views.append((a,y,pairs))
        self.rigid=[];self.five=[]
        for a,y,_ in self.views:
            x=a.Y[:,0];ix=np.linspace(0,len(x)-1,min(350,len(x)),dtype=int);x=x[ix]
            for k in range(1,len(nodes)):
                Y=y[k,ix,0]
                hit,detail=five_material_chord(x,Y)
                if hit is not None:
                    v=hit['Y_moment'];rx=np.linalg.norm(hit['X_moment'])
                    self.five.append((k,vec(v,v)/D**2,(.3+rx/D)**2,hit['finite_lower']/D))
                matches=registration(x,Y,15)
                for part in matches['components']:
                    j=part['indices'];w=part['weights'];old=x[j]-w@x[j];new=Y[j]-w@Y[j]
                    C=(new*w[:,None]).T@old;K=(new*w[:,None]).T@new;xx=np.einsum('n,ni,ni->',w,old,old)
                    # For any SPD H, 2||P^(1/2)C||_* <= tr(H)+tr(C H^(-1) C^T P), including singular C.
                    H=part['nuclear_majorant_P'];Z=C@np.linalg.solve(H,C.T);G=K-Z
                    self.rigid.append((k,np.einsum('ij,kij->k',G,BASIS)/D**2,(xx+np.trace(G)-np.trace(H))/D**2))
                self.info.append(dict(k=k,grid_len=len(a.ids),fits=detail,witness=hit))
        # An amplitude witness is required at one phase; weaker phases cannot veto its growth.
        self.five=sorted(self.five,key=lambda r:r[-1],reverse=True)[:1]
        self.rigid=sorted(self.rigid,key=lambda r:r[-1],reverse=True)[:1]
    def put(self,i,c,d,base,kind):
        zz=np.zeros((len(base),6*(self.n-1)+4))
        if i>0:zz[:,6*(i-1):6*i]=c
        zz[:,6*i:6*(i+1)]=d
        zz[:,6*(self.n-1)+kind]=-1.
        self.blocks.append((zz,np.asarray(base)))
    def cuts(self,coeff):
        tau=.1*self.D
        for a,y,pairs in self.views:
            for seg in range(self.n-1):
                p0,p1=to_matrix(coeff[seg:seg+2]);z0,z1=y[seg:seg+2]
                for u0,u1 in ((0.,.5),(.5,1.)):
                    tang=[a.L@((1-u)*z0[:,1:3]+u*z1[:,1:3]) for u in (u0,u1)]
                    frames=[(1-u)*p0+u*p1 for u in (u0,u1)]
                    for k,mat in enumerate(bernstein(tang,frames)):
                        ev,V=np.linalg.eigh(mat)
                        for axis,sign in ((0,-1.),(1,1.)):
                            use=np.argsort(sign*(ev[:,axis]-1.))[-7:];v=V[use,:,axis]
                            c,d=bernstein_row(tang,u0,u1,k,seg,v,use)
                            old=(c+d)[:,:3].sum(axis=1)
                            self.put(seg,sign*c,sign*d,sign*(1.-old),0)
                for u in (0.,.5,1.):
                    if seg and u==0.:continue
                    Y=(1-u)*z0+u*z1;P=(1-u)*p0+u*p1;T=Y[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
                    II=np.einsum('nid,nd->ni',Y[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
                    h=T@P@T.swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(h))
                    rho=(1+np.einsum('ni,ij,nj->n',N,P,N))/2
                    val,V=np.linalg.eigh((tau*rho[:,None,None])*(L@II@L.swapaxes(1,2)))
                    for axis,sign in ((0,-1.),(1,1.)):
                        use=np.argsort(sign*val[:,axis])[-12:];v=np.einsum('ni,nij->nj',V[use,:,axis],L[use])
                        tv=np.einsum('ni,nij->nj',v,T[use])
                        hess=sign*tau*np.einsum('ni,nij,nj->n',v,II[use],v)
                        op=.5*hess[:,None]*vec(N[use],N[use])-vec(tv,tv)
                        self.put(seg,(1-u)*op,u*op,np.einsum('ni,ni->n',tv,tv)-hess,1)
                    for h,k in pairs:
                        if h==k:continue
                        v=Y[k,0]-Y[h,0];size=v@v
                        if size<1.e-20:continue
                        raw=2*tau*abs(N[h]@v);scale=max(size,1.e-7)
                        op=(.5*raw*vec(N[h],N[h])-vec(v,v))/scale
                        self.put(seg,(1-u)*op[None,:],u*op[None,:],[(size-raw)/scale],2)
        for k,op,goal,_ in self.five:
            old=op[:3].sum();self.put(k-1,0.,-op[None,:],[old-goal],3)
        for k,op,old in self.rigid:self.put(k-1,0.,-op[None,:],[old-.09],3)
    @measured('B11_global_conic_frame_cuts_for_a_fixed_nonaffine_body_with_initial_embedding_unchanged')
    def solve(self,trust,weights):
        coeff=np.zeros((self.n,6));self.blocks=[];hist=[]
        for i in range(4):
            self.cuts(coeff);A,b=map(np.concatenate,zip(*self.blocks,strict=True))
            fit=linprog(np.r_[np.zeros(6*(self.n-1)),weights],A_ub=A,b_ub=b,
                        bounds=[(-trust,trust)]*(6*(self.n-1))+[(0,None)]*4,method='highs')
            if not fit.success:return None,dict(solver=fit.message,iterations=hist)
            new=np.vstack((np.zeros(6),fit.x[:-4].reshape(-1,6)))
            hist.append(dict(iteration=i,rows=len(b),slack=fit.x[-4:],
                             min_eig=float(np.linalg.eigvalsh(to_matrix(new)).min())))
            if np.max(abs(new-coeff))<1e-9:coeff=new;break
            coeff=new
        return coeff,dict(iterations=hist,returned_frame_sqrt_positive=True)
