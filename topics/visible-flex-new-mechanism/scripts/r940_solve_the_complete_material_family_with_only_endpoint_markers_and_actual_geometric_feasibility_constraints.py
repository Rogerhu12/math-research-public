"""True geometric inequalities and a whole-family Eulerian/Lagrangian model.

All raw geometric rows, including currently satisfied rows, have derivatives.
Only endpoint marker positions are constrained. Interior material trajectories
are free; the geometry-preserving map is a feasible seed, not a prescribed
solution or a constant-metric claim.
"""
from pathlib import Path
import json,math,sys,time
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator,lsmr
from ambient_basis import WholeAmbientBasis,ExactMarkerSpace,temporal_matrix
from geometry_jacobian import CompleteGeometryResidual
from metric_jacobian import CommonMetricResidual,symmetric_coordinates,symmetric_load
from physical import setup_form,diameter


def named(root,name):
    p=list(Path(root).rglob(name))
    if len(p)!=1:raise ValueError((name,len(p)))
    return p[0]


def save(path,data):
    Path(path).write_text(json.dumps(data,indent=2)+"\n")


class FirstMaterialBasis:
    """Only values and the two true material first derivatives; no fake 2-jet."""
    def __init__(self,points,tangent,centers,support,origin,linear_scale,background):
        self.X=np.asarray(points,float);self.U=np.asarray(tangent,float)
        self.n=len(self.X);self.centers=np.asarray(centers,float)
        self.size=len(self.centers)+5;self.shape=(self.size,3)
        self.origin=np.asarray(origin);self.linear_scale=float(linear_scale)
        lists=cKDTree(self.centers).query_ball_point(self.X,float(support))
        lens=np.asarray([len(a) for a in lists])
        rows=np.repeat(np.arange(self.n),lens)
        cols=np.concatenate(lists).astype(int) if len(rows) else np.zeros(0,int)
        diff=self.X[rows]-self.centers[cols];rad=float(support)
        q=np.sum(diff*diff,axis=1)/(rad*rad);good=q<1
        rows=rows[good];cols=cols[good];diff=diff[good];q=q[good]
        t=1-q;f=np.exp(-1/t);grad=(-2*f/(t*t*rad*rad))[:,None]*diff
        rows=np.r_[rows,np.arange(self.n)]
        cols=np.r_[cols,np.full(self.n,len(self.centers))]
        f=np.r_[f,np.full(self.n,float(background))]
        grad=np.vstack([grad,np.zeros((self.n,3))])
        denominator=np.bincount(rows,weights=f,minlength=self.n)
        dg=np.zeros((self.n,3));np.add.at(dg,rows,grad)
        den=denominator[rows];gden=dg[rows]
        psi=f/den;dpsi=grad/den[:,None]-f[:,None]*gden/den[:,None]**2
        ar=np.repeat(np.arange(self.n),4);ac=np.tile(np.arange(4),self.n)
        values=[psi]+[np.sum(dpsi*self.U[rows,j],axis=1) for j in range(2)]
        self.matrices=[]
        for j,value in enumerate(values):
            affine=np.zeros((self.n,4))
            if j==0:affine[:,0]=1;affine[:,1:]=(self.X-self.origin)/self.linear_scale
            else:affine[:,1:]=self.U[:,j-1]/self.linear_scale
            self.matrices.append(csr_matrix((np.r_[value,affine.ravel()],
                (np.r_[rows,ar],np.r_[cols+4,ac])),shape=(self.n,self.size)))
        self.partition_error=[float(np.max(abs(M[:,4:].sum(1).A.ravel()-(j==0))))
                              for j,M in enumerate(self.matrices)]

    def subset(self,ids):
        ans=object.__new__(FirstMaterialBasis)
        ans.X=self.X[ids];ans.U=self.U[ids];ans.n=len(ids)
        ans.size=self.size;ans.shape=self.shape;ans.centers=self.centers
        ans.origin=self.origin;ans.linear_scale=self.linear_scale
        ans.matrices=[M[ids] for M in self.matrices];ans.partition_error=self.partition_error
        return ans

    def eval(self,C):
        return np.stack([M@C for M in self.matrices],axis=1)

    def transpose(self,L):
        return sum(M.T@L[:,j] for j,M in enumerate(self.matrices))


