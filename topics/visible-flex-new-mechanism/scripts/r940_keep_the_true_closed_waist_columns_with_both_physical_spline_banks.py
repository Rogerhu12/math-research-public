"""Actual C2 disk columns for two genuinely moving closed-waist parameters.

The material period, the exact cylindrical collar, all weak seats, and the
two Cartesian spline fields remain the same construction. The two angular
coordinates have their original nonlinear endpoint closure corrections.
All moving original-material waist feet participate in signed-ball rows.
"""
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.integrate import solve_ivp
import fixed_disk_geometry as O
from fixed_disk_geometry import *
from actual_closed_waist import restored_gamma
from released_waist_shoulders import _AngleFamily


class ClosedWaistParameters:
    def __init__(self,root,period,cfg):
        self.root=root;self.period=float(period);self.cfg=dict(cfg)
        self.parameters=None
        self.set(cfg["waist_parameters"])

    def set(self,parameters):
        p=np.asarray(parameters,float)
        if p.shape!=(2,) or not np.all(np.isfinite(p)):
            raise ArithmeticError("Two actual closed-waist coordinates are required")
        if self.parameters is not None and np.array_equal(p,self.parameters):return
        cfg=dict(self.cfg);cfg["waist_parameters"]=p.tolist()
        # The value evaluator is EXACTLY the previously retained one.
        value=restored_gamma(self.root,self.period,cfg)
        family=_AngleFamily(self.period,*p)
        def rhs(u,unused):
            th,_=family.field(np.array([u]))
            n=np.array([np.cos(th[0,0]),np.sin(th[0,0])])
            return (-n[:,None]*th[0,1:][None,:]).ravel()
        sol=solve_ivp(rhs,(0.,1.2),np.zeros(4),method="DOP853",max_step=.004,
            dense_output=True,rtol=2.3e-14,atol=2e-16)
        if not sol.success or np.max(abs(sol.y[:,-1]))>2e-11:
            raise ArithmeticError(("The true waist endpoint derivative did not close",sol.y[:,-1]))
        self.value=value;self.family=family;self.position_derivative=sol
        self.parameters=p.copy()

    def derivative(self,s,parameter):
        s=np.asarray(s,float).reshape(-1);n=len(s)
        q=self.period/4;phase=np.mod(s,self.period)
        quadrant=np.floor(phase/q).astype(int)%4;u=phase-quadrant*q
        u=np.where(quadrant%2,q-u,u)
        signs=np.column_stack((np.where((quadrant==0)|(quadrant==3),1.,-1.),
                               np.where(quadrant<2,1.,-1.)))
        answer=[np.zeros((n,3)) for _ in range(3)]
        inside=u<1.2
        if not np.any(inside):return tuple(answer)
        w=u[inside];th,kk=self.family.field(w);p=int(parameter)
        normal=signs[inside]*np.column_stack((np.cos(th[:,0]),np.sin(th[:,0])))
        dn=signs[inside]*np.column_stack((-np.sin(th[:,0]),np.cos(th[:,0])))*th[:,p+1,None]
        dt=np.column_stack((-dn[:,1],dn[:,0]))
        dsecond=-kk[:,p+1,None]*normal-kk[:,:1]*dn
        dposition=self.position_derivative.sol(w).T.reshape(-1,2,2)[:,:,p]*signs[inside]
        for target,value in zip(answer,(dposition,dt,dsecond)):
            target[inside,0]=value[:,0];target[inside,2]=value[:,1]
        return tuple(answer)


