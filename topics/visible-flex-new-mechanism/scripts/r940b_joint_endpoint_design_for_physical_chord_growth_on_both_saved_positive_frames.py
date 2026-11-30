"""Move the two saved B11 bodies in physical directions selected by a joint endpoint design."""
import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import linprog
from r940b_positive_time_frames_on_actual_nonaffine_keyframes_with_material_chords import to_matrix, sqrt_matrix
from r940b_rigid_free_cartesian_modes_and_quadratic_acceleration_on_the_physical_B11_metric import block
from r940_joint_endpoint_design_and_squared_chord_growth import design
from r940_sparse_five_material_label_chords_for_two_changing_endpoints import five_material_chord
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def six_changes(atlas,coefficients):
    return np.stack([np.einsum('nm,jmc->ncj',b,coefficients,optimize=True) for b in atlas.B],axis=1)


@measured('B11_joint_endpoint_chord_and_full_metric_Riesz_responses_at_the_true_positive_frame')
def physical_modes(a,nodes,frame,D):
    P=to_matrix(frame);S=sqrt_matrix(P[-1]);Y=(a.Y+a.delta(nodes[-1]))@S
    d=design(a.Y[:,0],Y[:,0]);hit,_=five_material_chord(a.Y[:,0],Y[:,0])
    B=a.B;x=a.Y[:,0];y=Y[:,0];T=Y[:,1:3];C=a.L@T
    G=T@T.swapaxes(1,2)
    gamma=np.linalg.solve(G,T@Y[:,3:].swapaxes(1,2)).swapaxes(1,2)
    U=a.L@np.stack(B[1:3],axis=1);B2=np.stack(B[3:],axis=1)-gamma@np.stack(B[1:3],axis=1)
    B2=B2[:,[0,1,1,2]].reshape(len(x),2,2,-1)
    B2=np.einsum('nai,nbk,nikm->nabm',a.L,a.L,B2,optimize=True).reshape(-1,B[0].shape[1])
    J=np.vstack((2*block(U[:,0],C[:,0]),2*block(U[:,1],C[:,1]),
                 np.sqrt(2)*(block(U[:,0],C[:,1])+block(U[:,1],C[:,0]))))
    n=len(x);m=B[0].shape[1]
    H=((.035*D)**2*B2.T@B2+1.e-4*B[0].T@B[0])/n+8.e-6*np.eye(m)
    h=cho_factor(J.T@J/n+np.kron(np.eye(3),H))
    forces=[];description=[]
    for i,j,value in d['signed_pairs'] if d is not None else ():
        k=2*(y[i]-y[j])*np.sign(value if value else 1)
        forces.append(np.outer(k,B[0][i]-B[0][j]).ravel());description.append(('physical_pair',int(a.ids[i]),int(a.ids[j]),value))
    if hit is not None:
        delta=hit['weights']@(B[0][hit['indices']]-B[0][hit['indices'][0]])
        forces.append(np.outer(hit['direction'],delta).ravel());description.append(('five_labels',a.ids[hit['indices']]))
    ev,V=np.linalg.eigh(C@C.swapaxes(1,2))
    for k in (0,1):
        for i in np.argsort(abs(ev[:,k]-1.))[-3:]:
            v=V[i,:,k];forces.append(-np.sign(ev[i,k]-1.)*2*np.outer(v@C[i],v@U[i]).ravel())
            description.append(('metric',int(a.ids[i]),float(ev[i,k]-1.)))
    if not forces:raise ValueError('empty physical direction family')
    Z=cho_solve(h,np.stack(forces).T).T.reshape(-1,3,m).transpose(0,2,1)
    size=np.max(np.linalg.norm(np.einsum('nm,jmc->njc',B[0],Z,optimize=True),axis=-1),axis=0)
    good=size>1.e-12
    Z=Z[good]*(.075*D/size[good])[:,None,None]
    # Different temporal laws provide a change of the intermediate body even for a fixed terminal correction.
    clock=np.linspace(0.,1.,len(nodes));inv=np.stack([np.linalg.inv(sqrt_matrix(p)) for p in P])
    def law(t):
        world=np.einsum('k,jmc->kjmc',t,Z)
        return np.einsum('kjmc,kcd->jkmd',world,inv,optimize=True)
    modes=np.concatenate((law(clock),law(clock*(1.-clock)*4)))
    return modes,dict(design=d,five=hit,retained_directions=[z for z,t in zip(description,good,strict=True) if t],
                       endpoint_directions=len(Z),physical_endpoint_rule_ids=a.ids)