class RawGeometryInequalities(CompleteGeometryResidual):
    """h <= 0, with all fixed-branch rows differentiated even when negative."""
    def __init__(self,W,*,radius,diameter_limit=None,neighbors=3,rank_floor=.04):
        super().__init__(W,np.ones(len(W)),np.zeros((0,3)),np.zeros((0,3)),
           radius=radius,diameter_limit=None,outward_sign=1,
           weights=dict(focal=0,pencil=0,rank=0,ordinary=0,opposite=0,diameter=0))
        self.blocks=[];self.parts=[];self.tags=[];n=self.n;R=self.R
        def form(V,aG,aH,raw,derivative,tag):
            self.blocks.append(dict(kind="form",V=V,aG=np.asarray(aG),aH=np.asarray(aH),
                                    jac=np.broadcast_to(derivative,(n,)).copy(),size=n))
            self.parts.append(np.asarray(raw,float));self.tags.append(tag)
        for j in (0,1):
            kval=self.k[:,j]
            form(self.V[:,:,j],-kval,1.,R*abs(kval)-1,R*np.sign(kval),("focal",j))
        for sign in (-1,1):
            ev,V=np.linalg.eigh(self.G+sign*R*self.II)
            form(V[:,:,0],1.,sign*R,-ev[:,0],-1.,("pencil",sign))
        ev,V=np.linalg.eigh(self.G)
        form(V[:,:,0],1.,0.,rank_floor-ev[:,0],-1.,("rank",float(rank_floor)))
        def pair(i,j,ni,nj,raw,K,tag,scale=1.):
            i=np.asarray(i,int);j=np.asarray(j,int)
            self.blocks.append(dict(kind="pair",i=i,j=j,ni=float(ni),nj=float(nj),
                jac=np.full(len(i),float(scale)),K=np.asarray(K),size=len(i)))
            self.parts.append(float(scale)*np.asarray(raw));self.tags.append(tag)
        count=min(int(neighbors)+1,len(self.pos))
        ids=np.repeat(np.arange(len(self.pos)),count)
        tree=cKDTree(self.pos)
        self.raw_ball_peaks={}
        for sign in (-1,1):
            centers=self.pos+sign*R*self.nor
            distance,other=tree.query(centers,k=count)
            other=np.asarray(other).reshape(-1);keep=other!=ids
            i=ids[keep];j=other[keep]
            delta=centers[i]-self.pos[j]
            raw=(R*R-np.sum(delta*delta,axis=1))/(2*R)
            self.raw_ball_peaks["ordinary_"+str(sign)]=float(raw.max(initial=-np.inf))
            pair(i,j,sign*R,0.,raw,-delta/R,("ordinary",sign),1/R)
        for sign in (-1,1):
            centers=self.pos+sign*R*self.nor;targets=self.pos-sign*R*self.nor
            distance,other=cKDTree(targets).query(centers,k=count)
            other=np.asarray(other).reshape(-1);keep=other!=ids
            i=ids[keep];j=other[keep];delta=centers[i]-targets[j]
            raw=(4*R*R-np.sum(delta*delta,axis=1))/(4*R)
            self.raw_ball_peaks["opposite_"+str(sign)]=float(raw.max(initial=-np.inf))
            pair(i,j,sign*R,-sign*R,raw,-delta/(2*R),("opposite",sign),1/R)
        if diameter_limit is not None:
            limit=float(diameter_limit)
            for label,points,extra,normal in (
                ("point_D",self.pos,0.,0.),
                ("inside_ball_D",self.pos-R*self.nor,2*R,-R)):
                i,j,d,delta,_=diameter(points,extra,limit)
                # All current hull-point farthest partners are retained.
                # Nonlinear trials reconstruct the entire discrete diameter.
                self.records[label]=float(d.max()+extra)
                pair(i,j,normal,normal,d+extra-limit,
                     delta/np.maximum(d[:,None],1e-14),("diameter",extra,limit),1/limit)
        self._residual=np.concatenate(self.parts)
        self.offset=np.r_[0,np.cumsum([b["size"] for b in self.blocks])]
        self.records.update(self.raw_ball_peaks)
        self.records["maximum_raw_dimensionless_violation"]=float(max(0,self._residual.max()))

    def frozen_values(self,W):
        X=np.asarray(W).reshape(-1,6,3)*self.scale[:,:,None]
        cross=np.cross(X[:,1],X[:,2]);N=cross/np.linalg.norm(cross,axis=1)[:,None]
        G,II=setup_form(X,N);P=X[:,0];out=[]
        for block,tag in zip(self.blocks,self.tags):
            if block["kind"]=="form":
                V=block["V"]
                g=np.einsum("ni,nij,nj->n",V,G,V)
                h=np.einsum("ni,nij,nj->n",V,II,V)
                if tag[0]=="focal":
                    out.append(self.R*abs(h/g)-1)
                elif tag[0]=="pencil":out.append(-(g+tag[1]*self.R*h))
                else:out.append(tag[1]-g)
            else:
                i=block["i"];j=block["j"]
                d=P[i]+block["ni"]*N[i]-P[j]-block["nj"]*N[j]
                if tag[0]=="ordinary":raw=(self.R**2-np.sum(d*d,axis=1))/(2*self.R)
                elif tag[0]=="opposite":raw=(4*self.R**2-np.sum(d*d,axis=1))/(4*self.R)
                else:raw=np.linalg.norm(d,axis=1)+tag[1]-tag[2]
                out.append(block["jac"]*raw)
        return np.concatenate(out)

    def diagnostics(self):
        return dict(**self.records,raw_rows=len(self._residual),
          scope="True finite geometry and non-self near-contact constraints; not a continuous reach certificate.")