class DiskModel(O.DiskModel):
    def __init__(self,root,cfg):
        super().__init__(root,cfg)
        old_gamma=self.gamma
        self.waist_family=ClosedWaistParameters(root,self.period,cfg)
        sample=self.period*np.arange(257)/257
        error=max(float(np.max(abs(x-y))) for x,y in zip(
            old_gamma(sample),self.waist_family.value(sample)))
        if error!=0.:
            raise ArithmeticError(("The new parameter interface changed the retained waist value",error))
        self.waist_parameters=np.asarray(cfg["waist_parameters"],float).copy()
        self.gamma=self.waist_family.value;self.carrier.gamma=self.gamma
        self._waist_full_columns=None;self._waist_work_columns=None
        self._waist_work_points=None

    def set_waist_parameters(self,parameters):
        p=np.asarray(parameters,float)
        if np.array_equal(p,self.waist_parameters):return
        self.waist_family.set(p)
        self.waist_parameters=p.copy()
        self.gamma=self.waist_family.value;self.carrier.gamma=self.gamma
        self._waist_full_columns=None;self._waist_work_columns=None;self._waist_work_points=None
        self.make_full_stations()

    def waist_columns(self,z):
        z=np.asarray(z,complex).reshape(-1)
        if (self._waist_full_columns is not None and len(z)==len(self.z)
            and np.array_equal(z,self.z)):return self._waist_full_columns
        if (self._waist_work_points is not None and
            np.array_equal(z,self._waist_work_points)):return self._waist_work_columns
        _,H=self.carrier.collar(z)
        active=abs(z)>np.exp(-self.carrier.sigma*(self.carrier.extension+self.carrier.transition))
        columns=np.zeros((2,len(z),6,3))
        if np.any(active):
            v=z[active];sigma=self.carrier.sigma
            s=np.mod(np.angle(v),2*np.pi)/sigma;inv=1/v
            dlog=np.column_stack((inv,1j*inv,-inv**2,-1j*inv**2,inv**2))
            sj=dlog.imag/sigma
            for p in range(2):
                g,gs,gss=self.waist_family.derivative(s,p)
                G=np.zeros((len(z),6,3));G[active,0]=g
                for j in range(2):G[active,1+j]=gs*sj[:,j,None]
                for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
                    G[active,3+k]=gss*(sj[:,a]*sj[:,b])[:,None]+gs*sj[:,2+k,None]
                result=(1-H[:,:1,None])*G
                for j in range(2):result[:,1+j]-=H[:,1+j,None]*G[:,0]
                for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
                    result[:,3+k]-=(H[:,3+k,None]*G[:,0]+
                        H[:,1+a,None]*G[:,1+b]+H[:,1+b,None]*G[:,1+a])
                columns[p]=result
        if len(z)==len(self.z) and np.array_equal(z,self.z):
            self._waist_full_columns=columns
        else:
            self._waist_work_points=z.copy();self._waist_work_columns=columns
        return columns

    def pose_six(self,feet,full=None):
        feet=np.asarray(feet,int);disk=feet<2*self.north_count
        W=np.zeros((len(feet),6,3))
        if np.any(disk):
            take=feet[disk];hemi=np.where(take<self.north_count,1.,-1.)
            if full is None:values=self.carrier.evaluate(self.z[take%self.north_count])
            else:values=np.array(full["W"][take%self.north_count],copy=True)
            values[:,:,1]*=hemi[:,None];W[disk]=values
        if np.any(~disk):
            local=feet[~disk]-2*self.north_count
            s=self.waist_s[local%len(self.angles)]
            g,gs,gss=self.gamma(s)
            W[~disk,0]=self.waist_X[local];W[~disk,1]=gs
            W[~disk,2]=[0.,1.,0.];W[~disk,3]=gss
        if full is None:
            sign=np.where(feet<self.north_count,self.carrier.outward_sign,-self.carrier.outward_sign)
            if np.any(~disk):
                raw=unit(np.cross(W[~disk,1],W[~disk,2]))
                normal=self.waist_N[feet[~disk]-2*self.north_count]
                sign[~disk]=np.where(dot(raw,normal)>=0,1.,-1.)
        else:
            raw=unit(np.cross(W[:,1],W[:,2]))
            sign=np.where(dot(raw,full["N"][feet])>=0,1.,-1.)
        return W,np.asarray(sign,float)

    def waist_columns_at_feet(self,feet):
        feet=np.asarray(feet,int);disk=feet<2*self.north_count
        out=np.zeros((2,len(feet),6,3))
        if np.any(disk):
            take=feet[disk];hemi=np.where(take<self.north_count,1.,-1.)
            cols=np.array(self.waist_columns(self.z[take%self.north_count]),copy=True)
            cols[:,:,:,1]*=hemi[None,:,None]
            out[:,disk]=cols
        if np.any(~disk):
            local=feet[~disk]-2*self.north_count
            s=self.waist_s[local%len(self.angles)]
            for p in range(2):
                g,gs,gss=self.waist_family.derivative(s,p)
                out[p,~disk,0]=g;out[p,~disk,1]=gs;out[p,~disk,3]=gss
        return out

    def complete(self):
        full=super().complete()
        if hasattr(self,"waist_parameters"):
            full["report"].update(actual_closed_waist_parameters=self.waist_parameters.tolist(),
                free_true_closed_waist_parameter_count=2,
                original_material_period_fixed=True,exact_cylindrical_collar_preserved=True)
        return full


