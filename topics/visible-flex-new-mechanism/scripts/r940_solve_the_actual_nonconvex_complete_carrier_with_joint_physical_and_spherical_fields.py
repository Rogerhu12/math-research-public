"""Prepare and physically optimize one full static sphere against a rotational target.

Both the actual soft XYZ field and the sphere-coordinate field are free. All
hard material two-jets remain fixed. Physical geometry is constrained on the
actual trial field, and a separate held set is reconstructed before acceptance.
This finite solve is not a continuous reach or common-metric certificate.
"""
from pathlib import Path
import itertools,json,sys,time
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import LinearOperator,lsmr
from scipy.spatial import cKDTree
from ambient_basis import WholeAmbientBasis,farthest_indices
from endpoint_family import RawGeometryInequalities
from joint_rotational_metric import JointRotationalMetric,FlatCollarRadialDensity,sphere_six,normalized_first_jvp,normalized_first_vjp,audit
from reference_build import named

def save(path,data):Path(path).write_text(json.dumps(data,indent=2,default=lambda x:x.item() if isinstance(x,np.generic) else x.tolist())+"\n")
def emit(tag,data):print(tag,json.dumps(data,default=lambda x:x.item() if isinstance(x,np.generic) else x.tolist()),flush=True)

def sphere_area(Q,F):
    a,b,c=[Q[F[:,i]] for i in range(3)]
    det=np.einsum("ni,ni->n",a,np.cross(b-a,c-a))
    den=1+np.sum(a*b+b*c+c*a,axis=1)
    return 2*np.arctan2(det,den)

def transform_six(W,L):
    out=np.array(W,copy=True)
    out[:,1:3]=np.einsum("nij,njc->nic",L,W[:,1:3])
    H=np.stack([W[:,3],W[:,4],W[:,4],W[:,5]],axis=1).reshape(-1,2,2,W.shape[-1])
    S=np.einsum("nai,nijc,nbj->nabc",L,H,L)
    out[:,3]=S[:,0,0];out[:,4]=S[:,0,1];out[:,5]=S[:,1,1]
    return out

def whole_reference(data):
    rows=np.asarray(data["world_six_global_rows"]);m,n=rows.shape[:2]
    W=np.concatenate([rows.reshape(-1,6,3),np.asarray(data["pole_six"])])
    normals=np.concatenate([np.asarray(data["world_normal"]).reshape(-1,3),[[0.,-1.,0.],[0.,1.,0.]]])
    P=float(data["period"]);sigma=2*np.pi/P;s=np.asarray(data["material_s"])
    A=float(data["true_waist_half_axes"][0]);H=float(data["physical_top_height"])
    strong=rows[:,0]
    R=strong[:,0,0]/A;Rv=strong[:,2,0]/A;Rvv=strong[:,5,0]/A
    yy=strong[:,0,1];yv=strong[:,2,1];yvv=strong[:,5,1]
    Z=np.sinh(sigma*yy);Zv=sigma*np.cosh(sigma*yy)*yv
    Zvv=sigma*np.cosh(sigma*yy)*yvv+sigma*sigma*np.sinh(sigma*yy)*yv*yv
    c=np.cos(sigma*s);d=np.sin(sigma*s)
    Y=np.zeros((m,n,6,3))
    for k,r in ((0,R),(2,Rv),(5,Rvv)):
        Y[:,:,k,0]=r[:,None]*c;Y[:,:,k,2]=r[:,None]*d
    Y[:,:,0,1]=Z[:,None];Y[:,:,2,1]=Zv[:,None];Y[:,:,5,1]=Zvv[:,None]
    Y[:,:,1,0]=-sigma*R[:,None]*d;Y[:,:,1,2]=sigma*R[:,None]*c
    Y[:,:,3,0]=-sigma*sigma*R[:,None]*c;Y[:,:,3,2]=-sigma*sigma*R[:,None]*d
    Y[:,:,4,0]=-sigma*Rv[:,None]*d;Y[:,:,4,2]=sigma*Rv[:,None]*c
    q=sphere_six(Y.reshape(-1,6,3))[0]
    qp=np.zeros((2,6,3));qp[:,0,1]=[-1,1]
    k=1/(A*np.sinh(sigma*H))
    qp[:,1:3]=k*np.asarray(data["pole_six"])[:,1:3]
    qp[0,3,1]=qp[0,5,1]=k*k
    qp[1,3,1]=qp[1,5,1]=-k*k
    Q=np.concatenate([q,qp])
    mx=np.asarray(data["radial_material_mask_jets"])
    mask=np.zeros((m,n,6,1));mask[:,:,0,0]=mx[:,0,None]
    mask[:,:,2,0]=mx[:,1,None];mask[:,:,5,0]=mx[:,2,None]
    mask=np.concatenate([mask.reshape(-1,6,1),np.array([[[1.],[0.],[0.],[0.],[0.],[0.]]]*2)])
    U,ss,_=np.linalg.svd(W[:,1:3],full_matrices=False)
    if ss[:,-1].min()<=0:raise ArithmeticError("True source charts are singular")
    L=(U/ss[:,None,:])@U.swapaxes(1,2)
    O=np.einsum("nij,njc->nic",L,W[:,1:3])
    sign=np.sign(np.einsum("ni,ni->n",np.cross(O[:,0],O[:,1]),normals))
    if np.any(sign==0):raise ArithmeticError("Source orientation is unresolved")
    L[:,1]*=sign[:,None]
    return transform_six(W,L),transform_six(Q,L),transform_six(mask,L),L

