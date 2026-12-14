"""Shared material formulas, with original caller dependencies passed explicitly."""


def source_identity(HERE, jj, sha, params, prm):
    paths = [params, *(HERE.parent / path for path in prm["physical_source_files"])]
    ids = {f.name: dict(bytes=f.stat().st_size, sha256=sha(f.read_bytes())) for f in paths}
    return ids, sha(jj(ids))


def read_original_return(json, sha, out, number, family, level, seed):
    path = out / ("stage-%02d-return.json" % number)
    body = path.read_bytes()
    result = json.loads(body)
    if (result["stage"], result["family"], result["level"], result["design"]) != (
            number, family, level, "seed-%s" % seed):
        raise ValueError("Original stage return identifies a different initial condition")
    short = {k: result[k] for k in ("stage", "level", "family", "design", "status",
        "error", "score", "extrema", "point_shape", "point_sha256",
        "closed_point_sha256", "parent")}
    short["report"] = dict(path=path.name, bytes=len(body), sha256=sha(body))
    return short


def original_selected_point(file_digest, json, np, os, point, job, prm, family, index, short):
    number = short["stage"]
    out = job["out"]
    record = json.loads((out / ("stage-%02d-return.json" % number)).read_bytes())
    state_path = out / ("stage-%02d-field.npz" % number)
    with state_path.open("rb") as stream:
        if (os.fstat(stream.fileno()).st_size, file_digest(stream, "sha256").hexdigest()) != (
                record["field_npz_bytes"], record["field_npz_sha256"]):
            raise ValueError("Selected stage field differs from its own complete original report")
    with np.load(state_path, allow_pickle=False) as arrays:
        z = arrays["static_and_temporal_words"]
        flow = arrays["shared_world_rotating_coefficients"]
    sp, design = prm["levels"][0], prm["starts"][index]
    pk, identity = point(job, family, sp, design, z, flow)
    if pk != record["closed_point_sha256"] or identity != record["identity"]:
        raise ValueError("Recovered original coarse words or original rotation identify a different field")
    return dict(point=pk, z=z, flow=flow, spec=sp, design=design,
                score=record["score"], identity=identity)


def publish_progress(os, write, out, summary, workers):
    write(out / "matrix-coarse-workers.json", dict(family=summary["matrix_family"],
          coordinator_pid=os.getpid(), workers=workers))
    write(out / "summary.json", summary)


def finish_family(event, exception, field, np, probe, refine, terminal, write, out, prm, f, cur, summary):
    fam = prm["families"]
    cfg = prm["terminal"]
    mesh = np.linspace(0, 1, cfg["mesh_intervals"]+1)
    phases = np.unique(np.r_[np.linspace(0,1,cfg["phase_intervals"]+1), mesh])
    dest=out if f==fam[0] else out/f;dest.mkdir(exist_ok=True)
    world,ref=refine(cur,f,dest,cfg)
    try:
        if world is None:raise ArithmeticError("final fixed double-core field unavailable")
        result=terminal.export(dest,cur["point"],phases,mesh,world.read,lambda x,q:world.read(x,q,0.),
             progress=lambda v:event(dict(terminal=f,measurement=v)),hold_patch=(0.,1.,.001,.015),
             material_witness=(1.,float(world.donor.psi_at_longitude(1.98,0.))),chart_read=world.chart,
             section_extra=np.unique(np.r_[1+field.control.extra_local(world.edge),3+field.control.extra_local(world.edge)]))
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        result=dict(point_sha256=cur["point"],completed_phases=0,phase_count=len(phases),phases=[],meshes=[],
              details=[],complete_requested_meshes=False,all_phase_measurements_returned=False,errors=[dict(where="complete double-lip closed body",**exception(e))],finite_extrema={})
    try:
        if world is None:raise ArithmeticError("no final represented physical surface")
        bounds=probe.certificate(world)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        bounds=dict(error=exception(e),actual_continuous_reach_verified=False)
    try:
        if world is None:raise ArithmeticError("no final represented physical surface")
        final_flow=probe.measure_flow(world,phases,cfg["fixed_radial"][-1],cfg["fixed_angles"][-1],
                                      cfg["terminal_flow_offsets"])
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        final_flow=dict(error=exception(e),requested_phases=len(phases),
                        coefficient_identity=probe.identity(cur["flow"]),continuous_whole_reach_verified=False)
    try:
        if world is None:raise ArithmeticError("no final represented physical surface")
        final_moment=probe.endpoint_moment_domain(world,phases,cfg["fixed_angles"][-1])
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        final_moment=dict(error=exception(e),requested_phases=len(phases))
    try:
        if world is None:raise ArithmeticError("no physical terminal field")
        widths=probe.whole_shoulder_domain(world,phases,cfg["fixed_angles"][-1])
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        widths=dict(error=exception(e),requested_phases=len(phases))
    try:
        if world is None:raise ArithmeticError("no final physical surface for the interval comparison")
        three=probe.three_sites(world,phases,cfg["fixed_angles"][-1])
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
        three=dict(error=exception(err),requested_phases=len(phases))
    result["straight_interval_three_site_bounds"]=write(dest/"straight-interval-three-label-terminal.json",three)
    result["whole_matching_width"]=write(dest/"prescribed-exit-shoulders-terminal.json",widths)
    moment_file=write(dest/"positive-endpoint-terminal.json",final_moment)
    result["positive_endpoint_domain"]=moment_file
    try:
        if world is None:raise ArithmeticError("the physical terminal world was not constructed")
        core=probe.material.core_enclosure(world.donor.divisions)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        core=dict(error=exception(e),core_reach_lower=None,full_shell_reach=None)
    result["corrected_finite_core"]=write(dest/"corrected-finite-core-terminal.json",core)
    flow_file=write(dest/"shared-world-flow-terminal.json",final_flow)
    result["shared_world_flow"]=flow_file
    macro=write(dest/"continuous-macro-lip-bounds.json",bounds)
    result["frozen_evaluation"]=ref;result["continuous_macro_bounds"]=macro
    ix=write(dest/"closed-geometry-index.json",result)
    summary["terminals"][f]=dict(point=cur["point"],index=ix,phases=len(phases),returned=result.get("completed_phases"),
             straight_interval_three_site_bounds=result["straight_interval_three_site_bounds"],
             whole_matching_width=result["whole_matching_width"],corrected_finite_core=result["corrected_finite_core"],errors=result.get("errors"),finite_extrema=result.get("finite_extrema"),analytic_bounds=macro,shared_world_flow=flow_file,positive_endpoint_domain=moment_file,
             frozen_initial_metric=cur["identity"]["frozen_initial_metric"])
    write(out/"summary.json",summary)


