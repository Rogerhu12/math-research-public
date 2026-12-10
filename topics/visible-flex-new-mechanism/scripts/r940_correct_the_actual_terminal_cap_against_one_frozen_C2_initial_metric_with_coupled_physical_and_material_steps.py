"""Correct the actual terminal cap against one frozen C2 initial metric.

The target is the certified literal initial sphere. Every trial changes the
actual physical position and appends a separately positive material disk map,
while all three entries of g0 remain fixed. The boundary-energy target is
unchanged for a rotational disk. Both complete physical geometry lattices are
priced before each acceptance; no finite result asserts a full-time family.
"""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
import r940_continue_the_returned_joint_energy_field_with_all_persisted_contacts_and_a_true_geometry_repair_phase as prior
import r940_protect_the_exact_hard_metric_and_join_its_true_two_jet_to_the_saved_fixed_initial_cap as initial
import r940_continue_the_actual_repaired_cap_with_both_complete_geometry_lattices_in_every_trial as paired
parent=prior.parent
material=prior.material
energy=prior.energy
moving=prior.moving
emit=prior.emit

def physical_world(actual,d,z,m,layers):
    return prior.registered(material.ActualWorld(actual,d,z),m,layers)

def restore_fixed_reference(root,cfg):
    path=next(root.rglob(cfg["fixed_reference_member"]))
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    if digest!=cfg["fixed_reference_sha"]:raise ArithmeticError("the frozen initial geometry changed")
    report_path=next(root.rglob(cfg["fixed_reference_report"]))
    report=json.loads(report_path.read_text())
    if hashlib.sha256(report_path.read_bytes()).hexdigest()!=cfg["fixed_reference_report_sha"]:
        raise ArithmeticError("the complete initial certificate changed")
    if report["canonical_member"]["sha256"]!=digest or not report["geometry"]["continuous_geometry_pass"]:
        raise ArithmeticError("the new fixed initial geometry has no complete passed certificate")
    a=np.load(path,allow_pickle=False)
    if not np.array_equal(a["waist_height_rational"],[1,40]):raise ArithmeticError("the initial cylinder changed")
    if not bool(a["first_node_from_exact_analytic_hard_end"]):
        raise ArithmeticError("the protected original hard metric is missing")
    ref,_,hard,pole=initial.build_reference(a)
    if "hard_sector" not in report["geometry"]:
        raise ArithmeticError("the complete certificate omits the exact protected hard sector")
    return ref,dict(member=digest,certificate_sha256=cfg["fixed_reference_report_sha"],
        initial_continuous_geometry=report["geometry"]["whole_meridian_bounds"],
        defining_source=cfg["fixed_reference_defining_source"],pole=pole,
        scope="This one complete g0 is fixed before all subsequent correction steps")

class FixedGrid(material.Grid):
    def __init__(self,world,m,shape,offset,ref):
        super().__init__(world,m,shape,offset)
        self.reference=ref
        a,b,c=ref.metric_x(self.radial,.55)
        # ActualWorld and a composition of RegisteredWorld have the same fixed
        # seam b=.55. The explicit assertion is made in main before these grids.
        a=np.repeat(a,self.shape[1]);b=np.repeat(b,self.shape[1]);c=np.repeat(c,self.shape[1])
        H=np.empty((len(self.x),2,2))
        H[:,0,0]=a/self.sc[:,0]**2
        H[:,0,1]=H[:,1,0]=b/(self.sc[:,0]*self.sc[:,1])
        H[:,1,1]=c/self.sc[:,1]**2
        self.fixed_W=np.linalg.inv(np.linalg.cholesky(H))

    def state(self,z):
        k=self.m.nk;da=z[:k];db=z[k:]
        X=self.x+self.B@da;U=self.u+2*np.pi*(self.B@db)
        Xx=1+self.D@da;Xu=self.E@da;Ux=2*np.pi*(self.D@db);Uu=1+2*np.pi*(self.E@db)
        F=self.world.jets(X,U)
        A=(F[1]*Xx[:,None]+F[2]*Ux[:,None])/self.sc[:,0,None]
        B=(F[1]*Xu[:,None]+F[2]*Uu[:,None])/self.sc[:,1,None]
        Q=np.stack((A,B),axis=2);G=Q.swapaxes(1,2)@Q
        W=self.fixed_W;lam,V=np.linalg.eigh(W@G@W.swapaxes(1,2));vectors=W.swapaxes(1,2)@V
        values=np.stack((1-lam[:,0],lam[:,1]-1));j=int(values.max(axis=0).argmax())
        meta=dict(peak=float(values.max()),rms=float(np.sqrt(np.mean((lam-1)**2))),
            spectrum=[float(lam.min()),float(lam.max())],worst_material_x_u=[float(self.x[j]),float(self.u[j])],
            points=len(self.x),comparison="one frozen complete initial induced metric")
        return values,meta,(F,A,B,Xx,Xu,Ux,Uu,lam,vectors)

    def price(self,z):
        return self.state(z)[1]

