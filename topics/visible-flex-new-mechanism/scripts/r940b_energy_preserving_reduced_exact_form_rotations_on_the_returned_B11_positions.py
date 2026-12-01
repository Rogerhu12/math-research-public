"""One exact-position Galerkin space for the complete physical B11 trajectories.

The auxiliary evolution acts at every material time on the original positive-root
trajectory. Its isometry is for the specified, positive, defining cubature of
the round Dirichlet integral. The independent cubature is a separate observation.
"""
import numpy as np
from scipy.linalg import eigh
from r940b_two_noncommuting_rotation_fields_from_desingularized_green_material_loads import MomentProjection
from r940b_positive_time_frames_on_actual_nonaffine_keyframes_with_material_chords import step_info,sqrt_matrix,to_matrix
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured

CROSS=np.array([[[0,0,0],[0,0,-1],[0,1,0]],[[0,0,1],[0,0,0],[-1,0,0]],[[0,-1,0],[1,0,0],[0,0,0.]]])


def spectral_norm(X):
    return np.linalg.svd(X,compute_uv=False)[...,0]


class Rotor:
    def __init__(self,S):
        if not np.allclose(S,-S.T,rtol=0,atol=1.e-11):raise ArithmeticError('angular generator lost its skew symmetry')
        self.matrix=S.copy();self.s,self.V=eigh(1j*S)
        self.norm=float(np.max(abs(self.s)))

    def apply(self,t,c):
        if t==0.:return c.copy()
        a=-.5j*t*self.s
        v=self.V@(((1+a)/(1-a))*(self.V.conj().T@c))
        if np.max(abs(v.imag))>2.e-9*(1+np.max(abs(v.real))):raise ArithmeticError('a real Cayley arc lost its conjugate pairs')
        return v.real


