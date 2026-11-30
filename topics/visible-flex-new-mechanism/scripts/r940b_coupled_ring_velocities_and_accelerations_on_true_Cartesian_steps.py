"""Finite material-locked full-Cartesian proposals from complete ring transverse velocities and accelerations."""
import numpy as np
from scipy.optimize import linprog
from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import real_principal
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured,pack


from r940b_forced_transverse_Frenet_ring_fields import forced_from_fields,turn_nodes
from r940b_returned_vertical_spine_and_registered_equal_length_meridians import density
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import L


class Transport:
    """One physical displacement between each pair of adjacent labelled hoops."""
    def __init__(self,surf,bank,radius):
        self.edges=np.unique(np.r_[np.linspace(0.,L,27),4.25,4.397058823529411,4.403225806451613,4.72675,4.75])
        self.h=np.diff(self.edges)[:,None,None]
        self.radius=radius
        self.nodes=np.empty(2*len(self.edges)-1)
        self.nodes[::2]=self.edges;self.nodes[1::2]=(self.edges[:-1]+self.edges[1:])/2
        self.order=49;angles=turn_nodes(self.order)
        t,p=np.meshgrid(self.nodes,angles,indexing='ij');t=t.ravel();p=p.ravel()
        self.y=surf.six('tube',t,p).reshape(len(self.nodes),self.order,6,3)
        self.z=np.stack([field.six('tube',t,p).reshape(self.y.shape) for field in bank],axis=-1)
        data,diag=forced_from_fields(self.nodes,self.y,radius)
        self.sign=-1 if np.sum(data[-1][2])<=np.sum(data[1][2]) else 1
        valid=np.array([r['eligible'] for r in diag if r['sign']==self.sign])
        self.active=valid[:-2:2]&valid[1::2]&valid[2::2]
        self.scale=self.h*density(self.nodes[1::2])[:,None,None]

    @measured('actual_adjacent_position_jumps_and_forced_speed_acceleration_integrals')
    def residual(self,co,details=False):
        Y=self.y+self.z@co
        data,diag=forced_from_fields(self.nodes,Y,self.radius)
        valid=np.array([r['eligible'] for r in diag if r['sign']==self.sign])
        valid=valid[:-2:2]&valid[1::2]&valid[2::2]
        if np.any(self.active & ~valid):
            raise ArithmeticError('previously regular transverse branch lost its Frenet domain')
        # Both tests use exactly the same material angle at the ends and all
        # interior quadrature nodes. Recompute the forced branch from this trial.
        v,a,_=data[self.sign];v=v+Y[:,:,1];a=a+Y[:,:,3]
        jump=Y[2::2,:,0]-Y[:-2:2,:,0];h=self.h
        herm=h*(v[2::2]+v[:-2:2])/2+h*h*(a[:-2:2]-a[2::2])/12
        simp=h*(v[2::2]+4*v[1::2]+v[:-2:2])/6
        H=((jump-herm)/self.scale)[self.active];S=((jump-simp)/self.scale)[self.active]
        if not len(H):raise ArithmeticError('no eligible transverse ring pair on the parent')
        if not details:return np.r_[H.ravel(),S.ravel()]
        norm=np.linalg.norm(H,axis=-1);i,j=np.unravel_index(np.argmax(norm),norm.shape)
        ri=np.flatnonzero(self.active)[i]
        return dict(branch=self.sign,angular_order=self.order,eligible_intervals=int(np.sum(self.active)),
            initially_ineligible=np.flatnonzero(~self.active),Hermite_RMS=float(np.sqrt(np.mean(norm**2))),
            Simpson_RMS=float(np.sqrt(np.mean(np.sum(S*S,axis=-1)))),maximum_Hermite=float(norm[i,j]),
            maximum_Simpson=float(np.max(np.linalg.norm(S,axis=-1))),quadrature_disagreement=float(np.max(np.linalg.norm(H-S,axis=-1))),
            largest_interval=[float(self.edges[ri]),float(self.edges[ri+1])],angle=float(turn_nodes(self.order)[j]),
            true_displacement=jump[ri,j],forced_Hermite_displacement=herm[ri,j],forced_Simpson_displacement=simp[ri,j])

    def jacobian(self,co):
        unit=np.eye(len(co));step=2e-5
        r=self.residual(co);J=np.stack([(self.residual(co+step*u)-self.residual(co-step*u))/(2*step) for u in unit],axis=1)
        direction=np.sin(.32+np.arange(len(co)));direction/=np.linalg.norm(direction)
        signed=[]
        for h in (9e-5,4.5e-5,2.25e-5):
            fd=(self.residual(co+h*direction)-self.residual(co-h*direction))/(2*h)
            signed.append(float(np.max(abs(fd-J@direction))/max(1.,np.max(abs(fd)))))
        return r,J,signed


