"""Coupled global Cartesian latitude fields on the retained R940B material, including the lower pose."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import Basis as SharedBasis,frame_target
from r935_whole_core_sparse_cartesian_spline_differential import scaled
from r940b_full_latitude_length_centers_and_physical_second_derivatives import target_radius
from r940b_returned_vertical_spine_and_registered_equal_length_meridians import density,density_prime
from r940b_exact_screw_frames_and_full_circle_Gaussian_acceleration import target_K
from r940b_measured_vector_area_and_its_true_Cartesian_spatial_derivative import build_flux,ring_integrands
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class MaterialSpace:
    def __init__(self,breaks,angular):
        self.base=SharedBasis(breaks,angular);self.size=self.base.raw.size+1;self.L=self.base.end
    def at(self,k,t,p):
        t=np.asarray(t);p=np.asarray(p)
        if k=='tube':
            mats=self.base.matrices(t,p);u=t/self.L
            w=u**4*(35+u*(-84+u*(70-20*u)));d=140*u**3*(1-u)**3/self.L
            d2=420*u**2*(1-u)**2*(1-2*u)/self.L**2
        else:
            mats=[sparse.csr_matrix((len(t),self.size-1))]*6
            w=np.full(len(t),float(k.startswith('lower')));d=d2=np.zeros_like(t)
        return [sparse.hstack((m,sparse.csr_matrix(v[:,None])),format='csr')
                for m,v in zip(mats,(w,d,0*w,d2,0*w,0*w),strict=True)]


class Field:
    def __init__(self,space,co):
        self.space=space;self.co=np.asarray(co)
    def six(self,k,t,p):
        return np.stack([M@self.co for M in self.space.at(k,t,p)],axis=1)


def flatten(co):return co.T.ravel()


def jet_target(world,space,t,p,weights,D0,rho):
    Y=world.six('tube',t,p)
    D,Dt,_=target_radius(t,'tube');m=density(t);mt=density_prime(t);K=target_K(t)
    co=lambda a:a[:,None]
    V=np.stack((Y[:,1]/co(m),Y[:,2]/co(D)),axis=1)
    H=np.stack(((Y[:,3]-co(mt/m)*Y[:,1])/co(m*m),
                (Y[:,4]-co(Dt/D)*Y[:,2])/co(m*D),
                (Y[:,5]+co(D*Dt/m**2)*Y[:,1])/co(D*D)),axis=1)
    frames,second,point,report=frame_target(V,H,K,.985/(.1*D0),rho,3)
    _,ay,ap,ayy,ayp,app=space.at('tube',t,p)
    mats=[scaled(ay,1/m),scaled(ap,1/D),scaled(ayy-scaled(ay,mt/m),1/m**2),
          scaled(ayp-scaled(ap,Dt/D),1/(m*D)),scaled(app+scaled(ay,D*Dt/m**2),1/D**2)]
    W=weights*(.25+np.minimum(7.,point/max(1e-8,np.average(point,weights=weights))))
    W/=W.sum();w=np.sqrt(W)
    coeff=(1.,1.,rho,np.sqrt(2)*rho,rho)
    S=sparse.vstack([scaled(M,w*f) for M,f in zip(mats,coeff,strict=True)],format='csr')
    R=np.concatenate((frames-V,second-H),axis=1)
    rhs=np.concatenate([w[:,None]*f*R[:,j] for j,f in enumerate(coeff)])
    return sparse.block_diag((S,S,S),format='csr'),flatten(rhs),report


@measured('B_complete_periodic_vector_area_jacobian_on_full_Cartesian_shape_space')
def flux_rows(flux,space):
    nr=flux.order;nn=len(flux.nodes);ne=len(flux.edges)
    tt,pp=np.meshgrid(flux.nodes,2*np.pi*np.arange(nr)/nr,indexing='ij')
    mats=space.at('tube',tt.ravel(),pp.ravel());Y=flux.y
    # Separate all boundary ring integrals and all source terms. The latter
    # use exactly the original four radial Gauss points per original cell.
    prob=sparse.kron(sparse.eye(nn,format='csr'),np.ones((1,nr))/nr,format='csr')
    bnd=np.eye(ne)-np.ones((ne,1))@np.eye(ne)[0:1]
    ma=np.zeros((ne,nn));ma[:,:ne]=np.pi*bnd
    mn=np.zeros((ne,nn))
    for j in range(ne-1):mn[j+1:,ne+4*j:ne+4*j+4]=-2*np.pi*flux.weights[j]
    qa=sparse.csr_matrix(ma)@prob;qn=sparse.csr_matrix(mn)@prob
    blocks=[[sparse.csr_matrix((ne,space.size)) for j in range(3)] for k in range(3)]
    for component in range(3):
        for derivative in (1,2,4,5):
            d=np.zeros_like(Y);d[:,:,derivative,component]=1.
            A,N=ring_integrands(Y,d);A=A.reshape(-1,3);N=N.reshape(-1,3)
            M=mats[derivative]
            for k in range(3):
                blocks[k][component]+=qa@scaled(M,A[:,k])+qn@scaled(M,N[:,k])
    # Interleaving the three Cartesian rows per ring matches Flux.value.ravel().
    J=sparse.bmat(blocks,format='csr')
    perm=np.arange(3*ne).reshape(3,ne).T.ravel();J=J[perm]
    coeff=np.cos(.54+np.arange(space.size*3)).reshape(space.size,3)/max(1.,np.sqrt(space.size))
    d=Field(space,coeff).six('tube',tt.ravel(),pp.ravel()).reshape(Y.shape)
    g=J@flatten(coeff);err=[]
    for h in (4e-4,2e-4,1e-4):
        a,e=flux.parts(Y+h*d);b,f=flux.parts(Y-h*d)
        err.append(float(np.max(abs(((a-e-b+f)/(2*h)).ravel()-g))/(1+np.max(abs(g)))))
    if min(err)>3e-5 or not np.isfinite(err).all():raise ValueError('analytic full-area direction failed')
    return flux.value([]).ravel(),J,err


def macro_rows(world,space,groups,geometry):
    Y=[];M=[]
    for k,t,p,g in groups:
        yy=world.six(k,t,p);Y.append(yy[:,0]);M.append(space.at(k,t,p)[0])
    # Rows on the stationary grip have zero physical derivative.
    from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import upper_static
    a=2*np.pi*np.arange(113)/113
    xy=np.linspace(0,1.13,8)[:,None];cap,_=upper_static((xy*np.cos(a)).ravel(),(xy*np.sin(a)).ravel())
    Y.append(cap);M.append(sparse.csr_matrix((len(cap),space.size)))
    X=np.vstack(Y);M=sparse.vstack(M,format='csr')
    from scipy.spatial import ConvexHull
    from scipy.spatial.distance import pdist,squareform
    hh=ConvexHull(X).vertices;dd=squareform(pdist(X[hh]));aa,bb=np.unravel_index(dd.argmax(),dd.shape)
    i,j=hh[aa],hh[bb];e=(X[i]-X[j])/dd[aa,bb]
    JD=sparse.hstack([z*(M.getrow(i)-M.getrow(j)) for z in e],format='csr')
    flip=np.array([-1.,-1.,1.]);pi=X.copy();cut=len(X)-len(cap);pi[:cut]*=flip
    gain=[]
    for tilt in (-.20,-.35,-5/12,-.53,-.7):
        a=np.array([1.,0.,tilt]);a/=np.linalg.norm(a)
        src=int(np.argmax(X@a));tar=int(np.argmax(pi@a));gain.append(((X[src]-pi[tar])@a,a,src,tar))
    h,axis,i,j=max(gain,key=lambda z:z[0]);f=flip if j<cut else np.ones(3)
    JH=sparse.hstack([a*M.getrow(i)-a*b*M.getrow(j) for a,b in zip(axis,f,strict=True)],format='csr')
    return .3*JD-JH,dict(support_direction=axis,signed_macro_slack=h-.3*dd[aa,bb],
                            retained_margin=geometry['held']-.3*geometry['sampled_D'])


@measured('B_global_sparse_joint_polar_Gauss_two_jet_and_vector_area_spatial_projection')
def directions(world,space,groups,geometry,peak_t):
    L=space.L
    tt=[];pp=[];weights=[]
    for g in groups:
        k,t,p,met=next(b for b in g if b[0]=='tube')
        radial=np.unique(t)
        # Each registered full ring has equal angular rule and true frozen positive area.
        wid=np.gradient(radial);D=target_radius(radial,'tube')[0];m=density(radial)
        w=wid*D*m;w/=sum(w);ids=np.searchsorted(radial,t)
        tt.extend(t);pp.extend(p);weights.extend(w[ids]/np.bincount(ids)[ids]/len(groups))
    t,p,w=np.asarray(tt),np.asarray(pp),np.asarray(weights)
    # The repaired narrow ring is paid separately and retains a fixed total fit weight.
    a,b=np.meshgrid(np.linspace(peak_t-.115,peak_t+.115,9),2*np.pi*np.arange(41)/41,indexing='ij')
    t=np.r_[t,a.ravel()];p=np.r_[p,b.ravel()];w=np.r_[w,np.full(a.size,.08/a.size)]
    f=build_flux(world,[],65);r,J,check=flux_rows(f,space)
    macro,mg=macro_rows(world,space,groups[-1],geometry)
    fields=[];info=dict(flux_RMS=float(np.sqrt(np.mean(r.reshape(-1,3)**2)*3)),area_direction_check=check,
                        macro=mg,area_rows=J.shape[0],true_spatial_dof=J.shape[1],cases=[])
    for rho in (.12,.38,.72):
        A,b,rep=jet_target(world,space,t,p,w,geometry['sampled_D'],rho)
        for flux_weight in (.035,.25):
            ww=np.sqrt(flux_weight/len(r))
            mats=[A,J*ww,macro*.7];rhs=np.r_[b,-r*ww,0.]
            system=sparse.vstack(mats,format='csr')
            z=lsmr(system,rhs,damp=.006,atol=2e-8,btol=2e-8,maxiter=350)
            co=z[0].reshape(3,space.size).T
            mag=float(np.max(np.linalg.norm(co,axis=1)));co*=min(1.,.55/max(1e-12,mag))
            if not np.all(np.isfinite(co)):raise ArithmeticError('nonfinite Cartesian shape')
            fields.append(Field(space,co));info['cases'].append(dict(rho=rho,flux_weight=flux_weight,
                lsmr_code=int(z[1]),iterations=int(z[2]),before=float(rhs@rhs),
                after=float(np.sum((system@flatten(co)-rhs)**2)),maximum_unclipped_coefficient=mag,frame=rep))
    return fields,info