class QuarticCommonMetric:
    def __init__(self,W,weight=1.,alpha=.2):
        self.base=CommonMetricResidual(W)
        self.scale=math.sqrt(float(weight));self.fourth=math.sqrt(float(alpha)/2)
        a=self.base.residual()
        b=self.fourth*self.base.sqrt_weight[...,None]*symmetric_coordinates(self.base.B@self.base.B)
        self.shape=a.shape;self.n=a.size
        self.r=self.scale*np.r_[a.ravel(),b.ravel()]
    def jvp(self,dW):
        a=self.base.jvp(dW);A=symmetric_load(a);B=self.base.B
        b=self.fourth*symmetric_coordinates(B@A+A@B)
        return self.scale*np.r_[a.ravel(),b.ravel()]
    def vjp(self,load):
        v=np.asarray(load).ravel()*self.scale
        a=v[:self.n].reshape(self.shape);b=symmetric_load(v[self.n:].reshape(self.shape));B=self.base.B
        return self.base.vjp(a+self.fourth*symmetric_coordinates(B@b+b@B))


class WholeEndpointFamily:
    def __init__(self,data,cfg):
        self.cfg=cfg
        self.W0=np.asarray(data["reference_six"]);self.N=len(self.W0)
        self.times=np.asarray(data["material_times"])
        self.Y=np.asarray(data["material_points"])
        self.U=np.asarray(data["material_first"])
        if self.Y.shape!=(len(self.times),self.N,3) or self.U.shape!=(len(self.times),self.N,2,3):
            raise ValueError("Actual material map dimensions differ")
        self.centers=np.asarray(data["basis_centers"])
        self.support=float(data["basis_support"]);self.origin=np.asarray(data["basis_origin"])
        self.linear_scale=float(data["basis_linear_scale"]);self.background=float(data["basis_background"])
        self.scales=np.asarray(data["coefficient_scales"])
        self.control_ids=np.asarray(cfg["control_time_indices"],int)
        self.nodes=self.times[self.control_ids]
        if self.control_ids[0]!=0 or self.control_ids[-1]!=len(self.times)-1:
            raise ValueError("Initial and final parameter controls must be present")
        self.T=temporal_matrix(self.nodes,self.times)
        self.E=WholeAmbientBasis(self.W0,self.centers,self.support,
              origin=self.origin,linear_scale=self.linear_scale,background=self.background)
        self.L=[FirstMaterialBasis(y,u,self.centers,self.support,self.origin,
                self.linear_scale,self.background) for y,u in zip(self.Y,self.U)]
        self.endpoint_spaces={0:ExactMarkerSpace(self.L[0].subset(np.arange(self.N-8,self.N)),self.scales),
             len(self.nodes)-1:ExactMarkerSpace(self.L[-1].subset(np.arange(self.N-8,self.N)),self.scales)}
        self.shape=(len(self.nodes),self.E.size,3);self.size=int(np.prod(self.shape))

    def node_coefficients(self,Z):
        Z=np.asarray(Z).reshape(self.shape).copy()
        for i,space in self.endpoint_spaces.items():Z[i]=space.project(Z[i])
        return self.scales[None,:,None]*Z

    def coefficients(self,Z):
        return np.einsum("ti,ikc->tkc",self.T,self.node_coefficients(Z))

    def coefficient_transpose(self,L):
        out=np.einsum("ti,tkc->ikc",self.T,np.asarray(L))
        out*=self.scales[None,:,None]
        for i,space in self.endpoint_spaces.items():out[i]=space.project(out[i])
        return out.ravel()

    def maximum_world_step(self,dZ):
        C=self.coefficients(dZ);flat=C.transpose(1,0,2).reshape(self.E.size,-1)
        d=(self.E.matrices[0]@flat).reshape(self.N,len(self.times),3)
        return float(np.max(np.linalg.norm(d,axis=2)))

    def report(self):
        return dict(whole_points=self.N,actual_times=self.times.tolist(),
          parameter_control_times=self.nodes.tolist(),parameter_count=self.size,
          scalar_ambient_basis_size=self.E.size,
          first_only_partition_error=max(max(a.partition_error) for a in self.L),
          endpoint_marker_conditions=[s.condition for s in self.endpoint_spaces.values()],
          initial_and_final_eight_markers_fixed=True,intermediate_eight_trajectories_free=True,
          entire_initial_shape_free=True,material_second_derivatives_used_for_geometry=False)

    def view(self,ids):
        return FamilyView(self,np.asarray(ids,int))


