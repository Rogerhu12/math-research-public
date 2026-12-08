"""Continue the actual retained sphere with a genuinely free polar disk in
physical position, spherical coordinates, and the common radial metric.

Every cone direction is checked on the entire actual field before line search.
Missing full-field metric/geometry stations are exchanged at the same parameter
base. Complete prior physical steps and harmonic solves are restored, not replayed.
"""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy import sparse
import clarabel
import actual_face_orientation as FO
import joint_carrier_solve as S
import canonical_physical_base as C
from free_hard_modulus import JointFreeModulusMetric as JointRotationalMetric
from joint_rotational_metric import sphere_six,normalized_first_jvp
from open_polar_kernel import PolarFreeModulusRadial as HardLockedRadialDensity
from open_polar_kernel import open_polar_atlas,audit_new_polar_kernel
from released_darboux_caps import ReleasedDarbouxSpindleCaps
from released_waist_shoulders import ReleasedStrongWaistShoulders
from reference_build import named

def dot(a,b):return np.einsum("...i,...i->...",a,b)
def row_norm(x):return np.linalg.norm(x.reshape(len(x),-1),axis=1)
def largest_ids(score,count):
    count=min(int(count),len(score))
    if count==0:return np.zeros(0,int)
    return np.argsort(score)[-count:]

def restored_material_ids(values):
    raw=np.asarray(values)
    ids=raw.astype(np.int64)
    if np.any(raw!=ids):raise ValueError("A retained station index is not an integer")
    return ids