def fixed_rows(grid,state,mapped,channel,indices):
    F,A,B,Xx,Xu,Ux,Uu,lam,V=state
    # These rows are used only at the identity of a fresh material layer.
    if max(np.max(abs(Xx-1)),np.max(abs(Xu)),np.max(abs(Ux)),np.max(abs(Uu-1)))>1e-12:
        raise ArithmeticError("fixed differential requires the new layer identity")
    indices=np.asarray(indices,dtype=int);answer=[]
    sign=-1. if channel==0 else 1.
    for start in range(0,len(indices),192):
        ids=indices[start:start+192]
        p=V[ids,0,channel];q=V[ids,1,channel]
        w0=p/grid.sc[ids,0];w1=q/grid.sc[ids,1]
        T=p[:,None]*A[ids]+q[:,None]*B[ids]
        BB=mapped.basis(grid.x[ids],grid.u[ids])
        physical=2*T[:,mapped.axes]*(w0[:,None]*BB[1]+w1[:,None]*BB[2])
        phi,D,E=grid.B[ids],grid.D[ids],grid.E[ids]
        dot=lambda a,b:np.sum(a*b,axis=1)
        linear=w0[:,None]*D+w1[:,None]*E
        first=dot(T,w0[:,None]*F[3,ids]+w1[:,None]*F[4,ids])[:,None]*phi
        first+=dot(T,F[1,ids])[:,None]*linear
        second=dot(T,w0[:,None]*F[4,ids]+w1[:,None]*F[5,ids])[:,None]*phi
        second+=dot(T,F[2,ids])[:,None]*linear
        answer.append(sign*np.column_stack((physical,2*first,4*np.pi*second)))
    return np.vstack(answer)

def active_coupled_rows(actual,d,z,m,layers,shape,offset,bank,reference):
    grid=FixedGrid(physical_world(actual,d,z,m,layers),m,shape,offset,reference)
    values,meta,state=grid.state(np.zeros(m.nc))
    fresh=parent.active_indices(values,grid.shape,160)
    selected=fresh if bank is None else [np.unique(np.r_[a,b]) for a,b in zip(bank,fresh)]
    mapped=prior.MappedDirections(d,m,layers)
    A=np.vstack([fixed_rows(grid,state,mapped,k,ids) for k,ids in enumerate(selected)])
    v=np.concatenate([values[k,ids] for k,ids in enumerate(selected)])
    return v,A,meta,selected,grid

def nonlinear_prices(grids,actual,d,z,m,layers,c):
    world=physical_world(actual,d,z,m,layers)
    answer=[]
    for grid in grids:
        grid.world=world
        # Both the normalization and g0 remain fixed in this nonlinear line search.
        answer.append(grid.price(c))
    return answer

def coupled_derivative_gate(actual,d,z,m,layers,reference):
    grid=FixedGrid(physical_world(actual,d,z,m,layers),m,(11,53),(.419,.237),reference)
    value,meta,state=grid.state(np.zeros(m.nc))
    mapped=prior.MappedDirections(d,m,layers)
    ids=np.arange(len(grid.x))
    J=np.stack([fixed_rows(grid,state,mapped,k,ids) for k in range(2)])
    delta=np.cos(.371*np.arange(len(z)+m.nc)+.29)
    delta*=.025/max(1.,np.max(abs(J@delta)),m.lip(delta[len(z):]))
    expected=J@delta;dz=delta[:len(z)];dc=delta[len(z):];h=2e-6
    grid.world=physical_world(actual,d,z+h*dz,m,layers)
    plus=grid.state(h*dc)[0]
    grid.world=physical_world(actual,d,z-h*dz,m,layers)
    minus=grid.state(-h*dc)[0]
    gap=abs(value[0]+value[1])>2e-5
    error=float(np.max(abs(((plus-minus)/(2*h)-expected)[:,gap]))/(1+np.max(abs(expected))))
    if error>3e-5:raise ArithmeticError(("actual fixed-g0 coupled derivative",error))
    return dict(frozen_full_g0_coupled_relative_fd_error=error,
        physical_columns=len(z),material_columns=m.nc,step=h,
        target_derivative="exactly zero: the complete initial induced metric is frozen")

