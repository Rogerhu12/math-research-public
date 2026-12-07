"""Audit two genuinely new closed-waist/shoulder parameters on original material.

Restore the saved complete physical field. Do not rebuild the old Cauchy
shoulders, caps, harmonic map, ten physical steps or eight joint updates.
The baseline evaluations below only register this new parameter kernel to the
retained hard six-jets; they are not repetitions of the old scientific solves.
"""
from pathlib import Path
import json,sys,time
import numpy as np
from released_waist_shoulders import ReleasedStrongWaistShoulders

def emit(kind,value):
    print(kind,json.dumps(value,allow_nan=False),flush=True)
def save(path,value):
    path.write_text(json.dumps(value,indent=2,allow_nan=False)+"\n")
def locate(root,name):
    matches=list(root.rglob(name))
    if len(matches)!=1:raise ValueError(("Expected exactly one retained member",name,len(matches)))
    return matches[0]
def dot(a,b):return np.einsum("...i,...i->...",a,b)
def relative(a,b):
    return float(np.max(abs(a-b)/(1+np.maximum(abs(a),abs(b)))))

def material_adapter(data,destination):
    raw=np.asarray(data["world_six_global_rows"])
    if raw.ndim!=4 or raw.shape[-2:]!=(6,3):raise ValueError(("Unexpected actual six-jet layout",raw.shape))
    nr,na=raw.shape[:2];s=np.asarray(data["material_s"],float).reshape(-1)
    y=np.asarray(data["upper_wall_y"],float).reshape(-1);period=float(data["period"])
    if len(s)!=na or nr%2!=1 or len(y)>(nr+1)//2:raise ValueError(("Original component axes differ",nr,na,s.shape,y.shape))
    if not np.all(np.diff(s)>0) or not np.all(np.diff(y)>=0):raise ValueError("Retained axes are not ordered")
    if abs(s[0])>1e-12 or s[-1]>=period or abs(y[0])>1e-12:raise ValueError("Original material origin differs")
    # upper_wall_y labels only the original cylindrical/shoulder component.
    # The remaining rows belong to the positive-cap chart, not this wall axis.
    mid=nr//2;row=np.arange(nr);side=np.where(row>=mid,1.,-1.);distance=abs(row-mid)
    wall=distance<len(y);yy=np.full(nr,np.inf);yy[wall]=y[distance[wall]]
    local=np.remainder(s+period/4,period/2)-period/4
    opposite=np.rint((s-local)/(period/2)).astype(int)%2;op=(-1.)**opposite
    mask=(yy[:,None]<=1.36+1e-13)&(abs(local)[None,:]<1.24)
    rr,aa=np.nonzero(mask);ids=rr*na+aa
    ss,si=np.unique(local[aa],return_inverse=True)
    vv,vi=np.unique(np.maximum(yy[rr]-1.08,0.),return_inverse=True)
    reflection=np.column_stack((op[aa],side[rr],op[aa]))
    cache=dict(all_station_count=np.int64(nr*na+2),material_period=period,
        strong_station_ids=ids.astype(np.int64),unique_local_material_s=ss,unique_shoulder_v=vv,
        local_angle_index=si.astype(np.int64),shoulder_level_index=vi.astype(np.int64),
        native_world_reflection=reflection,physical_v_raw_derivative=side[rr],
        physical_v_raw_second_derivative=np.zeros(len(ids)))
    np.savez_compressed(destination,**cache)
    geo=dict(rows=rr,angles=aa,unsigned_wall_y=yy[rr],reference_half_width=float(raw[mid,0,0,0]),
             reflection=reflection,dv=side[rr],whole_wall_y=np.repeat(yy,na),nr=nr,na=na)
    report=dict(all_material_stations=nr*na+2,active_material_stations=len(ids),
        original_positive_wall_levels=len(y),unique_local_s=len(ss),unique_shoulder_v=len(vv),maximum_shoulder_v=float(vv.max()),
        period=period,old_complete_physical_builder_repeated=False,old_scientific_solves_repeated=False)
    return cache,geo,report