def init(geometry, np, self, j, cut, weight):
    u,v=j[...,1,:],j[...,2,:]
    f=geometry.dot(u,v);area=np.linalg.norm(np.cross(u,v),axis=-1)
    if np.min(area)<1e-10:raise ArithmeticError("degenerate fitted area in full second form")
    n=np.cross(u,v)/area[...,None];w=area
    x=j[...,3,:];y=j[...,4,:]-f[...,None]*x
    z=j[...,5,:]-2*f[...,None]*j[...,4,:]+f[...,None]**2*x
    a=geometry.dot(n,x);b=geometry.dot(n,y)/w;c=geometry.dot(n,z)/w**2
    U=a/cut;V=b/cut;W=c/cut
    vals=[];coefs=[]
    for sign in (-1.,1.):
        raw=V**2-(1+sign*U)*(1+sign*W)
        plus=np.maximum(raw,0.);factor=weight*(raw>0)/(2*cut*np.sqrt(1+plus))
        vals.append(weight*plus/(1+np.sqrt(1+plus)))
        coefs.append(np.stack((-sign*(1+sign*W),2*V,-sign*(1+sign*U)),axis=-1)*factor[...,None])
    for value,index in ((U,0),(W,2)):
        vals.append(weight*np.maximum(abs(value)-1.,0.))
        cc=np.zeros(value.shape+(3,));cc[...,index]=weight*np.sign(value)*(abs(value)>1)/cut;coefs.append(cc)
    self.r=np.stack(vals,axis=-1)
    self.v=[]
    for i in range(3):
        aa,bb,cc=np.eye(3)[i]
        hn=aa*x+bb*y/w[...,None]+cc*z/w[...,None]**2
        hn=(hn-n*geometry.dot(hn,n)[...,None])/area[...,None]
        fw=-bb*b/w-2*cc*c/w
        ff=-bb*a/w-2*cc*b/w-f*fw/w
        g=np.zeros_like(j)
        g[...,1,:]=np.cross(v,hn)+ff[...,None]*v
        g[...,2,:]=np.cross(hn,u)+ff[...,None]*u+(fw/w)[...,None]*v
        g[...,3,:]=(aa-bb*f/w+cc*f*f/w**2)[...,None]*n
        g[...,4,:]=(bb/w-2*cc*f/w**2)[...,None]*n
        g[...,5,:]=(cc/w**2)[...,None]*n
        self.v.append(g)
    self.C=np.stack(coefs,axis=-2)
    self.facts=dict(maximum_transverse_normal_curvature=float(np.max(abs(a))),
        maximum_orthonormal_mixed_normal_curvature=float(np.max(abs(b))),
        maximum_longitudinal_normal_curvature=float(np.max(abs(c))),
        largest_positive_and_negative_determinant_deficits=[float(np.max(np.maximum(V**2-(1+sg*U)*(1+sg*W),0))) for sg in (-1.,1.)])