class FamilyView:
    def __init__(self,master,ids):
        self.master=master;self.ids=ids;self.n=len(ids);self.nt=len(master.times)
        self.W0=master.W0[ids]
        self.Y=master.Y[:,ids];self.U=master.U[:,ids]
        self.E=object.__new__(WholeAmbientBasis)
        for key in ("size","shape","centers","radius","background","origin","linear_scale"):
            setattr(self.E,key,getattr(master.E,key))
        self.E.W=self.W0;self.E.X=self.W0[:,0];self.E.n=self.n
        self.E.matrices=[M[ids] for M in master.E.matrices]
        self.L=[b.subset(ids) for b in master.L]

    def fields(self,Z):
        C=self.master.coefficients(Z)
        E=self.W0[None]+self.E.eval_times(C)
        L=np.zeros((self.nt,self.n,6,3))
        for t,b in enumerate(self.L):
            extra=b.eval(C[t])
            L[t,:,0]=self.Y[t]+extra[:,0]
            L[t,:,1:3]=self.U[t]+extra[:,1:3]
        return E,L

    def geometry_variation(self,dZ):
        return self.E.eval_times(self.master.coefficients(dZ))

    def material_variation(self,dZ):
        C=self.master.coefficients(dZ)
        L=np.zeros((self.nt,self.n,6,3))
        for t,b in enumerate(self.L):L[t,:,:3]=b.eval(C[t])
        return L

    def variation(self,dZ):
        return self.geometry_variation(dZ),self.material_variation(dZ)

    def transpose(self,geometry_load=None,material_load=None):
        C=np.zeros((self.nt,self.master.E.size,3))
        if geometry_load is not None:C+=self.E.transpose_times(geometry_load)
        if material_load is not None:
            for t,b in enumerate(self.L):C[t]+=b.transpose(material_load[t,:,:3])
        return self.master.coefficient_transpose(C)