def direction_increment(model,z,direction):
    result=O.actual_increment(model,z,model.coefficient_increment(direction))
    if hasattr(model,"waist_parameter_indices"):
        result+=np.einsum("p,pnjc->njc",np.asarray(direction)[model.waist_parameter_indices],
            model.waist_columns(z))
    return result


def direction_increment_at_feet(model,feet,direction):
    feet=np.asarray(feet,int);disk=feet<2*model.north_count
    result=np.zeros((len(feet),6,3))
    if np.any(disk):
        take=feet[disk];hemi=np.where(take<model.north_count,1.,-1.)
        values=O.actual_increment(model,model.z[take%model.north_count],
            model.coefficient_increment(direction))
        values[:,:,1]*=hemi[:,None];result[disk]=values
    result+=np.einsum("p,pnjc->njc",np.asarray(direction)[model.waist_parameter_indices],
        model.waist_columns_at_feet(feet))
    return result


def collar_contribution(model,z):
    base,H=model.carrier.collar(z)
    result=(1-H[:,:1,None])*base
    for j in range(2):result[:,1+j]-=H[:,1+j,None]*base[:,0]
    for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        result[:,3+k]-=(H[:,3+k,None]*base[:,0]+
            H[:,1+a,None]*base[:,1+b]+H[:,1+b,None]*base[:,1+a])
    return result


def add_column(matrix,values,column):
    value=np.asarray(values).ravel();rows=np.flatnonzero(value)
    return matrix+sparse.csc_matrix((value[rows],(rows,np.full(len(rows),column))),
        shape=matrix.shape)


def local_sparse(model,z,cfg,gamma=None,gamma_radius=None,center_gamma=None,center_gamma_radius=None):
    state=O.local_sparse(model,z,cfg,gamma,gamma_radius,center_gamma,center_gamma_radius)
    cols=model.waist_columns(z);focal=state["focal"];center=state["ball_center"];geom=state["geometry"]
    for p,column in enumerate(model.waist_parameter_indices):
        dW=cols[p];fields=focal.linear_fields(dW,0.);cf=center.linear_fields(dW,0.)
        _,scalar=geom.jvp(dW,0.)
        values=dict(focal=triplet(fields["linear_pencil_increment"]).reshape(len(z),6),
            quadratic=fields["convex_quadratic_coordinates"],tangent=fields["A"].reshape(len(z),4),
            world=dW[:,0],scalars=scalar/np.array([model.d,model.d,model.r]),
            center_linear=cf["center_linear_increment"][:,0],
            center_quadratic=cf["convex_quadratic_coordinates"])
        for name,value in values.items():state["jac"][name]=add_column(state["jac"][name],value,column)
    probe=.0001*np.sin(np.arange(model.size)+.4921)
    dW=direction_increment(model,z,probe);dd=float(probe[model.diameter_parameter_index])
    fields=focal.linear_fields(dW,.1*dd);cf=center.linear_fields(dW,.1*dd);_,scalar=geom.jvp(dW,dd)
    expected=dict(focal=triplet(fields["linear_pencil_increment"]).reshape(len(z),6),
        quadratic=fields["convex_quadratic_coordinates"],tangent=fields["A"].reshape(len(z),4),
        world=dW[:,0],scalars=scalar/np.array([model.d,model.d,model.r]),
        center_linear=cf["center_linear_increment"][:,0],
        center_quadratic=cf["convex_quadratic_coordinates"])
    errors={key:float(np.max(abs(state["jac"][key]@probe-value.ravel()),initial=0.))
        for key,value in expected.items()}
    if max(errors.values())>cfg["sparse_column_audit_tolerance"]:
        raise ArithmeticError(("The true closed-waist sparse columns disagree",errors))
    state["audit"].update({"with_true_waist_"+k:v for k,v in errors.items()})
    return state