class SymmetricMaskedBasis:
    def __init__(self,W,mask,orbits,radius):
        self.W=W;self.n=len(W);self.orbits=orbits;self.p=len(orbits)+1;self.shape=(self.p,3)
        signs=np.array(list(itertools.product((-1.,1.),repeat=3)))
        centers=(orbits[:,None,:]*signs[None]).reshape(-1,3)
        base=WholeAmbientBasis(W,centers,radius,origin=np.zeros(3),linear_scale=4.6,background=1e-4)
        self.matrices=[]
        for xyz in range(3):
            rr=np.r_[1+xyz,4+np.arange(len(centers))]
            cc=np.r_[0,np.repeat(np.arange(1,self.p),len(signs))]
            vv=np.r_[1.,np.tile(signs[:,xyz],len(orbits))]
            transfer=sparse.csr_matrix((vv,(rr,cc)),shape=(base.size,self.p))
            B=[(a@transfer).tocsr() for a in base.matrices]
            mul=lambda j,k:B[j].multiply(mask[:,k,0,None]).tocsr()
            M=[mul(0,0),mul(1,0)+mul(0,1),mul(2,0)+mul(0,2),
               mul(3,0)+2*mul(1,1)+mul(0,3),
               mul(4,0)+mul(2,1)+mul(1,2)+mul(0,4),
               mul(5,0)+2*mul(2,2)+mul(0,5)]
            self.matrices.append(M)
    def subset(self,ids):
        obj=object.__new__(SymmetricMaskedBasis);obj.W=self.W[ids];obj.n=len(ids)
        obj.orbits=self.orbits;obj.p=self.p;obj.shape=self.shape
        obj.matrices=[[M[ids] for M in axis] for axis in self.matrices]
        return obj
    def eval(self,C):
        return np.stack([np.stack([M@C[:,k] for M in self.matrices[k]],axis=1) for k in range(3)],axis=2)
    def transpose(self,load):
        return np.stack([sum(M.T@load[:,j,k] for j,M in enumerate(self.matrices[k])) for k in range(3)],axis=1)
    def scales(self):
        out=np.zeros(self.shape)
        factors=[1.,.4,.4,.12,.12,.12]
        for k in range(3):
            mx=np.max(np.stack([f*abs(M).max(axis=0).toarray().ravel() for f,M in zip(factors,self.matrices[k])]),axis=0)
            out[:,k]=1/np.maximum(mx,.05)
        return out