def cross(a,b):
    return np.cross(a,b)


class Data:
    def __init__(self,surface,bank,groups):
        arrays=[];cols=[];metric=[];labels=[];self.slices=[]
        n0=0
        for group in groups:
            start=n0
            for k,t,p,g in group:
                arrays.append(surface.six(k,t,p))
                cols.append(np.stack([field.six(k,t,p) for field in bank],axis=-1))
                metric.append(g);labels.extend(zip([k]*len(t),t,p,strict=True))
                n0+=len(t)
            self.slices.append(slice(start,n0))
        self.y=np.concatenate(arrays);self.z=np.concatenate(cols)
        self.g=np.concatenate(metric);self.labels=labels

    @measured('actual_all_material_Gram_and_principal_rows_of_affine_shape')
    def rows(self,c):
        y=self.y+self.z@c;_,kappa=real_principal(y)
        V=y[:,1:3]/np.sqrt(self.g)[:,:,None];h=V@V.swapaxes(1,2)
        eig=np.linalg.eigvalsh(h);strain=np.max(abs(eig-1),axis=1)
        rms2=np.sum(pack(h-np.eye(2))**2,axis=1)
        ans=[]
        for i in self.slices:
            j=i.start+int(np.argmax(strain[i]));w=i.start+int(np.argmax(np.max(abs(kappa[i]),axis=1)))
            ans.append(dict(eta=float(strain[j]),eta_site=self.labels[j],rms=float(np.sqrt(np.mean(rms2[i]))),
                max_principal=float(np.max(abs(kappa[w]))),curvature_site=self.labels[w],principal_pair=kappa[w],
                minimum_gaussian=float(np.min(np.prod(kappa[i],axis=1))),sites=i.stop-i.start))
        return ans


@measured('all_clamped_full_ring_Cartesian_value_first_second_responses')
def prepare(surface,bank,groups,radius):
    data=Data(surface,bank,groups)
    data.transport=Transport(surface,bank,radius)
    return data


def eigen_rows(data,co):
    Y=data.y+data.z@co;Z=data.z
    T,P=Y[:,1],Y[:,2];dT=Z[:,1].transpose(0,2,1);dP=Z[:,2].transpose(0,2,1)
    cross0=cross(T,P);area=np.linalg.norm(cross0,axis=-1)
    N=cross0/area[:,None];delta_cross=cross(dT,P[:,None])+cross(T[:,None],dP)
    dn=(delta_cross-N[:,None]*np.sum(N[:,None]*delta_cross,axis=-1)[...,None])/area[:,None,None]
    V=Y[:,1:3];h=V@V.swapaxes(1,2)
    dV=Z[:,1:3].transpose(0,3,1,2);raw=np.einsum('nix,najx->naij',V,dV)
    dh=raw+raw.swapaxes(2,3)
    W=np.linalg.inv(np.linalg.cholesky(h));H=Y[:,[3,4,4,5]].reshape(-1,2,2,3)
    dH=Z[:,[3,4,4,5]].reshape(-1,2,2,3,len(co))
    b=np.einsum('nx,nijx->nij',N,H)
    db=np.einsum('nax,nijx->naij',dn,H)+np.einsum('nx,nijxa->naij',N,dH)
    k,kk=np.linalg.eigh(W@b@W.swapaxes(1,2))
    e=W.swapaxes(1,2)@kk
    dk=np.einsum('niv,naij,njv->nva',e,db,e)-k[:,:,None]*np.einsum('niv,naij,njv->nva',e,dh,e)
    R=1/np.sqrt(data.g)
    val,U=np.linalg.eigh(R[:,:,None]*h*R[:,None,:]);tang=R[:,:,None]*U
    dv=np.einsum('niv,naij,njv->nva',tang,dh,tang)
    return val-1,dv,k,dk


