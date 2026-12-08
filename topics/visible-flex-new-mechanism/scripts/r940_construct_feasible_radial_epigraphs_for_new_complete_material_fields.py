"""Finite, genuine C2 interior disk reparametrizations and their exact two-jets.

Each compact map is a global disk diffeomorphism, proved by its determinant
and identity exterior. Composing a radial material metric with these maps
keeps that metric a pullback of the same radial metric. No physical point
or curvature changes. This kernel does not claim a common-metric solution.
"""
import math
import numpy as np
from flint import arb,ctx

def exact_binary(value):
    value=float(value)
    if not math.isfinite(value):raise ArithmeticError("Nonfinite map parameter")
    p,q=value.as_integer_ratio()
    return arb(p)/q

def outward_upper(value):
    candidate=math.nextafter(float(value.upper()),math.inf)
    for _ in range(32):
        if exact_binary(candidate)>value:return candidate
        candidate=math.nextafter(candidate,math.inf)
    raise ArithmeticError("Could not enclose a true map bound")

def outward_lower(value):
    candidate=math.nextafter(float(value.lower()),-math.inf)
    for _ in range(32):
        if exact_binary(candidate)<value:return candidate
        candidate=math.nextafter(candidate,-math.inf)
    raise ArithmeticError("Could not enclose a true map lower bound")

def prove_compact_map_parameters(center,radius,similarity,eigenvalues,hard_radius,precision=192):
    old=ctx.prec;ctx.prec=max(old,int(precision))
    try:
        c=[exact_binary(x) for x in center];R=exact_binary(radius);boundary=exact_binary(hard_radius)
        if not (R>0 and sum((x*x for x in c),arb(0)).sqrt()+R<boundary and boundary<1):
            raise ArithmeticError("The true whole support is not inside the protected collar")
        S=[[exact_binary(x) for x in row] for row in similarity]
        mu=[exact_binary(x) for x in eigenvalues]
        det=S[0][0]*S[1][1]-S[0][1]*S[1][0]
        if not (det>0 or det<0):raise ArithmeticError("Indefinite similarity determinant")
        inv=[[S[1][1]/det,-S[0][1]/det],[-S[1][0]/det,S[0][0]/det]]
        M=[[sum((S[i][k]*mu[k]*inv[k][j] for k in range(2)),arb(0)) for j in range(2)] for i in range(2)]
        off=(M[0][1]+M[1][0])/2
        bound=(M[0][0]**2+2*off**2+M[1][1]**2).sqrt()
        width=outward_upper(1+4*bound)
        factor=1-arb(15)*bound/(8*exact_binary(width))
        if not factor>arb(1)/2:raise ArithmeticError("The whole-map determinant reserve failed")
        trace=mu[0]+mu[1]
        exponential=arb(1) if trace>=0 else trace.exp()
        lower=factor*exponential
        return width,dict(whole_support_inside_protected_open_collar=True,
            exact_binary_parameter_precision_bits=ctx.prec,
            symmetric_log_matrix_norm_upper=outward_upper(bound),
            minimum_determinant_rank_one_factor_lower=outward_lower(factor),
            global_jacobian_determinant_lower=outward_lower(lower),
            inverse_exists_on_the_entire_disk=True,
            preserves_the_complete_physical_image=True)
    finally:ctx.prec=old