def transpose(np, self, a):
    out=np.zeros((self.n,6,3));p=a[:,None]*self.dp
    np.add.at(out[:,0],self.j,p);np.add.at(out[:,0],self.i,-p)
    np.add.at(out[:,1],self.i,a[:,None]*self.dx);np.add.at(out[:,2],self.i,a[:,None]*self.dq)
    return out


def arclength_site_response(Model, np, self, index, local):
    ix=np.array([index])
    words=[x.at(ix) for x in self.raw]
    h=1.e-24
    B=[]
    mark=np.array([local])
    pos=self.read(mark,ix).real[0]
    for axis in range(3):
        kick=[0.,0.,0.];kick[axis]=1j*h
        model=Model(self.w,self.side,self.collar,self.q[ix],words,self.phase,
                    column_base=self,physical_kick=kick)
        B.append(model.read(mark,np.array([0])).imag[0,0]/h)
    cols=np.array(B)
    segment=next((i for i,(b,_,m,_,_) in enumerate(self.segments)
                  if local<(b.v[index]+m.v[index]).real),10)
    return dict(segment=segment,actual_response_includes_R974_four_moments_and_moving_material_inverse=True,
        R971_common_rotation_and_two_physical_lengths=dict(actual_physical_response_columns=cols.tolist(),
            actual_absolute_physical_three_column_determinant=float(abs(np.linalg.det(cols))),
            actual_physical_three_column_singular_values=np.linalg.svd(cols,compute_uv=False).tolist(),
            mixed_angular_gram_by_three_independent_physical_slopes=(np.stack((pos[1],2*pos[2]))@cols.T).tolist()))


def scan(LAMBDA, OFFSETS, direction, direction_value, np, sector, j, alpha, height, xi, psi, piece):
    n,_=direction(j,1.)
    records={}
    lower=0.;upper=None;weak=0
    for delta in OFFSETS:
        er,et,b,bp,h,hp,x,y,R,A,B=sector(j[...,0,:],n,delta,alpha,height)
        positive=B>0;negative=B<0
        if np.any(positive):lower=max(lower,float(np.max(-A[positive]/B[positive])))
        if np.any(negative):
            v=float(np.min(-A[negative]/B[negative]));upper=v if upper is None else min(v,upper)
        weak+=int(np.count_nonzero((B==0)&(A<=0)))
        for lam in (1.,16.,LAMBDA):
            value,_,_=direction_value(er,h,x,y,n,lam);raw=A+lam*B
            k=str(int(lam))
            for label,arr in (("minimum_normalized",value),("minimum_raw",raw)):
                old=records.setdefault(k,{}).get(label)
                ij=np.unravel_index(np.argmin(arr),arr.shape);v=float(arr[ij])
                if old is None or v<old["value"]:
                    records[k][label]=dict(value=v,piece=piece,material_x=float(piece+xi[ij[0]]),
                       material_psi=float(psi[ij[1]]),phase=float(alpha),offset=float(delta))
    return dict(weights=records,strict_lower=lower,strict_upper=upper,zero_B_nonpositive_A=weak,
                evaluated_signed_points=int(n[...,0].size*len(OFFSETS)))


def fibre_at(ANCHORS, self, index):
    def item(z):
        return dict(length=float(z.v[index].real),angular_first=float(z.d[index].real),
                    angular_second=float(z.dd[index].real))
    return dict(optional_before=[item(z) for z in self.old_optional],
                optional_additions=[item(z) for z in self.null_added],
                anchors_before=[item(z) for z in self.old_anchor],
                anchors_after=[item(self.dwell[i]) for i in ANCHORS],
                anchor_indices=list(ANCHORS),
                compensation_columns=[[item(a) for a in col] for col in self.anchor_columns],
                scale=float(self.null_scale.v[index].real))