def restore(root,d,m,original_layers,cfg):
    p=next(root.rglob(cfg["coupled_parent_member"]))
    if hashlib.sha256(p.read_bytes()).hexdigest()!=cfg["coupled_parent_sha"]:
        raise ArithmeticError("wrong actual physical/material continuation member")
    a=np.load(p,allow_pickle=False)
    if str(a["exact_background_sha"])!=cfg["physical_parent_member"] or str(a["actual_core_sha"])!=cfg["new_core_member_sha"]:
        raise ArithmeticError("actual physical background or shared core changed")
    if not np.array_equal(a["increment_basis"],[d.n,d.frequency,d.degree]) or not np.array_equal(a["material_basis"],cfg["material_basis"]):
        raise ArithmeticError("actual physical/material basis changed")
    z=a["physical_increment_coefficients"].copy()
    layers=a["fixed_material_layers"].copy()
    if z.shape!=(len(d.axes),) or not np.isfinite(z).all():
        raise ArithmeticError("actual physical increment has wrong columns")
    if len(layers)<len(original_layers) or not np.array_equal(layers[:len(original_layers)],original_layers):
        raise ArithmeticError("retained positive layers were not restored literally")
    certificates=[m.certified_lip(row) for row in layers]
    addresses=[];identities=[]
    for name,count in cfg["coupled_contact_counts"].items():
        f=next(root.rglob(name));q=np.load(f,allow_pickle=False)
        if not np.array_equal(q["last_priced_physical_coefficients"],z) or str(q["source_parent"])!=cfg["physical_parent_member"]:
            raise ArithmeticError(("actual contact bank belongs to a different world",name))
        rows=q["material_addresses"]
        if rows.shape!=(count,2) or not np.isfinite(rows).all():
            raise ArithmeticError(("missing actual physical contacts",name,rows.shape))
        addresses.append(rows)
        identities.append(dict(name=name,count=count,sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
    f=next(root.rglob(cfg["coupled_parent_report"]));report=json.loads(f.read_text())
    if report["final_member"]["sha256"]!=cfg["coupled_parent_sha"]:
        raise ArithmeticError("the actual parent report does not name the restored field")
    maxima=[]
    for q in [report["initial"]["geometry"],report["final"]["geometry"],report["independent_geometry"]]+[r.get("geometry",{}) for r in report["trials"]]:
        if "worst_focal_t_u" in q:maxima.append(q["worst_focal_t_u"])
    if maxima:addresses.append(np.asarray(maxima,float))
    cfg["_returned_contact_addresses"]=np.vstack(addresses)
    return z,layers,dict(member=cfg["coupled_parent_sha"],contacts=identities,
        saved_trial_maxima=len(maxima),actual_positive_layer_bounds=certificates,old_steps_repeated=0)

def save(out,label,z,d,cfg,m,layers,price):
    # The retained layer array is the complete literal composition at this state.
    return prior.save(out,label,z,d,cfg,m,np.asarray(layers),price)

def absorb_final_work_contacts(out,z,cfg,trials):
    name="retained-extrema-%d-%d.npz"%tuple(cfg["dense_geometry"])
    f=out/name
    if not f.is_file():raise ArithmeticError("the final work contact bank was not persisted")
    q=np.load(f,allow_pickle=False)
    if not np.array_equal(q["last_priced_physical_coefficients"],z) or str(q["source_parent"])!=cfg["physical_parent_member"]:
        raise ArithmeticError("final work contacts are not from the same final physical field")
    rows=q["material_addresses"];extra=[]
    for r in trials:
        v=r.get("geometry",{})
        if "worst_focal_t_u" in v:extra.append(v["worst_focal_t_u"])
    pieces=[cfg["_returned_contact_addresses"],rows]
    if extra:pieces.append(np.asarray(extra,float))
    cfg["_returned_contact_addresses"]=np.vstack(pieces)
    return dict(name=name,count=len(rows),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),
                all_new_saved_trial_maxima=len(extra))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3])
    out.mkdir(exist_ok=True,parents=True);cfg["_physical_contact_output"]=str(out);started=time.monotonic()
    seed,plain,m,original_layers,identity=energy.mean.restore(cfg,root)
    actual=parent.World(seed,plain.d,plain.z);actual.dev=seed.dev;actual.end=seed.end
    d=parent.Directions(seed.b,*cfg["joint_physical_basis"])
    z,layers,continuation=restore(root,d,m,original_layers,cfg)
    reference,reference_identity=restore_fixed_reference(root,cfg)
    if abs(actual.b-.55)>1e-15:raise ArithmeticError("the frozen reference seam changed")
    cfg["_inherited_extrema_addresses"]=cfg["_returned_contact_addresses"]
    identity["one_frozen_initial_metric"]=reference_identity
    identity["actual_coupled_parent"]=continuation
    identity["diameter_scope"]="terminal construction may use D<=3.05; the one frozen initial sphere has its own complete D0<2.86 and radius-.286 tube certificate"
    bank=paired.PairedLiteralExtrema(actual,d,cfg,(.417,.293))
    e=prior.EnergyRows(root,d,cfg)
    gates=dict(coupled=coupled_derivative_gate(actual,d,z,m,layers,reference),
        actual_geometry=moving.dense.actual_finite_difference(bank,z,cfg),
        actual_energy=prior.actual_energy_gate(e,z))
    shapes=[cfg["joint_work"],cfg["joint_guard"]];offsets=[(.317,.719),(.783,.193)]
    initial_grids=[FixedGrid(physical_world(actual,d,z,m,layers),m,s,o,reference) for s,o in zip(shapes,offsets)]
    first=nonlinear_prices(initial_grids,actual,d,z,m,layers,np.zeros(m.nc))
    first_geo=bank.scan(z,cfg)
    initial=dict(metric=first,energy=e.price(z)[2],geometry=bank.summary(first_geo,cfg))
    emit("ACTUAL_FIXED_G0_COUPLED_START",dict(identity=identity,gates=gates,initial=initial))
    if first_geo[2:].max()>2e-7:raise ArithmeticError("nonfocal parent geometry requires separate restoration")
    save(out,"actual-coupled-initial",z,d,cfg,m,layers,initial)
    del initial_grids
    history=[];trials=[];metric_bank=[None,None];geo_bank=np.empty(0,dtype=int)
    weight=cfg["energy_objective_weight"]
    for step in range(cfg["coupled_steps"]):
        systems=[];grids=[];same=[]
        for i,(shape,offset) in enumerate(zip(shapes,offsets)):
            v,A,meta,metric_bank[i],grid=active_coupled_rows(actual,d,z,m,layers,shape,offset,metric_bank[i],reference)
            systems.append((v,A,meta));grids.append(grid)
        log,J,ep=e.price(z,True);gs=bank.scan(z,cfg)
        phase="geometry" if gs[:2].max()>0 else "metric"
        before=max(*(a[2]["peak"] for a in systems),weight*ep["log_peak"])
        zeros=np.zeros((len(log),m.nc));JE=np.column_stack((weight*J,zeros))
        vm=np.concatenate([weight*log,-weight*log,*[a[0] for a in systems]])
        Am=np.vstack([JE,-JE,*[a[1] for a in systems]])
        sel=parent.active_indices(gs,bank.shape,cfg["geometry_contacts"])
        geo_bank=np.unique(np.r_[geo_bank,*sel])
        vg,AG=bank.active(z,geo_bank,cfg)
        Ag=np.concatenate((AG,np.zeros((*AG.shape[:-1],m.nc))),axis=-1)
        accepted=False
        for trust in cfg["coupled_trust"]:
            delta,pred=parent.proposal(vm,Am,vg,Ag,phase,cfg["geometry_repair_objective_ceiling"],trust)
            if delta is None:
                trials.append(dict(step=step,trust=trust,proposal=pred));continue
            dz=delta[:len(z)];dc=delta[len(z):]
            lip=m.lip(dc);scale=min(1.,cfg["new_layer_lip_ceiling"]/max(lip,1e-30))
            dz*=scale;dc*=scale
            pred=dict(pred,entire_direction_positive_map_scale=scale,raw_new_layer_lip=lip)
            for half in range(cfg["coupled_halvings"]):
                fraction=2.**(-half);candidate=z+fraction*dz;c=fraction*dc
                newlip=m.lip(c)
                row=dict(step=step,trust=trust,half=half,phase=phase,proposal=pred,
                         new_layer_lip=newlip,comparison="one frozen initial induced metric")
                ok=newlip<cfg["new_layer_lip_ceiling"]+1e-11
                if ok:
                    met=nonlinear_prices(grids,actual,d,candidate,m,layers,c);row["metric"]=met
                    ceiling=cfg["geometry_repair_objective_ceiling"] if phase=="geometry" else before-max(1e-8,1e-5*before)
                    ok=max(a["peak"] for a in met)<ceiling
                if ok:
                    en=e.price(candidate)[2];row["energy"]=en
                    objective=max(*(a["peak"] for a in met),weight*en["log_peak"]);row["objective"]=objective
                    ok=objective<ceiling
                if ok:
                    cg=bank.scan(candidate,cfg);row["geometry"]=bank.summary(cg,cfg)
                    geo_bank=np.unique(np.r_[geo_bank,cg.argmax(axis=1)])
                    if phase=="geometry":
                        ok=cg[2:].max()<=2e-7 and cg[:2].max()<gs[:2].max()-max(1e-7,1e-5*abs(gs[:2].max()))
                    else:ok=cg.max()<=2e-7
                candidate_layers=np.vstack((layers,c))
                row["accepted"]=bool(ok)
                row["member"]=save(out,("coupled-accepted-" if ok else "coupled-rejected-")+str(len(trials)),
                    candidate,d,cfg,m,candidate_layers,None)
                trials.append(row)
                if ok:
                    row["certified_new_layer_lip_upper"]=m.certified_lip(c)
                    z=candidate;layers=candidate_layers;history.append(row);accepted=True
                    save(out,"actual-coupled-checkpoint",z,d,cfg,m,layers,row)
                    (out/"actual-coupled-progress.json").write_text(json.dumps(dict(history=history,trials=trials),indent=2)+"\n")
                    emit("ACTUAL_FIXED_G0_COUPLED_ACCEPT",row);break
            if accepted:break
        if not accepted:
            emit("ACTUAL_FIXED_G0_COUPLED_NO_ACCEPT",dict(step=step,phase=phase,objective=before));break
    final_grids=[FixedGrid(physical_world(actual,d,z,m,layers),m,s,o,reference) for s,o in zip(shapes,offsets)]
    final=dict(metric=nonlinear_prices(final_grids,actual,d,z,m,layers,np.zeros(m.nc)),
        energy=e.price(z)[2],geometry=bank.summary(bank.scan(z,cfg),cfg))
    member=save(out,"actual-final-coupled-physical-material-cap",z,d,cfg,m,layers,final)
    contacts=absorb_final_work_contacts(out,z,cfg,trials)
    del final_grids,bank
    independent_grid=FixedGrid(physical_world(actual,d,z,m,layers),m,cfg["joint_independent"],(.491,.827),reference)
    independent_metric=independent_grid.price(np.zeros(m.nc));del independent_grid
    other=dict(cfg);other["dense_geometry"]=cfg["independent_dense_geometry"]
    otherbank=paired.PairedLiteralExtrema(actual,d,other,(.813,.733))
    independent_geometry=otherbank.summary(otherbank.scan(z,other),other)
    whole=parent.World(actual,d,z)
    X,flat,faces,traces,t,u=energy.mesh(whole,*cfg["energy_independent_shape"])
    operator=energy.DiskEnergy(faces,np.arange(cfg["energy_independent_shape"][1]),traces)
    R,_=operator.solve(flat);E,_=operator.solve(X);spectrum=eigh(E,R,eigvals_only=True)
    mesh=out/"actual-independent-coupled-physical-cap-mesh.npz"
    np.savez_compressed(mesh,xyz=X,faces=faces,material_t=t,material_u=u,energy=E,flat_reference=R)
    if mesh.stat().st_size>=5000000:raise ArithmeticError("actual cap mesh exceeds five megabytes")
    result=dict(input=identity,initial=initial,gates=gates,accepted=len(history),final=final,
        independent_mapped_metric=independent_metric,independent_geometry=independent_geometry,
        independent_energy_spectrum=spectrum[[0,-1]].tolist(),final_member=member,
        final_positive_layers=len(layers),certified_layer_lip_upper=[m.certified_lip(c) for c in layers],
        final_work_contacts_carried_into_independent=contacts,
        actual_mesh=dict(name=mesh.name,bytes=mesh.stat().st_size,sha256=hashlib.sha256(mesh.read_bytes()).hexdigest()),
        elapsed_seconds=time.monotonic()-started,
        scope="Actual coupled position and positive-material steps against one frozen complete initial g0, with image-invariant boundary energy. Initial sphere has its own complete certificate; no full-time common-g family or terminal continuous tube is asserted.")
    (out/"actual-fixed-g0-coupled-physical-material-result.json").write_text(json.dumps(dict(result,history=history,trials=trials),indent=2)+"\n")
    emit("ACTUAL_FIXED_G0_COUPLED_FINAL",result)
if __name__=="__main__":main()
