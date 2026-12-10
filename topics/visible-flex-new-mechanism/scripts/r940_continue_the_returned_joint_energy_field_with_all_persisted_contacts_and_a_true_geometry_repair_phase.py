"""Continue the actual eight-step joint field with retained extrema and geometry restoration.

The exact old 2e7 physical world is a fixed background. New 1180-column fields
are literal position increments. All three saved positive material maps remain
fixed, and the entire angular comparison tensor is differentiated. Discrete
energy rows are a physical construction guide, not a continuous energy bound.
"""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
import r940_price_the_whole_actual_chiral_boundary_energy_and_its_physical_shape_loads as energy
import r940_stream_the_complete_radial_mean_metric_derivatives_and_refine_the_actual_physical_cap_in_nested_spaces as streamed
import r940_continue_the_attained_chiral_cap_by_retaining_true_between_grid_physical_extrema as moving
parent=energy.mean.material.parent
material=energy.mean.material
emit=energy.mean.emit

class IdentityMaterial:
    z=np.zeros(0)
    def jets(self,x,u):
        F=np.zeros((6,len(x),3))
        F[0,:,0]=x;F[0,:,1]=u;F[1,:,0]=1;F[2,:,1]=1
        return F

def registered(world,m,layers):
    for c in layers:world=material.RegisteredWorld(world,m,c)
    return world

class MappedDirections:
    def __init__(self,d,m,layers):
        self.raw=d;self.axes=d.axes;self.b=d.b;self.width=1-d.b
        self.map=registered(IdentityMaterial(),m,layers)
    def basis(self,x,u):
        M=self.map.jets(x,u);xx=M[0,:,0];uu=M[0,:,1]
        if np.any(xx<0) or np.any(xx>=1):raise ArithmeticError("fixed positive map left the physical chart")
        y=self.b+self.width*xx;t=np.arccos(y);sn=np.sin(t)
        tx=-self.width/sn;txx=-self.width**2*y/sn**3
        B=self.raw.basis(t,uu)
        F=[B[0],B[1]*tx[:,None],B[2],B[3]*tx[:,None]**2+B[1]*txx[:,None],B[4]*tx[:,None],B[5]]
        Xx,Xu=M[1,:,0],M[2,:,0];Ux,Uu=M[1,:,1],M[2,:,1]
        Xxx,Xxu,Xuu=M[3,:,0],M[4,:,0],M[5,:,0]
        Uxx,Uxu,Uuu=M[3,:,1],M[4,:,1],M[5,:,1]
        v=lambda a,q:a*q[:,None]
        a,b,c,d,e=F[1:]
        return np.stack((F[0],v(a,Xx)+v(b,Ux),v(a,Xu)+v(b,Uu),
            v(c,Xx*Xx)+2*v(d,Xx*Ux)+v(e,Ux*Ux)+v(a,Xxx)+v(b,Uxx),
            v(c,Xx*Xu)+v(d,Xx*Uu+Xu*Ux)+v(e,Ux*Uu)+v(a,Xxu)+v(b,Uxu),
            v(c,Xu*Xu)+2*v(d,Xu*Uu)+v(e,Uu*Uu)+v(a,Xuu)+v(b,Uuu)))

class MappedPrepared(streamed.Prepared):
    def __init__(self,actual,d,m,layers,shape,offset):
        self.directions=MappedDirections(d,m,layers);self.axes=d.axes
        self.seed=registered(material.ActualWorld(actual,d,np.zeros(len(d.axes))),m,layers)
        nr,nu=shape
        x=np.r_[0.,(np.arange(nr)+offset[0])/nr,1-1e-6]
        u=2*np.pi*(np.arange(nu)+offset[1])/nu
        self.q=np.column_stack((np.repeat(x,nu),np.tile(u,len(x))))
        self.shape=(len(x),nu);self.base=self.seed.jets(self.q[:,0],self.q[:,1])
        self.ids=[np.flatnonzero(self.axes==a) for a in range(3)]
        E=np.sum(self.base[1]**2,axis=1).reshape(self.shape).mean(axis=1)
        G=np.sum(self.base[2]**2,axis=1).reshape(self.shape).mean(axis=1)
        self.sc=np.repeat(np.sqrt(np.column_stack((E,G))),nu,axis=0)
        self.factor=np.stack((np.ones(len(self.q)),self.sc[:,0],self.sc[:,1],
            self.sc[:,0]**2,self.sc.prod(axis=1),self.sc[:,1]**2))