def physical_domain_four_moment_fibre_arclength_site_response(ANCHORS, np, self, index, local):
    site=np.array([index])
    jet=self.read(np.array([local]),site).real[0]
    tangent=jet[1]
    angular=jet[2]
    segment=next((k for k,(s,_,m,_,_) in enumerate(self.segments)
                  if local<float((s.v+m.v)[index].real)),10)
    count=(segment+1)//2
    axes=np.array([[x.v[index].real for x in axis] for axis in self.axes])
    result=[]
    for optional,column in zip((1,4),self.anchor_columns):
        rate={i:-a.v[index].real for i,a in zip(ANCHORS,column)}
        rate[optional]=1.
        response=np.zeros(3)
        for i in range(count):
            direction=np.array([z.v[index].real for z in self.V[i]])@axes
            response+=rate.get(i,0.)*(direction-tangent)
        result.append(dict(optional_waypoint=optional,world_position_per_independent_length=response.tolist(),
                           mixed_per_independent_angular_slope=float(tangent@response),
                           angular_per_independent_angular_slope=float(2*angular@response)))
    return dict(segment=segment,completed_straight_intervals=count,physical_slope_response=result)


def choices(base_values, np, unit_jet, j, b):
    T,_=unit_jet(j);P=j[...,2,:]
    f,_,w2,_=base_values(b)
    if np.any(w2<1.e-12):raise ArithmeticError("singular physical initial angular frame in R869")
    v2=1-T*T
    # These are squared signed-root margins; choose a chart before computing its square root.
    score=v2-(P-T*f[...,None])**2/w2[...,None]
    normal=np.cross(T,P);sign=np.where(normal<0,-1.,1.)
    axis=np.argmax(score,axis=-1)
    previous=np.concatenate((axis[:1],axis[:-1]),axis=0)
    return axis,previous,sign


def chart(base_values, dot, np, unit_jet, j, b, which, sign):
    axis=np.eye(3)[which];sg=np.take_along_axis(sign,which[...,None],axis=-1)[...,0]
    T,Ts=unit_jet(j);P=j[...,2,:];Ps=j[...,4,:]
    f,fs,w2,wds=base_values(b)
    z=dot(T,axis);zs=dot(Ts,axis);H=dot(P,axis);Hs=dot(Ps,axis)
    v2=1-z*z;w=np.sqrt(w2)
    # Mark invalid input explicitly. Dummy denominators only serve inactive
    # arithmetic. Invalid sites contribute a real domain debt and no transport observation.
    raw=v2-(H-z*f)**2/w2
    usable=(v2.real>1.e-7)&(raw.real>1.e-7)
    v=np.sqrt(np.where(usable,v2,1.))
    t=(T-z[...,None]*axis)/v[...,None];N=np.cross(axis,t)
    vs=-z*zs/v
    B=(H-z*f)/v;Bs=(Hs-zs*f-z*fs-B*vs)/v
    p=(f-z*H)/v;ps=(fs-zs*H-z*Hs-p*vs)/v
    J=sg*np.sqrt(np.where(usable,w2-B*B,1.));Js=(wds-B*Bs)/J
    phis=dot(Ts,N)/v
    target=p[...,None]*t+J[...,None]*N+H[...,None]*axis
    target_s=(ps-J*phis)[...,None]*t+(Js+p*phis)[...,None]*N+Hs[...,None]*axis
    err=(P-target)/w[...,None]
    derivative=Ps-target_s
    transport=np.stack((dot(t,derivative)/w,dot(N,derivative)/w),axis=-1)
    return raw,usable,np.where(usable[...,None],err,0.),np.where(usable[...,None],transport,0.)


def linearize(np, self):
    if self.grads is not None:return
    j,b=self.inputs
    self.grads=np.empty(self.r.shape+(2,4,3))
    for side in range(2):
        src=(j if side==0 else b).astype(complex)
        for a in range(4):
            for c in range(3):
                src[...,a+1,c]+=1.e-24j
                val=self.value(src,b)[0] if side==0 else self.value(j,src)[0]
                self.grads[...,side,a,c]=val.imag/1.e-24
                src[...,a+1,c]-=1.e-24j


def value(chart, np, self, j, b):
    raw,good,err,flow=chart(j,b,self.axis,self.sign)
    prv,ok,other,_=chart(j,b,self.previous,self.sign)
    gap=np.where((self.switch&good&ok)[...,None],err-other,0.)
    domain=np.where(raw.real<.04,.04-raw,0.)
    back=np.where(self.switch&(prv.real<.003),.003-prv,0.)
    values=np.concatenate((domain[...,None],.16*flow,.45*err,back[...,None],gap),axis=-1)
    return self.weight*values*self.mask[...,None],raw,good,err,flow,prv,ok,gap


def vjp(np, self, y):
    self.linearize()
    vals=np.sum(self.grads*y[...,None,None,None],axis=-4)
    shape=y.shape[:-1]+(6,3)
    j=np.zeros(shape);b=np.zeros(shape)
    j[...,1:5,:]=vals[...,0,:,:];b[...,1:5,:]=vals[...,1,:,:]
    return j,b