def material_cut_groups(nr,na):
    # These labels diversify the finite cone working set. They are not used
    # to remove any station from the full linear or nonlinear acceptance test.
    if na%4:raise ValueError("The retained angular grid needs four complete quadrants")
    ii,jj=np.indices((nr,na))
    jj=jj%(na//2);jj=np.minimum(jj,na//2-jj)
    ii=np.minimum(ii,nr-1-ii)
    ring=(ii*(na//4+1)+jj).ravel()
    return np.r_[ring,int(ring.max())+1,int(ring.max())+2]

def representative_sites(ids,score,groups):
    ids=np.unique(np.asarray(ids,int))
    if not len(ids):return ids
    order=ids[np.argsort(score[ids],kind="stable")[::-1]]
    _,first=np.unique(groups[order],return_index=True)
    return np.sort(order[np.sort(first)])

class Model(C.RingModel):
    def __init__(self,data,atlas,cfg):
        self.polar_atlas,self.polar_mask_raw,self.material_polar_rho2,self.polar_release_report=open_polar_atlas(
            atlas,cfg["_released_cap_cache_path"],cfg["polar_support_radius"])
        atlas=self.polar_atlas
        super().__init__(data,atlas,cfg)
        # Seed actual positive-octant polar world points as well as the original
        # global orbit selection.  The new columns are evaluated in all six
        # true source derivatives, rather than a row-only mask approximation.
        allowed=(self.polar_mask_raw[:,0,0]>.02)&np.all(self.W[:,0]>=-1e-10,axis=1)
        candidates=self.W[allowed,0]
        if not len(candidates):raise ArithmeticError("The newly free true polar disk supplied no world orbit")
        bins=np.floor(candidates/cfg["polar_orbit_grid"]).astype(np.int64)
        _,keep=np.unique(bins,axis=0,return_index=True)
        candidates=candidates[keep]
        extra=candidates[C.farthest_indices(candidates,min(len(candidates),cfg["additional_polar_orbits"]))]
        all_orbits=np.concatenate([self.orbits,extra])
        _,keep=np.unique(np.round(all_orbits,12),axis=0,return_index=True)
        self.orbits=all_orbits[np.sort(keep)]
        self.basis=S.SymmetricMaskedBasis(self.W,self.mask,self.orbits,cfg["basis_radius"])
        self.scales=C.covariant_column_scales(self.basis,self.W)
        self.nf=int(np.prod(self.basis.shape))
        self.polar_release_report.update(additional_selected_polar_orbits=len(extra),complete_orbit_count=len(self.orbits))
        qr=np.concatenate([np.asarray(atlas["Q_six_global_rows"]).reshape(-1,6,3),
                           np.asarray(atlas["Q_pole_six"])])
        if qr.shape!=self.raw.shape:raise ValueError("The full physical and Q charts differ")
        self.Y=S.transform_six(qr,self.L)
        self.radial=HardLockedRadialDensity(self.P,atlas,support_radius=cfg["polar_support_radius"],
            powers=tuple(cfg["polar_density_powers"]));self.nafree=self.radial.count
        self.radial_scale=float(cfg["radial_parameter_scale"])
        self.qscales=np.empty(self.basis.shape)
        for xyz,B in enumerate(self.basis.matrices):
            maximum=np.max(np.stack([abs(B[j]).max(axis=0).toarray().ravel() for j in (0,1,2)]),axis=0)
            self.qscales[:,xyz]=cfg["coordinate_parameter_scale"]/np.maximum(maximum,.05)
        self.cap=ReleasedDarbouxSpindleCaps(cfg["_released_cap_cache_path"],
            order=cfg["released_cap_darboux_order"],ray_nodes=cfg["released_cap_ray_nodes"],
            dirichlet_tolerance=cfg["released_cap_darboux_tolerance"])
        self.nc=4
        self.cut_groups=material_cut_groups(self.nr,self.na)
        if self.cap.stations!=self.n:raise ValueError("The released cap uses a different whole material ordering")
        self.cap_base=np.asarray(data["released_cap_parameters"] if "released_cap_parameters" in data.files
                                 else cfg["starting_cap_parameters"],float)
        self.cap_scales=np.asarray(cfg["released_cap_parameter_scales"],float)
        if self.cap_base.shape!=(self.nc,) or self.cap_scales.shape!=(self.nc,):raise ValueError("Four cap parameters are required")
        self.cap_reference=self.cap.evaluate(*self.cap_base,stations=self.cap.active)[0]
        self.cap_full_key=None;self.cap_full_value=None;self.cap_full_report=None;self.actual_cap_report=None
        self.nw=2
        self.waist=ReleasedStrongWaistShoulders(cfg["_released_waist_cache_path"],
            angular_nodes=cfg["released_waist_angular_nodes"],max_step=cfg["released_waist_maximum_radial_step"])
        if self.waist.stations!=self.n:raise ValueError("The two waist parameters use a different original material ordering")
        self.waist_base=np.asarray(data["released_closed_waist_parameters"] if "released_closed_waist_parameters" in data.files
                                  else cfg["starting_closed_waist_parameters"],float)
        self.waist_scales=np.asarray(cfg["released_waist_parameter_scales"],float)
        if self.waist_base.shape!=(2,) or self.waist_scales.shape!=(2,):raise ValueError("Two closed-waist parameters are required")
        self.waist_reference=self.waist.evaluate(*self.waist_base,stations=self.waist.active)[0]
        self.waist_full_key=None;self.waist_full_value=None;self.waist_full_report=None;self.actual_waist_report=None
        self.size=2*self.nf+self.nafree+self.nw+self.nc+1
        self.qbase=sphere_six(self.Y)[0]
        orient=dot(self.qbase[:,0],np.cross(self.qbase[:,1],self.qbase[:,2]))
        self.qsign=float(np.sign(np.median(orient)));self.qarea0=self.qsign*orient
        if self.qarea0.min()<=0:raise ArithmeticError("The retained actual C2 chart has a nonpositive differential")
        if self.weights.min()<=0:raise ArithmeticError("All physical material weights must be positive")
        region=np.asarray(data["hard_region"]).reshape(-1)
        self.positive_hard=np.r_[region==3,[True,True]]
        if len(self.positive_hard)!=self.n:raise ValueError("Incorrect complete hard-region array")
        self.fixed_negative_and_waist=self.hard&~self.positive_hard
        wall_y=np.asarray(data["upper_wall_y"]);distance=abs(np.arange(self.nr)-self.nr//2)
        yy=np.full(self.nr,np.inf);on_wall=distance<len(wall_y);yy[on_wall]=wall_y[distance[on_wall]]
        material_s=np.asarray(data["material_s"])
        weak=abs(np.remainder(material_s,self.P/2)-self.P/4)<=3.10
        self.unchanged_weak_seat=np.r_[((yy[:,None]<=1.08)&weak[None,:]).ravel(),False,False]
    def cap_parameters(self,z):
        return self.cap_base+self.cap_scales*np.asarray(z)[-self.nc-1:-1]
    def cap_data(self,z,ids=None):
        parameters=self.cap_parameters(z);key=tuple(parameters)
        if ids is None and self.cap_full_key==key:
            self.actual_cap_report=self.cap_full_report
            return self.cap_full_value
        stations=np.arange(self.n) if ids is None else np.asarray(ids,int)
        change,*columns=self.cap.evaluate(*parameters,stations=stations)
        source=self.cap.lookup[stations];valid=source>=0
        change[valid]-=self.cap_reference[source[valid]]
        L=self.L[stations]
        value=tuple(S.transform_six(v,L) for v in (change,*columns))
        if ids is None:
            self.cap_full_key=key;self.cap_full_value=value
            self.cap_full_report=dict(self.cap.last_report);self.actual_cap_report=self.cap_full_report
        return value
    def waist_parameters(self,z):
        start=2*self.nf+self.nafree
        return self.waist_base+self.waist_scales*np.asarray(z)[start:start+self.nw]
    def waist_data(self,z,ids=None):
        parameters=self.waist_parameters(z);key=tuple(parameters)
        if ids is None and self.waist_full_key==key:
            self.actual_waist_report=self.waist_full_report
            return self.waist_full_value
        stations=np.arange(self.n) if ids is None else np.asarray(ids,int)
        change,*columns=self.waist.evaluate(*parameters,stations=stations)
        source=self.waist.lookup[stations];valid=source>=0
        change[valid]-=self.waist_reference[source[valid]]
        value=tuple(S.transform_six(v,self.L[stations]) for v in (change,*columns))
        self.actual_waist_report=dict(self.waist.last_report)
        if ids is None:
            self.waist_full_key=key;self.waist_full_value=value;self.waist_full_report=dict(self.actual_waist_report)
        return value
    def split(self,z):
        z=np.asarray(z)
        A=z[:self.nf].reshape(self.basis.shape)*self.scales
        B=z[self.nf:2*self.nf].reshape(self.basis.shape)*self.qscales
        a=z[2*self.nf:2*self.nf+self.nafree]*self.radial_scale
        d=self.d0+self.cfg["diameter_parameter_scale"]*z[-1]
        return A,B,a,d
    def variation(self,dz,z):
        A,B,a,d=self.split(dz);_,*columns=self.cap_data(z)
        dc=self.cap_scales*np.asarray(dz)[-self.nc-1:-1]
        _,*waist_columns=self.waist_data(z);start=2*self.nf+self.nafree
        dw=self.waist_scales*np.asarray(dz)[start:start+self.nw]
        physical=self.basis.eval(A)+sum(v*c for v,c in zip(dc,columns))+sum(v*c for v,c in zip(dw,waist_columns))
        return physical,self.basis.eval(B),a,d-self.d0
    def full(self,z):
        A,B,a,d=self.split(z);change=self.cap_data(z)[0]+self.waist_data(z)[0]
        F=self.W+self.basis.eval(A)+change;Y=self.Y+self.basis.eval(B)
        metric=JointRotationalMetric(F,Y,self.radial,a,self.weights)
        geometry=self.geometry.linearize(F,d)
        return F,Y,metric,geometry
    def transpose(self,cf,cq,ca,cd,cap_load,waist_load):
        return np.r_[(cf*self.scales).ravel(),(cq*self.qscales).ravel(),
                      ca*self.radial_scale,np.asarray(waist_load)*self.waist_scales,
                      np.asarray(cap_load)*self.cap_scales,cd*self.cfg["diameter_parameter_scale"]]

class View:
    def __init__(self,M,mi,gi):
        self.model=M;self.mi=np.unique(np.asarray(mi,int));self.gi=np.unique(np.asarray(gi,int))
        self.Bm=M.basis.subset(self.mi);self.Bg=M.basis.subset(self.gi)
        self.cap_key=None;self.waist_key=None
    def caps(self,z):
        key=tuple(self.model.cap_parameters(z))
        if key!=self.cap_key:
            self.cm=self.model.cap_data(z,self.mi);self.cg=self.model.cap_data(z,self.gi);self.cap_key=key
        return self.cm,self.cg
    def waists(self,z):
        key=tuple(self.model.waist_parameters(z))
        if key!=self.waist_key:
            self.wm=self.model.waist_data(z,self.mi);self.wg=self.model.waist_data(z,self.gi);self.waist_key=key
        return self.wm,self.wg
    def fields(self,z):
        M=self.model;A,B,a,d=M.split(z);cm,cg=self.caps(z);wm,wg=self.waists(z)
        return M.W[self.mi]+self.Bm.eval(A)+cm[0]+wm[0],M.Y[self.mi]+self.Bm.eval(B),a,M.W[self.gi]+self.Bg.eval(A)+cg[0]+wg[0],d
    def variation(self,dz,z):
        M=self.model;A,B,a,d=M.split(dz);cm,cg=self.caps(z);wm,wg=self.waists(z)
        dc=M.cap_scales*np.asarray(dz)[-M.nc-1:-1]
        start=2*M.nf+M.nafree;dw=M.waist_scales*np.asarray(dz)[start:start+M.nw]
        fm=self.Bm.eval(A)+sum(v*c for v,c in zip(dc,cm[1:]))+sum(v*c for v,c in zip(dw,wm[1:]))
        fg=self.Bg.eval(A)+sum(v*c for v,c in zip(dc,cg[1:]))+sum(v*c for v,c in zip(dw,wg[1:]))
        return fm,self.Bm.eval(B),a,fg,d-M.d0
    def transpose(self,lf,ly,la,lg,ld,z):
        cm,cg=self.caps(z);wm,wg=self.waists(z)
        cap_load=[np.sum(lf*cm[j])+np.sum(lg*cg[j]) for j in range(1,self.model.nc+1)]
        waist_load=[np.sum(lf*wm[j])+np.sum(lg*wg[j]) for j in range(1,self.model.nw+1)]
        return self.model.transpose(self.Bm.transpose(lf)+self.Bg.transpose(lg),
                                    self.Bm.transpose(ly),la,ld,cap_load,waist_load)

def coordinate_scalars(metric,M,ids):
    Q=metric.Q
    area=M.qsign*dot(Q[:,0],np.cross(Q[:,1],Q[:,2]))/M.qarea0[ids]
    return np.r_[M.cfg["sphere_area_fraction_floor"]-area,
                 M.cfg["coordinate_normalizer_floor"]**2-dot(metric.Y[:,0],metric.Y[:,0])]

def coordinate_derivatives(metric,M,ids,dY,da):
    dQ=metric.coordinate_jvp(dY,da)
    q,q1,q2=[metric.Q[:,j] for j in range(3)]
    ar=M.qsign*(dot(dQ[:,0],np.cross(q1,q2))+dot(q,np.cross(dQ[:,1],q2)+np.cross(q1,dQ[:,2])))/M.qarea0[ids]
    normalizer=-2*dot(metric.Y[:,0],dY[:,0])
    dh=metric.hz*dQ[:,0,1]+metric.design@da
    return dQ,np.r_[-ar,normalizer],dh

class State:
    def __init__(self,V,z):
        self.view=V;M=V.model;self.z=np.asarray(z)
        self.F,self.Y,self.a,self.Fg,self.d=V.fields(z)
        self.metric=JointRotationalMetric(self.F,self.Y,M.radial,self.a)
        self.geometry=M.geometry.linearize(self.Fg,self.d,stations=V.gi)
        self.mt=C.triplet(self.metric.common.R)
        self.gt=C.triplet(self.geometry.matrices).reshape(-1,3)
        self.sc=np.r_[(self.geometry.scalars/M.scalar_scales).ravel(),coordinate_scalars(self.metric,M,V.mi)]
    def derivative(self,dz):
        V=self.view;M=V.model
        dF,dY,da,dG,dd=V.variation(dz,self.z)
        jm=C.symmetric_triplet(self.metric.jvp(dF,dY,da)/self.metric.common.sqrt_weight[:,None])
        gp,gs=self.geometry.jvp(dG,dd)
        dQ,qc,dh=coordinate_derivatives(self.metric,M,V.mi,dY,da)
        return dict(metric=jm.ravel(),geometry=C.triplet(gp).ravel(),
                    scalars=np.r_[(gs/M.scalar_scales).ravel(),qc],
                    world=dG[:,0].ravel(),physical_first=dG[:,1:3].ravel(),
                    coordinate_position=dQ[:,0].ravel(),
                    coordinate_first=(self.metric.root_density[:,None,None]*dQ[:,1:3]).ravel(),
                    log_density=dh)
    def audit(self):
        M=self.view.model;rng=np.random.default_rng(202612071716)
        dz=.01*rng.normal(size=M.size)
        dF,dY,da,dG,dd=self.view.variation(dz,self.z)
        ml=rng.normal(size=self.metric.residual().shape)
        gl=rng.normal(size=self.geometry.matrices.shape);sl=rng.normal(size=self.geometry.scalars.shape)
        gp,gs=self.geometry.jvp(dG,dd)
        left=float(np.sum(ml*self.metric.jvp(dF,dY,da))+np.sum(gl*gp)+np.sum(sl*gs))
        lf,ly,la=self.metric.vjp(ml);lg,ld=self.geometry.vjp(gl,sl)
        right=float(self.view.transpose(lf,ly,la,lg,ld,self.z)@dz)
        adj=abs(left-right)/max(1.,abs(left),abs(right))
        der=self.derivative(dz)
        target=np.r_[der["metric"],der["geometry"],der["scalars"]]
        fd=[]
        for h in (2e-5,5e-6,1e-6):
            plus=State(self.view,self.z+h*dz);minus=State(self.view,self.z-h*dz)
            a=np.r_[plus.mt.ravel(),plus.gt.ravel(),plus.sc]
            b=np.r_[minus.mt.ravel(),minus.gt.ravel(),minus.sc]
            fd.append(dict(step=h,relative_error=float(np.linalg.norm((a-b)/(2*h)-target)/max(np.linalg.norm(target),1e-30))))
        if adj>2e-8 or min(v["relative_error"] for v in fd)>3e-5:
            raise ArithmeticError(("The new complete F/Q/hard-radial/capsule chain failed its audit",adj,fd))
        return dict(adjoint_relative_error=adj,centered_parameter_derivatives=fd,
                    exact_hard_radial_values_and_first_derivatives_included=True,
                    nonlinear_common_metric_cap_parameters_included=True,
                    true_coordinate_and_density_modulus_paths_included=True)

def norm_cone_rows(J,width,limit):
    """Each consecutive width-vector J*d has norm at most limit."""
    count=J.shape[0]//width
    if count*width!=J.shape[0]:raise ValueError("Incorrect true norm-cone block")
    q=J.tocoo()
    row=(q.row//width)*(width+1)+1+q.row%width
    A=sparse.csc_matrix((-q.data,(row,q.col)),shape=(count*(width+1),J.shape[1]+1))
    rhs=np.zeros(count*(width+1));rhs[::width+1]=limit
    return A,rhs,[clarabel.SecondOrderConeT(width+1) for _ in range(count)]

def cone_direction(state,cfg):
    started=time.perf_counter();V=state.view;M=V.model;n=M.size;m=len(V.mi)
    keys=("metric","geometry","scalars","world","physical_first",
          "coordinate_position","coordinate_first","log_density")
    columns={key:[] for key in keys};unit=np.zeros(n)
    for k in range(n):
        unit[k]=1.;d=state.derivative(unit)
        for key in keys:columns[key].append(sparse.csc_matrix(d[key][:,None]))
        unit[k]=0.
    jac={key:sparse.hstack(columns[key],format="csc") for key in keys}
    del columns
    probe=np.sin(np.arange(n)+.71)/np.sqrt(n);direct=state.derivative(probe)
    multiplication={key:float(np.max(abs(jac[key]@probe-direct[key]),initial=0)) for key in keys}
    if max(multiplication.values())>cfg["jacobian_column_audit_tolerance"]:
        raise ArithmeticError(("The joint full columns disagree with the independent JVP",multiplication))
    metric_j=jac["metric"];geo_j=jac["geometry"];scalar_j=jac["scalars"]
    norm=np.sqrt(np.asarray(metric_j.power(2).sum(axis=0)).ravel()/max(1,metric_j.shape[0])+
                 np.asarray(geo_j.power(2).sum(axis=0)).ravel()/max(1,geo_j.shape[0])+
                 np.asarray(scalar_j.power(2).sum(axis=0)).ravel()/max(1,scalar_j.shape[0]))
    scale=np.minimum(cfg["cone_maximum_right_scale"],1/np.maximum(norm,cfg["cone_column_floor"]))
    for key in keys:jac[key]=(jac[key]@sparse.diags(scale)).tocsc()
    J=jac["metric"];A=jac["geometry"];B=jac["scalars"]
    g=len(state.gt)
    tau=sparse.csc_matrix((-np.ones(m),(3*np.arange(m),np.zeros(m,int))),shape=(3*m,1))
    blocks=[sparse.hstack([-J,tau],format="csc"),sparse.hstack([J,tau],format="csc"),
            sparse.hstack([-A,sparse.csc_matrix((3*g,1))],format="csc")]
    rhs=[state.mt.ravel(),-state.mt.ravel(),state.gt.ravel()]
    cones=[clarabel.SecondOrderConeT(3) for _ in range(2*m+g)]
    trusts=[("world",3,cfg["world_step_trust"]),("physical_first",6,cfg["first_jet_step_trust"]),
            ("coordinate_position",3,cfg["coordinate_position_trust"]),
            ("coordinate_first",6,cfg["coordinate_first_jet_trust"])]
    for key,width,limit in trusts:
        ma,rr,cc=norm_cone_rows(jac[key],width,limit);blocks.append(ma);rhs.append(rr);cones.extend(cc)
    scalar_blocks=[sparse.hstack([B,sparse.csc_matrix((len(state.sc),1))],format="csc")]
    scalar_rhs=[-state.sc]
    H=sparse.hstack([jac["log_density"],sparse.csc_matrix((m,1))],format="csc")
    scalar_blocks.extend([H,-H]);scalar_rhs.extend([np.full(m,cfg["log_density_step_trust"])]*2)
    box=sparse.hstack([sparse.eye(n,format="csc"),sparse.csc_matrix((n,1))],format="csc")
    scalar_blocks.extend([box,-box]);scalar_rhs.extend([np.full(n,cfg["cone_scaled_parameter_box"])]*2)
    diameter=np.zeros((4,n+1));dd=M.cfg["diameter_parameter_scale"]*scale[-1]
    diameter[:,n-1]=[dd,-dd,dd,-dd]
    scalar_blocks.append(sparse.csc_matrix(diameter))
    scalar_rhs.append(np.array([cfg["maximum_diameter_epigraph"]-state.d,
                               state.d-cfg["minimum_diameter_epigraph"],
                               cfg["diameter_step_trust"],cfg["diameter_step_trust"]]))
    cap_rows=np.zeros((4*M.nc,n+1));cap_rhs=[]
    current_caps=M.cap_parameters(state.z)
    lower=np.asarray(cfg["released_cap_lower_bounds"]);upper=np.asarray(cfg["released_cap_upper_bounds"])
    for j in range(M.nc):
        cc=M.cap_scales[j]*scale[n-M.nc-1+j]
        cap_rows[4*j:4*j+4,n-M.nc-1+j]=[cc,-cc,cc,-cc]
        cap_rhs.extend([upper[j]-current_caps[j],current_caps[j]-lower[j],
                        cfg["released_cap_step_trust"][j],cfg["released_cap_step_trust"][j]])
    scalar_blocks.append(sparse.csc_matrix(cap_rows));scalar_rhs.append(np.asarray(cap_rhs))
    waist_rows=np.zeros((4*M.nw,n+1));waist_rhs=[]
    current_waist=M.waist_parameters(state.z)
    lower=np.asarray(cfg["released_waist_lower_bounds"]);upper=np.asarray(cfg["released_waist_upper_bounds"])
    for j in range(M.nw):
        k=2*M.nf+M.nafree+j;ww=M.waist_scales[j]*scale[k]
        waist_rows[4*j:4*j+4,k]=[ww,-ww,ww,-ww]
        waist_rhs.extend([upper[j]-current_waist[j],current_waist[j]-lower[j],
                          cfg["released_waist_step_trust"][j],cfg["released_waist_step_trust"][j]])
    scalar_blocks.append(sparse.csc_matrix(waist_rows));scalar_rhs.append(np.asarray(waist_rhs))
    modulus_rows=np.zeros((4,n+1))
    modulus_index=2*M.nf+M.nafree-1
    ma=M.radial_scale*scale[modulus_index]
    modulus_rows[:,modulus_index]=[ma,-ma,ma,-ma]
    alpha=float(state.a[-1])
    scalar_blocks.append(sparse.csc_matrix(modulus_rows))
    scalar_rhs.append(np.array([cfg["maximum_modulus_increment"]-alpha,
                                alpha-cfg["minimum_modulus_increment"],
                                cfg["modulus_step_trust"],cfg["modulus_step_trust"]]))
    scalar=sparse.vstack(scalar_blocks,format="csc");br=np.concatenate(scalar_rhs)
    blocks.append(scalar);rhs.append(br);cones.append(clarabel.NonnegativeConeT(len(br)))
    matrix=sparse.vstack(blocks,format="csc");right=np.concatenate(rhs)
    quadratic=sparse.diags(np.r_[np.full(n,cfg["cone_step_penalty"]),0.],format="csc")
    objective=np.zeros(n+1);objective[-1]=1.
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=cfg["cone_iterations"]
    settings.tol_gap_abs=settings.tol_gap_rel=settings.tol_feas=cfg["cone_tolerance"]
    solution=clarabel.DefaultSolver(quadratic,objective,matrix,right,cones,settings).solve()
    report=dict(status=str(solution.status),parameters=n,physical_parameters=M.nf,
                coordinate_parameters=M.nf,free_internal_radial_parameters=M.radial.internal_count,free_polar_radial_parameters=M.radial.polar_count,free_conformal_modulus_parameters=1,free_diameter_parameters=1,
                released_positive_cap_parameters=M.nc,actual_cap_parameters=M.cap_parameters(state.z).tolist(),
                metric_sites=m,geometry_sites=len(V.gi),all_geometry_psd_cones=g,
                matrix_rows=int(matrix.shape[0]),matrix_nonzeros=int(matrix.nnz),
                full_column_jvp_errors=multiplication,
                right_scale_range=[float(scale.min()),float(scale.max())],
                true_physical_and_coordinate_trust_norms_in_the_cone=True,
                seconds=time.perf_counter()-started)
    if solution.x is None or str(solution.status) not in ("Solved","AlmostSolved"):
        return None,report
    x=np.asarray(solution.x);direction=x[:-1]*scale;bound=float(x[-1])
    pred=state.mt+(J@x[:-1]).reshape(m,3)
    pg=state.gt+(A@x[:-1]).reshape(g,3)
    tests={"metric":float(np.max(abs(pred[:,0])+row_norm(pred[:,1:])-bound)),
           "geometry":float(np.max(row_norm(pg[:,1:])-pg[:,0])),
           "all_scalar_rows":float(np.max(scalar@x-br))}
    for key,width,limit in trusts:
        tests[key]=float(np.max(row_norm((jac[key]@x[:-1]).reshape(-1,width))-limit))
    worst=max(0.,*tests.values())
    report.update(predicted_full_log_bound=bound,maximum_original_unscaled_violation=worst,
                  original_cone_checks=tests,seconds=time.perf_counter()-started)
    if worst>cfg["cone_raw_tolerance"]:
        raise ArithmeticError(("An original joint cone constraint failed",report))
    return direction,report

def full_state(M,z,cfg,mesh=True):
    F,Y,metric,geo=M.full(z)
    geometry,gscore=C.geometry_report(geo,M)
    Q=metric.Q
    qarea=M.qsign*dot(Q[:,0],np.cross(Q[:,1],Q[:,2]))/M.qarea0
    qc=coordinate_scalars(metric,M,np.arange(M.n))
    qscore=np.maximum(qc[:M.n],qc[M.n:])
    report=dict(metric=metric.common.diagnostics(),geometry=geometry,
        chart=dict(minimum_relative_oriented_area=float(qarea.min()),
                   minimum_normalizer=float(metric.length.min()),
                   maximum_coordinate_inequality_violation=float(np.maximum(qscore,0).max())),
        log_density_range=[float(metric.h.min()),float(metric.h.max())],
        hard_physical_six_difference=float(abs(F[M.hard]-M.W[M.hard]-M.cap_data(z)[0][M.hard]-M.waist_data(z)[0][M.hard]).max(initial=0)),
        expected_negative_and_waist_six_residual=float(abs(F[M.fixed_negative_and_waist]-M.W[M.fixed_negative_and_waist]-M.waist_data(z)[0][M.fixed_negative_and_waist]).max(initial=0)),
        unchanged_true_weak_seat_six_difference=float(abs(F[M.unchanged_weak_seat]-M.W[M.unchanged_weak_seat]).max(initial=0)),
        released_closed_waist_parameters=M.waist_parameters(z).tolist(),
        actual_waist_closure_report=M.actual_waist_report,
        released_positive_cap_parameters=M.cap_parameters(z).tolist(),
        positive_cap_world_displacement=float(row_norm(M.cap_data(z)[0][M.positive_hard,0]).max(initial=0)),
        actual_cap_darboux_report=M.actual_cap_report,
        hard_coordinate_six_difference=float(abs(metric.Q0[M.hard]-M.qbase[M.hard]).max(initial=0)),
        hard_coordinate_comparison_uses_the_unwarped_material_field=True,
        actual_annulus_modulus=M.radial.reference_c*np.exp(metric.coeff[-1]),
        annulus_modulus_increment=float(metric.coeff[-1]),
        hard_relative_metric_error=float(abs(metric.common.ce[M.hard]-1).max(initial=0)),
        polar_density_coefficients=M.radial.snapshot(metric.coeff)["polar_density_coefficients"].tolist(),
        full_metric_error_on_the_released_polar_disk=float(abs(metric.common.ce[M.polar_mask_raw[:,0,0]>0]-1).max(initial=0)),
        additional_polar_physical_and_coordinate_six_jets_at_the_poles=float(max(
            abs(F[-2:]-M.W[-2:]-M.cap_data(z)[0][-2:]-M.waist_data(z)[0][-2:]).max(initial=0),
            abs(Y[-2:]-M.Y[-2:]).max(initial=0))))
    if mesh:
        report.update(C.physical_mesh_report(F,geo.N,M.faces))
        signed=M.qsign*S.sphere_area(Q[:,0],M.faces)
        report["chart"].update(nonpositive_faces=int((signed<=0).sum()),
                              minimum_oriented_face_area=float(signed.min()),
                              absolute_degree=float(signed.sum()/(4*np.pi)))
    return dict(F=F,Y=Y,metric=metric,geometry=geo,report=report,parameters=np.array(z,copy=True),
                error=abs(metric.common.loge).max(axis=1),gscore=gscore,qscore=qscore)

def full_linear_check(M,full,direction,bound,cfg):
    """A new differential query on every saved actual material station."""
    dF,dY,da,dd=M.variation(direction,full["parameters"]);metric=full["metric"];geo=full["geometry"]
    derivative=metric.jvp(dF,dY,da)/metric.common.sqrt_weight[:,None]
    pred=C.triplet(metric.common.R)+C.symmetric_triplet(derivative)
    logscore=abs(pred[:,0])+row_norm(pred[:,1:])-bound
    choices=geo.directional_choices(dF,dd)
    gp,gs=geo.jvp(dF,dd,choices=choices)
    base=C.triplet(geo.matrices);variation=C.triplet(gp)
    pend=base+variation
    matrix_score=(row_norm(pend.reshape(-1,3)[:,1:])-pend[...,0].ravel()).reshape(M.n,3).max(axis=1)
    scalar_score=((geo.scalars+gs)/M.scalar_scales).max(axis=1)
    world=row_norm(dF[:,0]);first=row_norm(dF[:,1:3])
    geometry_score=np.maximum.reduce([matrix_score,scalar_score,
             world-cfg["world_step_trust"],first-cfg["first_jet_step_trust"]])
    dQ,qder,dh=coordinate_derivatives(metric,M,np.arange(M.n),dY,da)
    qc=coordinate_scalars(metric,M,np.arange(M.n))+qder
    qpos=row_norm(dQ[:,0]);qfirst=row_norm(metric.root_density[:,None,None]*dQ[:,1:3])
    metric_score=np.maximum.reduce([logscore,qc[:M.n],qc[M.n:],
        qpos-cfg["coordinate_position_trust"],qfirst-cfg["coordinate_first_jet_trust"],
        abs(dh)-cfg["log_density_step_trust"]])
    # A full-field linear feasible factor is retained if exchange hits its
    # finite limit. Scalar and true norm constraints are handled directly.
    factor=1.
    for maximum,limit in [(world.max(),cfg["world_step_trust"]),(first.max(),cfg["first_jet_step_trust"]),
                          (qpos.max(),cfg["coordinate_position_trust"]),(qfirst.max(),cfg["coordinate_first_jet_trust"]),
                          (abs(dh).max(),cfg["log_density_step_trust"]),(abs(dd),cfg["diameter_step_trust"])]:
        factor=min(factor,limit/max(float(maximum),1e-30))
    qb=coordinate_scalars(metric,M,np.arange(M.n))
    for b,d in [(geo.scalars.ravel(),gs.ravel()),(qb,qder)]:
        rising=d>0
        if np.any(rising):factor=min(factor,float(np.min((cfg["actual_geometry_tolerance"]-b[rising])/d[rising])))
    factor=max(0.,min(1.,factor))
    def matrix_bad(a):
        T=base+a*variation
        return float(np.max(np.linalg.norm(T[...,1:],axis=-1)-T[...,0]))
    if matrix_bad(factor)>cfg["actual_geometry_tolerance"]:
        lo,hi=0.,factor
        for _ in range(32):
            mid=(lo+hi)/2
            if matrix_bad(mid)<=cfg["actual_geometry_tolerance"]:lo=mid
            else:hi=mid
        factor=lo
    if factor<1:factor*=.98
    report=dict(maximum_full_linear_log_cone_violation=float(max(0,logscore.max())),
        maximum_full_linear_geometry_violation=float(max(0,geometry_score.max())),
        maximum_full_linear_metric_chart_and_trust_violation=float(max(0,metric_score.max())),
        full_linear_geometry_and_trust_factor=factor,
        maximum_full_world_direction=float(world.max()),maximum_full_first_direction=float(first.max()),
        maximum_full_coordinate_direction=float(qpos.max()),maximum_full_log_density_direction=float(abs(dh).max()),
        all_actual_stations=M.n,true_one_sided_capsule_choices=True)
    return report,metric_score,geometry_score

def new_sites(score,already,count,tolerance,groups):
    order=np.argsort(score,kind="stable")[::-1]
    order=order[(score[order]>tolerance)&~np.isin(order,already)]
    if not len(order):return order
    _,first=np.unique(groups[order],return_index=True)
    return order[np.sort(first)][:count]

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    data=np.load(named(root,cfg["physical_member"]))
    atlas=np.load(named(root,cfg["atlas_member"]))
    parent=np.load(named(root,cfg["parent_checkpoint_member"]))
    if int(data["new_physical_steps_accepted"])!=cfg["restored_physical_steps"]:
        raise ValueError("The retained completed physical construction is not the intended parent")
    cfg=dict(cfg);cfg["_released_cap_cache_path"]=str(named(root,cfg["released_cap_cache_member"]))
    cfg["_released_waist_cache_path"]=str(named(root,cfg["released_waist_cache_member"]))
    waist_audit=json.loads((root/cfg["waist_audit_summary_path"]).read_text())
    waist_receipt=json.loads((root/cfg["waist_audit_receipt_path"]).read_text())
    if waist_audit.get("kernel_audit_passed") is not True:
        raise ArithmeticError("The retained new-waist implementation audit has not passed")
    if waist_receipt["source_blob"]!=cfg["waist_audit_source_blob"] or waist_receipt["config_sha256"]!=cfg["waist_audit_config_sha256"]:
        raise ValueError("The retained independent waist audit is not the configured native result")
    if int(data["new_joint_steps_accepted"])!=cfg["restored_parent_joint_steps"]:
        raise ValueError("The retained immediate joint parent differs from the specified checkpoint")
    inherited_joint_steps=int(data["new_joint_steps_accepted"])+int(data["prior_joint_steps_restored"] if "prior_joint_steps_restored" in data.files else 0)
    if inherited_joint_steps!=cfg["restored_joint_steps"]:
        raise ValueError("The complete inherited joint-step history differs from the configured total")
    M=Model(data,atlas,cfg);z=np.zeros(M.size)
    M.retained_orientation_faces=restored_material_ids(parent["mesh_orientation_faces"]) if "mesh_orientation_faces" in parent.files else np.zeros(0,dtype=np.int64)
    polar_kernel_audit=audit_new_polar_kernel(M.radial)
    S.save(out/"new-true-polar-material-and-radial-kernel-audit.json",polar_kernel_audit)
    S.emit("ACTUAL_TRUE_POLAR_KERNEL_AUDIT",polar_kernel_audit)
    full=full_state(M,z,cfg)
    baseline=full["report"]
    if baseline["geometry"]["maximum_actual_inequality_violation"]>cfg["actual_geometry_tolerance"]:
        raise ArithmeticError(("The actual retained physical parent is infeasible",baseline))
    if baseline["nonpositive_physical_mesh_faces"] or baseline["chart"]["nonpositive_faces"]:
        raise ArithmeticError(("An actual complete physical or spherical mesh has reversed faces",baseline))
    if baseline["chart"]["maximum_coordinate_inequality_violation"]>cfg["actual_geometry_tolerance"]:
        raise ArithmeticError(("The retained true C2 map has an invalid differential",baseline))
    if baseline["hard_relative_metric_error"]>cfg["hard_metric_tolerance"]:
        raise ArithmeticError(("The two exact hard metrics did not restore",baseline))
    S.save(out/"restored-parent-baseline-before-new-cones.json",baseline)
    S.emit("ACTUAL_OPEN_POLAR_RESTORED_BASELINE",baseline)
    grid=np.arange(M.ring_count).reshape(M.nr,M.na)
    axes=np.unique(np.r_[0,1,M.na//4-1,M.na//4,M.na//2,3*M.na//4])
    mi=np.unique(np.r_[restored_material_ids(parent["metric_sites"]),grid[::cfg["metric_row_stride"],::cfg["metric_angle_stride"]].ravel(),
            grid[::cfg["axis_row_stride"]][:,axes].ravel(),M.n-2,M.n-1,
            largest_ids(full["error"],cfg["initial_hot_metric_sites"])])
    gi=np.unique(np.r_[restored_material_ids(parent["geometry_sites"]),grid[::cfg["geometry_row_stride"],::cfg["geometry_angle_stride"]].ravel(),
            grid[::cfg["axis_row_stride"]][:,axes].ravel(),M.n-2,M.n-1])
    parent_seed_sizes=dict(metric=int(len(mi)),geometry=int(len(gi)))
    if not cfg.get("retain_parent_working_set",False):
        mi=representative_sites(mi,full["error"],M.cut_groups)
        gi=representative_sites(gi,full["gscore"],M.cut_groups)
    pool=gi[abs(abs(full["geometry"].C[gi,1])-cfg["capsule_half_length"])>1e-4]
    audit_g=pool[np.linspace(0,len(pool)-1,min(127,len(pool)),dtype=int)]
    audit_m=mi[np.linspace(0,len(mi)-1,min(127,len(mi)),dtype=int)]
    pi=np.flatnonzero(M.polar_mask_raw[:,0,0]>.02)
    pi=pi[abs(abs(full["geometry"].C[pi,1])-cfg["capsule_half_length"])>1e-4]
    if not len(pi):raise ArithmeticError("No genuine polar stations are available for the new complete chain audit")
    polar_audit_sites=pi[np.linspace(0,len(pi)-1,min(37,len(pi)),dtype=int)]
    audit_m=np.unique(np.r_[audit_m,polar_audit_sites,M.n-2,M.n-1])
    audit_g=np.unique(np.r_[audit_g,polar_audit_sites,M.n-2,M.n-1])
    parameter_audit=State(View(M,audit_m,audit_g),z).audit()
    initial=dict(vertices=M.n,faces=len(M.faces),physical_parameters=M.nf,coordinate_parameters=M.nf,
        free_internal_radial_parameters=M.radial.internal_count,free_polar_radial_parameters=M.radial.polar_count,free_conformal_modulus_parameters=1,free_diameter_parameters=1,
        metric_sites=len(mi),geometry_sites=len(gi),parent_seed_sizes=parent_seed_sizes,
        finite_working_set_diversified_by_material_reflection_labels=not cfg.get("retain_parent_working_set",False),
        entire_parent_working_set_retained=cfg.get("retain_parent_working_set",False),
        all_original_actual_stations_checked_before_any_acceptance=True,
        restored_prior_physical_steps=cfg["restored_physical_steps"],
        prior_physical_steps_repeated=0,prior_harmonic_or_PU_solves_repeated=0,
        prior_joint_steps_restored=cfg["restored_joint_steps"],prior_joint_steps_repeated=0,
        released_cap_base_parameters=M.cap_base.tolist(),released_positive_cap_parameters=M.nc,
        released_closed_waist_base_parameters=M.waist_base.tolist(),released_closed_waist_parameter_count=M.nw,
        previous_two_waist_audit_repeated=False,waist_audit_summary=waist_audit,
        exact_hard_radial_endpoint_control_adjustment=M.radial.endpoint_adjustment,
        initial_complete_field=baseline,new_parameter_chain_audit=parameter_audit,
        new_polar_material_release=M.polar_release_report,
        new_polar_kernel_audit=polar_kernel_audit,
        new_polar_density_parameter_count=M.radial.polar_count,
        new_polar_density_powers=list(M.radial.powers),
        fixed_polar_curvature_retained_by_the_new_modes=True,
        physical_column_scaling_is_covariant=True,coordinate_scaling_uses_true_first_jets=True)
    S.save(out/"actual-smooth-coordinate-joint-initial.json",initial)
    S.emit("ACTUAL_SMOOTH_COORDINATE_JOINT_INITIAL",initial)
    accepted=0;history=[];stop="configured new joint step count"
    def checkpoint(label):
        A,B,a,d=M.split(z)
        np.savez_compressed(out/"latest-actual-smooth-coordinate-joint-coefficients.npz",
            parameters=z,physical_coefficients=A,coordinate_coefficients=B,free_radial_coefficients=a,
            initial_diameter_epigraph=d,basis_orbit_centers=M.orbits,basis_radius=cfg["basis_radius"],
            physical_parameter_scales=M.scales,coordinate_parameter_scales=M.qscales,
            radial_parameter_scale=M.radial_scale,metric_sites=mi,geometry_sites=gi,
            mesh_orientation_faces=M.retained_orientation_faces,
            new_joint_steps_accepted=accepted,restored_previous_physical_steps=cfg["restored_physical_steps"],
            prior_joint_steps_restored=cfg["restored_joint_steps"],released_cap_parameters=M.cap_parameters(z),
            released_cap_parameter_scales=M.cap_scales,released_cap_base_parameters=M.cap_base,
            released_closed_waist_parameters=M.waist_parameters(z),released_closed_waist_parameter_scales=M.waist_scales,
            polar_density_coefficients=M.radial.snapshot(a)["polar_density_coefficients"],
            polar_density_powers=M.radial.powers,polar_density_support_radius=M.radial.support_radius)
        S.save(out/"actual-smooth-coordinate-joint-history.json",history)
        S.save(out/"latest-actual-smooth-coordinate-joint-summary.json",dict(label=label,full=full["report"]))
    checkpoint("restored the actual complete joint parent and opened true polar F/Q/radial freedom without replaying prior steps")
    for outer in range(cfg["outer_iterations"]):
        if time.perf_counter()-began>cfg["seconds_budget"]:
            stop="configured finite new joint construction budget";break
        exchanges=[];direction=None;lin=None
        for exchange in range(cfg["maximum_same_base_exchanges"]):
            if exchange and time.perf_counter()-began>cfg["seconds_budget"]:break
            V=View(M,mi,gi);state=State(V,z)
            candidate_direction,candidate_conic=cone_direction(state,cfg)
            if candidate_direction is None:
                exchanges.append(dict(exchange=exchange,cone=candidate_conic))
                S.save(out/("actual-joint-exchanges-%03d.json"%outer),exchanges)
                if direction is not None and lin is not None:
                    S.emit("ACTUAL_JOINT_PREVIOUS_QUALIFIED_DIRECTION_PRESERVED",
                        dict(outer=outer,failed_exchange=exchange,
                             qualified_raw_member=conic.get("raw_solver_iterate_member"),
                             later_unqualified_raw_member=candidate_conic.get("raw_solver_iterate_member"),
                             later_unqualified_vector_used=False,
                             complete_nonlinear_acceptance_still_required=True))
                break
            direction,conic=candidate_direction,candidate_conic
            np.savez_compressed(out/("actual-joint-direction-%03d-%02d.npz"%(outer,exchange)),
                direction=direction,at_parameters=z,metric_sites=mi,geometry_sites=gi)
            lin,ms,gs=full_linear_check(M,full,direction,conic["predicted_full_log_bound"],cfg)
            newm=new_sites(ms,mi,cfg["maximum_new_metric_sites"],cfg["full_linear_exchange_tolerance"],M.cut_groups)
            newg=new_sites(gs,gi,cfg["maximum_new_geometry_sites"],cfg["full_linear_exchange_tolerance"],M.cut_groups)
            item=dict(exchange=exchange,cone=conic,full_linear=lin,
                      new_metric_sites=newm.tolist(),new_geometry_sites=newg.tolist())
            exchanges.append(item)
            S.emit("ACTUAL_SMOOTH_COORDINATE_SAME_BASE_EXCHANGE",dict(outer=outer,**item))
            mi=np.unique(np.r_[mi,newm]).astype(np.int64);gi=np.unique(np.r_[gi,newg]).astype(np.int64)
            S.save(out/("actual-joint-exchanges-%03d.json"%outer),exchanges)
            if not len(newm) and not len(newg) and not lin.get("new_face_orientation_constraints",0):break
            if conic.get("qualified_pilot_retained_after_reserved_failure",False):break
        if direction is None:
            history.append(dict(outer=outer,accepted=False,exchanges=exchanges))
            stop="The finite checked joint cone returned no direction";checkpoint(stop);break
        guard=float(lin["full_linear_geometry_and_trust_factor"])
        trials=[];chosen=None;extra_m=[];extra_g=[]
        for ls in range(cfg["line_search_steps"]):
            factor=guard*2.**(-ls)
            if factor<=cfg["minimum_trial_factor"]:break
            try:
                cand=full_state(M,z+factor*direction,cfg,mesh=False);report=cand["report"]
                decreasing=report["metric"]["maximum_absolute_log_eigenvalue"]<full["report"]["metric"]["maximum_absolute_log_eigenvalue"]-cfg["minimum_log_peak_decrease"]*factor
                feasible=report["geometry"]["maximum_actual_inequality_violation"]<=cfg["actual_geometry_tolerance"]
                chart=report["chart"]["maximum_coordinate_inequality_violation"]<=cfg["actual_geometry_tolerance"]
                hard=max(report["hard_physical_six_difference"],report["hard_coordinate_six_difference"],report["unchanged_true_weak_seat_six_difference"])<=cfg["hard_jet_tolerance"] and report["hard_relative_metric_error"]<=cfg["hard_metric_tolerance"]
                trial=dict(factor=factor,full_log_decreasing=bool(decreasing),full_geometry_feasible=bool(feasible),
                           full_coordinate_differential_feasible=bool(chart),hard_two_jets_and_metrics=bool(hard),full=report)
                trials.append(trial)
                if not decreasing:extra_m.extend(largest_ids(cand["error"],cfg["nonlinear_new_sites"]).tolist())
                if not feasible:extra_g.extend(largest_ids(cand["gscore"],cfg["nonlinear_new_sites"]).tolist())
                if not chart:extra_m.extend(largest_ids(cand["qscore"],cfg["nonlinear_new_sites"]).tolist())
                if not (decreasing and feasible and chart and hard):continue
                report.update(C.physical_mesh_report(cand["F"],cand["geometry"].N,M.faces))
                signed=M.qsign*S.sphere_area(cand["metric"].Q[:,0],M.faces)
                report["chart"].update(nonpositive_faces=int((signed<=0).sum()),
                    minimum_oriented_face_area=float(signed.min()),absolute_degree=float(signed.sum()/(4*np.pi)))
                if report["nonpositive_physical_mesh_faces"] or report["chart"]["nonpositive_faces"] or abs(report["chart"]["absolute_degree"]-1)>1e-8:
                    face_report,bad_faces=FO.retain_actual_bad_faces(M,cand,signed)
                    trial["retained_actual_bad_face_report"]=face_report
                    if len(bad_faces):
                        vertices=np.unique(M.faces[bad_faces].ravel())
                        extra_m.extend(vertices.tolist());extra_g.extend(vertices.tolist())
                    continue
                z=z+factor*direction;full=cand;accepted+=1;chosen=factor;break
            except (ArithmeticError,ValueError,np.linalg.LinAlgError,FloatingPointError) as err:
                trials.append(dict(factor=factor,error=repr(err)))
        extra_m.extend(largest_ids(full["error"],cfg["nonlinear_new_sites"]).tolist())
        rec=dict(outer=outer,new_joint_steps_accepted=accepted,accepted_factor=chosen,
                 same_base_exchanges=exchanges,trials=trials,full=full["report"])
        history.append(rec)
        newm=np.setdiff1d(np.asarray(extra_m,dtype=np.int64),mi);newg=np.setdiff1d(np.asarray(extra_g,dtype=np.int64),gi)
        mi=np.unique(np.r_[mi,newm]).astype(np.int64);gi=np.unique(np.r_[gi,newg]).astype(np.int64)
        checkpoint("accepted complete physical-coordinate-radial update" if chosen is not None else "no nonlinear acceptance")
        S.emit("ACTUAL_SMOOTH_COORDINATE_JOINT_UPDATE",rec)
        if full["report"]["metric"]["maximum_relative_gram_error"]<cfg["construction_metric_goal"]:
            stop="Finite construction goal reached; fixed-parameter continuum verification is still required";break
        if chosen is None and not len(newm) and not len(newg):
            stop="No accepted direction after full-field exchange in this finite joint space";break
    A,B,a,d=M.split(z)
    if hasattr(M,"export_material_six"):
        physical_normalized,physical_raw,q_raw,y_raw=M.export_material_six(full["F"],full["metric"].Q,full["Y"])
    else:
        physical_normalized=full["F"]
        physical_raw=S.transform_six(full["F"],M.Linv)
        q_raw=S.transform_six(full["metric"].Q,M.Linv)
        y_raw=S.transform_six(full["Y"],M.Linv)
    fields={key:np.asarray(data[key]) for key in data.files if not key.startswith("canonical_")}
    radial_snapshot=M.radial.snapshot(a)
    fields.update(world_six_global_rows=physical_raw[:M.ring_count].reshape(M.nr,M.na,6,3),
        pole_six=physical_raw[-2:],world_normal=full["geometry"].N[:M.ring_count].reshape(M.nr,M.na,3),
        V=full["F"][:,0],F=M.faces,physical_six_normalized=physical_normalized,source_chart_transform=M.L,
        Q_six_global_rows=q_raw[:M.ring_count].reshape(M.nr,M.na,6,3),Q_pole_six=q_raw[-2:],
        Q_vertex=full["metric"].Q[:,0],raw_Y_six_global_rows=q_raw[:M.ring_count].reshape(M.nr,M.na,6,3),
        raw_Y_pole_six=q_raw[-2:],
        unwarped_raw_Y_six_global_rows=y_raw[:M.ring_count].reshape(M.nr,M.na,6,3),
        unwarped_raw_Y_pole_six=y_raw[-2:],soft_mask_six_global_rows=M.raw_mask[:M.ring_count].reshape(M.nr,M.na,6,1),
        soft_mask_pole_six=M.raw_mask[-2:],
        pre_polar_soft_mask_six_global_rows=np.asarray(M.polar_atlas["pre_polar_soft_mask_six_global_rows"]),
        polar_mask_support_radius=M.radial.support_radius,
        polar_density_coefficients=radial_snapshot["polar_density_coefficients"],
        polar_density_powers=radial_snapshot["polar_density_powers"],
        polar_density_support_radius=radial_snapshot["polar_density_support_radius"],
        physical_coefficients=A,coordinate_coefficients=B,
        basis_orbit_centers=M.orbits,basis_radius=cfg["basis_radius"],physical_parameter_scales=M.scales,
        coordinate_parameter_scales=M.qscales,initial_diameter_epigraph=d,
        static_normal_radius_budget=full["geometry"].r,modulus_c=radial_snapshot["modulus_c"],spindle_R=M.radial.R,
        radial_log_density_knots=radial_snapshot["knots"],radial_log_density_coefficients=radial_snapshot["coefficients"],
        radial_log_density_degree=3,radial_log_density_eta_boundaries=radial_snapshot["eta_boundaries"],
        selected_modulus_increment=float(a[-1]),modulus_reference_c=M.radial.reference_c,
        modulus_reference_eta_boundaries=[M.radial.eta0,M.radial.reference_eta1],
        free_radial_coefficients=a,new_joint_steps_accepted=accepted,
        mesh_orientation_faces=M.retained_orientation_faces,
        prior_joint_steps_restored=cfg["restored_joint_steps"],released_cap_parameters=M.cap_parameters(z),
        released_closed_waist_parameters=M.waist_parameters(z),released_closed_waist_parameter_scales=M.waist_scales,
        released_cap_parameter_scales=M.cap_scales,spindle_a=M.cap.R*M.cap_parameters(z)[0],
        spindle_aspect=M.cap_parameters(z)[0],actual_cap_raise=M.cap.reference_height+M.cap_parameters(z)[1],
        restored_previous_physical_steps=cfg["restored_physical_steps"],full_material_area_weights=M.weights)
    np.savez_compressed(out/"complete-actual-joint-sphere-with-a-free-polar-disk-and-its-matched-radial-metric.npz",**fields)
    result=dict(seconds=time.perf_counter()-began,initial=initial,final_full=full["report"],
                new_joint_steps_accepted=accepted,metric_sites=len(mi),geometry_sites=len(gi),stop=stop,
                new_polar_material_release=M.polar_release_report,
                polar_density_coefficients=radial_snapshot["polar_density_coefficients"].tolist(),
                free_polar_disk_is_a_finite_basis_not_the_complete_variational_space=True,
                full_parameter_values_not_frozen=True,continuous_changed_geometry_not_certified=True,
                continuous_sphere_diffeomorphism_not_certified=True,moving_panel_not_certified_for_changed_shape=True,
                retained_actual_orientation_faces=len(M.retained_orientation_faces),
                original_complete_nonlinear_mesh_gates_unchanged=True,
                completion_claimed=False)
    S.save(out/"summary.json",result);S.emit("ACTUAL_SMOOTH_COORDINATE_JOINT_RESULT",result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