def normal_derivative(W,sign,dW):
    cross=np.cross(W[:,1],W[:,2]);area=np.linalg.norm(cross,axis=1)
    n=cross/area[:,None]
    dc=np.cross(dW[:,1],W[:,2])+np.cross(W[:,1],dW[:,2])
    return sign[:,None]*(dc-n*dot(n,dc)[:,None])/area[:,None]


def pair_jacobian(model,full,pairs):
    J,rhs=O.pair_jacobian(model,full,pairs)
    if not pairs:return J,rhs
    feet=np.unique(np.asarray([(i,j) for _,i,j,_ in pairs],int).ravel())
    lookup={int(k):i for i,k in enumerate(feet)}
    W,sign=model.pose_six(feet,full);columns=model.waist_columns_at_feet(feet)
    for p,column in enumerate(model.waist_parameter_indices):
        dW=columns[p];dN=normal_derivative(W,sign,dW);values=[]
        for kind,i,j,_ in pairs:
            ii,jj=lookup[i],lookup[j];r=model.r
            if kind=="opposite":
                vector=full["E"][i]-full["C"][j]
                change=dW[ii,0]+r*dN[ii]-dW[jj,0]+r*dN[jj];denom=2*r
            elif kind=="inner":
                vector=full["C"][i]-full["X"][j]
                change=dW[ii,0]-r*dN[ii]-dW[jj,0];denom=r
            else:
                vector=full["E"][i]-full["X"][j]
                change=dW[ii,0]+r*dN[ii]-dW[jj,0];denom=r
            values.append(-float(dot(unit(vector[None])[0],change))/denom)
        J=add_column(J,np.asarray(values),column)
    return J,rhs


def contact_center_quadratics(model,full,pairs,cfg,pilot):
    selected=[];chosen=set();cutoff=cfg["minimum_reserved_contact_chord_factor"]*model.r
    for row,(kind,i,j,gap) in enumerate(pairs):
        if i==j or np.linalg.norm(full["X"][i]-full["X"][j])<cutoff:continue
        # Both disk and waist centers now move. No original-material foot is discarded.
        moving=(int(i),int(j)) if kind=="opposite" else (int(i),)
        selected.append((row,kind,moving));chosen.update(moving)
    feet=np.asarray(sorted(chosen),dtype=np.int64);count=len(feet)
    if not count:
        return dict(jac=sparse.csc_matrix((0,model.size)),feet=feet,selected=selected,
            lookup={},audit_error=0.)
    W,sign=model.pose_six(feet,full)
    focal=FiniteFocalReserve(W,model.r,cfg["focal_radius_upper_bound"],
        tangent_norm_bound=cfg["tangent_frobenius_trust"])
    center=FiniteBallCenterReserve(focal,outward_sign=sign,
        gamma=cfg["initial_center_gamma"],gamma_radius=cfg["initial_center_gamma_radius"])
    if pilot is not None:
        center.choose_majorizers_from_direction(direction_increment_at_feet(model,feet,pilot),
            .1*float(pilot[model.diameter_parameter_index]))
    disk=feet<2*model.north_count;take=feet[disk]
    hemi=np.where(take<model.north_count,1.,-1.)
    ids,weights=model.carrier.affine_basis(model.z[take%model.north_count])
    rows=[];cols=[];vals=[]
    for axis in range(3):
        for slot in range(ids.shape[1]):
            jj=np.full(count,-1,dtype=int);sg=np.zeros(count)
            jj[disk]=model.ids[ids[:,slot],axis]
            sg[disk]=model.signs[ids[:,slot],axis]*(hemi if axis==1 else 1.)
            dW=np.zeros_like(W);dW[disk,:,axis]=weights[:,:,slot]*sg[disk,None]
            value=center.linear_fields(dW,0.)["convex_quadratic_coordinates"]
            rr=np.arange(count)[:,None]*7+np.arange(7)[None]
            cc=np.broadcast_to(jj[:,None],rr.shape);keep=(cc>=0)&(value!=0)
            rows.append(rr[keep]);cols.append(cc[keep]);vals.append(value[keep])
    J=sparse.csc_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),
        shape=(count*7,model.size))
    dc=center.linear_fields(np.zeros_like(W),.1)["convex_quadratic_coordinates"]
    J=add_column(J,dc,model.diameter_parameter_index)
    for p,column in enumerate(model.waist_parameter_indices):
        value=center.linear_fields(model.waist_columns_at_feet(feet)[p],0.)["convex_quadratic_coordinates"]
        J=add_column(J,value,column)
    probe=.0001*np.sin(np.arange(model.size)+.7189)
    exact=center.linear_fields(direction_increment_at_feet(model,feet,probe),
        .1*float(probe[model.diameter_parameter_index]))["convex_quadratic_coordinates"].ravel()
    error=float(np.max(abs(J@probe-exact),initial=0.))
    if error>cfg["sparse_column_audit_tolerance"]:
        raise ArithmeticError(("Moving disk/waist contact-center columns disagree",error))
    return dict(jac=J,feet=feet,selected=selected,lookup={int(k):j for j,k in enumerate(feet)},
        audit_error=error,actual_moving_waist_centers=int(np.sum(~disk)))