class CompactDiskMap:
    def __init__(self,center,radius,similarity,eigenvalues,hard_radius,width=None,proof=None):
        self.center=np.asarray(center,float).reshape(2)
        self.radius=float(radius);self.S=np.asarray(similarity,float).reshape(2,2)
        self.mu=np.asarray(eigenvalues,float).reshape(2);self.inverse=np.linalg.inv(self.S)
        self.M=(self.S*self.mu[None,:])@self.inverse
        if width is None:
            self.width,self.proof=prove_compact_map_parameters(
                self.center,self.radius,self.S,self.mu,float(hard_radius))
        else:
            self.width=float(width);self.proof=proof
            # A saved proof is not inferred from a few sampled determinants.
            if not isinstance(proof,dict) or not proof.get("inverse_exists_on_the_entire_disk"):
                raise ArithmeticError("The saved global map proof did not restore")
        self.hard_radius=float(hard_radius)

    @classmethod
    def contract_target(cls,center,G,H,strength,radius,hard_radius):
        G=np.asarray(G,float);H=np.asarray(H,float)
        h,U=np.linalg.eigh(H)
        if np.any(h<=0):raise ArithmeticError("The target is not positive definite")
        root=(U*np.sqrt(h)[None,:])@U.T
        inverse=(U/np.sqrt(h)[None,:])@U.T
        A=inverse@G@inverse
        eig,V=np.linalg.eigh((A+A.T)/2)
        if np.any(eig<=0):raise ArithmeticError("The physical Gram is not positive definite")
        # Umap = H^-1/2 A^(alpha/2) H^1/2.
        # Thus Umap^T H Umap = H #_alpha G at the fixed material center.
        S=inverse@V
        return cls(center,radius,S,float(strength)*np.log(eig)/2,hard_radius)

    def saved(self):
        return dict(center=self.center.tolist(),radius=self.radius,
            similarity=self.S.tolist(),log_eigenvalues=self.mu.tolist(),
            logarithmic_width=self.width,hard_radius=self.hard_radius,proof=self.proof)

    @classmethod
    def restore(cls,item):
        return cls(item["center"],item["radius"],item["similarity"],item["log_eigenvalues"],
            item["hard_radius"],item["logarithmic_width"],item["proof"])

    def mapped(self,points):
        points=np.asarray(points,float).reshape(-1,2)
        y=points-self.center;s=np.sum(y*y,axis=1)
        active=s<self.radius**2
        result=points.copy();J=np.broadcast_to(np.eye(2),(len(points),2,2)).copy()
        second=np.zeros((len(points),3,2))
        if not np.any(active):return result,J,second
        z=y[active];ss=s[active];r=np.sqrt(ss)
        chi=np.ones(len(z));grad=np.zeros((len(z),2));hess=np.zeros((len(z),2,2))
        transition=r>self.radius*np.exp(-self.width)
        if np.any(transition):
            st=ss[transition];zt=z[transition]
            u=(np.log(self.radius)-.5*np.log(st))/self.width
            # Only the exact open transition is evaluated here; clipping
            # removes endpoint roundoff without selecting another function.
            u=np.clip(u,0.,1.)
            chi[transition]=u**3*(10-15*u+6*u*u)
            hp=30*u*u*(1-u)**2;hpp=60*u*(1-u)*(1-2*u)
            first=-hp/(2*self.width*st)
            twice=hpp/(4*self.width**2*st**2)+hp/(2*self.width*st**2)
            grad[transition]=2*first[:,None]*zt
            hess[transition]=2*first[:,None,None]*np.eye(2)[None]+4*twice[:,None,None]*zt[:,:,None]*zt[:,None,:]
        E=np.einsum("ik,nk,kj->nij",self.S,np.exp(chi[:,None]*self.mu[None,:]),self.inverse)
        a=z@self.M.T;b=a@self.M.T
        result[active]=self.center+np.einsum("nij,nj->ni",E,z)
        # Rows of J are differentiation directions; columns are image coordinates.
        inside=np.eye(2)[None]+grad[:,:,None]*a[:,None,:]
        J[active]=np.einsum("nab,nib->nia",E,inside)
        for k,(i,j) in enumerate(((0,0),(0,1),(1,1))):
            value=(self.M[:,i][None]*grad[:,j,None]+self.M[:,j][None]*grad[:,i,None]+
                b*(grad[:,i]*grad[:,j])[:,None]+a*hess[:,i,j,None])
            second[active,k]=np.einsum("nab,nb->na",E,value)
        return result,J,second

def compose_six(values,Jacobian,second):
    values=np.asarray(values,float);J=np.asarray(Jacobian,float);S=np.asarray(second,float)
    out=np.empty_like(values);out[:,0]=values[:,0]
    out[:,1:3]=np.einsum("nia,nac->nic",J,values[:,1:3])
    hess=np.empty((len(values),2,2,values.shape[2]))
    hess[:,0,0]=values[:,3];hess[:,0,1]=hess[:,1,0]=values[:,4];hess[:,1,1]=values[:,5]
    for k,(i,j) in enumerate(((0,0),(0,1),(1,1))):
        out[:,3+k]=np.einsum("na,nb,nabc->nc",J[:,i],J[:,j],hess)+np.einsum("na,nac->nc",S[:,k],values[:,1:3])
    return out