def original_chart(raw,normals):
    U,ss,_=np.linalg.svd(raw[:,1:3],full_matrices=False)
    if ss.min()<=0:raise ArithmeticError("A retained actual chart collapsed")
    L=(U/ss[:,None,:])@U.swapaxes(1,2)
    first=np.einsum("nij,njc->nic",L,raw[:,1:3])
    signs=np.sign(dot(np.cross(first[:,0],first[:,1]),normals))
    if np.any(signs==0):raise ArithmeticError("Retained chart orientation is unresolved")
    L[:,1]*=signs[:,None]
    return L
def transform(W,L):
    out=np.array(W,copy=True)
    out[:,1:3]=np.einsum("nij,njc->nic",L,W[:,1:3])
    H=np.stack([W[:,3],W[:,4],W[:,4],W[:,5]],axis=1).reshape(-1,2,2,3)
    HH=np.einsum("nia,nabc,njb->nijc",L,H,L)
    out[:,3]=HH[:,0,0];out[:,4]=HH[:,0,1];out[:,5]=HH[:,1,1]
    return out
def gram(W):
    return np.einsum("nic,njc->nij",W[:,1:3],W[:,1:3])
def full_geometry(W,faces,r,half,d):
    X=W[:,0];G=gram(W);cross=np.cross(W[:,1],W[:,2])
    area=np.linalg.norm(cross,axis=1)
    if area.min()<=0:raise ArithmeticError("A new actual chart collapsed")
    N=cross/area[:,None]
    II=np.stack([dot(W[:,3],N),dot(W[:,4],N),dot(W[:,4],N),dot(W[:,5],N)],axis=1).reshape(-1,2,2)
    eig,V=np.linalg.eigh(G)
    inv=(V/np.sqrt(eig)[:,None,:])@V.swapaxes(1,2)
    k=np.linalg.eigvalsh(inv@II@inv)
    C=X-r*N;projection=np.zeros_like(C);projection[:,1]=np.clip(C[:,1],-half,half)
    support=dot(N,C-projection)
    point=2*np.linalg.norm(X,axis=1);inside=2*np.linalg.norm(C,axis=1)+2*r
    a,b,c=faces.T
    signed=dot(np.cross(X[b]-X[a],X[c]-X[a]),N[a]+N[b]+N[c])
    report=dict(normal_radius=r,diameter_epigraph=d,maximum_absolute_principal_curvature=float(abs(k).max()),
        minimum_normalized_metric_eigenvalue=float(eig.min()),
        minimum_two_sided_focal_pencil=float(min(np.linalg.eigvalsh(G-r*II).min(),np.linalg.eigvalsh(G+r*II).min())),
        minimum_capsule_support=float(support.min()),maximum_centred_point_diameter=float(point.max()),
        maximum_inward_ball_diameter=float(inside.max()),nonpositive_oriented_faces=int((signed<=0).sum()),
        minimum_oriented_face_normal_product=float(signed.min()),
        all_sampled_capsule_conditions=bool(abs(k).max()<=1/r+2e-9 and support.min()>=1e-5-2e-9 and
            max(point.max(),inside.max())<=d+2e-9 and np.all(signed>0)))
    return report,N

def probe_cache(s,v,P):
    active=np.flatnonzero((abs(s)<1.24)&(v<=.28))
    ss,si=np.unique(s[active],return_inverse=True);vv,vi=np.unique(v[active],return_inverse=True)
    return dict(all_station_count=len(s),material_period=P,strong_station_ids=active,
        unique_local_material_s=ss,unique_shoulder_v=vv,local_angle_index=si,shoulder_level_index=vi,
        native_world_reflection=np.ones((len(active),3)),physical_v_raw_derivative=np.ones(len(active)),
        physical_v_raw_second_derivative=np.zeros(len(active)))