class Model:
    def __init__(self,W,Q,mask,basis,radial,a0,weights,cfg):
        self.W=W;self.Q=Q;self.mask=mask;self.basis=basis;self.radial=radial;self.a0=a0
        self.weights=weights;self.cfg=cfg;self.scales=basis.scales()
        self.nf=int(np.prod(basis.shape));self.size=2*self.nf+radial.count
        self.radial_scale=.35/(1+(radial.degrees/6.)**2)
        self.baseline_sphere_area=np.einsum("ni,ni->n",Q[:,0],np.cross(Q[:,1],Q[:,2]))
        if self.baseline_sphere_area.min()<=0:raise ArithmeticError(("The constructed global coordinate chart has a nonpositive Jacobian",float(self.baseline_sphere_area.min())))
    def view(self,ids):return View(self,np.asarray(ids,int))
    def split(self,Z):
        C=Z[:self.nf].reshape(self.basis.shape)*self.scales
        D=Z[self.nf:2*self.nf].reshape(self.basis.shape)*self.scales*self.cfg["coordinate_parameter_scale"]
        a=self.a0+Z[2*self.nf:]*self.radial_scale
        return C,D,a
    def transpose(self,physical,coordinate,radial):
        return np.r_[(physical*self.scales).ravel(),
          (coordinate*self.scales*self.cfg["coordinate_parameter_scale"]).ravel(),radial*self.radial_scale]
    def trust(self,dZ,view):
        dF,dY,dc=view.variation(dZ)
        world=float(np.linalg.norm(dF[:,0],axis=1).max())
        coordinate=float(np.linalg.norm(dY[:,0],axis=1).max())
        radial=float(np.linalg.norm(dc))
        factor=min(1.,self.cfg["world_trust"]/max(world,1e-30),
                   self.cfg["sphere_coordinate_trust"]/max(coordinate,1e-30),
                   self.cfg["radial_coefficient_trust"]/max(radial,1e-30))
        return factor,dict(world=world,coordinate=coordinate,radial=radial)

class View:
    def __init__(self,model,ids):
        self.master=model;self.ids=ids;self.W=model.W[ids];self.Q=model.Q[ids]
        self.B=model.basis.subset(ids);self.weights=model.weights[ids]
        self.area0=model.baseline_sphere_area[ids]
    def fields(self,Z):
        C,D,a=self.master.split(Z)
        return self.W+self.B.eval(C),self.Q+self.B.eval(D),a
    def variation(self,dZ):
        M=self.master
        dC=dZ[:M.nf].reshape(M.basis.shape)*M.scales
        dD=dZ[M.nf:2*M.nf].reshape(M.basis.shape)*M.scales*M.cfg["coordinate_parameter_scale"]
        return self.B.eval(dC),self.B.eval(dD),dZ[2*M.nf:]*M.radial_scale
    def transpose(self,F,Y,a):
        return self.master.transpose(self.B.transpose(F),self.B.transpose(Y),a)