class ExactPositions:
    @measured('B11_measured_whitened_exact_gradient_space_and_all_skew_angular_generators')
    def __init__(self,quadrature,nodes,frame):
        self.q=quadrature;self.nodes=nodes;self.P=to_matrix(frame)
        S=quadrature.U;weights=quadrature.w;self.segments=len(nodes)-1
        if not np.all(np.isfinite(weights)) or np.min(weights)<=0:
            raise ArithmeticError('defining gradient quadrature must have positive finite weights')
        rootw=np.sqrt(weights)[:,None,None]
        design=(rootw*S).reshape(-1,S.shape[2])
        _,s,V=np.linalg.svd(design,full_matrices=False)
        raw=np.column_stack((V[:min(18,len(s))].T,nodes[1:].transpose(1,0,2).reshape(S.shape[2],-1)))
        # Apply precisely the old squared singular-value cutoff directly to the weighted gradient design.
        # Only the search subspace is reduced. The donor always uses its full original position coefficients.
        initial_design=design@raw
        _,singular,V=np.linalg.svd(initial_design,full_matrices=False)
        threshold=max(1.e-6,1.e-5*singular[0])
        requested=int(np.count_nonzero(singular>threshold))
        attempts=[]
        for rank in range(requested,0,-1):
            lift=(raw@V[:rank].T)/singular[None,:rank]
            for k in range(3):
                G=(rootw*(S@lift)).reshape(-1,rank)
                error=float(np.max(abs(G.T@G-np.eye(rank))))
                attempts.append((rank,k,error))
                if np.isfinite(error) and error<=5.e-8:break
                if k<2:
                    _,R=np.linalg.qr(G,mode='reduced')
                    if not np.isfinite(R).all() or np.min(abs(np.diag(R)))<=np.finfo(float).eps:break
                    lift=np.linalg.solve(R.T,lift.T).T
            if np.isfinite(error) and error<=5.e-8:break
        else:raise ArithmeticError('weighted exact-gradient design has no verified orthonormal direction')
        self.lift=lift;self.g=S@lift;self.m=rank
        self.mean_error=error;self.phi=quadrature.B0@self.lift
        self.from0=G.T@(rootw*quadrature.T).reshape(-1,3)
        self.fromq=G.T@design
        residual=initial_design-G@(G.T@initial_design)
        self.gradient_factorization=dict(raw_singular_values=singular,cutoff=threshold,
            requested_rank=requested,retained_rank=rank,true_orthogonality_history=attempts,
            full_candidate_column_norms=np.linalg.norm(initial_design,axis=0),
            projected_residual_of_every_original_search_column=np.linalg.norm(residual,axis=0),
            spectral_norm_of_weighted_discarded_search_block=float(np.linalg.norm(residual,ord=2)),
            donor_body_position_coefficients_truncated=False)
        self.generator=[]
        for spin in quadrature.H[:,1:].T:
            A=np.einsum('n,nim,nik->mk',weights*spin,self.g,self.g,optimize=True)
            A=(A+A.T)/2
            self.generator.extend(np.kron(A,B) for B in CROSS)
        self.generator=np.array(self.generator)

    def state(self,t):
        z=self.clock(t)
        return self.geometric(z)

    def clock(self,t):
        j,u=step_info(len(self.nodes),t)
        return (j+u)/self.segments

    def geometric(self,z):
        j=min(self.segments-1,int(z*self.segments));u=z*self.segments-j
        q=(1-u)*self.nodes[j]+u*self.nodes[j+1];P=(1-u)*self.P[j]+u*self.P[j+1]
        S=sqrt_matrix(P);c=(self.from0+self.fromq@q)@S
        return q,S,c

    def matrix(self,x):
        M=np.tensordot(x,self.generator,axes=1);M=(M-M.T)/2
        return M

    def controls(self):
        q=self.q;m=self.m;nc=len(self.generator);J=[];rhs=[]
        for t in (.33,.67,1.):
            node,S,c=self.state(t)
            tangent=(q.T+q.U@node)@S
            L=np.linalg.inv(np.linalg.cholesky(q.T@q.T.swapaxes(1,2)))
            T=L@tangent
            dc=(self.generator@c.ravel()).reshape(nc,m,3)
            dt=np.einsum('nik,jkc->nicj',L@self.g,dc,optimize=True)
            I=np.einsum('nic,nhcj->nihj',T,dt,optimize=True)
            d=I+I.swapaxes(1,2)
            R=T@T.swapaxes(1,2)-np.eye(2)
            # Both signs of λ−1 and the actual mixed component take part.
            mass=np.sqrt(q.w*(.3+np.max(abs(np.linalg.eigvalsh(R)),axis=1)/max(.001,np.max(abs(R)))))
            aa=d[:,[0,0,1],[0,1,1]]*np.array([1,np.sqrt(2.),1.])[None,:,None]
            bb=R[:,[0,0,1],[0,1,1]]*np.array([1,np.sqrt(2.),1.])
            J.append((self.clock(t)*mass[:,None,None]*aa).reshape(-1,nc))
            rhs.append((-mass[:,None]*bb).ravel())
        J=np.vstack(J);rhs=np.concatenate(rhs);N=J.T@J;scale=max(float(np.trace(N)/nc),1.e-8)
        A=N+.004*scale*np.eye(nc)
        metric=np.linalg.solve(A,J.T@rhs)
        anchors,y=q.anchors(self.nodes[-1],self.P[-1])
        c=self.state(1.)[2];dc=(self.generator@c.ravel()).reshape(nc,m,3)
        drive=[]
        for ids,w,kind in anchors:
            old=w@y[ids];z0=w@q.X[ids];n=np.linalg.norm(old)
            if n<1.e-12:continue
            cov=np.einsum('m,jmc,c->j',w@self.phi[ids],dc,old/n,optimize=True)
            if n<np.linalg.norm(z0):cov=-cov
            d=np.linalg.solve(A,cov)
            if np.linalg.norm(d)>1.e-10:drive.append((d,dict(kind=kind,indices=ids,weights=w)))
        def unit(x):
            return x/max(float(spectral_norm(self.matrix(x))),1.e-12)
        metric=unit(metric)
        if not drive:raise ArithmeticError('no usable material endpoint moment')
        ans=[]
        for j,(g,detail) in enumerate(drive[:3]):
            g=unit(g)
            for sign in (1.,-1.):
                # The complete angular control is a real field, shared by every spatial point.
                x=unit(.6*metric+sign*g);z=unit(metric-.45*sign*g)
                A1=self.matrix(x);A2=self.matrix(z)
                ans.append((x,z,dict(anchor=detail,sign=sign,commutator=float(spectral_norm(A1@A2-A2@A1)),
                           derivative_of_sampled_metric=float(np.dot(J@x,-rhs)))))
        return ans

    @measured('B11_two_exact_form_Cayley_arcs_and_same_position_replay_on_both_true_cubatures')
    def replay(self,path,other,times):
        rows=[]
        for t in times:
            q,S,c=self.state(t);eff,_=path.effective(t);row=dict(t=t)
            for rule,name in ((self.q,'defining'),(other,'independent')):
                old=(rule.T+rule.U@q)@S;new=(rule.T+rule.U@eff)@S
                E=float(np.einsum('n,nic,nic->',rule.w,old,old))
                E1=float(np.einsum('n,nic,nic->',rule.w,new,new))
                r=path.scale(self.clock(t)) if hasattr(path,'scale') else 1.
                row[name]=dict(parent=E,unscaled_Cayley_energy=E1,finite_correction=r*r*E1,positive_physical_scale=r,
                               relative_change=(r*r*E1-E)/max(1.e-12,E))
                if name=='defining' and abs(E1-E)>2.e-7*(1+E):raise ArithmeticError('measured finite energy identity failed')
            rows.append(row)
        return rows