class EnergyRows:
    def __init__(self,root,d,cfg):
        p=next(root.rglob("actual-fixed-cap-energy-grid-1.npz"))
        q=next(root.rglob("actual-full-boundary-energy-and-1180-physical-loads.npz"))
        if hashlib.sha256(p.read_bytes()).hexdigest()!=cfg["energy_mesh_sha"]:raise ArithmeticError("wrong actual energy mesh")
        if hashlib.sha256(q.read_bytes()).hexdigest()!=cfg["energy_rows_sha"]:raise ArithmeticError("wrong actual energy loads")
        a=np.load(p);b=np.load(q)
        self.X=a["xyz"];self.t=a["material_t"];self.u=a["material_u"];self.faces=a["faces"]
        self.reference=b["flat_reference"];self.E0=b["energy"];self.val0=b["eigenvalues"];self.J0=b["logarithmic_shape_rows"]
        if self.J0.shape!=(12,len(d.axes)):raise ArithmeticError("physical load basis changed")
        boundary_u=self.u[:cfg["energy_work_angles"]]
        traces=np.stack([fun(k*boundary_u)/np.sqrt(np.pi*k) for k in range(1,7) for fun in (np.cos,np.sin)],axis=1)
        self.operator=energy.DiskEnergy(self.faces,np.arange(len(boundary_u)),traces)
        self.d=d;self.cached=None
    def price(self,z,derivative=False):
        if not np.any(z):
            val=self.val0;E=self.E0;J=self.J0 if derivative else None;X=self.X
        else:
            if self.cached is None or not np.array_equal(self.cached[0],z):
                X=self.X+energy.position_increment(self.d,self.t,self.u,z)
                E,state=self.operator.solve(X);val,V=eigh(E,self.reference)
                self.cached=(z.copy(),X,E,state,val,V,None)
            _,X,E,state,val,V,J=self.cached
            if derivative and J is None:
                loads=np.stack([self.operator.bilinear_vertex_load(state,V[:,k],V[:,k])/val[k] for k in range(12)])
                J=energy.project_loads(self.d,self.t,self.u,loads)
                self.cached=(z.copy(),X,E,state,val,V,J)
        log=np.log(val)
        price={"relative_spectrum":[float(val[0]),float(val[-1])],"log_peak":float(abs(log).max()),
               "continuum_identity_spectrum":np.linalg.eigvalsh(E)[[0,-1]].tolist()}
        return log,J,price

def rim_price(actual):
    u=2*np.pi*(np.arange(4096)+.371)/4096;t=np.full(len(u),np.arccos(actual.b))
    X,A,B,C,D,E=actual.jets(t,u);v=np.linalg.norm(B,axis=1)
    N=np.cross(A,B);N/=np.linalg.norm(N,axis=1)[:,None];T=B/v[:,None]
    kg=np.sum(E*np.cross(N,T),axis=1)/(v*v)
    return {"signed_geodesic_curvature_range":[float(kg.min()),float(kg.max())],
        "angular_metric_range":[float((v*v).min()),float((v*v).max())],
        "scope":"finite actual fixed-seam diagnostic; varying values cannot be repaired by zero-seam increments, no rigorous continuous exclusion"}