class FeasibleFamilyState:
    def __init__(self,view,Z,metric_ids=None):
        self.view=view;self.Z=np.asarray(Z).reshape(view.master.shape)
        self.cfg=view.master.cfg;self.E,self.L=view.fields(Z)
        self.metric_ids=np.arange(view.nt) if metric_ids is None else np.asarray(metric_ids,int)
        self.metric=QuarticCommonMetric(self.L[self.metric_ids],
             weight=self.cfg["metric_weight"],alpha=self.cfg["metric_quartic"])
        self.r=self.metric.r;self.cost=.5*float(self.r@self.r)
        self.geos=[RawGeometryInequalities(w,radius=self.cfg["radius"],
             diameter_limit=self.cfg["initial_diameter_limit"] if t==0 else None,
             neighbors=self.cfg["geometric_near_partners"],rank_floor=self.cfg["eulerian_rank_floor"])
             for t,w in enumerate(self.E)]
        self.offset=np.r_[0,np.cumsum([len(g.residual()) for g in self.geos])]
        self.h=np.concatenate([g.residual() for g in self.geos])
        self.scale=1/math.sqrt(view.nt*view.n)
        self.selected=np.flatnonzero(self.h>=-self.cfg["linear_constraint_band"])
        self.a=self.scale*self.h[self.selected]

    def metric_jvp(self,dZ):
        L=self.view.material_variation(dZ)
        return self.metric.jvp(L[self.metric_ids])

    def metric_vjp(self,load):
        L=np.zeros_like(self.L);L[self.metric_ids]=self.metric.vjp(load)
        return self.view.transpose(material_load=L)

    def inequality_jvp(self,dZ):
        E=self.view.geometry_variation(dZ)
        allrows=np.concatenate([g.jvp(w) for g,w in zip(self.geos,E)])
        return self.scale*allrows[self.selected]

    def inequality_vjp(self,load):
        rows=np.zeros(len(self.h));rows[self.selected]=self.scale*np.asarray(load)
        E=np.stack([g.vjp(rows[self.offset[t]:self.offset[t+1]])[0]
                    for t,g in enumerate(self.geos)])
        return self.view.transpose(geometry_load=E)

    def frozen_inequality_values(self,Z):
        E,_=self.view.fields(Z)
        allrows=np.concatenate([g.frozen_values(w) for g,w in zip(self.geos,E)])
        return self.scale*allrows[self.selected]

    def metric_values(self,Z):
        _,L=self.view.fields(Z)
        return QuarticCommonMetric(L[self.metric_ids],
               weight=self.cfg["metric_weight"],alpha=self.cfg["metric_quartic"]).r

    def feasible(self):
        return bool(np.max(self.h)<=self.cfg["nonlinear_geometry_tolerance"])

    def report(self):
        geo=[g.diagnostics() for g in self.geos]
        marker_error=max(float(np.max(np.linalg.norm(self.L[t,-8:,0]-self.view.Y[t,-8:],axis=1)))
                          for t in (0,self.view.nt-1))
        intermediate=float(np.max(np.linalg.norm(self.L[1:-1,-8:,0]-self.view.Y[1:-1,-8:],axis=2)))
        return dict(metric_cost=self.cost,metric=self.metric.base.diagnostics(),
          maximum_dimensionless_geometry_violation=float(max(0.,self.h.max())),
          finite_geometry_feasible=self.feasible(),
          peak_curvature=max(x["max_abs_k"] for x in geo),
          minimum_eulerian_gram=min(x["minimum_actual_gram_eigenvalue"] for x in geo),
          peak_ordinary=max(max(x["ordinary_-1"],x["ordinary_1"]) for x in geo),
          peak_opposite=max(max(x["opposite_-1"],x["opposite_1"]) for x in geo),
          initial_point_diameter=geo[0]["point_D"],
          initial_inside_ball_diameter=geo[0]["inside_ball_D"],
          endpoint_marker_error=marker_error,intermediate_marker_departure_from_seed=intermediate,
          all_raw_geometry_rows=len(self.h),linearized_near_active_rows=len(self.selected),
          actual_points=self.view.n,actual_metric_times=len(self.metric_ids),
          actual_geometry_times=self.view.nt,common_metric_frozen=False,
          continuous_reach_certified=False,completion_claimed=False)