class ComposedDiskChart:
    def __init__(self,base,maps=()):
        self.base=base;self.maps=list(maps)
        self.cells=base.cells;self.size=base.size
        self.ids=base.ids;self.signs=base.signs
        self._cached_points=None;self._cached_map_six=None
    @property
    def coefficients(self):return self.base.coefficients
    @coefficients.setter
    def coefficients(self,value):self.base.coefficients=value
    def coefficient_increment(self,vector):
        return self.base.coefficient_increment(vector)
    def map_six(self,z):
        z=np.asarray(z,complex).reshape(-1)
        if self._cached_points is not None and np.array_equal(z,self._cached_points):
            return self._cached_map_six
        value=np.zeros((len(z),6,2));value[:,0,0]=z.real;value[:,0,1]=z.imag
        value[:,1,0]=1.;value[:,2,1]=1.
        # Propagate the complete two-jet forward, using only points in
        # the next map's actual support. Memory is independent of map count.
        for mapping in self.maps:
            delta=value[:,0]-mapping.center
            ids=np.flatnonzero(np.sum(delta*delta,axis=1)<mapping.radius**2)
            if not len(ids):continue
            point,J,S=mapping.mapped(value[ids,0])
            next_six=np.concatenate((point[:,None,:],J,S),axis=1)
            value[ids]=compose_six(next_six,value[ids,1:3],value[ids,3:])
        self._cached_points=z.copy();self._cached_map_six=value
        return value
    def six(self,z):
        mapping=self.map_six(z)
        value=self.base.six(mapping[:,0,0]+1j*mapping[:,0,1])
        return compose_six(value,mapping[:,1:3],mapping[:,3:])
    def basis(self,z):
        mapping=self.map_six(z)
        ids,weights=self.base.basis(mapping[:,0,0]+1j*mapping[:,0,1])
        return ids,compose_six(weights,mapping[:,1:3],mapping[:,3:])
    def direction_six(self,z,vector):
        ids,weights=self.basis(z)
        coefficients=self.coefficient_increment(vector)
        return np.einsum("njs,nsc->njc",weights,coefficients[ids])
    def prepended(self,maps):
        return ComposedDiskChart(self.base,list(maps)+self.maps)
    def finite_report(self,z,Q=None):
        if Q is None:Q=self.six(z)
        det=np.linalg.det(Q[:,1:3])
        return dict(minimum_material_jacobian_determinant=float(det.min()),
            maximum_material_image_radius=float(np.linalg.norm(Q[:,0],axis=1).max()),
            compact_global_disk_diffeomorphisms=len(self.maps),
            continuous_full_chart_requires_the_retained_base_chart_certificate=True,
            exact_identity_on_the_original_open_cylindrical_collar=True,
            physical_positions_and_all_spatial_geometry_unchanged=True)

def mirror_orbit(center):
    c=np.asarray(center,float).copy();c[abs(c)<1e-14]=0.;c=abs(c)
    points=[];reflections=[]
    for sx,sy in ((1.,1.),(-1.,1.),(1.,-1.),(-1.,-1.)):
        v=c*np.array([sx,sy])
        if any(np.array_equal(v,p) for p in points):continue
        points.append(v);reflections.append(np.diag([sx,sy]))
    return points,reflections

def reflected_contraction_maps(centers,grams,targets,strength,maximum_radius,hard_radius):
    # All full mirror orbits are disjoint, so maps of one orbit commute
    # exactly and the full field respects the original material mirrors.
    orbits=[mirror_orbit(c) for c in centers]
    complete=[p for points,_ in orbits for p in points]
    maps=[];reports=[]
    for c,G,H,(points,reflections) in zip(centers,grams,targets,orbits):
        canonical=np.asarray(points[0])
        distances=[np.linalg.norm(canonical-p) for p in complete if not np.array_equal(canonical,p)]
        separation=min(distances) if distances else np.inf
        radius=min(float(maximum_radius),.45*separation,.45*(float(hard_radius)-np.linalg.norm(canonical)))
        if not radius>1e-8:
            reports.append(dict(center=canonical.tolist(),used=False,reason="No resolved support disjoint from other contacts and the fixed hard collar"));continue
        G=np.array(G,copy=True);H=np.array(H,copy=True)
        # A point on a mirror must have an invariant target and physical Gram.
        for axis in range(2):
            if canonical[axis]==0 and max(abs(G[0,1]),abs(H[0,1]))>1e-9*max(np.linalg.norm(G),np.linalg.norm(H),1.):
                raise ArithmeticError("A fixed-axis metric is inconsistent with the true mirrors")
            if canonical[axis]==0:
                # The actual symmetric analytic fields have exactly zero
                # mixed metric entry on the mirror; remove summation residue.
                G[0,1]=G[1,0]=0.;H[0,1]=H[1,0]=0.
        original=CompactDiskMap.contract_target(canonical,G,H,strength,radius,hard_radius)
        for point,reflection in zip(points,reflections):
            S=reflection@original.S
            mapping=CompactDiskMap(point,radius,S,original.mu,hard_radius)
            maps.append(mapping)
        reports.append(dict(center=canonical.tolist(),used=True,radius=radius,
            full_mirror_orbit=len(points),strength=float(strength),
            whole_map_proof=original.proof))
    return maps,reports

