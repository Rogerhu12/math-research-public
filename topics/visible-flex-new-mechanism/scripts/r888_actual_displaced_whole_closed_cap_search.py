"""Full closed-shell solve on one upper annulus, with one immutable post-design metric."""
import argparse,json
from pathlib import Path
from time import monotonic_ns
import numpy as np
from scipy.linalg import qr,svd
from r885_complete_named_scientific_operands import Book,Pause,aid,put,raw,sha
from r888_displaced_oval_and_true_offset_cap import TAU,TWO_PI,D0,static_points,RIM,TOP,HALF
from r888_full_displaced_cap_material_and_shape import BASE_N,DES,labels,data,ref,registration_bounds
from r888_displaced_cap_whole_shell_and_pi_witness import degree_angles,geometry,ray_scores,frozen_scores
from r888_displaced_full_mesh_and_held_disks import surface,ply
from r888_admissible_path_lengths_and_all_world_columns import path_traces,path_report


def grids(nr,na,ind):
    # The panel boundaries on both sides of each short shoulder are material,
    # not inferred from the current world. Endpoint rows are retained.
    x=np.linspace(0.,1.,nr)
    if ind:x=x+.11*np.sin(np.pi*x)*np.sin(7*np.pi*x)/(nr-1)
    fine=np.array([0.,.0001,.0003,.001,.010,.020,.75,.85,.90,.91,.92,.93,.94,.95,
                   .97,.985,.995,.999,.9995,.9997,.9998,.9999,.99995,1.])
    t=np.unique(np.r_[x,fine])
    if t[-1]>1.:t=t[t<=1.]
    return t,degree_angles(na)


def eta(rows):
    g=np.concatenate([r["gram"] for r in rows])
    mean=(g[:,0]+g[:,2])/2
    dev=np.hypot((g[:,0]-g[:,2])/2,g[:,1])
    i=int(np.argmax(abs(mean)+dev))
    return {"eta":float(abs(mean[i])+dev[i]),"rms":float(np.sqrt(np.mean(g**2))),
            "peak":i,"three":g[i].tolist()}


def extend(old_labels,old_q,labs):
    v={tuple(k):x for k,x in zip(old_labels,old_q,strict=True)}
    return np.array([v.get(tuple(k),0.) for k in labs])


def make_state(book,labs,q,t,phi,columns=False):
    reg=registration_bounds(labs,q)
    rows=[]
    for u in t:
        source=book.unit("immutable_source_metric_at_exact_material_radius",
                         [float(u),BASE_N],lambda:ref(u))
        key=[list(map(list,labs)),aid(q),float(u),aid(phi),columns]
        r=book.unit("entire_registered_world_and_three_Gram"+("_columns" if columns else ""),
                    key,lambda:data(u,phi,labs,q,source,columns))
        rows.append(r)
    return rows


def axis_read(book,labs,q,t):
    phi=np.pi*np.arange(4)/2
    rows=make_state(book,labs,q,t,phi)
    def measure():
        speed=np.linalg.norm(np.stack([r["six"][1] for r in rows]),axis=-1)
        pos=np.stack([r["six"][0] for r in rows])
        length=np.trapezoid(speed,t,axis=0)
        gap=np.hypot(np.maximum(np.linalg.norm(pos[0,:,:2],axis=1)-.30,0.),TOP-HALF)
        L=float(np.trapezoid([r["m_D"][0] for r in rows],t))
        return dict(exact_material_axis_angles=phi.tolist(),sampled_curve_lengths=length.tolist(),
                    true_start_to_full_top_disk=gap.tolist(),sampled_target_length=L,
                    polyline_lower_bounds=np.sum(np.linalg.norm(np.diff(pos,axis=0),axis=-1),axis=0).tolist(),
                    signed_axes_minus_L=(length-L).tolist())
    return book.unit("four_real_axis_distance_and_length_channels",[list(map(list,labs)),aid(q),aid(t)],measure)


def physical(book,labs,q,t,phi,rows):
    return book.unit("whole_shell_ordered_sphere_geometry_and_active_tags",
        [list(map(list,labs)),aid(q),aid(t),aid(phi),TAU],
        lambda:geometry([r["six"] for r in rows],phi,t))