class State:
    def __init__(self,view,Z,phase=None):
        self.view=view;self.Z=Z;self.F,self.Y,self.coeff=view.fields(Z)
        cfg=view.master.cfg
        self.metric=JointRotationalMetric(self.F,self.Y,view.master.radial,self.coeff,view.weights)
        self.geometry=RawGeometryInequalities(self.F,radius=cfg["radius"],
            diameter_limit=None,neighbors=cfg["geometry_neighbors"],rank_floor=cfg["physical_rank_floor"])
        self.ga=self.geometry.residual()
        self.Q=self.metric.Q;self.qarea=np.einsum("ni,ni->n",self.Q[:,0],np.cross(self.Q[:,1],self.Q[:,2]))
        self.qa=cfg["sphere_area_fraction_floor"]-self.qarea/view.area0
        self.na=cfg["coordinate_normalizer_floor"]**2-np.sum(self.Y[:,0]**2,axis=1)
        self.center=self.F[:,0]-cfg["radius"]*self.geometry.N
        self.pnorm=np.linalg.norm(self.F[:,0],axis=1);self.cnorm=np.linalg.norm(self.center,axis=1)
        self.dp=(2*self.pnorm-cfg["diameter_limit"])/cfg["diameter_limit"]
        self.dc=(2*self.cnorm+2*cfg["radius"]-cfg["diameter_limit"])/cfg["diameter_limit"]
        self.a=np.r_[self.ga,self.qa,self.na,self.dp,self.dc]
        self.phase=("restore" if self.a.max()>cfg["actual_geometry_tolerance"] else "metric") if phase is None else phase
        self.active=self.a>0
        self.r=(np.maximum(self.a,0)/np.sqrt(len(self.a))) if self.phase=="restore" else self.metric.residual().ravel()
        self.cost=.5*float(self.r@self.r)
    def inequality_jvp(self,dZ):
        dF,dY,da=self.view.variation(dZ)
        dg=self.geometry.jvp(dF)
        dQ=normalized_first_jvp(self.Y,self.Q,self.metric.length,self.metric.alpha,dY)
        q,q1,q2=[self.Q[:,i] for i in range(3)]
        dq=np.einsum("ni,ni->n",dQ[:,0],np.cross(q1,q2))+np.einsum("ni,ni->n",q,np.cross(dQ[:,1],q2)+np.cross(q1,dQ[:,2]))
        dn=-2*np.einsum("ni,ni->n",self.Y[:,0],dY[:,0])
        cross=np.cross(dF[:,1],self.F[:,2])+np.cross(self.F[:,1],dF[:,2])
        N=self.geometry.N
        dN=(cross-N*np.einsum("ni,ni->n",N,cross)[:,None])/self.geometry.area[:,None]
        cfg=self.view.master.cfg
        ddp=2*np.einsum("ni,ni->n",self.F[:,0],dF[:,0])/np.maximum(self.pnorm,1e-15)/cfg["diameter_limit"]
        ddc=2*np.einsum("ni,ni->n",self.center,dF[:,0]-cfg["radius"]*dN)/np.maximum(self.cnorm,1e-15)/cfg["diameter_limit"]
        return np.r_[dg,-dq/self.view.area0,dn,ddp,ddc]
    def inequality_vjp(self,load):
        n=len(self.F);ng=len(self.ga);lg=load[:ng];lq=load[ng:ng+n];ln=load[ng+n:ng+2*n]
        lp=load[ng+2*n:ng+3*n];lc=load[ng+3*n:]
        lF=self.geometry.vjp(lg)[0]
        q,q1,q2=[self.Q[:,i] for i in range(3)]
        t=-lq/self.view.area0
        lQ=np.zeros_like(self.Y)
        lQ[:,0]=t[:,None]*np.cross(q1,q2);lQ[:,1]=t[:,None]*np.cross(q2,q);lQ[:,2]=t[:,None]*np.cross(q,q1)
        lY=normalized_first_vjp(self.Y,self.Q,self.metric.length,self.metric.alpha,lQ)
        lY[:,0]-=2*ln[:,None]*self.Y[:,0]
        cfg=self.view.master.cfg
        pforce=2*lp[:,None]*self.F[:,0]/np.maximum(self.pnorm,1e-15)[:,None]/cfg["diameter_limit"]
        cforce=2*lc[:,None]*self.center/np.maximum(self.cnorm,1e-15)[:,None]/cfg["diameter_limit"]
        lF[:,0]+=pforce+cforce
        normal=-cfg["radius"]*cforce;N=self.geometry.N
        normal=(normal-N*np.einsum("ni,ni->n",N,normal)[:,None])/self.geometry.area[:,None]
        lF[:,1]+=np.cross(self.F[:,2],normal);lF[:,2]+=np.cross(normal,self.F[:,1])
        return self.view.transpose(lF,lY,np.zeros_like(self.coeff))
    def metric_jvp(self,dZ):
        if self.phase=="restore":return self.active*self.inequality_jvp(dZ)/np.sqrt(len(self.a))
        return self.metric.jvp(*self.view.variation(dZ)).ravel()
    def metric_vjp(self,load):
        if self.phase=="restore":return self.inequality_vjp(self.active*load/np.sqrt(len(self.a)))
        return self.view.transpose(*self.metric.vjp(load.reshape(self.metric.residual().shape)))
    def report(self):
        return dict(phase=self.phase,objective=self.cost,metric=self.metric.diagnostics(),geometry=self.geometry.diagnostics(),
                    actual_symmetric_point_diameter=float(2*self.pnorm.max()),
                    actual_symmetric_inside_ball_diameter=float(2*self.cnorm.max()+2*self.view.master.cfg["radius"]),
                    maximum_coordinate_area_violation=float(max(0,self.qa.max())),
                    maximum_normalizer_violation=float(max(0,self.na.max())),
                    maximum_actual_inequality_violation=float(max(0,self.a.max())))