def spatial_audit(P,a,b,cfg):
    base=np.array([(s,v) for s in (-1.24,-1.225,-.83,-.29,0.,.29,.83,1.225,1.24)
                   for v in (.04,.085,.17,.25)])
    shifts=[(0.,0.)];layout=[]
    for h in cfg["spatial_difference_steps"]:
        start=len(shifts)
        shifts.extend([(h,0),(-h,0),(0,h),(0,-h),(h,h),(h,-h),(-h,h),(-h,-h)])
        layout.append((h,start))
    points=np.concatenate([base+np.array(q) for q in shifts],axis=0)
    K=ReleasedStrongWaistShoulders(probe_cache(points[:,0],points[:,1],P),
        angular_nodes=cfg["angular_nodes"],max_step=cfg["maximum_radial_step"])
    D=K.evaluate(a,b)[0].reshape(len(shifts),len(base),6,3)
    exact=D[0];reports=[]
    for h,k in layout:
        xp,xm,yp,ym,pp,pm,mp,mm=D[k:k+8,:,0]
        first=np.stack([(xp-xm)/(2*h),(yp-ym)/(2*h)],axis=1)
        second=np.stack([(xp-2*exact[:,0]+xm)/(h*h),(pp-pm-mp+mm)/(4*h*h),
                         (yp-2*exact[:,0]+ym)/(h*h)],axis=1)
        reports.append(dict(step=h,first_jet_error=relative(first,exact[:,1:3]),
                            second_jet_error=relative(second,exact[:,3:6])))
    zero_boundary=abs(base[:,0])==1.24
    report=dict(actual_continuous_material_probes=len(base),includes_both_true_angular_zero_boundaries=True,
        boundary_six_jet_maximum=float(abs(exact[zero_boundary]).max()),differences=reports)
    emit("ACTUAL_TWO_WAIST_SPATIAL_AUDIT",report)
    return report

