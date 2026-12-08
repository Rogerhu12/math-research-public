"""Actual C2 disk derivatives with true finite normal-ball-center remainders.

Every cone is solved at one unchanged physical base until its omitted true
finite-focal stations have been exchanged. All prior real coefficients and
working points are restored. Failed larger physical trials also retain their
hot spots. This does not replay the first 24 accepted geometric steps, and
finite geometry is not a continuous reach or fixed-metric certificate.
"""
import json
import sys
import time
from pathlib import Path

import clarabel
import numpy as np
from scipy import sparse
from scipy.spatial import cKDTree

from regular_disk_caps import CardinalDiskField, ClosedDiskCarrier
from actual_closed_waist import restored_gamma
from disk_carrier_price import intrinsic_geometry
from finite_focal_reserve import FiniteFocalReserve, triplet
from finite_ball_center_reserve import FiniteBallCenterReserve
from capsule_geometry import CapsuleGeometry


def emit(key, **data):
    print(key, json.dumps(data, allow_nan=False), flush=True)


def save(path, data):
    Path(path).write_text(json.dumps(data, indent=2, allow_nan=False)+"\n")


def dot(a, b):
    return np.einsum("...i,...i->...", a, b)


def unit(a):
    return a/np.linalg.norm(a, axis=-1, keepdims=True)


def canonical_points(z):
    # These are exact material reflections of the two genuine coefficient symmetries.
    z=np.abs(np.asarray(z).real)+1j*np.abs(np.asarray(z).imag)
    key=np.round(np.column_stack((z.real, z.imag)), 14)
    _, idx=np.unique(key, axis=0, return_index=True)
    return z[np.sort(idx)]


