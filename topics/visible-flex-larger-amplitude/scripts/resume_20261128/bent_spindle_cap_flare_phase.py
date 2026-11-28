"""R796 complete spindle-cap sphere at its newly frozen initial metric."""
import argparse,hashlib,importlib.util,json,os,sys,time
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"resume_20261126"))
import bent_spindle_cap_flare_fields as fld
import bent_spindle_cap_flare_stress as sysfit
import r796_spindle_cap_complete_lever as ref
from scipy.spatial import cKDTree

def put(path,obj):
    s=(json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
    p=Path(path);p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_suffix(p.suffix+".tmp");tmp.write_bytes(s);os.replace(tmp,p)
    return {"path":str(p.name),"bytes":len(s),"sha256":hashlib.sha256(s).hexdigest()}

def ah(a):return hashlib.sha256(np.ascontiguousarray(a,dtype="<f8").tobytes()).hexdigest()

def log(d):print(json.dumps(d,sort_keys=True,separators=(",",":"),allow_nan=False),flush=True)

def charts(conf,order,ind,d):
    grid=fld.grid(conf["ns"],conf["nv"],order,ind);ns=fld.names(conf["level"],d)
    out=[]
    for key,u,v in grid:
        z=fld.target(key,u,v,order)
        anchor=fld.target(key,u,v,20) if order!=20 else z
        B=fld.basis(key,u,v,anchor,ns,d,20)
        zh,Bh,C=sysfit.fixed(z,B);out.append((key,u,v,z,zh,Bh,C))
    return out

def base_fields(table,d,ts,order):
    tables=[];values=[]
    for key,u,v,z,zh,Bh,C in table:
        weight=(1. if key=="cylinder" else .52)/np.sqrt(len(u))
        groups=sysfit.old.station_groups(key,u,v)
        tables.append((Bh,np.full(len(u),weight),z[:,0],groups))
    for t in ts:
        part=[]
        for key,u,v,z,zh,Bh,C in table:
            vv=fld.base(key,u,v,float(t),order,d) if t else z
            part.append(sysfit.transformed(fld.local(vv,float(t)),C))
        values.append((float(t),part,fld.floor(t,order)))
    return tables,values

def transfer(old,nodes,ns):
    out=np.zeros((len(nodes)-1,len(ns),3))
    if old is None:return out
    prev,oldnodes,keys=old;W=sysfit.clock(oldnodes,nodes[1:]);new=np.einsum("tn,nkd->tkd",W,prev)
    ids={key:i for i,key in enumerate(ns)}
    for k,j in enumerate(keys):out[:,ids[j]]=new[:,k]
    return out

def stage_fit(conf,par,d,old,progress):
    order=conf["order"];table=charts(conf,order,False,d);ns=fld.names(conf["level"],d)
    T=conf["time_intervals"];nodes=np.linspace(0.,np.pi/2,T+1)
    # Half-knot phases enter the actual normal equations, not just reporting.
    ts=np.unique(np.r_[np.linspace(0.,np.pi/2,2*T+1)[1:],.15,.35,np.pi/4,np.pi/3]);W=sysfit.clock(nodes,ts)
    Z=transfer(old,nodes,ns)
    if old is None:
        for key,dim,value in d["seed"]:
            j=ns.index(tuple(key));Z[:,j,dim]=value*np.sin(nodes[1:])
    tabs,vals=base_fields(table,d,ts,order);hist=[]
    for it in range(conf["iterations"]):
        steps,read=sysfit.shape_step(tabs,vals,W,Z,par)
        original=Z;best=read["current_objective"];newpeak=read["raw_max_gram"]
        chosen="stationary";picked=0.;actual_trials=[]
        # Keep the full original GN backtracking. Test both signs of each physical second-order
        # direction from the same incumbent and retain the lowest true full-domain objective.
        for tag,step in steps:
            factors=([2.**(-j) for j in range(par["line_trials"])] if tag=="gauss-newton"
                     else [sg*f for f in par["stress_line_scales"] for sg in (1.,-1.)])
            for f in factors:
                v,p=sysfit.objective(tabs,vals,W,original+f*step,par)
                actual_trials.append([tag,float(f),float(v),float(p)])
                if v<best:
                    best,picked,newpeak=v,f,p;Z=original+f*step;chosen=tag
                    if tag=="gauss-newton":break
        read.update(accepted_direction=chosen,accepted_line_scale=picked,actual_new_objective=best,
                    actual_new_peak=newpeak,signed_trial_count=len(actual_trials),
                    best_trial_by_direction={label:min([a for a in actual_trials if a[0]==label],key=lambda a:a[2])
                                             for label,_ in steps})
        hist.append(read);progress({"iteration":it,"objective":best,"accepted_direction":chosen,
                                     "accepted_scale":picked,"training_gram":newpeak})
    return Z,nodes,ns,hist

PORT_COLUMNS=["phase","lambda","rim_y_x_pair_minus_z_pair","bare_rim_y_difference","spindle_witness_x","guaranteed_initial_support_minus_witness_x","right_grip_diameter","right_grip_displacement","left_roll_cap_seam_sixjet_error","right_roll_cap_seam_sixjet_error","left_waist_center_x","right_waist_center_x"]

def port_read(d,t,ns,co,order):
    angles=ref.R*np.array([0.,np.pi/2,np.pi,3*np.pi/2])
    def at(key,pos,secondary):
        return fld.image(key,pos,secondary,float(t),d,order,ns,co)
    vv=np.full(len(angles),ref.L)
    actual=at("end-",angles,vv)
    phi=ref.old.participation(t);outward=-np.array([np.sin(phi),np.cos(phi),0.])
    ys=actual[:,0]@outward;dy=(ys[0]+ys[2]-ys[1]-ys[3])/2
    lam=1+(d["stretch"]-1)*np.sin(t)**2
    rb=ref.R-ref.end_limits(order)[1];aa=np.arcsin(rb/ref.A)
    bare=ref.A*lam*(np.cos(aa/lam)-np.cos(aa))
    witness=at("end-",np.array([np.pi*ref.R]),np.array([ref.old.L]))[0,0]
    ids=angles[[1,3]];grip=at("end+",ids,np.zeros(2))[:,0]
    g0=fld.target("end+",ids,np.zeros(2),order)[:,0]
    a=np.arange(56)*ref.P/56
    seam=[]
    for sg in ("-","+"):
        edge=at("end"+sg,a,np.full(len(a),ref.L))
        collar=at("cap-normal"+sg,a,np.zeros(len(a)))
        seam.append(float(np.max(np.abs(edge-collar))))
    centers=[float(at("cylinder",a,np.full(len(a),s-ref.SHIFT))[:,0,0].mean())
             for s in (0.,ref.old.BEND)]
    return [float(t),float(lam),float(dy),float(bare),float(witness[0]),float(-.597-witness[0]),
            float(np.linalg.norm(grip[1]-grip[0])),float(np.linalg.norm(grip-g0,axis=1).max()),*seam,*centers]

def true_eval(conf,d,Z,nodes,ns,solver):
    other=dict(conf,ns=conf["check_ns"],nv=conf["check_nv"])
    table=charts(other,conf["check_order"],True,d);times=np.unique(np.r_[np.linspace(0.,np.pi/2,conf["check_phases"]),.15,.35,np.pi/4,np.pi/3])
    W=sysfit.clock(nodes,times);by={};peaks={};phase_rows=[];initial=None;held=[];support=[];far=[];harmonics={};poses=[];flares=[]
    material=np.concatenate([row[3][:,0] for row in table]);starts=np.cumsum([0]+[len(row[1]) for row in table])
    def material_label(i):
        j=int(np.searchsorted(starts[1:],i,side="right"));row=table[j];k=i-starts[j]
        return {"chart":row[0],"u":float(row[1][k]),"v":float(row[2][k])}
    for i,t in enumerate(times):
        co=np.tensordot(W[i],Z,axes=1);gmx=0.;kmx=0.;amin=float("inf");cloud=[]
        for key,u,v,z,zh,Bh,C in table:
            vv=fld.base(key,u,v,float(t),conf["check_order"],d) if t else z
            F=sysfit.transformed(fld.local(vv,float(t)),C)
            F=fld.world(fld.apply(F,Bh,co,0.,False)[0],float(t))
            op,pk,ar=sysfit.stats(F);cloud.append(F[:,0])
            if key=="cylinder":
                for side,sel in (("right",(v+ref.SHIFT>ref.old.BEND)&(v+ref.SHIFT<ref.RIGHT)),("left",(v+ref.SHIFT<0)&(v+ref.SHIFT>-ref.old.FLARE))):
                    ids=np.flatnonzero(sel);q0=ids[np.argmax(op[ids])];flares.append([float(t),side,float(op[q0]),float(u[q0]),float(v[q0]),float(pk[ids].max())])
            spec=sysfit.old.waist_read(F,sysfit.old.station_groups(key,u,v))
            if len(spec):
                spec=np.asarray(spec);oldspec=harmonics.get(key)
                rec=np.concatenate((np.full(spec.shape[:2]+(1,),t),spec),axis=2)
                if oldspec is not None:
                    keep=np.abs(rec[:,:,2])<=np.abs(oldspec[:,:,2]);rec[keep]=oldspec[keep]
                harmonics[key]=rec
            m0=np.einsum("nid,njd->nij",z[:,1:3],z[:,1:3])
            ab=np.einsum("nij,njd->nid",np.linalg.inv(np.swapaxes(C,1,2)),F[:,1:3])
            gm=np.einsum("nid,njd->nij",ab,ab);err=gm-m0
            den=np.sqrt(np.maximum(m0[:,0,0]*m0[:,1,1],1.e-30))
            for met,arr,sg in (("gram",op,1),("curvature",pk,1),("area",ar,-1),
                   ("covariant_ee",abs(err[:,0,0])/m0[:,0,0],1),
                   ("covariant_mixed",abs(err[:,0,1])/den,1),("covariant_vv",abs(err[:,1,1])/m0[:,1,1],1)):
                j=int(np.argmax(sg*arr));val=float(arr[j]);rec={"value":val,"phase":float(t),
                        "chart":key,"u":float(u[j]),"v":float(v[j])}
                cp=by.setdefault(key,{})
                if met not in cp or val*sg>sg*cp[met]["value"]:cp[met]=rec
                if met not in peaks or val*sg>sg*peaks[met]["value"]:peaks[met]=rec
            gmx=max(gmx,float(op.max()));kmx=max(kmx,float(pk.max()));amin=min(amin,float(ar.min()))
        pts=np.concatenate(cloud)
        poses.append(port_read(d,float(t),ns,co,conf["check_order"]))
        witness=poses[-1][4]
        support.append([float(t),float(pts[:,0].min()),witness,float(-.597-witness)])
        fi,fj,vs,count,radius=sysfit.far_constraints(pts,material,solver)
        detail={"phase":float(t),"all_active_pairs":count,"initial_radius":float(radius),"residual":0.}
        if len(vs):
            k=int(np.argmax(vs));i1,i2=int(fi[k]),int(fj[k])
            detail.update(residual=float(vs[k]),material=[material_label(i1),material_label(i2)],
                 initial_chord=float(np.linalg.norm(material[i1]-material[i2])),actual_chord=float(np.linalg.norm(pts[i1]-pts[i2])))
        far.append(detail)
        phase_rows.append([float(t),gmx,kmx,amin])
        if initial is None:initial=pts;c0=cKDTree(pts)
        if any(abs(float(t)-s)<1.e-13 for s in (0.,np.pi/4,np.pi/2)):
            ct=cKDTree(pts)
            held.append([float(t),float(c0.query(pts)[0].max()),float(ct.query(initial)[0].max())])
    return dict(peaks=peaks,charts=by,phase_gram_curvature_area=phase_rows,finite_two_directed_held=held,
                evaluation_order=conf["check_order"],station_count=other["ns"],bridge_subdivisions=other["nv"],
                fixed_chart_order=20,actual_phase_count=len(times),finite_points_per_phase=sum(len(x[1]) for x in table),phase_X_min_and_true_left_cap_witness=support,phase_metric_reach_chord=far,full_station_harmonic_peaks={k:v.tolist() for k,v in harmonics.items()},physical_ports=poses,each_complete_flare=flares)

def identity(d,ns,Z,nodes,files,par,path):
    docs={"schema":"r796-spindle-cap-flare-v1","design":d,"column_names":ns,"actual_coefficient_le_f64":ah(Z),
          "actual_coefficient_shape":list(Z.shape),"time_nodes_le_f64":ah(nodes),"fixed_sources":files,
          "fixed_metric":par["fixed_metric"],"world_motion":"R793 macro lever with R796 whole moving spindle cap and shoulder gates. The true right cross-strip and the original left collar witness are frozen in the material dictionary. Actual coefficients are independent world XYZ displacements.",
          "temporal_basis":"CubicSpline natural left and zero right derivative at pi/2, anchored at t=0",
          "continuum_integrals":"Initial physical R796 shape defines the sole exact tensor. Training and independent target quadratures are stage-specific. Basis material coordinates use definition order 20. Final same-run meshes and target use order 20.",
          "physical_order":par["defining_order"]}
    raw=json.dumps(docs,sort_keys=True,separators=(",",":")).encode()
    with path.open("wb") as h:np.savez_compressed(h,coefficients=Z,time_nodes=nodes)
    return hashlib.sha256(raw).hexdigest(),docs,dict(path=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())

def run():
    p=argparse.ArgumentParser()
    for a in ("params","geometry-source","export-source","out"):p.add_argument("--"+a,required=True)
    a=p.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    par=json.loads(Path(a.params).read_text())
    if Path(a.geometry_source).resolve()!=Path(ref.__file__).resolve():raise ValueError("wrong actual R796 geometry module")
    ep=Path(a.export_source);spec=importlib.util.spec_from_file_location("r772_mesh_terminal",ep)
    ex=importlib.util.module_from_spec(spec);spec.loader.exec_module(ex)
    files={"params":hashlib.sha256(Path(a.params).read_bytes()).hexdigest()}
    for p in [Path(__file__),Path(fld.__file__),Path(sysfit.__file__),Path(sysfit.old.__file__),
              Path(ref.__file__),Path(ref.lever.__file__),Path(ref.lever.ode.__file__),Path(ref.old.__file__),
              Path(sys.modules["r788_periodic_central_gauss_codazzi"].__file__),
              Path(sys.modules["r781_round_three_lobe_spatial_rings"].__file__),
              Path(sys.modules["r740_rolled_disk_seed"].__file__),Path(sys.modules["r742_tilted_disk_two_jets"].__file__),
              Path(sys.modules["r767_negative_track_profile"].__file__),Path(sys.modules["r767_preloaded_cap_atlas"].__file__),
              Path(sysfit.ref.__file__),ep,ep.with_name("closed_body_mesh_terminal.py"),ep.with_name("closed_body_mesh_geometry.py")]:
        files[p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
    assert par["defining_order"]==par["refine"][-1]["check_order"]
    report={"schema":"r796-fixed-spindle-cap-flare-stress-run-v1","sources":files,"fixed_metric":par["fixed_metric"],
            "fixed_proved_initial_D_interval":[2.99,ref.D_UPPER],"necessary_radius_from_D_lower":.03*2.99,
            "stronger_design_radius_from_D_upper":.03*ref.D_UPPER,
            "stages":[],"closed_exports":{},"field_families":par["families"],"notes":par["limits"]}
    put(out/"summary.json",report)
    allstates={};idx=0
    def save_stage(d,conf,old,desc):
        nonlocal idx
        d=fld.configure(d,conf)
        n=idx;idx+=1;start=time.monotonic();log({"stage":n,"start":desc,"budget":conf})
        Z,nodes,ns,hist=stage_fit(conf,par["solver"],d,old,lambda rec:log({"stage":n,**rec}))
        baseline=None
        if old is None:
            raw=true_eval(conf,d,np.zeros_like(Z),nodes,ns,par["solver"])
            baseline={k:raw[k] for k in ("peaks","charts","finite_two_directed_held","phase_X_min_and_true_left_cap_witness","phase_metric_reach_chord")}
        val=true_eval(conf,d,Z,nodes,ns,par["solver"]);sha,doc,npz=identity(d,ns,Z,nodes,files,par,out/("stage-%02d-field.npz"%n))
        score=val["peaks"]["gram"]["value"]+.02*max(0.,val["peaks"]["curvature"]["value"]-par["solver"]["curvature_bound"])+.20*max(0.,par["solver"]["area_floor"]-val["peaks"]["area"]["value"])
        st=dict(stage=n,name=desc,design=d,budget=conf,point_sha256=sha,point_identity=doc,field_npz=npz,score=score,
                bare_coarse_candidate=baseline,working_integration_order=conf["order"],training_history=hist,independent=val,
                elapsed_seconds=time.monotonic()-start)
        natural={key:val.pop(key) for key in ("physical_ports","each_complete_flare","full_station_harmonic_peaks")}
        if old is None:
            natural["bare_ports"]=raw["physical_ports"];natural["bare_flare_rows"]=raw["each_complete_flare"]
        natural.update(stage=n,closed_point_sha256=sha,port_columns=PORT_COLUMNS,station_peak_format="[phase,station,signed_coefficient], rows constant and cos/sin modes 1,2,3,4,6, columns normalized ee,mixed*sqrt(2),vv",flare_columns=["phase","side","relative_gram","e","v","abs_principal_max"])
        st["complete_cap_and_cuff_report"]=put(out/("stage-%02d-transfer.json"%n),natural)
        ret=put(out/("stage-%02d-return.json"%n),st)
        report["stages"].append(dict(stage=n,name=desc,point_sha256=sha,score=score,
               gram=val["peaks"]["gram"],curvature=val["peaks"]["curvature"],area=val["peaks"]["area"],
               complete_stage_file=ret,field_shape=list(Z.shape),field_le_f64_sha256=ah(Z)))
        put(out/"summary.json",report);log({"phase":"stage_complete","stage":n,"point":sha,"score":score,
               "gram":val["peaks"]["gram"],"curvature":val["peaks"]["curvature"]})
        return score,(Z,nodes,ns),sha
    # All three independent design families receive their own complete same-target refinements and final geometry.
    for family,starts in par["families"].items():
        best=None
        for label,d in starts:
            score,state,sha=save_stage(d,par["coarse"],None,family+"-"+label)
            if best is None or score<best[0]:best=(score,state,sha,label,d)
        allstates[family]=best
    for j,conf in enumerate(par["refine"]):
        for family,old in list(allstates.items()):
            _,state,_,label,d=old
            score,new,sha=save_stage(d,conf,state,family+"-"+label+"-refinement-"+str(j+1))
            allstates[family]=(score,new,sha,label,d)
    for family,(_,state,sha,label,d) in allstates.items():
        Z,nodes,ns=state;O=par["defining_order"];d=fld.configure(d,par["refine"][-1])
        def f(chart,u,v,t):
            coeff=np.tensordot(sysfit.clock(nodes,[t])[0],Z,axes=1)
            return fld.image(chart,np.asarray(u),np.asarray(v),t,d,O,ns,coeff)
        def target(chart,u,v):return fld.target(chart,np.asarray(u),np.asarray(v),O)
        dest=out if family=="hard_heads" else out/("free-rims" if family=="free_rims" else "spatial-rings");dest.mkdir(exist_ok=True)
        result=ex.export_final(dest,sha,np.unique(np.r_[np.linspace(0.,np.pi/2,65),.15,.35,np.pi/3]),ref.P,ref.HALF_WIDTH,ref.L,f,
                 target_evaluator=target,mesh_times=np.linspace(0.,np.pi/2,7),cap_atlas=ref,material_order=O,
                 profile_extra=np.unique(np.r_[ref.profile_marks(),ref.P*np.arange(48)/48]),end_extra=[0.,ref.SM/2,ref.SM,ref.old.L/2,ref.old.L-ref.SM,ref.old.L-ref.SM/2,ref.old.L,ref.old.L+ref.COLLAR/2,ref.L],central_extra=np.unique(np.r_[ref.axial_marks(),ref.old.BEND*np.arange(25)/24-ref.SHIFT]),
                 progress=lambda rec:log({"phase":"closed_mesh","family":family,"measurement":rec}))
        doc=put(dest/"closed-geometry-index.json",result)
        report["closed_exports"][family]={"point_sha256":sha,"directory":str(dest.relative_to(out)),
               "index":doc,"finite_extrema":result["finite_extrema"],"complete_requested_meshes":result["complete_requested_meshes"],
               "all_phase_measurements_returned":result["all_phase_measurements_returned"],"errors":result["errors"]}
        put(out/"summary.json",report)
    report["complete"]=True;put(out/"summary.json",report);log({"phase":"terminal","stages":idx})

if __name__=="__main__":run()