class Fit:
    @measured('B11_true_full_six_jet_spectral_rolling_and_squared_chord_first_variations')
    def __init__(self,views,nodes,frame,modes,D):
        self.count=len(modes);self.D=D;self.rows=[];self.chords=[];self.five=[];self.archive=[]
        P=to_matrix(frame)
        for a,contact in views:
            raw=[a.Y+a.delta(q) for q in nodes]
            columns=[six_changes(a,modes[:,j]) for j in range(len(nodes))]
            for j in range(len(nodes)-1):
                for u in (0.,.5,1.):
                    if j and u==0.:continue
                    S=sqrt_matrix((1-u)*P[j]+u*P[j+1])
                    Y=((1-u)*raw[j]+u*raw[j+1])@S
                    M=np.einsum('nacj,cd->nadj',(1-u)*columns[j]+u*columns[j+1],S,optimize=True)
                    T=Y[:,1:3];V=M[:,1:3];A=a.L@T;Av=np.einsum('nij,njcm->nicm',a.L,V,optimize=True)
                    eig,fr=np.linalg.eigh(A@A.swapaxes(1,2))
                    for k,sign in ((0,-1.),(1,1.)):
                        ids=np.argsort(sign*(eig[:,k]-1.))[-13:];e=fr[ids,:,k]
                        t=np.einsum('ni,nic->nc',e,A[ids]);dv=np.einsum('ni,nicm->ncm',e,Av[ids])
                        g=2*np.einsum('nc,ncm->nm',t,dv)
                        self.add(sign*g,sign*(eig[ids,k]-1.),0)
                    norm=np.cross(T[:,0],T[:,1]);length=np.linalg.norm(norm,axis=1);norm/=length[:,None]
                    dX=np.cross(V[:,0].swapaxes(1,2),T[:,None,1])+np.cross(T[:,None,0],V[:,1].swapaxes(1,2))
                    dn=(dX-norm[:,None,:]*np.sum(dX*norm[:,None,:],axis=2)[:,:,None])/length[:,None,None]
                    II=np.einsum('ni,nbi->nb',norm,Y[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
                    g=T@T.swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(g))
                    curv,fr=np.linalg.eigh(L@II@L.swapaxes(1,2))
                    for k,sgn in ((0,-1.),(1,1.)):
                        ids=np.argsort(sgn*curv[:,k])[-10:];v=np.einsum('ni,nij->nj',fr[ids,:,k],L[ids])
                        e=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1)
                        h=np.einsum('nb,nbc->nc',e,Y[ids,3:]);dh=np.einsum('nb,nbcm->ncm',e,M[ids,3:])
                        tt=np.einsum('nb,nbc->nc',v,T[ids]);dt=np.einsum('nb,nbcm->ncm',v,V[ids])
                        dc=np.einsum('nc,nmc->nm',h,dn[ids])+np.einsum('nc,ncm->nm',norm[ids],dh)-2*curv[ids,k,None]*np.einsum('nc,ncm->nm',tt,dt)
                        self.add(.1*D*sgn*dc,.1*D*sgn*curv[ids,k],1)
                    for i,k,sign in contact:
                        d=Y[k,0]-Y[i,0];dz=M[k,0]-M[i,0];s=sign*a.g.orientation[a.ids[i]]
                        value=.2*D*s*(norm[i]@d)-d@d
                        grad=.2*D*s*(dn[i]@d+norm[i]@dz)-2*d@dz
                        self.add(grad[None,:]/D**2,np.array([value/D**2]),2)
                    if u!=1. or j not in ((len(nodes)-2)//2,len(nodes)-2):continue
                    x=a.Y[:,0];y=Y[:,0];record=design(x,y)
                    if record is None:continue
                    for i,k,f in record['signed_pairs']:
                        s=np.sign(f) if f else 1.;dy=y[i]-y[k];Z=M[i,0]-M[k,0]
                        self.chords.append((s*2*dy@Z/D**2,abs(f)/D**2))
                    hit,_=five_material_chord(x,y)
                    if hit is not None:
                        w=hit['weights'];ids=hit['indices'];row=np.einsum('n,ndc->dc',w,M[ids,0])
                        self.five.append((hit['direction']@row/D,hit['finite_lower']/D))
                    self.archive.append(dict(keyframe=j+1,physical_labels=a.ids[record['indices']],signed_pairs=record['signed_pairs'],
                                             squared_chord_peak=record['finite_squared_chord_peak']))
    def add(self,grad,base,k):
        self.rows.append((grad,base,k))

    @measured('B11_joint_endpoint_squared_chord_spatial_linear_program_with_real_principal_derivatives')
    def solve(self,trust,weights):
        n=self.count;A=[];b=[]
        for grad,base,k in self.rows:
            z=np.zeros((len(base),n+5));z[:,:n]=grad;z[:,n+k]=-1.
            A.append(z);b.append(-base)
        for rows,j in ((self.chords,3),(self.five,4)):
            if not rows:continue
            ref=max(rows,key=lambda r:r[1])
            grad,base=ref;z=np.zeros((1,n+5));z[0,:n]=-grad;z[0,n+j]=1.
            A.append(z);b.append(np.array([base]))
        bounds=[(-trust,trust)]*n+[(0,None),(0,1.025),(0,.001),(0,None) if self.chords else (0,0),(0,None) if self.five else (0,0)]
        # Curvature slack is paid only for excess over .96, leaving useful feasible interior curvature unpenalized.
        for Z,Bv in zip(A,b,strict=True):
            if np.any(Z[:,n+1]):Bv+=.96
        bounds[n+1]=(0,.065)
        cost=np.r_[np.zeros(n),weights[:3],-np.asarray(weights[3:])]
        result=linprog(cost,A_ub=np.vstack(A),b_ub=np.concatenate(b),bounds=bounds,method='highs')
        return (result.x[:n] if result.success else None),dict(success=bool(result.success),message=result.message,
                  finite_objective=float(result.fun) if result.success else None)