class DiskModel:
    def __init__(self, root, cfg):
        data=np.load(next(root.rglob(cfg["parent_member"])))
        self.retained_working_disk_points=np.array(data["working_disk_points"],complex)
        self.prior_geometry_steps=int(data.get("total_geometry_steps",
            int(data.get("prior_geometry_steps",0))+int(data["new_accepted_steps"])))
        if self.prior_geometry_steps!=cfg["expected_prior_geometry_steps"]:
            raise ArithmeticError(("Wrong actual saved geometry endpoint",
                self.prior_geometry_steps,cfg["expected_prior_geometry_steps"]))
        self.period=float(data["period"])
        self.gamma=restored_gamma(root, self.period, cfg)
        self.field=CardinalDiskField(int(data["cells"]), np.array(data["coefficients"]))
        self.carrier=ClosedDiskCarrier(self.gamma, self.period, float(data["h"]),
            float(data["extension"]), float(data["transition"]), self.field)
        self.carrier.outward_sign=float(data["outward_sign"])
        self.reflections=np.asarray(data["reflections"])
        self.d=float(cfg["diameter_bound"])
        self.r=.1*self.d+.001
        self.cfg=cfg
        n=self.field.side
        self.ids=np.full((n, n, 3), -1, dtype=int)
        self.signs=np.zeros((n, n, 3))
        keys={}
        for i in range(n):
            for j in range(n):
                a, b=min(i,n-1-i),min(j,n-1-j)
                for c in range(3):
                    if (i==n-1-i and self.reflections[0,c]<0) or (j==n-1-j and self.reflections[1,c]<0):
                        continue
                    key=(a,b,c)
                    if key not in keys:keys[key]=len(keys)
                    sign=(self.reflections[0,c] if i>a else 1.)*(self.reflections[1,c] if j>b else 1.)
                    self.ids[i,j,c]=keys[key]
                    self.signs[i,j,c]=sign
        self.ids=self.ids.reshape(-1,3)
        self.signs=self.signs.reshape(-1,3)
        self.size=len(keys)
        # Symmetry was part of the actual fit; this checks it rather than silently re-fitting.
        original=self.field.coefficients.copy()
        self.field.reflect_coefficients(self.reflections)
        err=float(np.max(abs(original-self.field.coefficients)))
        if err>2e-12:raise ArithmeticError(("Retained actual coefficient mirrors changed",err))
        self.field.coefficients=original
        self.history=[]
        self.make_full_stations()

    def coefficient_increment(self, direction):
        value=np.asarray(direction)[np.maximum(self.ids,0)]*self.signs
        return np.where(self.ids>=0,value,0.)

    def make_full_stations(self):
        nr,na=self.cfg["whole_disk_grid"]
        self.radii=np.linspace(1/nr,1,nr)
        self.angles=np.arange(na)*(2*np.pi/na)
        self.z=np.r_[0j,(self.radii[:,None]*np.exp(1j*self.angles)).ravel()]
        self.north_count=len(self.z)
        s=self.period*np.arange(na)/na
        g,gs,gss=self.gamma(s)
        normal=unit(np.cross(gs,np.broadcast_to([0.,1.,0.],gs.shape)))
        if np.mean(dot(normal,g))<0:normal=-normal
        yy=np.linspace(-self.carrier.h,self.carrier.h,self.cfg["waist_rows"])[1:-1]
        self.waist_X=(g[None,:,:]+yy[:,None,None]*np.array([0.,1.,0.])).reshape(-1,3)
        self.waist_N=np.tile(normal,(len(yy),1))
        curvature=dot(gss,normal)
        self.waist_K=np.tile(np.column_stack((curvature,np.zeros(na))),(len(yy),1))
        self.waist_s=s

    def complete(self):
        W=self.carrier.evaluate(self.z)
        N=self.carrier.outward_sign*unit(np.cross(W[:,1],W[:,2]))
        K,eig=intrinsic_geometry(W,N)
        mirror=np.array([1.,-1.,1.])
        X=np.concatenate((W[:,0],W[:,0]*mirror,self.waist_X))
        NN=np.concatenate((N,N*mirror,self.waist_N))
        kk=np.concatenate((K,K,self.waist_K))
        C=X-self.r*NN
        E=X+self.r*NN
        projection=np.zeros_like(C)
        projection[:,1]=np.clip(C[:,1],-self.cfg["capsule_half_length"],self.cfg["capsule_half_length"])
        support=dot(C-projection,NN)
        treeC=cKDTree(C)
        opposite,feet=treeC.query(E,k=1,workers=-1)
        treeX=cKDTree(X)
        inner,inner_feet=treeX.query(C,k=1,workers=-1)
        outer,outer_feet=treeX.query(E,k=1,workers=-1)
        focal=self.r*np.max(abs(kk),axis=1)-1
        point=2*np.linalg.norm(X,axis=1)-self.d
        inside=2*np.linalg.norm(C,axis=1)+2*self.r-self.d
        support_v=self.cfg["support_floor"]-support
        opposite_v=(2*self.r-opposite)/(2*self.r)
        ordinary_v=np.maximum(self.r-inner,self.r-outer)/self.r
        scores=np.maximum.reduce((focal,point/self.d,inside/self.d,
            support_v/self.r,opposite_v,ordinary_v))
        merit=max(0.,float(np.max(scores)))
        radial_log=np.log(eig[1:].reshape(len(self.radii),len(self.angles),2))
        radial=radial_log.mean(axis=(1,2))
        # Actual triangle orientations on each whole disk are checked independently
        # of the differential, including the real pole fan.
        f=W[:,0]
        grid=np.arange(1,len(self.z)).reshape(len(self.radii),len(self.angles))
        first=np.stack((np.zeros(len(self.angles),int),grid[0],np.roll(grid[0],-1)),axis=1)
        a=grid[:-1].ravel();b=np.roll(grid[:-1],-1,axis=1).ravel()
        c=np.roll(grid[1:],-1,axis=1).ravel();d=grid[1:].ravel()
        faces=np.concatenate((first,np.stack((a,d,c),axis=1),np.stack((a,c,b),axis=1)))
        # The annular order is corrected to the same Cartesian orientation as the fan.
        # Establish it directly from the material triangle, not the world normal.
        zz=self.z[faces]
        material_det=((zz[:,1]-zz[:,0]).conj()*(zz[:,2]-zz[:,0])).imag
        reverse=material_det<0
        faces[reverse,1],faces[reverse,2]=faces[reverse,2].copy(),faces[reverse,1].copy()
        cross=np.cross(f[faces[:,1]]-f[faces[:,0]],f[faces[:,2]]-f[faces[:,0]])
        face_area=dot(cross,np.sum(N[faces],axis=1))*self.carrier.outward_sign
        report=dict(stations=len(X),north_disk_stations=len(W),physical_parameters=self.size,
            fixed_diameter_bound=self.d,normal_radius=self.r,
            maximum_actual_dimensionless_geometry_violation=merit,
            max_abs_curvature=float(np.max(abs(kk))),
            min_gram_eigenvalue=float(eig.min()),
            diameter_centered_upper=float(point.max()+self.d),
            inside_ball_diameter_upper=float(inside.max()+self.d),
            min_capsule_support=float(support.min()),
            min_opposite_ball_clearance=float(opposite.min()-2*self.r),
            min_ordinary_ball_clearance=float(min(inner.min(),outer.min())-self.r),
            radial_mean_eliminated_log_peak=float(np.max(abs(radial_log-radial[:,None,None]))),
            max_mu_in_cartesian_disk=float(np.max((np.sqrt(eig[:,1])-np.sqrt(eig[:,0]))/
                                                  (np.sqrt(eig[:,1])+np.sqrt(eig[:,0])))),
            nonpositive_actual_disk_faces=int(np.sum(face_area<=0)),
            minimum_actual_oriented_face=float(face_area.min()),
            minimum_true_disk_radius_squared_gram=float(np.min(np.linalg.det(
                np.einsum("nic,njc->nij",W[:,1:3],W[:,1:3])))),
            finite_sample_geometry_only=True,completion_claimed=False)
        return dict(W=W,X=X,N=NN,K=kk,C=C,E=E,scores=scores,focal=focal,
            opposite=opposite,feet=feet,inner=inner,inner_feet=inner_feet,
            outer=outer,outer_feet=outer_feet,report=report)

    def point_descriptor(self, ids):
        ids=np.asarray(ids,dtype=int)
        disk=ids<2*self.north_count
        north=ids<self.north_count
        z=np.zeros(len(ids),complex)
        z[disk]=self.z[ids[disk]%self.north_count]
        hemisphere=np.where(north,1.,-1.)
        return disk,z,hemisphere

    def bad_pairs(self, full):
        # Each row is an actual signed ball center against another true point or center.
        rows=[]
        n=len(full["X"])
        for kind,gap,foot in (
            ("opposite",full["opposite"]-2*self.r,full["feet"]),
            ("inner",full["inner"]-self.r,full["inner_feet"]),
            ("outer",full["outer"]-self.r,full["outer_feet"])):
            choose=np.flatnonzero(gap < -self.cfg["pair_activation"])
            if len(choose):
                choose=choose[np.argsort(gap[choose])[:self.cfg["maximum_bad_pairs_per_kind"]]]
                for i in choose:rows.append((kind,int(i),int(foot[i]),float(gap[i])))
        return rows

    def hot_points(self, full, count):
        n=self.north_count
        peak=np.maximum(full["scores"][:n],full["scores"][n:2*n])
        chosen=np.argsort(peak)[-int(count):]
        return canonical_points(self.z[chosen])