def response(rows,geo,weight,with_columns,path,active_path=None):
    path_values=path["rows"] if active_path is None else path["normalized_signed_gap"]*(active_path["rows"]>0)
    R=np.concatenate([r["gram"].ravel() for r in rows])
    w=weight*np.sqrt(len(R))
    if not with_columns:
        z=frozen_scores([r["six"] for r in rows],geo)
        return np.r_[R,w*z,w*path_values/np.sqrt(len(path_values))]
    x,j,t=ray_scores([r["six"] for r in rows],[r["columns"] for r in rows],geo)
    J=np.concatenate([r["gram_columns"].reshape(-1,len(j[0])) for r in rows])
    v=w/np.sqrt(len(path_values))
    return np.r_[R,w*x,v*path_values],np.vstack((J,w*j,v*path["jacobian"])),t


def spectrum(R,J,free):
    G=J[:,free]
    Q,T=qr(G,mode="economic",pivoting=False,check_finite=True)
    u,s,v=svd(T,full_matrices=False,lapack_driver="gesvd",check_finite=True)
    return dict(s=s,Vh=v,b=u.T@(Q.T@R),all_rows=R.size,total_columns=J.shape[1],
                free=np.asarray(free),literal_full_J=J,literal_R=R)


def mesh(book,root,labs,q,grid,opt):
    t,phi=grids(*grid,False)
    poses=[];pts=None;deltas=[]
    for i,alpha in enumerate(opt["phase_angles"]):
        actual=phi-alpha
        a=make_state(book,labs,q,t,actual)
        record=book.unit("whole_mirrored_mesh_at_fixed_original_material_label",
            [list(map(list,labs)),aid(q),aid(t),aid(phi),float(alpha)],
            lambda:surface([r["six"] for r in a],phi,alpha))
        fixed=record["P"][record["hold"]]
        if pts is None:pts=fixed
        deltas.append(float(np.max(abs(pts-fixed))))
        fn="surface-"+aid(q)[-1][:16]+"-phase-"+str(i)+".ply"
        if not (root/fn).exists():(root/fn).write_bytes(ply(record))
        poses.append([fn,aid(record["P"]),aid(record["F"]),float(record["cap_rim_error"])])
    if max(deltas)>1e-10:raise ArithmeticError("pointwise fixed material disk failed")
    return dict(poses=poses,whole_held_pointwise_errors=deltas,diameter_available=.60)


def summary(g):
    return dict(max_violation=g["max_violation"],budget=g["budget"],tests=g["tests"],
       long_axis_minimum_to_flat=g["long_axis_distance_to_top_disk"],
       sampled_short_meridian_length=np.asarray(g["marked_meridian_trapezoids"])[g["short_axis_index"]].item(),
       start_horizontal=g["start_tangent_horizontal_error"],rim_error=g["rim_position_error"])


def check(book,labs,q,t,phi,rr,geo,full,free,opt,path):
    records=[]
    for seed in opt["check_seeds"]:
        rng=np.random.default_rng(seed);d=np.zeros(len(q));d[free]=rng.normal(size=len(free))
        d/=np.linalg.norm(d);h=opt["check_step"]
        sides=[make_state(book,labs,q+sign*h*d,t,phi) for sign in (-1.,1.)]
        pr=[path_traces(book,labs,q+sign*h*d,t,False,opt["work_paths"]) for sign in (-1.,1.)]
        def measure():
            fd=(response(sides[1],geo,opt["physical_weight"],False,pr[1],path)-
                response(sides[0],geo,opt["physical_weight"],False,pr[0],path))/(2*h)
            dv=full["literal_full_J"]@d
            err=np.linalg.norm(fd-dv)/max(np.linalg.norm(fd),np.linalg.norm(dv),1e-12)
            fd6=(np.stack([r["six"] for r in sides[1]])-np.stack([r["six"] for r in sides[0]]))/(2*h)
            j6=np.stack([np.einsum("...k,k->...",r["columns"],d) for r in rr])
            e6=np.linalg.norm(fd6-j6)/max(np.linalg.norm(fd6),np.linalg.norm(j6),1e-12)
            return dict(direction=d,h=h,fd=fd,Jd=dv,fd_six=fd6,Jsix=j6,
                        error=float(err),six_error=float(e6))
        rec=book.unit("two_actual_full_directional_checks",
            [list(map(list,labs)),aid(q),aid(t),aid(phi),seed],
            measure)
        records.append([seed,rec["error"],rec["six_error"]])
    return records