@measured('signed_Frenet_cartesian_Gram_and_curvature_derivative_check')
def check(data,co):
    direction=np.cos(.61+np.arange(len(co)));direction/=np.linalg.norm(direction)
    y,J,k,K=eigen_rows(data,co)
    # At multiple eigenvalues a sorted individual eigenvalue need not be differentiable.
    # Report and remove just those two rows in this derivative diagnostic. The full
    # nonlinear tests retain every site and both eigenvalues.
    gm=np.abs(y[:,1]-y[:,0])>1e-4;cm=np.abs(k[:,1]-k[:,0])>1e-4
    out=[]
    for eps in (1e-5,3e-6,1e-6):
        def raw(v):
            Y=data.y+data.z@v;_,k=real_principal(Y)
            V=Y[:,1:3]/np.sqrt(data.g)[:,:,None]
            return np.linalg.eigvalsh(V@V.swapaxes(1,2))-1,k
        a,b=raw(co+eps*direction);aa,bb=raw(co-eps*direction)
        v=J@direction;w=K@direction
        out.append(dict(epsilon=eps,
            Gram_relative=float(np.max(np.abs((a[gm]-aa[gm])/(2*eps)-v[gm]))/max(1.,np.max(abs(v[gm])))),
            curvature_relative=float(np.max(np.abs((b[cm]-bb[cm])/(2*eps)-w[cm]))/max(1.,np.max(abs(w[cm])))),
            regular_Gram_sites=int(np.sum(gm)),regular_curvature_sites=int(np.sum(cm))))
    return out


@measured('joint_Frenet_Cartesian_steps_fixed_Gram_and_active_reach')
def offers(data,co,rho):
    eta,deta,k,dk=eigen_rows(data,co);n=len(co);proposals=[]
    i=np.argsort(-np.max(abs(eta),axis=1))[:500]
    j=np.argsort(-np.max(abs(k),axis=1))[:500]
    # Explicitly retain neighborhoods of every angular extremum in each of the radial grids.
    for group in data.slices:
        for loc in np.array_split(np.arange(group.start,group.stop),18):
            if len(loc):
                i=np.r_[i,loc[np.argsort(-np.max(abs(eta[loc]),axis=1))[:8]]]
                j=np.r_[j,loc[np.argsort(-np.max(abs(k[loc]),axis=1))[:8]]]
    i=np.unique(i);j=np.unique(j)
    ee=eta[i].ravel();aa=deta[i].reshape(-1,n)
    kk=(rho*k[j]).ravel();bb=(rho*dk[j]).reshape(-1,n)
    zmax=float(np.max(abs(ee)));kmax=float(np.max(abs(kk)))
    records=[]
    for name,goal,gain in (('fixed-material-with-reach',max(.20,zmax-.045),1.),
                            ('repair-curvature-with-Gram',min(zmax+.005,.5),4.),
                            ('full-field-balanced',max(.24,zmax-.025),2.)):
        # Minimize shared slack around the requested true material and curvature
        # budgets. A solution is a direction; neither an infeasible linearization
        # nor a zero slack value decides the actual geometry.
        A=np.concatenate((aa,-aa,gain*bb,-gain*bb))
        rhs=np.r_[goal-ee,goal+ee,gain*(.965-kk),gain*(.965+kk)]
        sol=linprog(np.r_[np.zeros(n),1.],A_ub=np.c_[A,-np.ones(len(rhs))],b_ub=rhs,
            bounds=[(-.38,.38)]*n+[(0.,None)],method='highs')
        records.append(dict(name=name,success=sol.success,message=sol.message,Gram_before=zmax,
                            curvature_before=kmax,active_Gram=len(i),active_curvature=len(j)))
        if sol.success:
            records[-1]['linear_slack']=float(sol.x[-1])
            proposals.append((name,sol.x[:-1]))
    # The weighted least-squares direction sees every eigenpair, including the
    # moderate part of the sleeve omitted from the peak cuts.
    ev=eta.ravel();W=np.sqrt(.08+abs(ev)**2)
    A=W[:,None]*deta.reshape(-1,n);rhs=W*ev
    kr=rho*k.ravel();act=abs(kr)>.91
    if np.any(act):
        A=np.vstack((A,3*rho*dk.reshape(-1,n)[act]))
        rhs=np.r_[rhs,3*(kr[act]-.91*np.sign(kr[act]))]
    rr,JJ,signed=data.transport.jacobian(co)
    records.append(dict(name='true_adjacent_displacements',signed_direction_error=signed,baseline=data.transport.residual(co,True)))
    if min(signed)>3e-4 or not np.all(np.isfinite(signed)):
        return proposals,records
    A=np.vstack((A,2.5*JJ));rhs=np.r_[rhs,2.5*rr]
    move=np.linalg.solve(JJ.T@JJ+.025*np.eye(n),-JJ.T@rr)
    move/=max(1.,np.max(abs(move))/.5)
    proposals.append(('actual-neighboring-rings-and-forced-speed-integral',move))
    delta=np.linalg.solve(A.T@A+.01*np.eye(n),-A.T@rhs)
    delta/=max(1.,np.max(abs(delta))/.55)
    proposals.append(('all-ring-physical-fit',delta))
    return proposals,records