def local_sparse(model, z, cfg, gamma=None, gamma_radius=None, center_gamma=None, center_gamma_radius=None):
    W=model.carrier.evaluate(z)
    outward=model.carrier.outward_sign*unit(np.cross(W[:,1],W[:,2]))
    focal=FiniteFocalReserve(W,model.r,cfg.get("focal_radius_upper_bound",model.r),
        tangent_norm_bound=cfg["tangent_frobenius_trust"],
        gamma=cfg["initial_focal_gamma"] if gamma is None else gamma,
        gamma_radius=cfg["initial_focal_gamma_radius"] if gamma_radius is None else gamma_radius)
    geometry=CapsuleGeometry(W,outward,rank_floor=0.,support_floor=cfg["support_floor"],
                             half_length=cfg["capsule_half_length"]).linearize(W,model.d)
    ball_center=FiniteBallCenterReserve(focal,outward_sign=model.carrier.outward_sign,
        gamma=cfg["initial_center_gamma"] if center_gamma is None else center_gamma,
        gamma_radius=cfg["initial_center_gamma_radius"] if center_gamma_radius is None else center_gamma_radius)
    ids,weights=model.carrier.affine_basis(z)
    names=dict(focal=6,quadratic=12,tangent=4,world=3,scalars=3,center_linear=3,center_quadratic=7)
    data={key:([],[],[]) for key in names}
    n=len(z)
    for axis in range(3):
        for slot in range(ids.shape[1]):
            jj=model.ids[ids[:,slot],axis]
            sg=model.signs[ids[:,slot],axis]
            dW=np.zeros_like(W)
            dW[:,:,axis]=weights[:,:,slot]*sg[:,None]
            linear=focal.linear_fields(dW,0.)
            centers=ball_center.linear_fields(dW,0.)
            _,scalar=geometry.jvp(dW,0.)
            vals=dict(focal=triplet(linear["linear_pencil_increment"]).reshape(n,6),
                quadratic=linear["convex_quadratic_coordinates"],
                tangent=linear["A"].reshape(n,4),world=dW[:,0],
                scalars=scalar/np.array([model.d,model.d,model.r]),
                center_linear=centers["center_linear_increment"][:,0],
                center_quadratic=centers["convex_quadratic_coordinates"])
            for name,width in names.items():
                rr=np.arange(n)[:,None]*width+np.arange(width)[None,:]
                cc=np.broadcast_to(jj[:,None],rr.shape)
                vv=vals[name]
                active=(cc>=0)&(vv!=0)
                data[name][0].append(rr[active])
                data[name][1].append(cc[active])
                data[name][2].append(vv[active])
    jac={}
    for name,width in names.items():
        rr,cc,vv=data[name]
        jac[name]=sparse.csc_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),
                                   shape=(n*width,model.size))
    diameter_index=getattr(model,"diameter_parameter_index",None)
    if diameter_index is not None:
        zero=np.zeros_like(W);dlinear=focal.linear_fields(zero,.1)
        dcenters=ball_center.linear_fields(zero,.1)
        _,dscalar=geometry.jvp(zero,1.)
        dvalues=dict(focal=triplet(dlinear["linear_pencil_increment"]).reshape(n,6),
            quadratic=dlinear["convex_quadratic_coordinates"],tangent=dlinear["A"].reshape(n,4),
            world=zero[:,0],scalars=dscalar/np.array([model.d,model.d,model.r]),
            center_linear=dcenters["center_linear_increment"][:,0],
            center_quadratic=dcenters["convex_quadratic_coordinates"])
        for name,width in names.items():
            value=dvalues[name].ravel();rows=np.flatnonzero(value)
            jac[name]+=sparse.csc_matrix((value[rows],(rows,np.full(len(rows),diameter_index))),
                shape=jac[name].shape)
    probe=.0001*np.sin(np.arange(model.size)+.4921)
    increment=model.coefficient_increment(probe)
    original=model.field.coefficients
    model.field.coefficients=increment
    actual=model.carrier.field.evaluate(z)
    model.field.coefficients=original
    # The affine field is H times this spline, including the exact product jets.
    _,H=model.carrier.collar(z)
    dF=H[:,:1,None]*actual
    for j in range(2):dF[:,1+j]+=H[:,1+j,None]*actual[:,0]
    for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        dF[:,3+k]+=H[:,3+k,None]*actual[:,0]+H[:,1+a,None]*actual[:,1+b]+H[:,1+b,None]*actual[:,1+a]
    dd=float(probe[diameter_index]) if diameter_index is not None else 0.
    direct=focal.linear_fields(dF,.1*dd)
    direct_centers=ball_center.linear_fields(dF,.1*dd)
    _,ds=geometry.jvp(dF,dd)
    expected=dict(focal=triplet(direct["linear_pencil_increment"]).reshape(n,6),
        quadratic=direct["convex_quadratic_coordinates"],tangent=direct["A"].reshape(n,4),
        world=dF[:,0],scalars=ds/np.array([model.d,model.d,model.r]),
        center_linear=direct_centers["center_linear_increment"][:,0],
        center_quadratic=direct_centers["convex_quadratic_coordinates"])
    errors={key:float(np.max(abs(jac[key]@probe-value.ravel()),initial=0.)) for key,value in expected.items()}
    if max(errors.values())>cfg["sparse_column_audit_tolerance"]:
        raise ArithmeticError(("The true local columns do not match the actual affine field",errors))
    return dict(W=W,focal=focal,geometry=geometry,ball_center=ball_center,
                jac=jac,ids=ids,weights=weights,audit=errors,z=z)