def audit_true_waist_parameter_columns(model,full,cfg,out):
    old=model.waist_parameters.copy();direction=np.array([.002,-.003])
    columns=model.waist_columns(model.z)
    score=np.max(abs(columns),axis=(0,2,3))
    take=np.unique(np.r_[np.linspace(0,len(model.z)-1,23,dtype=int),np.argsort(score)[-24:]])
    z=model.z[take];expected=np.einsum("p,pnjc->njc",direction,model.waist_columns(z))
    pair_rows=[];n=len(full["X"]);north=model.north_count
    waist_ids=2*north+np.arange(0,len(model.angles),max(1,len(model.angles)//12))
    for j,i in enumerate(waist_ids):
        other=int(take[j%len(take)])
        for kind in ("opposite","inner","outer"):pair_rows.append((kind,int(i),other,0.))
    J,_=pair_jacobian(model,full,pair_rows)
    predicted=-np.asarray(J[:,model.waist_parameter_indices]@direction).ravel()
    feet=np.unique(np.asarray([(i,j) for _,i,j,_ in pair_rows],int).ravel())
    lookup={int(k):i for i,k in enumerate(feet)}
    def actual_pair_values():
        W,sg=model.pose_six(feet)
        N=sg[:,None]*unit(np.cross(W[:,1],W[:,2]));C=W[:,0]-model.r*N;E=W[:,0]+model.r*N
        result=[]
        for kind,i,j,_ in pair_rows:
            ii,jj=lookup[i],lookup[j]
            if kind=="opposite":result.append((np.linalg.norm(E[ii]-C[jj])-2*model.r)/(2*model.r))
            elif kind=="inner":result.append((np.linalg.norm(C[ii]-W[jj,0])-model.r)/model.r)
            else:result.append((np.linalg.norm(E[ii]-W[jj,0])-model.r)/model.r)
        return np.asarray(result)
    jet_errors=[];pair_errors=[];steps=(.03,.01,.003)
    try:
        for epsilon in steps:
            model.set_waist_parameters(old+epsilon*direction)
            plus=model.carrier.evaluate(z);pv=actual_pair_values()
            model.set_waist_parameters(old-epsilon*direction)
            minus=model.carrier.evaluate(z);mv=actual_pair_values()
            jet_errors.append(float(np.max(abs((plus-minus)/(2*epsilon)-expected)/np.maximum(1.,abs(expected)))))
            pair_errors.append(float(np.max(abs((pv-mv)/(2*epsilon)-predicted))))
    finally:model.set_waist_parameters(old)
    limit=cfg["metric_finite_difference_tolerance"]
    if min(jet_errors)>limit or min(pair_errors)>limit:
        raise ArithmeticError(("Actual nonlinear closed-waist finite differences failed",jet_errors,pair_errors))
    report=dict(parameters=old.tolist(),material_period=model.period,steps=list(steps),
        actual_closed_waist_six_jet_errors=jet_errors,actual_moving_waist_pair_errors=pair_errors,
        independent_actual_nonlinear_profile_values=True,
        moving_waist_feet_priced_in_all_three_signed_ball_rows=True,
        old_D_or_soft_column_audit_repeated=False,
        original_metric_finite_difference_tolerance=limit)
    save(out/"new-true-closed-waist-and-moving-contact-derivative-audit.json",report)
    emit("ACTUAL_C2_DISK_NEW_TRUE_WAIST_PARAMETER_DERIVATIVE_AUDIT",**report)