def audit_chain(state,cfg):
    rng=np.random.default_rng(7145009);size=state.view.master.size
    d=rng.normal(size=size);d/=np.linalg.norm(d)
    j=state.metric_jvp(d);y=rng.normal(size=len(j));y/=np.linalg.norm(y)
    jleft=float(j@y);jright=float(d@state.metric_vjp(y))
    a=state.inequality_jvp(d);z=rng.normal(size=len(a));z/=np.linalg.norm(z)
    aleft=float(a@z);aright=float(d@state.inequality_vjp(z))
    h=cfg["audit_difference_step"];base=state.Z.ravel()
    jfd=(state.metric_values(base+h*d)-state.metric_values(base-h*d))/(2*h)
    afd=(state.frozen_inequality_values(base+h*d)-state.frozen_inequality_values(base-h*d))/(2*h)
    ans=dict(metric_adjoint_absolute_error=abs(jleft-jright),
       inequality_adjoint_absolute_error=abs(aleft-aright),
       metric_full_vector_fd_absolute=float(np.max(abs(j-jfd))),
       metric_full_vector_fd_relative=float(np.linalg.norm(j-jfd)/max(1e-30,np.linalg.norm(j))),
       frozen_geometry_full_vector_fd_absolute=float(np.max(abs(a-afd))),
       frozen_geometry_full_vector_fd_relative=float(np.linalg.norm(a-afd)/max(1e-30,np.linalg.norm(a))),
       finite_difference_step=h,nonzero_seed_metric_cost=state.cost,
       includes_actual_material_first_differential=True,
       includes_same_coefficients_in_eulerian_geometry=True,
       only_endpoint_marker_values_eliminated=True,
       geometric_spectral_and_pair_branches_frozen_only_for_this_derivative_audit=True)
    if max(ans["metric_adjoint_absolute_error"],ans["inequality_adjoint_absolute_error"])>1e-9:
        raise ArithmeticError(("Complete coupled adjoint failed",ans))
    if max(ans["metric_full_vector_fd_relative"],ans["frozen_geometry_full_vector_fd_relative"])>cfg["audit_relative_tolerance"]:
        raise ArithmeticError(("Complete coupled derivative failed",ans))
    return ans


def constrained_direction(state,cfg):
    n=state.view.master.size;m=len(state.r);l=len(state.a)
    J=LinearOperator((m,n),matvec=state.metric_jvp,rmatvec=state.metric_vjp,dtype=float)
    A=LinearOperator((l,n),matvec=state.inequality_jvp,rmatvec=state.inequality_vjp,dtype=float)
    damping=float(cfg["qp_damping"]);rho=float(cfg["admm_initial_penalty"])
    bound=-cfg["linear_slack_fraction"]*state.a
    d=np.zeros(n);z=np.minimum(np.zeros(l),bound);u=np.zeros(l)
    history=[];total_krylov=0;candidates=[]
    for outer in range(int(cfg["admm_rounds"])):
        sr=math.sqrt(rho)
        def mv(x):return np.r_[J.matvec(x),sr*A.matvec(x)]
        def rm(y):return J.rmatvec(y[:m])+sr*A.rmatvec(y[m:])
        op=LinearOperator((m+l,n),matvec=mv,rmatvec=rm,dtype=float)
        rhs=np.r_[-state.r,sr*(z-u)]
        ans=lsmr(op,rhs,damp=math.sqrt(damping),atol=cfg["krylov_tolerance"],
                 btol=cfg["krylov_tolerance"],maxiter=cfg["krylov_iterations"])
        d=ans[0];total_krylov+=int(ans[2]);ad=A.matvec(d);oldz=z
        z=np.minimum(ad+u,bound);primal=ad-z;u+=primal
        dual=rho*A.rmatvec(z-oldz)
        j=J.matvec(d);pred=.5*float((state.r+j)@(state.r+j))
        violation=float(max(0.,np.max(ad-bound)/state.scale))
        rawviolation=float(max(0.,np.max(ad+state.a)/state.scale))
        primalnorm=float(np.linalg.norm(primal));dualnorm=float(np.linalg.norm(dual))
        record=dict(round=outer,penalty=rho,krylov_iterations=int(ans[2]),
            krylov_stop=int(ans[1]),predicted_metric_cost=pred,
            maximum_linear_bound_violation=violation,
            maximum_linear_actual_geometry_violation=rawviolation,
            scaled_primal_norm=primalnorm,dual_parameter_norm=dualnorm,
            parameter_step_norm=float(np.linalg.norm(d)))
        history.append(record);candidates.append((rawviolation,pred,d.copy()))
        if violation<=cfg["qp_raw_constraint_tolerance"] and primalnorm<=cfg["qp_scaled_primal_tolerance"]:
            break
        if outer>=1:
            if primalnorm>10*dualnorm and rho<cfg["admm_max_penalty"]:
                rho*=2;u/=2
            elif dualnorm>10*primalnorm and rho>cfg["admm_min_penalty"]:
                rho/=2;u*=2
    feasible=[x for x in candidates if x[0]<=cfg["qp_raw_constraint_tolerance"]]
    chosen=min(feasible,key=lambda x:x[1]) if feasible else min(candidates,key=lambda x:(x[0],x[1]))
    d=chosen[2]
    world=state.view.master.maximum_world_step(d)
    trust=min(1.,cfg["world_trust"]/max(world,1e-30))
    d*=trust
    report=dict(rounds=history,actual_krylov_iterations=total_krylov,
        raw_maximum_whole_world_step=world,world_trust_factor=trust,
        selected_predicted_cost=chosen[1],selected_raw_linear_violation=chosen[0],
        maximum_linear_violation_after_trust=float(max(0.,np.max(state.a+A.matvec(d))/state.scale)),
        geometry_is_a_constraint_not_an_added_metric_penalty=True)
    return d,report