def pair_jacobian(model, full, pairs):
    if not pairs:return sparse.csc_matrix((0,model.size)),np.zeros(0)
    matrix_rows=[];matrix_cols=[];matrix_vals=[];rhs=[]
    for row,(kind,i,j,gap) in enumerate(pairs):
        ri=model.r
        if kind=="opposite":
            left=full["E"][i];right=full["C"][j];ni=ri;nj=-ri;denom=2*ri
        elif kind=="inner":
            left=full["C"][i];right=full["X"][j];ni=-ri;nj=0.;denom=ri
        else:
            left=full["E"][i];right=full["X"][j];ni=ri;nj=0.;denom=ri
        direction=unit((left-right)[None])[0]
        rhs.append(gap/denom)
        for site,side,normal_multiplier in ((i,1.,ni),(j,-1.,nj)):
            if site>=2*model.north_count:continue
            disk,z,hemisphere=model.point_descriptor([site])
            W=model.carrier.evaluate(z,int(hemisphere[0]))
            cross=np.cross(W[:,1],W[:,2])
            area=np.linalg.norm(cross,axis=1)
            N=hemisphere[:,None]*model.carrier.outward_sign*cross/area[:,None]
            ids,weight=model.carrier.affine_basis(z)
            for axis in range(3):
                for slot in range(ids.shape[1]):
                    column=int(model.ids[ids[0,slot],axis])
                    if column<0:continue
                    sign=model.signs[ids[0,slot],axis]
                    if axis==1:sign*=hemisphere[0]
                    dW=np.zeros_like(W);dW[:,:,axis]=weight[:,:,slot]*sign
                    cross_change=np.cross(dW[:,1],W[:,2])+np.cross(W[:,1],dW[:,2])
                    dN=(hemisphere*model.carrier.outward_sign/area)[:,None]*(
                        cross_change-N*dot(N,cross_change)[:,None])
                    derivative=side*dot(direction,dW[0,0]+normal_multiplier*dN[0])/denom
                    if derivative:
                        matrix_rows.append(row);matrix_cols.append(column);matrix_vals.append(-float(derivative))
        diameter_index=getattr(model,"diameter_parameter_index",None)
        if diameter_index is not None:
            if kind=="opposite":
                normal_slope=dot(direction,full["N"][i]+full["N"][j])-2.
            elif kind=="inner":
                normal_slope=-dot(direction,full["N"][i])-1.
            else:
                normal_slope=dot(direction,full["N"][i])-1.
            matrix_rows.append(row);matrix_cols.append(diameter_index)
            matrix_vals.append(-.1*float(normal_slope)/denom)
    J=sparse.csc_matrix((matrix_vals,(matrix_rows,matrix_cols)),shape=(len(pairs),model.size))
    return J,np.asarray(rhs)