class Path:
    def __init__(self,model,a,b,gain):
        self.model=model;self.a=a;self.b=b;self.gain=gain

    def effective(self,t):
        q,S,c=self.model.state(t)
        if t==0. or self.gain==0.:return q,S
        z=self.model.clock(t)
        x=self.a.apply(self.gain*z,c.ravel())
        y=self.b.apply(self.gain*z*z,x)
        return q+self.model.lift@((y.reshape(c.shape)-c)@np.linalg.inv(S)),S

    def geometric(self,z):
        q,S,c=self.model.geometric(z)
        if z==0. or self.gain==0.:return q,S,np.zeros_like(c)
        y=self.b.apply(self.gain*z*z,self.a.apply(self.gain*z,c.ravel()))
        return q,S,(y.reshape(c.shape)-c)


class PlaneArc:
    """Rotate the complete three-Cartesian coefficient vector in one fixed 2-plane."""
    def __init__(self,e,h,angle):
        self.e=e;self.h=h;self.angle=float(angle);self.norm=abs(self.angle)

    def apply(self,s,c):
        if s==0. or self.angle==0.:return c.copy()
        w=s*self.angle;co=-2*np.sin(.5*w)**2;si=np.sin(w)
        u=self.e@c;v=self.h@c
        return c+(co*u-si*v)*self.e+(si*u+co*v)*self.h


@measured('B11_exact_finite_signed_moment_range_and_plane_rotation_with_actual_locked_curvature_and_contact_jets')
def anchor_arcs(m,atlas,locked,D):
    q=m.q;node,S,current=m.state(1.);points,world=q.anchors(node,m.P[-1])
    lookup={int(v):j for j,v in enumerate(atlas.ids)}
    rows=[];locks=[]
    for idx,components in locked:
        j=lookup[int(idx)]
        for k in components:
            rows.append(np.asarray(atlas.B[k][j:j+1]@m.lift).ravel())
        locks.append(dict(material=(str(atlas.g.names[idx]),*map(float,atlas.g.material[idx])),components=components))
    R=np.array(rows).reshape(-1,m.m);scale=np.linalg.norm(R,axis=1)
    live=scale>1.e-14
    if np.any(live):
        T=R[live]/scale[live,None];_,d,V=np.linalg.svd(T,full_matrices=True)
        rank=int(np.sum(d>1.e-10*max(1.,d[0])));Z=V[rank:].T
    else:Z=np.eye(m.m)
    if Z.shape[1]<2:return []
    Zc=Z@(Z.T@current);size=float(np.linalg.norm(Zc))
    if size<1.e-14:return []
    e=Zc.ravel()/size;ans=[]
    for ids,w,kind in points[:4]:
        w=w/np.sum(abs(w));old=w@(world[ids]-world[ids[0]]);x=w@(q.X[ids]-q.X[ids[0]])
        cov=Z@(Z.T@(w@(m.phi[ids]-m.phi[ids[0]])));amp=float(np.linalg.norm(cov));r=amp*size
        if r<1.e-12:continue
        offset=old-cov@Zc
        if np.linalg.norm(offset)>1.e-12:u=offset/np.linalg.norm(offset)
        elif np.linalg.norm(old)>1.e-12:u=old/np.linalg.norm(old)
        else:u=np.eye(3)[0]
        target=(cov[:,None]*u/amp).ravel();dot=float(np.clip(e@target,-1.,1.))
        h=target-dot*e;hz=float(np.linalg.norm(h))
        if hz<1.e-10:
            if dot>=0:continue
            trial=np.eye(3)[int(np.argmin(abs(u)))];v=trial-u*(trial@u);h=(cov[:,None]*v/amp).ravel()
            h-=e*(h@e);hz=float(np.linalg.norm(h))
            if hz<1.e-12:continue
        h/=hz
        T=.3*D+np.linalg.norm(x);projection=float(u@offset)
        angle=max(0.,np.arccos(dot)-np.arccos(np.clip((T-projection)/r,-1.,1.)))
        if angle<1.e-6:continue
        R1=PlaneArc(e,h,angle);R2=PlaneArc(e,h,0.);end=R1.apply(1.,current.ravel()).reshape(current.shape)
        signed=old+cov@(end-current)
        expected=projection+r*np.cos(np.arccos(dot)-angle)
        if abs(float(u@signed)-expected)>1.e-8*(1.+r):raise ArithmeticError('explicit endpoint material rotation lost its target')
        # Measure against the actual unnormalized old six-jet rows, including discarded weak singular directions.
        leakage=max(np.max(abs(R@e.reshape(m.m,3)),initial=0.),np.max(abs(R@h.reshape(m.m,3)),initial=0.))
        if leakage>2.e-6:continue
        ans.append((R1,R2,dict(type='signed material moment in the free three-coordinate energy sphere',
            anchor_kind=kind,source_ids=ids,source_weights=w,locked=locks,dimension=Z.shape[1],
            absolute_raw_jet_leakage=float(leakage),initial_moment=x,unchanged_moment=offset,free_radius=r,
            sharp_norm_upper_for_this_single_witness=float(np.linalg.norm(offset)+r),
            candidate_signed_vector=signed,target_uses_sampled_initial_diameter=float(T),turn=angle,
            sampled_endpoint_witness_lower=float(max(0,np.linalg.norm(signed)-np.linalg.norm(x))))))
    return ans
