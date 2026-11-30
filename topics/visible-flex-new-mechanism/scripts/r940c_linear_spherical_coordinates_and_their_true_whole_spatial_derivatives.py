"""The three linear spherical coordinate equations and their joint physical-space derivatives on fixed R940C."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from r935_whole_core_sparse_cartesian_spline_differential import scaled
from r940c_quadratic_darboux_residual_and_consistent_spherical_direction_two_jets import power,times,dotjets,reference_data
from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import real_principal
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def asmatrix(v):
    return v[:,[0,1,1,2]].reshape(-1,2,2)


def analytic_power(a,e):
    if np.min(a[:,0].real)<=0:raise ValueError('positive analytic radius is required')
    u=a[:,0];d=e*u**(e-1);dd=e*(e-1)*u**(e-2)
    out=d[:,None]*a;out[:,0]=u**e;out[:,3]+=dd*a[:,1]**2
    out[:,4]+=dd*a[:,1]*a[:,2];out[:,5]+=dd*a[:,2]**2
    return out


def jets(Y,c,geo):
    # This algebra is holomorphic near a positive-radius positive-q real surface.
    z=Y.copy();z[:,0]-=c;R=analytic_power(dotjets(z,z),.5);P=times(analytic_power(R,-1.),z)
    D,Dt,m,mt,_=geo;g=np.zeros((len(Y),2,2));g[:,0,0]=m*m;g[:,1,1]=D*D
    dg=np.zeros((len(Y),2,2,2));dg[:,0,0,0]=2*m*mt;dg[:,0,1,1]=2*D*Dt
    b=R[:,0];v=R[:,1:3];H=asmatrix(R[:,3:])
    Q=(g-v[:,:,None]*v[:,None,:])/b[:,None,None]**2
    dQ=(dg-H[:,:,:,None]*v[:,None,None,:]-v[:,None,:,None]*H[:,:,None,:])/b[:,None,None,None]**2
    dQ-=2*v[:,:,None,None]*Q[:,None]/b[:,None,None,None]
    inv=np.linalg.inv(Q);ij=((0,0),(0,1),(1,1));C=[]
    for i,j in ij:
        t=.5*(dQ[:,i,j,:]+dQ[:,j,i,:]-dQ[:,:,i,j])
        C.append(np.einsum('nij,nj->ni',inv,t))
    gamma=np.stack(C,axis=1)
    qm=np.stack((Q[:,0,0],Q[:,0,1],Q[:,1,1]),axis=1)
    E=P[:,3:6]-gamma@P[:,1:3]+qm[:,:,None]*P[:,0,None]
    scale=np.column_stack((m*m,m*D,D*D));E*=b[:,None,None]**2/scale[:,:,None]
    # P dot E is exactly the sign-reversed physical three-Gram error in the fixed orthonormal frame.
    normal=np.einsum('nkd,nd->nk',E,P[:,0]);tan=E-normal[:,:,None]*P[:,0,None]
    return normal,tan,Q


def sqrt_metric_error(Y,g):
    B=Y[:,1:3]/np.sqrt(g)[:,:,None]
    return np.max(abs(np.linalg.eigvalsh(B@B.swapaxes(1,2))-1),axis=1)


@measured('fixed_radius_angular_coordinate_equations_and_all_physical_jet_derivatives')
def sample(world,space,groups,c,tau):
    As=[];bs=[];Cs=[];ds=[];Ks=[];ks=[];info=[]
    for group in groups:
        for k,t,p,g in group:
            Y=world.six(k,t,p);geo=reference_data(k,t);Z=Y.copy();Z[:,0]-=c;R=power(dotjets(Z,Z),.5)
            u=np.sum(R[:,1:3]**2/g,axis=1);active=np.flatnonzero((u<.9995)&(R[:,0]>.01))
            if not len(active):
                info.append(dict(patch=k,retained=0,radial_transversality_rejected=len(t)))
                continue
            normal,tan,Q=jets(Y[active],c,tuple(q[active] for q in geo))
            conn=np.linalg.norm(tan,axis=(1,2));e=sqrt_metric_error(Y[active],g[active])
            _,real=real_principal(Y[active]);cur=np.max(abs(real),axis=1)
            ids=np.unique(np.r_[np.argsort(conn)[-35:],np.argsort(e)[-55:],np.argsort(cur)[-55:],
                               np.linspace(0,len(active)-1,min(72,len(active)),dtype=int)])
            use=active[ids];Y=Y[use];gg=g[use];ge=tuple(v[use] for v in geo);normal=normal[ids];tan=tan[ids]
            raw=space.at(k,t[use],p[use]);nn=len(use);JN=np.empty((nn,3,3,6));JT=np.empty((nn,9,3,6))
            step=1e-20
            for d in range(3):
                for j in range(6):
                    zz=Y.astype(complex);zz[:,j,d]+=1j*step
                    n1,t1,_=jets(zz,c,ge);JN[:,:,d,j]=n1.imag/step;JT[:,:,d,j]=t1.imag.reshape(nn,9)/step
            fixed=0.14*np.cos(np.arange(18).reshape(1,6,3)+.63*t[use,None,None]+p[use,None,None])
            h=2e-6
            rp,tp,_=jets(Y+h*fixed,c,ge);rm,tm,_=jets(Y-h*fixed,c,ge)
            dn=np.einsum('nrdh,nhd->nr',JN,fixed);dt=np.einsum('nrdh,nhd->nr',JT,fixed)
            fn=(rp-rm)/(2*h);ft=(tp-tm).reshape(nn,9)/(2*h)
            fd=float(max(np.max(abs(fn-dn)/np.maximum(1.,abs(dn))),np.max(abs(ft-dt)/np.maximum(1.,abs(dt)))))
            # The ambient normal projection equals (g-h) as a three-component tensor, also away from the target isometry.
            BB=Y[:,1:3]/np.sqrt(gg)[:,:,None];sg=np.eye(2)-BB@BB.swapaxes(1,2)
            debit=float(np.max(abs(normal-sg[:,(0,0,1),(0,1,1)])))
            if fd>2e-4 or debit>1e-7:raise ArithmeticError(f'spherical connection derivative or three-Gram identity failed: {fd}, {debit}')
            if not np.isfinite(JN).all() or not np.isfinite(JT).all():raise ArithmeticError('nonfinite actual coordinate derivative')
            def insert(J,rhs,A,b,wt):
                for j in range(J.shape[1]):
                    cols=[sum((scaled(v,J[:,j,d,h]) for h,v in enumerate(raw)),sparse.csr_matrix(raw[0].shape)) for d in range(3)]
                    A.append(scaled(sparse.hstack(cols,format='csr'),wt))
                    b.append(-wt*rhs[:,j])
            # Different densities of retained active labels are deliberate. Scale each chart contribution independently.
            wt=np.sqrt((.3+np.minimum(5.,e[ids]/max(.012,np.mean(e))))/nn)
            insert(JN,normal,As,bs,wt)
            insert(JT,tan.reshape(nn,9),Cs,ds,np.sqrt(1./(1+conn[ids]))/np.sqrt(nn))
            T=Y[:,1:3];I=T@T.swapaxes(1,2);cross=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(cross,axis=1)
            N=cross/area[:,None];II=asmatrix(np.einsum('ni,nki->nk',N,Y[:,3:6]))
            inv=np.linalg.inv(np.linalg.cholesky(I));eig,V=np.linalg.eigh(inv@II@inv.swapaxes(1,2))
            for branch in (0,1):
                value=eig[:,branch];z0=inv.swapaxes(1,2)@V[:,:,branch,None];v=z0[:,:,0];a,b=v.T
                dz=v[:,0,None]*T[:,0]+v[:,1,None]*T[:,1]
                acc=a[:,None]**2*Y[:,3]+2*(a*b)[:,None]*Y[:,4]+b[:,None]**2*Y[:,5]
                proj=(acc-np.sum(acc*N,axis=1)[:,None]*N)/area[:,None]
                one=np.cross(T[:,1],proj)-2*(a*value)[:,None]*dz;two=np.cross(proj,T[:,0])-2*(b*value)[:,None]*dz
                cols=[]
                for j in range(3):
                    cols.append(scaled(raw[1],one[:,j])+scaled(raw[2],two[:,j])+scaled(raw[3],a*a*N[:,j])+
                                scaled(raw[4],2*a*b*N[:,j])+scaled(raw[5],b*b*N[:,j]))
                desired=np.clip(value,-.977/tau,.977/tau);selected=abs(value)*tau>.87
                if np.any(selected):
                    wgt=np.sqrt((.02+np.maximum(0.,tau*abs(value)-.87))/nn)
                    Ks.append(scaled(sparse.hstack(cols,format='csr'),wgt)[selected])
                    ks.append((wgt*(desired-value))[selected])
            info.append(dict(patch=k,retained=nn,signed_derivative_error=fd,three_Gram_identity_error=debit,radial_transversality_rejected=len(t)-len(active),
                         spherical_equation_peak=conn.max(),normal_Gram_peak=e.max(),target_min_eigenvalue=np.linalg.eigvalsh(Q).min()))
    def pack(A,b):
        return (sparse.vstack(A,format='csr'),np.concatenate(b)) if A else (sparse.csr_matrix((0,3*space.size)),np.empty(0))
    return pack(As,bs),pack(Cs,ds),pack(Ks,ks),info


@measured('joint_whole_sphere_metric_and_spherical_connection_compatible_Cartesian_trials')
def fits(world,space,groups,c,tau):
    (A,b),(D,d),(K,k),report=sample(world,space,groups,c,tau)
    offers=[];records=[]
    for w,r,lam in ((.035,1.4,.005),(.12,2.6,.009),(.006,5.,.006),(.27,.45,.015),(.055,.55,.003)):
        M=sparse.vstack((A,w*D,r*K),format='csr');rhs=np.r_[b,w*d,r*k]
        op=lsmr(M,rhs,damp=lam,atol=3.e-8,btol=3.e-8,maxiter=420)
        x=op[0].reshape(3,-1).T;size=float(np.linalg.norm(x,axis=1).max())
        x*=min(1.,.22/max(1e-14,size));q=x.T.ravel()
        info=dict(connection_weight=w,curvature_weight=r,damping=lam,solver_iterations=int(op[2]),
                  original_norm=float(np.linalg.norm(rhs)),model_norm=float(np.linalg.norm(M@q-rhs)))
        offers.append((x,info));records.append(info)
    return offers,report,records