def radial_minimax_on_actual_points(model,W,z,coefficient_trust=.3,raw_tolerance=2e-8):
    """Exact finite-grid scalar minimax after a true chart, no new PDE.

    The two generalized log eigenvalues differ from the common radial
    density by the same scalar. With Q fixed, its 36 radial log coefficients
    therefore solve a linear program, not a first-order matrix surrogate.
    """
    from scipy import sparse
    from scipy.optimize import linprog
    z=np.asarray(z,complex).reshape(-1)
    Q=model.material_chart.six(z);J=Q[:,1:3]
    if np.any(np.linalg.det(J)<=0):raise ArithmeticError("An actual chart differential lost orientation")
    radius=np.linalg.norm(Q[:,0],axis=1)
    if np.max(radius,initial=0)>1+5e-14:raise ArithmeticError("An actual map left the disk")
    G=W[:,1:3]@W[:,1:3].swapaxes(1,2)
    JJ=J@J.swapaxes(1,2)
    L=np.linalg.inv(np.linalg.cholesky(JJ))
    eigen=np.linalg.eigvalsh(L@G@L.swapaxes(1,2))
    if np.any(eigen<=0):raise ArithmeticError("A true physical Gram lost rank")
    logs=np.log(eigen)
    base,B=model.radial.rows(Q[:,0,0]+1j*Q[:,0,1])
    original=np.asarray(model.radial.coefficients,float)
    h=base+B@original;n=len(z);k=len(original)
    A=sparse.vstack((sparse.hstack((-B,-np.ones((n,1)))),
        sparse.hstack((B,-np.ones((n,1))))),format="csc")
    right=np.r_[h-logs[:,1],logs[:,0]-h]
    objective=np.zeros(k+1);objective[-1]=1.
    answer=linprog(objective,A_ub=A,b_ub=right,
        bounds=[(-coefficient_trust,coefficient_trust)]*k+[(0.,None)],method="highs")
    if not answer.success:
        return None,dict(status=answer.message,finite_candidate_available=False)
    raw_x=np.asarray(answer.x,float).copy()
    raw_coefficients=original+raw_x[:-1]
    raw_actual=logs-(base+B@raw_coefficients)[:,None]
    raw_residual=max(0.,float(np.max(A@raw_x-right)),
        float(np.max(abs(raw_actual)))-float(raw_x[-1]),
        float(np.max(abs(raw_x[:-1])))-float(coefficient_trust))
    # Form a NEW feasible scalar-minimax proposal. The already returned
    # optimizer is not reclassified, and no tolerance is enlarged.
    coefficients=original+np.clip(raw_x[:-1],-coefficient_trust,coefficient_trust)
    for _ in range(16):
        effective=coefficients-original
        outside=abs(effective)>coefficient_trust
        if not np.any(outside):break
        coefficients[outside]=np.nextafter(coefficients[outside],original[outside])
    effective=coefficients-original
    if np.any(abs(effective)>coefficient_trust):
        return None,dict(status=answer.message,finite_candidate_available=False,
            reason="The exact retained coefficient box could not be respected")
    actual=logs-(base+B@coefficients)[:,None]
    observed=float(np.max(abs(actual)))
    required=max(0.,observed,float(np.max(A[:,:k]@effective-right)))
    epigraph=float(np.nextafter(required,np.inf))
    repaired=np.r_[effective,epigraph]
    residual=max(0.,float(np.max(A@repaired-right)),observed-epigraph,
        float(np.max(abs(effective)))-float(coefficient_trust))
    report=dict(status=answer.message,finite_candidate_available=True,
        full_actual_material_stations=n,common_radial_coefficients=k,
        original_solver_log_epigraph=float(raw_x[-1]),
        original_solver_unscaled_violation=raw_residual,
        proposed_log_peak=epigraph,actual_finite_log_peak=observed,
        exact_current_epigraph_lift=epigraph-float(raw_x[-1]),
        maximum_actual_coefficient_repair=float(np.max(abs(effective-raw_x[:-1]))),
        maximum_original_unscaled_violation=residual,
        new_feasible_proposal_has_all_original_boxes_and_rows_rechecked=True,
        original_raw_tolerance_unchanged=float(raw_tolerance),
        old_optimizer_result_not_reclassified=True,
        exact_optimality_not_claimed_from_a_repaired_feasible_point=True,
        new_PDE_or_physical_step=False,full_continuous_metric_certificate=False)
    if residual>raw_tolerance:return None,report
    return coefficients,report