def solve(book,root,opt,req):
    cp=root/"checkpoint.json"
    st=json.loads(cp.read_bytes()) if cp.exists() else dict(stage=0,it=0,labs=[],q=[],
        accepted=[],finished=[],frozen=None,next=["initial full marked geometry"],trials=[])
    def save():put(cp,st)
    save()
    for l in range(st["stage"],len(opt["levels"])):
        lev=opt["levels"][l];labs=labels(lev)
        q=extend(st["labs"],st["q"],labs)
        if st["frozen"] is not None:
            for i,k in enumerate(labs):
                if k[0] in DES:q[i]=st["frozen"]["coefficients"].get(str(list(k)),0.)
        free=[i for i,k in enumerate(labs) if k[0] not in DES or st["frozen"] is None]
        work=grids(*opt["work"][l],False);ind=grids(*opt["independent"][l],True)
        st.update(stage=l,q=q.tolist(),labs=list(map(list,labs)));save()
        for it in range(st["it"],opt["iterations"][l]):
            st["next"]=["full work, independent and whole geometry",l,it];save()
            wr=make_state(book,labs,q,*work);ir=make_state(book,labs,q,*ind)
            wg=physical(book,labs,q,*work,wr);ig=physical(book,labs,q,*ind,ir)
            current=book.unit("full_Gram_spectral_error",[list(map(list,labs)),aid(q),aid(work[0]),aid(work[1])],lambda:eta(wr))
            val=book.unit("full_Gram_spectral_error",[list(map(list,labs)),aid(q),aid(ind[0]),aid(ind[1])],lambda:eta(ir))
            pw=path_traces(book,labs,q,work[0],False,opt["work_paths"])
            pi=path_traces(book,labs,q,ind[0],False,opt["independent_paths"])
            st.update(work_paths=path_report(pw),independent_paths=path_report(pi),
                      work=current,independent=val,work_geometry=summary(wg),ind_geometry=summary(ig),
                      true_axis_channels=axis_read(book,labs,q,ind[0]))
            st["display"]=mesh(book,root,labs,q,opt["display"],opt);save()
            if st["frozen"] is None and max(current["eta"],val["eta"])<=opt["freeze_eta"]:
                st["frozen"]={"stage":l,"by":"threshold","coefficients":
                    {str(list(k)):float(v) for k,v in zip(labs,q) if k[0] in DES}}
                free=[i for i,k in enumerate(labs) if k[0] not in DES];save()
            st["next"]=["all active columns, complete spectrum, two differences",l,it];save()
            rr=make_state(book,labs,q,*work,columns=True)
            pjac=path_traces(book,labs,q,work[0],True,opt["work_paths"])
            def assemble():
                R,J,tag=response(rr,wg,opt["physical_weight"],True,pjac)
                return dict(**spectrum(R,J,free),tags=tag)
            full=book.unit("full_registered_operator_and_all_singular_values",
                           [list(map(list,labs)),aid(q),aid(work[0]),aid(work[1]),free],assemble)
            tag=full["tags"];J=full["literal_full_J"]
            checked=check(book,labs,q,*work,rr,wg,full,free,opt,pjac)
            st["last_operator"]={"shape":list(J.shape),"active":len(free),"checks":checked,
                                 "all_singular_values":full["s"].tolist(),"tags":tag};save()
            if max(max(v[1:]) for v in checked)>opt["check_tolerance"]:
                st["next"]=["directional inconsistency",l,it];save();return st
            s=full["s"];V=full["Vh"];b=full["b"];accepted=False
            for damping in opt["dampings"]:
                h=opt["trust"][l]
                def new_step():
                    v=-V.T@(s*b/(s*s+(damping*max(s[0],1e-12))**2))
                    return v*min(1.,h/max(np.linalg.norm(v),1e-300))
                v=book.unit("actual_damped_step",[list(map(list,labs)),aid(q),free,damping,h],new_step)
                for rate in opt["rates"]:
                    trial=q.copy();trial[free]+=rate*v
                    try:
                        a=make_state(book,labs,trial,*work);c=make_state(book,labs,trial,*ind)
                        ga=physical(book,labs,trial,*work,a);gc=physical(book,labs,trial,*ind,c)
                        aw=book.unit("full_Gram_spectral_error",[list(map(list,labs)),aid(trial),aid(work[0]),aid(work[1])],lambda:eta(a))
                        ci=book.unit("full_Gram_spectral_error",[list(map(list,labs)),aid(trial),aid(ind[0]),aid(ind[1])],lambda:eta(c))
                        # Every accepted result accounts for the measured physical
                        # failures, each full independent Gram, and both meridian lengths.
                        qa=path_traces(book,labs,trial,work[0],False,opt["work_paths"])
                        qc=path_traces(book,labs,trial,ind[0],False,opt["independent_paths"])
                        ok=(max(qa["rows"])<=max(2e-4,1.005*max(pw["rows"]))
                            and max(qc["rows"])<=max(2e-4,1.005*max(pi["rows"]))
                            and aw["rms"]<current["rms"]*(1-1e-9) and ci["rms"]<val["rms"]*(1-1e-9)
                            and max(aw["eta"],ci["eta"])<=1.002*max(current["eta"],val["eta"])
                            and ga["max_violation"]<=max(2e-8,wg["max_violation"])
                            and gc["max_violation"]<=max(2e-8,ig["max_violation"]))
                        read=dict(work=aw,independent=ci,work_geometry=summary(ga),ind_geometry=summary(gc),
                                  work_paths=path_report(qa),independent_paths=path_report(qc))
                    except (ValueError,np.linalg.LinAlgError,FloatingPointError) as e:
                        ok=False;read={"rejected":str(e)}
                    st["trials"].append(dict(stage=l,it=it,rate=rate,damping=damping,
                                       candidate=aid(trial),accepted=bool(ok),result=read));save()
                    if ok:
                        q=trial;st["q"]=q.tolist();st["accepted"].append([l,it,aid(q)])
                        st.update(it=it+1,**read);save();accepted=True;break
                if accepted:break
            if not accepted:break
        if st["frozen"] is None:
            st["frozen"]={"stage":l,"by":"end_of_design_schedule","coefficients":
                {str(list(k)):float(v) for k,v in zip(labs,q) if k[0] in DES}}
        st["display"]=mesh(book,root,labs,q,opt["display"],opt)
        st["true_axis_channels"]=axis_read(book,labs,q,ind[0])
        st["finished"].append(dict(stage=l,metric=st["frozen"],q=aid(q),last_work=st["work"],
                                   last_independent=st["independent"]))
        st.update(q=q.tolist(),stage=l+1,it=0);save()
    st["next"]=None;save();return st


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--config",type=Path,required=True);ap.add_argument("--request-path",type=Path,required=True)
    args=ap.parse_args();req=json.loads(args.request_path.read_bytes());opt=json.loads(args.config.read_bytes())
    if sha(args.config.read_bytes())!=req["source_sha256"][str(args.config)]:raise ValueError("changed config")
    root=Path("r888-paid-state");root.mkdir(exist_ok=True)
    ident=sha(raw([req["source_sha256"],opt["world_id"],BASE_N]))
    identfile=root/"identity.json"
    if identfile.exists() and json.loads(identfile.read_bytes())["identity"]!=ident:
        raise ValueError("different scientific state")
    put(identfile,dict(identity=ident,source_sha256=req["source_sha256"],history=req["scope"]["provenance"]))
    book=Book(root,ident,opt["seconds"]);start=monotonic_ns();failed=None
    try:state=solve(book,root,opt,req)
    except Pause:state=json.loads((root/"checkpoint.json").read_bytes())
    except (ValueError,ArithmeticError,FloatingPointError,np.linalg.LinAlgError) as e:
        failed=type(e).__name__+": "+str(e);state=json.loads((root/"checkpoint.json").read_bytes())
    wall=monotonic_ns()-start
    out=dict(identity=ident,current=state,new_units=book.new,reused=book.old,exclusive_scientific_ns=book.ns,
             archive_io_ns=book.io,wall_ns=wall,outside_named_units_ns=wall-book.ns-book.io,
             exact_next_operand=book.next,checked_error=failed,continuous_new_certificate=False,
             original_world_seed_rigorous_geometry=True,old_numerical_runs_replayed=0,
             history=req["scope"]["provenance"])
    put(root/"final.json",out)
    compact=dict(out);compact["current"]={k:v for k,v in state.items() if k not in ("labs","trials","last_operator")}
    if "last_operator" in state:compact["last_operator"]={k:v for k,v in state["last_operator"].items() if k!="tags"}
    print("R888_FINAL "+raw(compact).decode(),flush=True)
    if failed:raise RuntimeError(failed)


if __name__=="__main__":main()