def save(out,label,z,d,cfg,m,layers,extra):
    path=out/(label+".npz")
    np.savez_compressed(path,physical_increment_coefficients=z,increment_basis=np.array([d.n,d.frequency,d.degree]),
        exact_background_sha=cfg["physical_parent_member"],actual_core_sha=cfg["new_core_member_sha"],
        fixed_material_layers=layers,material_basis=np.array(cfg["material_basis"]),
        scope="literal old physical field plus new zero-two-jet physical increments; no implicit projection")
    return {"name":path.name,"bytes":path.stat().st_size,"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"price":extra}

class ReturnedContactBank(moving.MovingExtremaBank):
    def __init__(self,seed,directions,cfg,offset):
        super().__init__(seed,directions,cfg,offset)
        self.remember(cfg["_returned_contact_addresses"])
    def scan(self,z,cfg):
        local=dict(cfg);local["dense_geometry"]=self.cfg["dense_geometry"]
        return super().scan(z,local)

def restore_returned_field(root,d,cfg,layers):
    p=next(root.rglob(cfg["continued_member_name"]))
    if hashlib.sha256(p.read_bytes()).hexdigest()!=cfg["continued_member_sha"]:
        raise ArithmeticError("wrong actual eight-step continuation input")
    a=np.load(p,allow_pickle=False)
    if str(a["exact_background_sha"])!=cfg["physical_parent_member"] or str(a["actual_core_sha"])!=cfg["new_core_member_sha"]:
        raise ArithmeticError("the actual background or core changed")
    if not np.array_equal(a["increment_basis"],[d.n,d.frequency,d.degree]) or not np.array_equal(a["fixed_material_layers"],layers):
        raise ArithmeticError("actual increment basis or material layers changed")
    z=a["physical_increment_coefficients"].copy();addresses=[];identities=[]
    for name,count in cfg["continued_contact_counts"].items():
        f=next(root.rglob(name));q=np.load(f,allow_pickle=False)
        if not np.array_equal(q["last_priced_physical_coefficients"],z) or str(q["source_parent"])!=cfg["physical_parent_member"]:
            raise ArithmeticError(("persisted bank is from a different physical endpoint",name))
        rows=q["material_addresses"]
        if rows.shape!=(count,2) or not np.isfinite(rows).all():raise ArithmeticError(("missing actual contacts",name,rows.shape))
        addresses.append(rows)
        identities.append(dict(member=name,count=count,sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
    p=next(root.rglob("actual-joint-energy-physical-result.json"));report=json.loads(p.read_text())
    if report["final_member"]["sha256"]!=cfg["continued_member_sha"] or report["accepted"]!=8:
        raise ArithmeticError("the actual eight-step report was not restored")
    maxima=[]
    for q in [report["initial"]["geometry"],report["final"]["geometry"],report["independent_geometry"]]+[r.get("geometry",{}) for r in report["trials"]]:
        if "worst_focal_t_u" in q:maxima.append(q["worst_focal_t_u"])
    addresses.append(np.asarray(maxima,float))
    cfg["_returned_contact_addresses"]=np.vstack(addresses)
    identities.append(dict(member=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),saved_trial_maxima=len(maxima)))
    return z,identities

def actual_energy_gate(e,z):
    value,J,_=e.price(z,True)
    d=np.cos(.371*np.arange(len(z))+.29);d/=max(1.,np.max(abs(J@d)))*4
    h=2e-6
    plus=e.price(z+h*d)[0];minus=e.price(z-h*d)[0]
    error=float(np.max(abs((plus-minus)/(2*h)-J@d)))
    if error>2e-6:raise ArithmeticError(("actual new-field full energy differential",error))
    return error

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    cfg["_physical_contact_output"]=str(out);began=time.monotonic()
    seed,plain,m,layers,identity=energy.mean.restore(cfg,root)
    actual=parent.World(seed,plain.d,plain.z);actual.dev=seed.dev;actual.end=seed.end
    d=parent.Directions(seed.b,*cfg["joint_physical_basis"])
    z,returned=restore_returned_field(root,d,cfg,layers)
    identity["continued_actual_increment"]=cfg["continued_member_sha"]
    identity["continued_banks_and_trials"]=returned
    identity["old_accepted_steps_repeated"]=0
    identity["diameter_scope"]="Only the terminal physical construction ceiling is released; the required initial D0<=2.86 and rho=.286 are separate unpaid reference constraints"
    work=MappedPrepared(actual,d,m,layers,cfg["joint_work"],(.317,.719))
    guard=MappedPrepared(actual,d,m,layers,cfg["joint_guard"],(.783,.193))
    bank=ReturnedContactBank(actual,d,cfg,(.417,.293))
    inherited=next(root.rglob("retained-extrema-173-1090.npz"))
    q=np.load(inherited)
    if not np.array_equal(q["last_priced_physical_coefficients"],plain.z):raise ArithmeticError("old contacts belong to a different physical world")
    bank.remember(q["material_addresses"])
    report=json.loads(next(root.rglob("whole-dense-physical-contact-exchange.json")).read_text())
    if report["final_member"]["sha256"]!=cfg["physical_parent_member"]:raise ArithmeticError("old contact report changed")
    for row in [report["initial"]["dense"],report["final_geometry"],report["independent_geometry"]]+[a.get("geometry",{}) for a in report["trials"]]:
        if "worst_focal_t_u" in row:bank.remember([row["worst_focal_t_u"]])
        elif "worst_focal_y_u" in row:
            y,u=row["worst_focal_y_u"];bank.remember([[np.arccos(y),u]])
    e=EnergyRows(root,d,cfg);v0=bank.scan(z,cfg)
    gates={"mapped_full_mean":parent.derivative_gate(work,z,cfg),
           "actual_geometry":moving.dense.actual_finite_difference(bank,z,cfg),
           "actual_new_field_energy_derivative":actual_energy_gate(e,z)}
    initial={"work":work.metric(z)[2],"guard":guard.metric(z)[2],"energy":e.price(z)[2],"geometry":bank.summary(v0,cfg),"fixed_rim":rim_price(actual)}
    if max(initial["work"]["peak"],initial["guard"]["peak"])>cfg["initial_mapped_peak_gate"]:
        raise ArithmeticError(("fixed-map actual background mismatch",initial))
    emit("ACTUAL_JOINT_ENERGY_INITIAL",{"identity":identity,"initial":initial,"gates":gates,"physical_columns":len(z)})
    if v0[2:].max()>2e-7:raise ArithmeticError(("nonfocal input geometry requires a different physical repair",initial["geometry"]))
    trials=[];history=[];metric_bank=[None,None];geo_bank=np.empty(0,dtype=int)
    weight=cfg["energy_objective_weight"]
    save(out,"actual-joint-energy-initial",z,d,cfg,m,layers,initial)
    for step in range(cfg["joint_steps"]):
        systems=[obj.metric(z,True) for obj in (work,guard)]
        log,J,ep=e.price(z,True);gs=bank.scan(z,cfg)
        before=max(*(row[2]["peak"] for row in systems),weight*ep["log_peak"])
        phase="geometry" if gs[:2].max()>0 else "metric"
        vectors=[weight*log,-weight*log];matrices=[weight*J,-weight*J]
        for i,(obj,(v,A,summary)) in enumerate(zip((work,guard),systems)):
            chosen=parent.active_indices(v,obj.shape,cfg["metric_contacts"])
            metric_bank[i]=chosen if metric_bank[i] is None else [np.unique(np.r_[a,b]) for a,b in zip(metric_bank[i],chosen)]
            vectors.extend([a[ix] for a,ix in zip(v,metric_bank[i])])
            matrices.extend([a[ix] for a,ix in zip(A,metric_bank[i])])
        vm=np.concatenate(vectors);Am=np.vstack(matrices)
        fresh=parent.active_indices(gs,bank.shape,cfg["geometry_contacts"]);geo_bank=np.unique(np.r_[geo_bank,*fresh])
        vg,Ag=bank.active(z,geo_bank,cfg);accepted=False
        for trust in cfg["joint_trust"]:
            dz,pred=parent.proposal(vm,Am,vg,Ag,phase,cfg["geometry_repair_objective_ceiling"],trust)
            if dz is None:
                trials.append({"step":step,"trust":trust,"proposal":pred});continue
            for half in range(cfg["joint_halvings"]):
                candidate=z+2.**(-half)*dz
                mp=[obj.metric(candidate)[2] for obj in (work,guard)]
                row={"step":step,"trust":trust,"half":half,"phase":phase,"proposal":pred,"metric":mp}
                ok=max(a["peak"] for a in mp)<(cfg["geometry_repair_objective_ceiling"] if phase=="geometry" else before-1e-8)
                if ok:
                    en=e.price(candidate)[2];row["energy"]=en
                    value=max(*(a["peak"] for a in mp),weight*en["log_peak"]);row["objective"]=value
                    ok=value<(cfg["geometry_repair_objective_ceiling"] if phase=="geometry" else before-max(1e-8,1e-5*before))
                if ok:
                    cg=bank.scan(candidate,cfg);row["geometry"]=bank.summary(cg,cfg)
                    geo_bank=np.unique(np.r_[geo_bank,cg.argmax(axis=1)])
                    if phase=="geometry":
                        ok=cg[2:].max()<=2e-7 and cg[:2].max()<gs[:2].max()-max(1e-7,1e-5*abs(gs[:2].max()))
                    else:ok=cg.max()<=2e-7
                row["accepted"]=bool(ok)
                row["member"]=save(out,("joint-accepted-" if ok else "joint-rejected-")+str(len(trials)),candidate,d,cfg,m,layers,None)
                trials.append(row)
                if ok:
                    z=candidate;history.append(row);accepted=True
                    save(out,"actual-joint-energy-checkpoint",z,d,cfg,m,layers,row)
                    (out/"joint-energy-progress.json").write_text(json.dumps({"history":history,"trials":trials},indent=2)+"\n")
                    emit("ACTUAL_JOINT_ENERGY_ACCEPT",row);break
            if accepted:break
        if not accepted:
            emit("ACTUAL_JOINT_ENERGY_NO_ACCEPT",{"step":step,"objective":before,"energy":ep});break
    final={"metric":[obj.metric(z)[2] for obj in (work,guard)],"energy":e.price(z)[2],"geometry":bank.summary(bank.scan(z,cfg),cfg)}
    saved=save(out,"actual-final-joint-energy-physical-cap",z,d,cfg,m,layers,final)
    del work,guard,bank
    audit=MappedPrepared(actual,d,m,layers,cfg["joint_independent"],(.491,.827))
    independent_metric=audit.metric(z)[2];del audit
    other=dict(cfg);other["dense_geometry"]=cfg["independent_dense_geometry"]
    audit=ReturnedContactBank(actual,d,other,(.813,.733));gv=audit.scan(z,other)
    independent_geometry=audit.summary(gv,other)
    whole=parent.World(actual,d,z)
    X,flat,faces,traces,t,u=energy.mesh(whole,*cfg["energy_independent_shape"])
    op=energy.DiskEnergy(faces,np.arange(cfg["energy_independent_shape"][1]),traces)
    R,_=op.solve(flat);E,_=op.solve(X);values=eigh(E,R,eigvals_only=True)
    f=out/"actual-independent-joint-energy-cap-mesh.npz"
    np.savez_compressed(f,xyz=X,faces=faces,material_t=t,material_u=u,energy=E,flat_reference=R)
    if f.stat().st_size>=5000000:raise ArithmeticError("new actual mesh exceeds five megabytes")
    result={"input":identity,"initial":initial,"gates":gates,"accepted":len(history),"final":final,
        "independent_mapped_metric":independent_metric,"independent_geometry":independent_geometry,
        "independent_energy_spectrum":values[[0,-1]].tolist(),"final_member":saved,
        "actual_mesh":{"name":f.name,"bytes":f.stat().st_size,"sha256":hashlib.sha256(f.read_bytes()).hexdigest()},
        "elapsed_seconds":time.monotonic()-began,
        "scope":"new literal physical updates using complete fixed material maps, variable full angular comparison and nonlocal finite energy rows; no frozen common-g time family or continuous tube transferred"}
    (out/"actual-joint-energy-physical-result.json").write_text(json.dumps(dict(result,history=history,trials=trials),indent=2)+"\n")
    emit("ACTUAL_JOINT_ENERGY_FINAL",result)

if __name__=="__main__":main()