def padded(mat, ng):
    return sparse.hstack((mat,sparse.csc_matrix((mat.shape[0],ng+1))),format="csc")


def norm_cones(matrix, width, limit, variables, extra):
    q=matrix.tocoo()
    rr=(q.row//width)*(width+1)+1+q.row%width
    mat=sparse.csc_matrix((-q.data,(rr,q.col)),shape=(matrix.shape[0]//width*(width+1),variables))
    right=np.zeros(mat.shape[0]);right[::width+1]=limit
    return mat,right,[clarabel.SecondOrderConeT(width+1) for _ in range(matrix.shape[0]//width)]


def solve_phase_one(model, state, full, pairs, cfg, reserved):
    began=time.perf_counter()
    n=model.size;ng=len(state["z"]);ne=ng if reserved else 0;nv=n+ne+1
    jac=state["jac"]
    blocks=[];right=[];cones=[]
    focal=jac["focal"]
    rr=6*np.arange(ng)[:,None]+np.array([0,3])[None,:]
    cc=np.broadcast_to(np.arange(ng)[:,None],rr.shape)
    if reserved:
        eta=sparse.csc_matrix((np.ones(rr.size),(rr.ravel(),cc.ravel())),shape=(ng*6,ne))
    else:eta=sparse.csc_matrix((ng*6,0))
    peak=sparse.csc_matrix((-np.ones(rr.size),(rr.ravel(),np.zeros(rr.size,int))),shape=(ng*6,1))
    blocks.append(sparse.hstack((-focal,eta,peak),format="csc"))
    right.append(triplet(state["focal"].base).ravel())
    cones.extend(clarabel.SecondOrderConeT(3) for _ in range(2*ng))
    for key,width,limit in (("world",3,cfg["world_step_trust"]),("tangent",4,cfg["tangent_frobenius_trust"])):
        mat,rhs,co=norm_cones(jac[key],width,limit,nv,ne)
        blocks.append(mat);right.append(rhs);cones.extend(co)
    if reserved:
        sigma=cfg["focal_epigraph_scale"];q=jac["quadratic"].tocoo()
        rows=(q.row//12)*14+2+q.row%12
        rr=np.r_[rows,14*np.arange(ng),14*np.arange(ng)+1]
        cc=np.r_[q.col,n+np.arange(ng),n+np.arange(ng)]
        vv=np.r_[-2*np.sqrt(sigma)*q.data,-np.ones(ng),-np.ones(ng)]
        blocks.append(sparse.csc_matrix((vv,(rr,cc)),shape=(14*ng,nv)))
        rhs=np.zeros(14*ng);rhs[::14]=sigma;rhs[1::14]=-sigma
        right.append(rhs);cones.extend(clarabel.SecondOrderConeT(14) for _ in range(ng))
    # The actual centered point diameter is an exact affine norm constraint.
    q=jac["world"].tocoo()
    rr=(q.row//3)*4+1+q.row%3
    blocks.append(sparse.csc_matrix((-2*q.data,(rr,q.col)),shape=(4*ng,nv)))
    rhs=np.empty((ng,4));rhs[:,0]=model.d;rhs[:,1:]=2*state["W"][:,0]
    right.append(rhs.ravel());cones.extend(clarabel.SecondOrderConeT(4) for _ in range(ng))
    Jpair,bpair=pair_jacobian(model,full,pairs)
    rows=[padded(jac["scalars"],ne)]
    rhs=[-state["geometry"].scalars.ravel()/np.tile([model.d,model.d,model.r],ng)]
    if len(pairs):
        rows.append(sparse.hstack((Jpair,sparse.csc_matrix((len(pairs),ne)),-np.ones((len(pairs),1))),format="csc"))
        rhs.append(bpair)
    box=padded(sparse.eye(n,format="csc"),ne)
    rows.extend((box,-box));rhs.extend((np.full(n,cfg["coefficient_step_trust"]),np.full(n,cfg["coefficient_step_trust"])))
    rows.append(sparse.csc_matrix(([-1.],([0],[nv-1])),shape=(1,nv)));rhs.append(np.zeros(1))
    ss=sparse.vstack(rows,format="csc");sr=np.concatenate(rhs)
    blocks.append(ss);right.append(sr);cones.append(clarabel.NonnegativeConeT(len(sr)))
    matrix=sparse.vstack(blocks,format="csc");bound=np.concatenate(right)
    objective=np.zeros(nv);objective[-1]=1.
    P=sparse.diags(np.r_[np.full(n,cfg["step_penalty"]),np.zeros(ne+1)],format="csc")
    settings=clarabel.DefaultSettings();settings.verbose=False
    settings.max_iter=cfg["cone_iterations"]
    settings.tol_gap_abs=settings.tol_gap_rel=settings.tol_feas=cfg["cone_tolerance"]
    result=clarabel.DefaultSolver(P,objective,matrix,bound,cones,settings).solve()
    report=dict(status=str(result.status),reserved=bool(reserved),working_disk_stations=ng,
        coefficient_parameters=n,actual_pair_rows=len(pairs),matrix_rows=int(matrix.shape[0]),
        matrix_nonzeros=int(matrix.nnz),seconds=time.perf_counter()-began,sparse_JVP_errors=state["audit"])
    for key in ("iterations","r_prim","r_dual","obj_val","obj_val_dual","solve_time"):
        value=getattr(result,key,None)
        if value is not None:report["solver_"+key]=float(value)
    if result.x is None or str(result.status) not in ("Solved","AlmostSolved"):
        return None,report
    x=np.asarray(result.x)
    slack=bound-matrix@x
    off=0;viol=0.
    for cone in cones:
        dim=int(cone.dim)
        block=slack[off:off+dim]
        if isinstance(cone,clarabel.SecondOrderConeT):
            v=float(np.linalg.norm(block[1:])-block[0])
        else:v=float(-block.min())
        viol=max(viol,v);off+=dim
    report.update(raw_cone_violation=viol,phase_one_epigraph=float(x[-1]),
        direction_norm=float(np.linalg.norm(x[:n])))
    if viol>cfg["raw_cone_tolerance"]:return None,report
    return x[:n],report


def actual_increment(model, z, coeff):
    original=model.field.coefficients
    model.field.coefficients=coeff
    P=model.carrier.field.evaluate(z)
    model.field.coefficients=original
    _,H=model.carrier.collar(z)
    result=H[:,:1,None]*P
    for j in range(2):result[:,1+j]+=H[:,1+j,None]*P[:,0]
    for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        result[:,3+k]+=H[:,3+k,None]*P[:,0]+H[:,1+a,None]*P[:,1+b]+H[:,1+b,None]*P[:,1+a]
    return result


def export(model, full, work, out, accepted):
    np.savez_compressed(out/"latest-actual-C2-disk-coefficients-with-finite-focal-corrections.npz",
        coefficients=model.field.coefficients,cells=model.field.cells,period=model.period,
        h=model.carrier.h,extension=model.carrier.extension,transition=model.carrier.transition,
        outward_sign=model.carrier.outward_sign,reflections=model.reflections,
        waist_parameters=model.cfg["waist_parameters"],working_disk_points=work,
        diameter_bound=model.d,radius=model.r,new_accepted_steps=accepted,
        prior_geometry_steps=model.prior_geometry_steps,
        total_geometry_steps=model.prior_geometry_steps+accepted)
    mirror=np.array([1.,-1.,1.])
    g,gs,gss=model.gamma(model.waist_s)
    np.savez_compressed(out/"complete-actual-C2-disk-six-jets-after-finite-focal-correction.npz",
        z=model.z,north_six=full["W"],south_six=full["W"]*mirror,
        north_outward_sign=model.carrier.outward_sign,
        coefficients=model.field.coefficients,cells=model.field.cells,
        h=model.carrier.h,extension=model.carrier.extension,transition=model.carrier.transition,
        period=model.period,radius=model.r,diameter_bound=model.d,
        waist_material_s=model.waist_s,waist_X=g,waist_T=gs,waist_second=gss,
        all_world_positions=full["X"],all_outward_normals=full["N"],
        new_accepted_steps=accepted,prior_geometry_steps=model.prior_geometry_steps,
        total_geometry_steps=model.prior_geometry_steps+accepted,
        finite_samples_are_not_a_continuous_reach_certificate=True)


def add_new_points(work, candidates, maximum=None):
    old={tuple(q) for q in np.round(np.column_stack((work.real,work.imag)),14)}
    added=[]
    for z in np.asarray(candidates).ravel():
        value=abs(z.real)+1j*abs(z.imag)
        key=tuple(np.round([value.real,value.imag],14))
        if key not in old:
            old.add(key);added.append(value)
            if maximum is not None and len(added)>=maximum:break
    return np.r_[work,np.asarray(added,complex)],len(added)


def seed_spline_cell_points(model, work):
    # Cardinal knot and half-cell positions observe the local second-jet pieces.
    # The north disk has two exact material reflections, so retain a quarter.
    count=model.field.cells//2
    if 2*count!=model.field.cells:raise ValueError("Even Cartesian cell count required")
    knots=np.arange(count+1)/count
    mid=(np.arange(count)+.5)/count
    for axis in (knots,mid):
        points=(axis[:,None]+1j*axis[None,:]).ravel()
        points=points[abs(points)<=1+2e-15]
        work,_=add_new_points(work,points)
    return work


def same_base_full_field_check(model, full, full_focal, full_geometry, direction,
                               phase_epigraph, cfg):
    dW=actual_increment(model,model.z,model.coefficient_increment(direction))
    linear=full_focal.linear_fields(dW,0.)
    eta=np.sum(linear["convex_quadratic_coordinates"]**2,axis=1)
    inner=full_focal.base+linear["linear_pencil_increment"]-eta[:,None,None,None]*np.eye(2)[None,None]
    mineig=np.linalg.eigvalsh(inner)[...,0].min(axis=1)
    a=np.linalg.norm(linear["A"].reshape(len(model.z),-1),axis=1)
    world=np.linalg.norm(dW[:,0],axis=1)
    _,dscalar=full_geometry.jvp(dW,0.)
    scale=np.array([model.d,model.d,model.r])
    scalar=(full_geometry.scalars+dscalar)/scale
    point=(2*np.linalg.norm(full["W"][:,0]+dW[:,0],axis=1)-model.d)/model.d
    components=np.stack((
        -mineig-float(phase_epigraph),
        a-cfg["tangent_frobenius_trust"],
        (world-cfg["world_step_trust"])/model.r,
        scalar.max(axis=1),point),axis=1)
    scores=components.max(axis=1)
    report=dict(stations=len(model.z),same_physical_base=True,
        maximum_omitted_constraint_violation=float(scores.max()),
        maximum_finite_focal_epigraph_excess=float(components[:,0].max()),
        minimum_full_inner_focal_eigenvalue=float(mineig.min()),
        cone_phase_one_epigraph=float(phase_epigraph),
        maximum_full_tangent_frobenius=float(a.max()),
        maximum_full_world_step=float(world.max()),
        maximum_full_normalized_scalar_violation=float(scalar.max()),
        number_above_exchange_tolerance=int(np.sum(scores>cfg["full_linear_exchange_tolerance"])))
    return dW,scores,report


def main(cfg, root, out):
    started=time.perf_counter();out.mkdir(exist_ok=True)
    model=DiskModel(root,cfg)
    full=model.complete()
    if full["report"]["nonpositive_actual_disk_faces"]:
        raise ArithmeticError(("The retained whole C2 cap has a reversed physical face",full["report"]))
    initial=full["report"]
    for key,value in cfg["expected_parent_geometry"].items():
        error=abs(initial[key]-value)
        if error>cfg["parent_geometry_restore_tolerance"]*max(1.,abs(value)):
            raise ArithmeticError(("Saved actual 24-step geometry was not restored",key,initial[key],value,error))
    save(out/"retained-actual-24-step-C2-disk-baseline.json",initial)
    emit("TRUE_C2_DISK_PHASE_ONE_BASELINE",prior_geometry_steps=model.prior_geometry_steps,**initial)
    work=canonical_points(model.retained_working_disk_points)
    if len(work)<cfg["expected_retained_working_stations"]:
        raise ArithmeticError(("Lost actual retained working stations",len(work)))
    work=seed_spline_cell_points(model,work)
    work,_=add_new_points(work,model.hot_points(full,cfg["new_hot_stations"]))
    accepted=0;stop="outer budget";cones=0;exchanges=0;failed_trial_hotpoints=0
    export(model,full,work,out,accepted)
    for outer in range(cfg["outer_iterations"]):
        if time.perf_counter()-started>cfg["seconds_budget"]:
            stop="elapsed native budget; real final field retained";break
        if full["report"]["maximum_actual_dimensionless_geometry_violation"]<=cfg["finite_geometry_goal"]:
            stop="finite geometry phase I reached its target; continuous reach and common g remain open";break
        state=local_sparse(model,work,cfg)
        pairs=model.bad_pairs(full)
        pilot,pilot_report=solve_phase_one(model,state,full,pairs,cfg,False);cones+=1
        save(out/("phase-one-pilot-%02d.json"%outer),pilot_report)
        emit("TRUE_C2_DISK_UNRESERVED_MAJORIZE_ONLY_PILOT",outer=outer,**pilot_report)
        full_focal=FiniteFocalReserve(full["W"],model.r,model.r,
            tangent_norm_bound=cfg["tangent_frobenius_trust"],
            gamma=cfg["initial_focal_gamma"],gamma_radius=cfg["initial_focal_gamma_radius"])
        pilot_coeff=None
        if pilot is not None:
            pilot_coeff=model.coefficient_increment(pilot)
            pilot_full=actual_increment(model,model.z,pilot_coeff)
            weights=full_focal.choose_majorizers_from_direction(pilot_full,0.)
            save(out/("phase-one-full-majorizers-%02d.json"%outer),weights)
        full_geometry=CapsuleGeometry(full["W"],full["N"][:model.north_count],
            rank_floor=0.,support_floor=cfg["support_floor"],
            half_length=cfg["capsule_half_length"]).linearize(full["W"],model.d)
        direction=None;report=None;exchange_passed=False
        for exchange in range(cfg["same_base_exchange_rounds"]+1):
            if exchange>0:state=local_sparse(model,work,cfg)
            if pilot_coeff is not None:
                increment=actual_increment(model,work,pilot_coeff)
                state["focal"].choose_majorizers_from_direction(increment,0.)
                state=local_sparse(model,work,cfg,state["focal"].gamma,state["focal"].gamma_radius)
            direction,report=solve_phase_one(model,state,full,pairs,cfg,True);cones+=1
            save(out/("phase-one-reserved-cone-%02d-%02d.json"%(outer,exchange)),report)
            emit("TRUE_C2_DISK_RESERVED_PHASE_ONE_CONE",outer=outer,exchange=exchange,**report)
            if direction is None:break
            dW,scores,check=same_base_full_field_check(model,full,full_focal,
                full_geometry,direction,report["phase_one_epigraph"],cfg)
            order=np.argsort(scores)[::-1]
            order=order[scores[order]>cfg["full_linear_exchange_tolerance"]]
            next_work,added=add_new_points(work,model.z[order],cfg["new_exchange_stations"])
            check.update(outer=outer,exchange=exchange,new_material_stations=added,
                working_stations_before=len(work),working_stations_after=len(next_work))
            save(out/("same-base-full-field-exchange-%02d-%02d.json"%(outer,exchange)),check)
            emit("TRUE_C2_DISK_SAME_BASE_FULL_FIELD_EXCHANGE",**check)
            if check["maximum_omitted_constraint_violation"]<=cfg["full_linear_exchange_tolerance"]:
                exchange_passed=True;break
            if added==0:break
            work=next_work;exchanges+=1
            if exchange==cfg["same_base_exchange_rounds"]:
                # This direction is not relabeled globally feasible. Its full actual
                # line search is allowed, and all new rows stay for the next cone.
                break
        if direction is None:
            stop="no verified finite-focal cone direction; solver report retained";break
        original=model.field.coefficients.copy()
        delta=model.coefficient_increment(direction)
        old_merit=full["report"]["maximum_actual_dimensionless_geometry_violation"]
        success=False;rejected_hot=[]
        for back in range(cfg["line_search_steps"]):
            factor=.5**back
            model.field.coefficients=original+factor*delta
            trial=model.complete()
            actual_delta=trial["W"]-full["W"]
            affine_error=float(np.max(abs(actual_delta-factor*dW)/np.maximum(1.,abs(full["W"]))))
            audit=full_focal.actual_step_report(factor*dW,0.)
            record=dict(outer=outer,factor=factor,full=trial["report"],
                same_base_full_field_exchange_passed=exchange_passed,
                actual_affine_increment_relative_error=affine_error,whole_true_focal_identity=audit)
            good=(affine_error<=cfg["actual_affine_gate"] and audit["trust_or_radius_failures"]==0
                and audit["minimum_proved_matrix_difference"]>=-cfg["focal_formula_tolerance"]
                and audit["inner_pass_but_actual_fail"]==0
                and trial["report"]["nonpositive_actual_disk_faces"]==0
                and trial["report"]["maximum_actual_dimensionless_geometry_violation"]<
                    old_merit-cfg["minimum_geometry_decrease"]*factor)
            record["accepted"]=bool(good)
            save(out/("actual-whole-disk-trial-%02d-%02d.json"%(outer,back)),record)
            emit("TRUE_C2_DISK_ACTUAL_WHOLE_GEOMETRY_TRIAL",**record)
            if good:
                full=trial;accepted+=1;success=True
                model.history.append(record);break
            rejected_hot.append(model.hot_points(trial,cfg["new_hot_stations"]))
            model.field.coefficients=original
        if not success:model.field.coefficients=original
        old_count=len(work)
        work,added=add_new_points(work,model.hot_points(full,cfg["new_hot_stations"]))
        for hot in rejected_hot:
            work,added=add_new_points(work,hot);failed_trial_hotpoints+=added
        export(model,full,work,out,accepted)
        save(out/"latest-phase-one-summary.json",dict(initial=initial,final=full["report"],
            new_accepted_steps=accepted,prior_geometry_steps=model.prior_geometry_steps,
            total_geometry_steps=model.prior_geometry_steps+accepted,
            whole_native_seconds=time.perf_counter()-started,working_stations=len(work),
            full_field_exchanges=exchanges,failed_trial_hotpoints_retained=failed_trial_hotpoints,
            completion_claimed=False))
        if not success and len(work)==len(state["z"]):
            stop="no true geometry decrease and no new material station; full reports retained";break
    export(model,full,work,out,accepted)
    result=dict(initial=initial,final=full["report"],new_accepted_steps=accepted,
        prior_geometry_steps=model.prior_geometry_steps,
        total_geometry_steps=model.prior_geometry_steps+accepted,
        seconds=time.perf_counter()-started,working_stations=len(work),cone_solves=cones,
        full_field_exchanges=exchanges,failed_trial_hotpoints_retained=failed_trial_hotpoints,
        stop=stop,first_twenty_four_actual_geometry_steps_repeated=False,
        original_four_cap_fits_repeated=False,earlier_physical_parent_steps_repeated=False,
        all_new_fields_are_actual_C2_cartesian_disk_functions=True,
        continuous_global_reach_certified=False,common_radial_metric_solved=False,completion_claimed=False)
    save(out/"summary.json",result);emit("TRUE_C2_DISK_PHASE_ONE_RESULT",**result)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