def violating_material_ids(state,limit):
    scored={}
    for g in state.geos:
        for part,block in zip(g.parts,g.blocks):
            ids=np.flatnonzero(part>state.cfg["nonlinear_geometry_tolerance"])
            if not len(ids):continue
            if block["kind"]=="form":
                for i in ids:
                    global_id=int(state.view.ids[i])
                    scored[global_id]=max(scored.get(global_id,0.),float(part[i]))
            else:
                for i in ids:
                    for v in (block["i"][i],block["j"][i]):
                        global_id=int(state.view.ids[v])
                        scored[global_id]=max(scored.get(global_id,0.),float(part[i]))
    return [i for i,_ in sorted(scored.items(),key=lambda x:-x[1])[:int(limit)]]


def snapshot(out,name,master,Z,held):
    C=master.coefficients(Z)
    np.savez_compressed(out/name,Z=np.asarray(Z).reshape(master.shape),
       control_times=master.nodes,actual_times=master.times,actual_coefficients=C,
       eulerian_six=held.E,material_positions=held.L[:,:,0],
       material_first=held.L[:,:,1:3],current_mean_metric=held.metric.base.M,
       endpoint_seed_points=master.Y[[0,-1],-8:],
       complete_initial_reference_six=master.W0)


def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    data=np.load(named(root,cfg["material_map_member"]))
    master=WholeEndpointFamily(data,cfg);full=master.view(np.arange(master.N))
    workids=np.asarray(data["work_ids"],int)
    if not np.array_equal(workids[-8:],np.arange(master.N-8,master.N)):
        raise ValueError("Declared work marker positions are not last")
    view=master.view(workids);metric_ids=np.asarray(cfg["work_metric_time_indices"],int)
    Z=np.zeros(master.shape)
    state=FeasibleFamilyState(view,Z,metric_ids);held=FeasibleFamilyState(full,Z)
    if not state.feasible() or not held.feasible():
        raise ArithmeticError(("The supposedly geometric seed is not feasible",state.report(),held.report()))
    audit=audit_chain(state,cfg);save(out/"actual-coupled-endpoint-only-derivative-audit.json",audit)
    print("ACTUAL_ENDPOINT_ONLY_COUPLED_DERIVATIVE_AUDIT",json.dumps(audit),flush=True)
    save(out/"parameter-space.json",master.report())
    initial=dict(work=state.report(),held=held.report(),parameter_space=master.report())
    save(out/"initial-feasible-family.json",initial)
    print("ACTUAL_ENDPOINT_ONLY_FEASIBLE_SEED",json.dumps(initial),flush=True)
    history=[];refinements=0;accepted=0;total_krylov=0
    for step in range(int(cfg["outer_steps"])):
        direction,qp=constrained_direction(state,cfg)
        total_krylov+=qp["actual_krylov_iterations"]
        record=dict(step=step,before=state.report(),held_before=held.report(),quadratic_program=qp,trials=[])
        selected=None;newids=set()
        for alpha in cfg["line_fractions"]:
            trialZ=Z+float(alpha)*direction.reshape(master.shape)
            try:
                trial=FeasibleFamilyState(view,trialZ,metric_ids)
                row=dict(alpha=float(alpha),work=trial.report())
                if not trial.feasible():
                    row["rejected"]="Actual work geometry violates a hard finite constraint"
                    record["trials"].append(row);continue
                if trial.cost>=state.cost-max(1e-14,1e-9*state.cost):
                    row["rejected"]="No true metric decrease on work points"
                    record["trials"].append(row);continue
                check=FeasibleFamilyState(full,trialZ)
                row["held"]=check.report()
                if not check.feasible():
                    row["rejected"]="Actual independent whole point set violates geometry"
                    newids.update(violating_material_ids(check,cfg["points_added_per_refinement"]))
                    record["trials"].append(row);continue
                if check.cost>=held.cost-max(1e-14,1e-9*held.cost):
                    row["rejected"]="No actual whole-set metric decrease"
                    record["trials"].append(row);continue
                record["trials"].append(row);selected=(trialZ,trial,check,float(alpha));break
            except (ArithmeticError,np.linalg.LinAlgError,ValueError) as error:
                record["trials"].append(dict(alpha=float(alpha),invalid_geometry=str(error)))
        if selected is None:
            possible=sorted(newids-set(map(int,workids)))
            if possible and refinements<cfg["maximum_active_point_refinements"]:
                ordinary=np.unique(np.r_[workids[:-8],possible])
                ordinary=ordinary[ordinary<master.N-8]
                workids=np.r_[ordinary,np.arange(master.N-8,master.N)]
                view=master.view(workids);state=FeasibleFamilyState(view,Z,metric_ids)
                refinements+=1
                record.update(accepted=False,refined_for_actual_held_violations=True,
                              added_point_ids=possible,new_work_points=len(workids))
                history.append(record);save(out/"actual-constrained-steps.json",history)
                print("ACTUAL_ENDPOINT_ONLY_CONSTRAINT_REFINEMENT",json.dumps(record),flush=True)
                continue
            record.update(accepted=False,reason="No registered trial decreases both metric objectives while preserving whole finite geometry")
            history.append(record);save(out/"actual-constrained-steps.json",history)
            print("ACTUAL_ENDPOINT_ONLY_GEOMETRY_CONSTRAINED_STALL",json.dumps(record),flush=True)
            break
        Z,state,held,alpha=selected;accepted+=1
        record.update(accepted=True,accepted_fraction=alpha,after=state.report(),held_after=held.report())
        history.append(record);save(out/"actual-constrained-steps.json",history)
        snapshot(out,"latest-actual-endpoint-only-feasible-family.npz",master,Z,held)
        save(out/"progress.json",dict(seconds=time.perf_counter()-began,accepted_steps=accepted,
                actual_krylov_iterations=total_krylov,work=state.report(),held=held.report()))
        print("ACTUAL_ENDPOINT_ONLY_GEOMETRY_FEASIBLE_ACCEPTED",json.dumps(dict(step=step,alpha=alpha,
                  work=state.report(),held=held.report())),flush=True)
        # This is a finite solve stopping condition, not the task's completion gate.
        if held.metric.base.diagnostics()["maximum_relative_gram_error"]<cfg["finite_metric_target"]:break
    snapshot(out,"final-actual-endpoint-only-feasible-family.npz",master,Z,held)
    macro=cfg["seed_endpoint_macro_lower_bound"]-2*held.report()["endpoint_marker_error"]
    final=dict(seconds=time.perf_counter()-began,accepted_steps=accepted,
       actual_krylov_iterations=total_krylov,active_point_refinements=refinements,
       parameter_space=master.report(),derivative_audit=audit,
       initial=initial,work=state.report(),held=held.report(),
       numerical_endpoint_macro_lower_bound=macro,
       numerical_macro_margin_against_working_initial_D=macro-.3*cfg["initial_diameter_limit"],
       full_intermediate_marker_trajectories_were_free=True,
       original_analytic_reference_recomputed=False,
       geometry_preserving_material_map_recomputed=False,
       metric_residual_has_no_geometry_penalty=True,
       every_accepted_step_passed_both_work_and_whole_finite_geometry=True,
       common_metric_fixed_and_refined=False,continuous_embedding_proved=False,
       continuous_reach_proved=False,unmarked_extrinsic_motion_proved=False,
       completion_claimed=False)
    save(out/"summary.json",final)
    print("ACTUAL_COMPLETE_ENDPOINT_ONLY_GEOMETRY_CONSTRAINED_FAMILY",json.dumps(final),flush=True)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
