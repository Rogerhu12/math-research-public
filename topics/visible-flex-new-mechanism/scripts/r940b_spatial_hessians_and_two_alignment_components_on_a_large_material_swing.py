"""Joint spatial fields for a finite B11 material swing, using the two components of O(3) inside the fit."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import minimize
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import basis,chain
from r940b_integrable_whole_sphere_cartesian_fields_from_finite_width_asymptotic_normal_requests import FiniteCones,OrderedBallCones
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import sphere_rows
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def speed(t):
    return t**3*(10.+t*(-15.+6.*t))


def profiles(t):
    u=speed(t)
    return np.array([u,4*u*(1-u)])


def both_rotation(C,parity):
    U,_,V=np.linalg.svd(C);s=np.ones(3);s[-1]=parity*np.sign(np.linalg.det(U@V))
    return (U*s)@V


def fixed_connection(y,h):
    T=y[:,1:3]
    return np.linalg.solve(h,T@y[:,3:].swapaxes(1,2)).swapaxes(1,2)


def symmetric_pull(L):
    return np.stack([np.stack((L[:,i,0]*L[:,j,0],L[:,i,0]*L[:,j,1]+L[:,i,1]*L[:,j,0],L[:,i,1]*L[:,j,1]),axis=1)
                     for i,j in ((0,0),(0,1),(1,1))],axis=1)


class SpatialModes:
    def __init__(self,sphere,centres,width,degree):
        Z,_=basis(sphere,degree);self.centres=np.array(centres);self.width=width;self.degree=degree
        blocks=[Z[:,:,1:]]
        if len(centres):
            req=[]
            for c in centres:
                d=sphere@c;d[:,0]-=1.
                req.append(chain(d/(width*width),np.exp,np.exp,np.exp))
            blocks.append(np.stack(req,axis=2))
        self.values=np.concatenate(blocks,axis=2)
        self.k=self.values.shape[2]
    def time_rows(self,t):
        h=profiles(t)
        return np.concatenate([w*self.values for w in h],axis=2)
    def delta(self,t,coef):
        weights=np.tensordot(profiles(t),coef.reshape(2,self.k,3),axes=1)
        return self.values@weights


class Mass:
    """A probability measure of actual fixed-initial labels for one orthogonal component."""
    def __init__(self,x,y,basis,result,D,gain):
        ids=np.asarray(result['indices'],int);w=np.asarray(result['weights'],float)
        self.parity=int(result['parity']);self.w=w;self.ids=ids;self.D=D
        x=x[ids];self.x=x-w@x;y=y[ids];self.y=y-w@y
        Z=basis[ids];self.basis=Z-w@Z
        self.C=(self.y*w[:,None]).T@self.x
        self.S=w@(np.sum(self.y**2,axis=1)+np.sum(self.x**2,axis=1))
        self.dS=2*self.basis.T@(w[:,None]*self.y)
        self.B=self.basis.T@(w[:,None]*self.x)
        Q=both_rotation(self.C,self.parity)
        start=max(0.,self.S-2*np.sum(Q*self.C))
        self.goal=(min(.32*D,np.sqrt(start)+gain*D))**2
    def cut(self,coef):
        cov=self.C+coef.T@self.B;Q=both_rotation(cov,self.parity)
        row=(self.dS-2*self.B@Q.T)/self.D**2
        rhs=(self.goal-self.S+2*np.sum(Q*self.C))/self.D**2
        return row,rhs
    def public(self,co):
        row,b=self.cut(co)
        return dict(parity=self.parity,indices=self.ids,weights=self.w,requested_squared_displacement=self.goal,
            worst_affine_normalized_shortfall=float(b-np.sum(row*co)))


@measured('B11_same_true_fixed_material_metric_real_spatial_Hessians_and_both_rigid_components_after_a_large_material_rotation')
def solve(x,h,sphere,samples,D,contacts,degree=4,locked_pair=None,gauss_fit=False):
    # samples contains actual (time, pulled donor six). The initial x is evaluated at the same unrotated labels.
    if samples[-1][0]!=1.:raise ValueError('missing the true end frame')
    L=np.linalg.inv(np.linalg.cholesky(h));root=np.linalg.cholesky(h)
    connection=fixed_connection(x,h);W=symmetric_pull(L)
    gauss=[]
    if gauss_fit:
        from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import frame_target
        _,reference_principal,*_=spectra(x,h)
        reference_gauss=np.prod(reference_principal,axis=1)
    centres=[];regions=[]
    for t,y in samples:
        e,k,*_=spectra(y,h)
        score=np.max(abs(e),axis=1)+.4*np.maximum(0.,.1*D*np.max(abs(k),axis=1)-.90)
        local=[]
        for i in np.argsort(-score):
            if all(np.dot(sphere[i,0],c)<.972 for c in centres):
                centres.append(sphere[i,0].copy());local.append(int(i))
            if len(local)>=3:break
        regions.append((t,local))
    modes=SpatialModes(sphere,centres,.23,degree);k=2*modes.k
    total=np.zeros((k,k));rhs=np.zeros((k,3));actual=[];cones=[]
    for (t,y),active_pairs in zip(samples,contacts,strict=True):
        Z=modes.time_rows(t);T=y[:,1:3];A=L@T
        U,s,V=np.linalg.svd(A,full_matrices=False);B=U@V
        err=np.max(abs(s*s-1.),axis=1)
        weights=np.sqrt((.20+err/max(float(np.max(err)),.03))**2/len(y))
        dt=L@Z[:,1:3];Tstar=B-A
        I=T@T.swapaxes(1,2);n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
        ii=np.einsum('nhd,nd->nh',y[:,3:],n)
        own=np.linalg.inv(np.linalg.cholesky(I))
        shape=own@ii[:,[0,1,1,2]].reshape(-1,2,2)@own.swapaxes(1,2)
        eig,axes=np.linalg.eigh(shape);limit=.98/(.1*D)
        # Clipping is a target for the physical Hessian; the candidate is always rebuilt as a single C2 map.
        K=(axes*np.clip(eig,-limit,limit)[:,None,:])@axes.swapaxes(1,2)
        # The measured Weingarten matrix is in the current Cholesky frame. The target
        # covariant Hessian uses the polar frame B of the fixed-metric tangents.
        align=B@(own@T).swapaxes(1,2)
        K=align@K@align.swapaxes(1,2)
        cur=W@(y[:,3:]-connection@T)
        resid=K.reshape(-1,4)[:,[0,1,3],None]*n[:,None,:]-cur
        if gauss_fit:
            # Where the true prescribed Gauss product lies within the given cap, use both
            # principal constraints and the tangency of all covariant Hessians in one fit.
            feasible=abs(reference_gauss)<=limit**2
            row=dict(time=t,available=int(np.sum(feasible)),sampled_incompatible_with_margin=int(np.sum(~feasible)),
                     cap=limit,largest_absolute_intrinsic_curvature=float(np.max(abs(reference_gauss))))
            if np.any(feasible):
                BB,HH,_,detail=frame_target(A[feasible],cur[feasible],reference_gauss[feasible],limit,.045*D,1)
                Tstar[feasible]=BB-A[feasible];resid[feasible]=HH-cur[feasible];row.update(detail)
            gauss.append(row)
        dd=W@(Z[:,3:] - connection@Z[:,1:3])
        for M,E,b in ((dt,Tstar,1.),(dd,resid,.045*D)):
            p=(weights[:,None,None]*M*b).reshape(-1,k)
            v=(weights[:,None,None]*E*b).reshape(-1,3)
            total+=p.T@p;rhs+=p.T@v
        actual.append((t,float(np.max(err)),float(.1*D*np.max(abs(eig)))))
        # The genuine joined field shares its spatial coefficients at every observed time.
        curv=np.max(abs(eig),axis=1)
        ids=np.unique(np.r_[np.argsort(-err)[:14],np.argsort(-curv)[:14],
                             np.asarray([i for pair in active_pairs for i in pair],int)]).astype(int)
        zz=np.einsum('nij,cd->nicjd',Z[ids],np.eye(3)).reshape(len(ids),6,3,3*k)
        _,_,dirs,_,_=spectra(y[ids],h[ids])
        fc=FiniteCones(y[ids],zz,L[ids],dirs,.1*D)
        ordered={(int(a),int(b)) for i,j in active_pairs for a,b in ((i,j),(j,i))}
        pairs=[tuple(np.searchsorted(ids,p)) for p in ordered]
        bc=OrderedBallCones(y[ids],zz,pairs,D)
        metric_target=.82*actual[-1][1]
        cap=max(0.,actual[-1][2]-1.)
        init=bc.maximum(np.zeros(3*k))
        ball_limit=max(0.,init[1]) if init is not None else 0.
        cones.append((fc,bc,(metric_target,cap,ball_limit)))
    baseE,r=registration(x[:,0],samples[-1][1][:,0],24),samples[-1][1][:,0]
    ops=[Mass(x[:,0],r,modes.time_rows(1.)[:,0],v,D,.025) for v in baseE['components']]
    if len(ops)!=2:raise ValueError('material alignment must contain both orthogonal components')
    size=max(float(np.trace(total)/k),1.e-10);fact=cho_factor(total+.002*size*np.eye(k),check_finite=False)
    free=cho_solve(fact,rhs,check_finite=False);fields=[(free,dict(target='same-metric tangent and covariant Hessian fit'))]
    # Keep one actual terminal chord vector while repairing the physical field, in
    # addition to the free offers. This is one scalar constraint on each Cartesian
    # column; both tangent derivatives and all Hessians at its endpoints stay free.
    def chords(P):
        return np.linalg.norm(P[:,None,:]-P[None,:,:],axis=2)
    difference=abs(chords(x[:,0])-chords(r))
    ia,ib=map(int,np.unravel_index(np.argmax(difference),difference.shape) if locked_pair is None else locked_pair)
    pin=modes.time_rows(1.)[ia,0]-modes.time_rows(1.)[ib,0]
    pv=cho_solve(fact,pin,check_finite=False);den=float(pin@pv)
    regimes=[(12.,False),(12000.,False)]
    if den>0. and difference[ia,ib]>0.:regimes.append((12000.,True))
    for penalty,locked in regimes:
        def inverse(Y):
            Z=cho_solve(fact,Y,check_finite=False)
            if locked:Z=Z-pv[:,None]*((pin@Z)/den)[None,:]
            return Z
        base=inverse(rhs) if locked else free
        co=base.copy();constraints=[];bds=[]
        for it in range(8):
            newer=[o.cut(co) for o in ops]
            for fc,bc,limit in cones:
                flat=co.ravel();conditions=list(fc.maxima(flat))
                ball=bc.maximum(flat)
                if ball is not None:conditions.append(ball)
                for j,value,der in conditions:
                    if value>limit[j]+1.e-8:
                        newer.append((-der.reshape(k,3),value-der@flat-limit[j]))
            if constraints and max(b-np.sum(row*co) for row,b in newer)<1.e-7:break
            for row,b in newer:
                if not any(np.linalg.norm(row-q)<1.e-10 and abs(b-v)<1.e-10 for q,v in zip(constraints,bds,strict=True)):
                    constraints.append(row);bds.append(b)
            M=np.array(constraints);HM=inverse(M.transpose(1,0,2).reshape(k,-1)).reshape(k,len(M),3).transpose(1,0,2)
            G=np.einsum('arc,brc->ab',M,HM)+np.eye(len(M))/penalty
            grad0=np.einsum('arc,rc->a',M,base)-bds
            fit=minimize(lambda v:(.5*v@G@v+grad0@v,G@v+grad0),np.zeros(len(M)),
                jac=True,method='L-BFGS-B',bounds=[(0.,None)]*len(M))
            if not np.isfinite(fit.x).all():break
            co=base+np.einsum('a,arc->rc',fit.x,HM)
        fields.append((co,dict(target='same-metric and both true finite material displacement components',penalty=penalty,
            terminal_chord_locked=locked,terminal_chord_labels=[ia,ib],actual_original_chord_change=float(difference[ia,ib]),
            actual_change_of_the_chord_vector_from_this_xyz_step=np.linalg.norm(pin@co),
            material_metric_curvature_and_ordered_ball_cuts=len(constraints),actual_slacks=[o.public(co) for o in ops])))
    return modes,fields,dict(parent_readings=actual,centres=centres,centre_labels_by_phase=regions,gauss_compatible_targets=gauss,
        initial_swing_registration=baseE,reference_height='all finite XYZ components remain free',degree=degree,width=modes.width)