def direction(state,cfg):
    n=state.view.master.size;m=len(state.r);l=len(state.a)
    J=LinearOperator((m,n),matvec=state.metric_jvp,rmatvec=state.metric_vjp,dtype=float)
    if state.phase=="restore":
        ans=lsmr(J,-state.r,damp=cfg["restoration_damping"],atol=cfg["krylov_tolerance"],btol=cfg["krylov_tolerance"],maxiter=cfg["krylov_iterations"]*2)
        return ans[0],dict(restoration=True,krylov_iterations=int(ans[2]),stop=int(ans[1]))
    A=LinearOperator((l,n),matvec=state.inequality_jvp,rmatvec=state.inequality_vjp,dtype=float)
    bound=-cfg["linear_slack_fraction"]*state.a;rho=cfg["initial_admm_penalty"]
    d=np.zeros(n);z=np.minimum(np.zeros(l),bound);u=np.zeros(l);history=[];candidates=[]
    for k in range(cfg["admm_rounds"]):
        sr=np.sqrt(rho)
        op=LinearOperator((m+l,n),
            matvec=lambda x:np.r_[J.matvec(x),sr*A.matvec(x)],
            rmatvec=lambda y:J.rmatvec(y[:m])+sr*A.rmatvec(y[m:]),dtype=float)
        ans=lsmr(op,np.r_[-state.r,sr*(z-u)],damp=cfg["metric_damping"],
                 atol=cfg["krylov_tolerance"],btol=cfg["krylov_tolerance"],maxiter=cfg["krylov_iterations"])
        d=ans[0];ad=A.matvec(d);oldz=z;z=np.minimum(ad+u,bound);primal=ad-z;u+=primal
        dual=rho*A.rmatvec(z-oldz);lin=state.r+J.matvec(d)
        violation=float(max(0.,np.max(state.a+ad)));pred=.5*float(lin@lin)
        row=dict(round=k,krylov_iterations=int(ans[2]),penalty=rho,raw_linear_violation=violation,predicted_metric_cost=pred)
        history.append(row);candidates.append((violation,pred,d.copy()))
        if violation<cfg["linear_geometry_tolerance"] and np.linalg.norm(primal)<cfg["scaled_primal_tolerance"]:break
        if np.linalg.norm(primal)>10*np.linalg.norm(dual):rho=min(2*rho,1e4);u/=2
        elif np.linalg.norm(dual)>10*np.linalg.norm(primal):rho=max(rho/2,1e-5);u*=2
    feasible=[v for v in candidates if v[0]<=cfg["linear_geometry_tolerance"]]
    chosen=min(feasible,key=lambda v:v[1]) if feasible else min(candidates,key=lambda v:(v[0],v[1]))
    return chosen[2],dict(restoration=False,history=history,chosen_linear_violation=chosen[0],chosen_predicted_cost=chosen[1])

def audit_state(state):
    rng=np.random.default_rng(202612071300)
    d=rng.normal(size=state.view.master.size);d*=.01/np.linalg.norm(d)
    a=rng.normal(size=len(state.a));r=rng.normal(size=len(state.r))
    pairs=[]
    for label,left,right in (("metric",float(r@state.metric_jvp(d)),float(d@state.metric_vjp(r))),
                             ("geometry",float(a@state.inequality_jvp(d)),float(d@state.inequality_vjp(a)))):
        err=abs(left-right)/max(1.,abs(left),abs(right));pairs.append(dict(operator=label,error=err))
        if err>2e-9:raise ArithmeticError(("Actual parameter-chain transpose failed",label,err))
    return pairs