def main(cfg,root,out):
    started=time.perf_counter();out.mkdir(exist_ok=True,parents=True)
    data=np.load(locate(root,cfg["original_physical_member"]),allow_pickle=False)
    cache,geo,adapter=material_adapter(data,out/"original-strong-waist-and-shoulder-material-map.npz")
    emit("ACTUAL_TWO_WAIST_MATERIAL_ADAPTER",adapter)
    raw=np.concatenate([np.asarray(data["world_six_global_rows"]).reshape(-1,6,3),np.asarray(data["pole_six"])])
    normals=np.concatenate([np.asarray(data["world_normal"]).reshape(-1,3),[[0.,-1.,0.],[0.,1.,0.]]])
    faces=np.asarray(data["F"],int);L=original_chart(raw,normals)
    model=ReleasedStrongWaistShoulders(cache,angular_nodes=cfg["angular_nodes"],max_step=cfg["maximum_radial_step"])
    ids=model.active;hard_active=geo["unsigned_wall_y"]<=1.185+1e-13
    base=np.array(model.baseline[:,:,:,0],copy=True)
    base[:,0,0]+=geo["reference_half_width"];base[:,0,1]+=np.minimum(geo["unsigned_wall_y"],1.08)
    base[:,2]*=geo["dv"][:,None];base[:,4]*=geo["dv"][:,None]
    base*=geo["reflection"][:,None,:]
    old_registration=relative(base[hard_active],raw[ids][hard_active])
    zero=model.evaluate(0.,0.,stations=ids)[0]
    baseline=dict(original_hard_six_jet_registration_error=old_registration,
        zero_parameter_change_maximum=float(abs(zero).max()),angle_model=model.base_report)
    emit("ACTUAL_TWO_WAIST_BASELINE_REGISTRATION",baseline)
    a,b=map(float,cfg["new_parameters"])
    change,A,B=model.evaluate(a,b,stations=ids)
    active_report=dict(model.last_report)
    d=np.asarray(cfg["parameter_audit_direction"],float);analytic=d[0]*A+d[1]*B
    parameter=[]
    for h in cfg["parameter_difference_steps"]:
        plus=model.evaluate(a+h*d[0],b+h*d[1],stations=ids)[0]
        minus=model.evaluate(a-h*d[0],b-h*d[1],stations=ids)[0]
        fd=(plus-minus)/(2*h);err=relative(fd,analytic)
        parameter.append(dict(step=h,complete_six_jet_directional_error=err))
        emit("ACTUAL_TWO_WAIST_PARAMETER_DIFFERENCE",parameter[-1])
    rng=np.random.default_rng(5427);load=rng.normal(size=analytic.shape)
    transpose=np.array([np.sum(load*A),np.sum(load*B)])
    lhs=float(np.sum(load*analytic));rhs=float(d@transpose)
    adjoint=abs(lhs-rhs)/(1+abs(lhs)+abs(rhs))
    W=raw.copy();W[ids]+=change
    normalW=transform(W,L);originalW=transform(raw,L)
    hard=np.r_[geo["whole_wall_y"]<=1.185+1e-13,[False,False]]
    region=np.asarray(data["hard_region"]).reshape(-1)
    if len(region)!=len(raw)-2:raise ValueError("Original hard-region array differs")
    positive=np.r_[region==3,[True,True]]
    hard|=positive
    g0=gram(originalW[hard]);gn=gram(normalW[hard])
    ev,U=np.linalg.eigh(g0);ir=(U/np.sqrt(ev)[:,None,:])@U.swapaxes(1,2)
    hard_error=float(abs(np.linalg.eigvalsh(ir@gn@ir)-1).max())
    positive_six=float(abs(W[positive]-raw[positive]).max())
    geometry,N=full_geometry(normalW,faces,cfg["normal_radius"],cfg["capsule_half_length"],cfg["diameter_epigraph"])
    spatial=spatial_audit(model.P,a,b,cfg)
    fields={key:np.asarray(data[key]) for key in data.files}
    fields.update(world_six_global_rows=W[:-2].reshape(geo["nr"],geo["na"],6,3),pole_six=W[-2:],
        world_normal=N[:-2].reshape(geo["nr"],geo["na"],3),V=W[:,0],
        released_closed_waist_parameters=np.array([a,b]))
    np.savez_compressed(out/"complete-new-two-waist-parameter-sphere-on-the-original-carrier.npz",**fields)
    np.savez_compressed(out/"actual-two-waist-parameter-change-and-jacobian.npz",
        active_station_ids=ids,parameters=[a,b],physical_change=change,
        alpha_derivative=A,beta_derivative=B,source_chart_transform=L[ids])
    passed=bool(old_registration<=cfg["hard_registration_tolerance"] and baseline["zero_parameter_change_maximum"]==0 and
        hard_error<=cfg["hard_metric_tolerance"] and positive_six==0 and
        min(v["complete_six_jet_directional_error"] for v in parameter)<=cfg["parameter_difference_tolerance"] and
        adjoint<=cfg["adjoint_tolerance"] and spatial["boundary_six_jet_maximum"]==0 and
        min(v["first_jet_error"] for v in spatial["differences"])<=cfg["spatial_first_jet_tolerance"] and
        min(v["second_jet_error"] for v in spatial["differences"])<=cfg["spatial_second_jet_tolerance"])
    result=dict(seconds=time.perf_counter()-started,adapter=adapter,baseline=baseline,
        new_parameters=[a,b],actual_angle_branch=active_report,parameter_differences=parameter,
        adjoint_relative_error=adjoint,complete_hard_relative_gram_error=hard_error,
        unchanged_positive_hard_six_jet_difference=positive_six,full_finite_geometry=geometry,spatial_audit=spatial,
        kernel_audit_passed=passed,continuum_Cauchy_existence_not_reproved=True,
        continuum_changed_normal_tube_not_certified=True,old_scientific_solves_repeated=0,
        this_field_does_not_replace_the_saved_eighth_joint_parent=True,completion_claimed=False)
    save(out/"summary.json",result);emit("ACTUAL_TWO_WAIST_COMPLETE_AUDIT_RESULT",result)
    if not passed:raise ArithmeticError("The new two-waist kernel failed a stated independent audit; actual fields retained")

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