def full_finite_geometry(W,Y,area0,cfg):
    X=W[:,0];T=W[:,1:3]
    cross=np.cross(T[:,0],T[:,1]);aa=np.linalg.norm(cross,axis=1)
    if aa.min()<1e-13:raise ArithmeticError("A full physical tangent plane collapses")
    N=cross/aa[:,None];G=T@T.swapaxes(1,2)
    H=np.stack([np.sum(W[:,3]*N,axis=1),np.sum(W[:,4]*N,axis=1),
                np.sum(W[:,4]*N,axis=1),np.sum(W[:,5]*N,axis=1)],axis=1).reshape(-1,2,2)
    L=np.linalg.inv(np.linalg.cholesky(G));k=np.linalg.eigvalsh(L@H@L.swapaxes(1,2))
    r=cfg["radius"];D=cfg["diameter_limit"]
    peak=r*np.max(abs(k),axis=1)-1
    violation=np.maximum(peak,cfg["physical_rank_floor"]-np.linalg.eigvalsh(G)[:,0])
    details=dict(vertices=len(W),maximum_actual_curvature=float(abs(k).max()),
                 minimum_actual_gram_eigenvalue=float(np.linalg.eigvalsh(G)[:,0].min()),
                 actual_symmetric_point_diameter=float(2*np.linalg.norm(X,axis=1).max()),
                 actual_symmetric_inside_ball_diameter=float(2*np.linalg.norm(X-r*N,axis=1).max()+2*r))
    violation=np.maximum(violation,(2*np.linalg.norm(X,axis=1)-D)/D)
    violation=np.maximum(violation,(2*np.linalg.norm(X-r*N,axis=1)+2*r-D)/D)
    tree=cKDTree(X);ids=np.arange(len(X))
    for sign in (-1,1):
        center=X+sign*r*N;distance,index=tree.query(center,k=cfg["full_geometry_neighbors"]+1)
        distance=np.where(index==ids[:,None],np.inf,distance)
        raw=(r*r-np.min(distance,axis=1)**2)/(2*r*r)
        details["ordinary_"+str(sign)]=float(raw.max());violation=np.maximum(violation,raw)
        target=X-sign*r*N;distance,index=cKDTree(target).query(center,k=cfg["full_geometry_neighbors"]+1)
        distance=np.where(index==ids[:,None],np.inf,distance)
        raw=(4*r*r-np.min(distance,axis=1)**2)/(4*r*r)
        details["opposite_"+str(sign)]=float(raw.max());violation=np.maximum(violation,raw)
    Q,length,alpha=sphere_six(Y)
    qarea=np.einsum("ni,ni->n",Q[:,0],np.cross(Q[:,1],Q[:,2]))
    violation=np.maximum(violation,cfg["sphere_area_fraction_floor"]-qarea/area0)
    violation=np.maximum(violation,cfg["coordinate_normalizer_floor"]**2-length*length)
    details["minimum_relative_sphere_chart_area"]=float(np.min(qarea/area0))
    details["maximum_actual_inequality_violation"]=float(max(0,violation.max()))
    worst=np.argsort(violation)[-cfg["maximum_new_active_points"]:]
    details["worst_actual_vertex_ids"]=worst.tolist()
    return details,worst[violation[worst]>cfg["actual_geometry_tolerance"]],Q

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    data=np.load(named(root,cfg["physical_carrier_member"]))
    W,Q,mask,L=whole_reference(data);V=np.asarray(data["V"]);faces=np.asarray(data["F"],int)
    if np.max(abs(V-W[:,0]))>1e-12:raise ArithmeticError("Stored actual six-jets and mesh points disagree")
    om=sphere_area(Q[:,0],faces)
    if om.sum()<0:faces=faces[:,[0,2,1]];om=-om
    qreport=dict(degree=float(om.sum()/(4*np.pi)),nonpositive_faces=int(np.sum(om<=0)),minimum_face_area=float(om.min()))
    emit("ACTUAL_COMPLETE_FLAT_COLLAR_SPHERE_COORDINATES",qreport)
    np.savez_compressed(out/"original-new-physical-and-flat-collar-coordinate-jets.npz",
        physical_six=W,coordinate_six=Q,mask_six=mask,faces=faces,source_chart_transform=L)
    if qreport["nonpositive_faces"] or abs(qreport["degree"]-1)>1e-8:raise ArithmeticError("The actual complete collar coordinate map is not positive degree one")
    facearea=np.linalg.norm(np.cross(V[faces[:,1]]-V[faces[:,0]],V[faces[:,2]]-V[faces[:,0]]),axis=1)/2
    weights=np.zeros(len(V))
    for j in range(3):np.add.at(weights,faces[:,j],facearea/3)
    allowed=(mask[:,0,0]>.01)&np.all(V>=-1e-10,axis=1)
    orbit_candidates=V[allowed]
    bins=np.floor(orbit_candidates/cfg["orbit_grid"]).astype(int)
    _,retain=np.unique(bins,axis=0,return_index=True)
    orbit_candidates=orbit_candidates[retain]
    chosen=farthest_indices(orbit_candidates,min(len(orbit_candidates),cfg["maximum_orbits"]))
    orbits=orbit_candidates[chosen]
    basis=SymmetricMaskedBasis(W,mask,orbits,cfg["basis_radius"])
    radial=FlatCollarRadialDensity(float(data["period"]),cfg["hard_halfwidth"],cfg["radial_coefficients"])
    G=W[:,1:3]@W[:,1:3].swapaxes(1,2);B=Q[:,1:3]@Q[:,1:3].swapaxes(1,2)
    htarget=.5*(np.linalg.slogdet(G)[1]-np.linalg.slogdet(B)[1])
    base,_,design=radial.evaluate(Q[:,0,1],np.zeros(radial.count))
    sw=np.sqrt(weights/weights.sum())
    penalty=np.diag(.0002*(1+radial.degrees)**2)
    a0=np.linalg.lstsq(np.vstack([sw[:,None]*design,penalty]),np.r_[sw*(htarget-base),np.zeros(radial.count)],rcond=None)[0]
    model=Model(W,Q,mask,basis,radial,a0,weights,cfg);Z=np.zeros(model.size)
    gridrows,angles=np.asarray(data["world_six_global_rows"]).shape[:2]
    topology=np.arange(gridrows*angles).reshape(gridrows,angles)
    dense=np.unique(np.r_[topology[::cfg["held_row_stride"],::cfg["held_angle_stride"]].ravel(),len(V)-2,len(V)-1])
    work=np.unique(np.r_[topology[::cfg["work_row_stride"],::cfg["work_angle_stride"]].ravel(),len(V)-2,len(V)-1])
    # Explicitly retain all real high-curvature or coordinate-sensitive rows on the axis and nearby.
    extra=topology[::cfg["axis_row_stride"]][:,[0,1,angles//4-1,angles//4,angles//2,3*angles//4]]
    work=np.unique(np.r_[work,extra.ravel()]);dense=np.unique(np.r_[dense,work])
    held=model.view(dense);view=model.view(work)
    report=dict(vertices=len(V),faces=len(faces),work=len(work),held=len(dense),orbit_centers=len(orbits),
                scalar_basis_per_component=basis.p,physical_parameters=model.nf,coordinate_parameters=model.nf,
                radial_parameters=radial.count,hard_halfwidth=cfg["hard_halfwidth"],
                physical_radial_masks_exactly_fixed=True,target_initial_coefficients=a0.tolist())
    save(out/"actual-joint-model.json",report);emit("ACTUAL_JOINT_COMPLETE_CARRIER_MODEL",report)
    initial_full,initial_bad,_=full_finite_geometry(W,Q,model.baseline_sphere_area,cfg)
    save(out/"initial-full-physical-and-coordinate-geometry.json",initial_full)
    emit("ACTUAL_FULL_COMPLETE_CARRIER_INITIAL_GEOMETRY",initial_full)
    if len(initial_bad):
        work=np.unique(np.r_[work,initial_bad]);dense=np.unique(np.r_[dense,initial_bad])
        held=model.view(dense);view=model.view(work)
    initial=State(view,Z);heldstate=State(held,Z)
    audit_ids=np.linspace(0,len(work)-1,min(127,len(work)),dtype=int)
    aa=audit(initial.F[audit_ids],initial.Y[audit_ids],radial,a0,view.weights[audit_ids])
    chain=audit_state(initial);save(out/"actual-joint-chain-audits.json",dict(local=aa,parameter=chain))
    emit("ACTUAL_JOINT_COMPLETE_CARRIER_CHAIN_AUDIT",dict(local=aa,parameter=chain))
    hard=mask[:,0,0]==0
    hardstate=JointRotationalMetric(W[hard],Q[hard],radial,a0,weights[hard])
    harderr=hardstate.diagnostics()["relative_error_to_actual_radial_target"]
    if harderr>2e-8:raise ArithmeticError(("The true preserved flat band does not match the target metric",harderr))
    history=[];accepted=0;stop="outer iteration budget"
    def checkpoint(label,state):
        C,D,a=model.split(Z)
        np.savez_compressed(out/"latest-actual-joint-complete-carrier.npz",
          parameters=Z,physical_coefficients=C,coordinate_coefficients=D,radial_coefficients=a,
          basis_orbit_centers=orbits,basis_radius=cfg["basis_radius"],basis_parameter_scales=model.scales,
          physical_source_member=cfg["physical_carrier_member"],work_ids=work,held_ids=dense,
          actual_held_physical_six=state.F,actual_held_coordinate_six=state.Y,hard_halfwidth=cfg["hard_halfwidth"],
          period=float(data["period"]),faces=faces)
        save(out/"actual-joint-history.json",history);save(out/"latest-actual-joint-summary.json",dict(label=label,report=state.report()))
    checkpoint("initial",heldstate);emit("ACTUAL_JOINT_COMPLETE_CARRIER_INITIAL",heldstate.report())
    for outer in range(cfg["outer_iterations"]):
        if time.perf_counter()-began>cfg["seconds_budget"]:stop="configured actual solve budget";break
        state=State(view,Z,phase=heldstate.phase)
        step,qp=direction(state,cfg)
        trust,change=model.trust(step,held);step*=trust
        old=heldstate.report();attempts=[];used=None;new_active=[];accepted_full=None
        for j in range(cfg["line_search_steps"]):
            scale=2.**(-j)
            try:
                candidate=State(held,Z+scale*step,phase=heldstate.phase)
                new=candidate.report()
                if heldstate.phase=="restore":
                    feasible=new["maximum_actual_inequality_violation"]<old["maximum_actual_inequality_violation"]*(1-1e-5*scale)
                    better=candidate.cost<heldstate.cost
                else:
                    feasible=new["maximum_actual_inequality_violation"]<=cfg["actual_geometry_tolerance"]
                    better=candidate.metric.value()<heldstate.metric.value()-cfg["minimum_metric_decrease"]*scale
                attempts.append(dict(scale=scale,feasible=bool(feasible),better=bool(better),
                    actual_violation=new["maximum_actual_inequality_violation"],metric_cost=candidate.metric.value()))
                if feasible and better:
                    # Positive local charts are checked above. The full actual spherical mesh is checked for every accepted trial.
                    C,D,a=model.split(Z+scale*step)
                    allY=Q+basis.eval(D);allF=W+basis.eval(C)
                    full,bad,allQ=full_finite_geometry(allF,allY,model.baseline_sphere_area,cfg)
                    new_active.extend(bad.tolist())
                    if heldstate.phase=="metric" and full["maximum_actual_inequality_violation"]>cfg["actual_geometry_tolerance"]:
                        attempts[-1]["full_true_geometry_rejected"]=full;continue
                    if heldstate.phase=="restore" and full["maximum_actual_inequality_violation"]>=initial_full["maximum_actual_inequality_violation"]*(1-1e-7*scale):
                        attempts[-1]["full_restoration_rejected"]=full;continue
                    area=sphere_area(allQ[:,0],faces)
                    if area.min()<=0 or abs(area.sum()/(4*np.pi)-1)>1e-8:
                        attempts[-1]["whole_sphere_mesh_rejected"]=True;continue
                    Z+=scale*step;heldstate=State(held,Z);accepted+=1;used=scale;accepted_full=full;initial_full=full
                    break
            except (ArithmeticError,np.linalg.LinAlgError,ValueError,FloatingPointError) as error:
                attempts.append(dict(scale=scale,error=repr(error)))
        row=dict(outer=outer,accepted=accepted,phase=state.phase,trust_factor=trust,raw_changes=change,
                 linear_solve=qp,trials=attempts,accepted_scale=used,held=heldstate.report(),full_true_geometry=accepted_full)
        history.append(row);checkpoint("accepted" if used is not None else "rejected",heldstate)
        emit("ACTUAL_JOINT_COMPLETE_CARRIER_UPDATE",row)
        if used is None:
            added=np.setdiff1d(np.asarray(new_active,int),work)
            if len(added):
                work=np.unique(np.r_[work,added]);dense=np.unique(np.r_[dense,added])
                held=model.view(dense);view=model.view(work);heldstate=State(held,Z)
                row["actual_new_active_vertices"]=added.tolist();checkpoint("new active full vertices",heldstate)
                emit("ACTUAL_JOINT_FULL_GEOMETRY_ACTIVE_POINTS",dict(outer=outer,added=added.tolist(),work=len(work),held=len(dense)))
                continue
            # A failed finite direction is recorded, never promoted to a stationary point or a no-go theorem.
            stop="No actual held-feasible decreasing trial along the computed direction";break
    result=dict(seconds=time.perf_counter()-began,accepted_physical_updates=accepted,stop=stop,model=report,
        hard_flat_target_relative_error=float(harderr),initial_model_changed_only_in_true_soft_region=True,
        final=heldstate.report(),final_full_finite_geometry=initial_full,continuous_reach_certified=False,common_metric_proved=False,completion_claimed=False)
    save(out/"summary.json",result);emit("ACTUAL_JOINT_COMPLETE_CARRIER_RESULT",result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
