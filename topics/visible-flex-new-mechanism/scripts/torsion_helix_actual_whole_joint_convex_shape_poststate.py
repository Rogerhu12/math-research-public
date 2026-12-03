"""Select one protected, convex-hull-preserving ambient deformation for material, curvature, and ordered normal-chord probes."""
import argparse
from fractions import Fraction as Q
from hashlib import sha1
import json
from pathlib import Path
import time
import numpy as np
from flint import ctx
from scipy.linalg import eigh
from scipy.optimize import linprog

import torsion_helix_convex_clamped_ambient_shape_poststate as hull
import torsion_helix_true_whole_protected_complement_from_restored_mesh as whole
import torsion_helix_whole_exterior_harmonic_variance_adjoint as var

WHOLE_SOURCE="9baaed5b2987d177f8c05f8aa3884c3334476f24"
RIM="58896e6df965bd8ecc3a89ab9a06adc0237fd0a0e1c7c628cbeb6822bebc0b11"


def jet(x,grid,h):
    q=x/h-grid;t=np.abs(q);sg=np.sign(q);a=np.maximum(2-t,0);b=np.maximum(1-t,0)
    f=(a**3-4*b**3)/6;fp=sg*(4*b*b-a*a)/(2*h);fpp=(a-4*b)/h**2
    v=f.prod(axis=1);d=np.empty((len(grid),3));dd=np.empty((len(grid),3,3))
    for i in range(3):
        j,k=(i+1)%3,(i+2)%3
        d[:,i]=fp[:,i]*f[:,j]*f[:,k]
        dd[:,i,i]=fpp[:,i]*f[:,j]*f[:,k]
        dd[:,i,j]=dd[:,j,i]=fp[:,i]*fp[:,j]*f[:,k]
    return v,d,dd


def candidates(path,L,rho,ncurv,nchord):
    with np.load(path,allow_pickle=False) as z:
        s=z["s"];u=z["u"];P=z["x"];n=z["normal"];k=z["kmax"]
    cd=[]
    for ind in np.argsort(-k):
        if k[ind]<.95/rho:break
        if all((abs((s[ind]-s[j]+L/2)%L-L/2)/.09)**2+((u[ind]-u[j])/.009)**2>=1 for j in cd):cd.append(int(ind))
        if len(cd)==ncurv:break
    ids=np.flatnonzero(np.isclose(abs(u),.015,rtol=0,atol=1e-12)|np.isclose(abs(u),.11,rtol=0,atol=1e-12))
    xyz=P[ids];nrm=n[ids];d=xyz[None,:,:]-xyz[:,None,:];sq=var.dot(d,d);q=abs(var.dot(nrm[:,None,:],d))
    R=np.divide(sq,2*q,out=np.full_like(q,np.inf),where=(q>1e-12)&(sq>1e-9))
    pairs=[];taken=set()
    for row in np.argsort(R,axis=None):
        i,j=np.unravel_index(row,R.shape)
        if R[i,j]>rho*1.08:break
        a,b=int(ids[i]),int(ids[j]);pair=tuple(sorted((a,b)))
        if pair in taken:continue
        if any(min(var.length(P[a]-P[k])+var.length(P[b]-P[l]),var.length(P[a]-P[l])+var.length(P[b]-P[k]))<.025 for k,l in pairs):continue
        pairs.append((a,b));taken.add(pair)
        if len(pairs)==nchord:break
    used=sorted(set(cd)|{j for pair in pairs for j in pair})
    if not used:raise ArithmeticError("No active curvature or ordered chord candidates on the actual old shoulder grid")
    idx={t:j for j,t in enumerate(used)}
    return s[used],u[used],[idx[j] for j in cd],[(idx[i],idx[j]) for i,j in pairs],used


def principal(data,j):
    Ds=np.stack([data["Xs"][j],data["Xu"][j]])
    norm=np.cross(Ds[1],Ds[0]);norm/=var.length(norm)
    M=Ds@Ds.T;W=np.array([[norm@data["Xss"][j],norm@data["Xsu"][j]],
                          [norm@data["Xsu"][j],norm@data["Xuu"][j]]])
    k,e=eigh(W,M);return k,Ds.T@e,norm


def witness_data(a):
    for key in ("finite","regular","cloud","core","spec","graft"):
        if hull.sha(getattr(a,key))!=whole.exterior.ADDR[key]:raise ValueError("Changed genuine Frenet, entropy or finite input")
    if hull.sha(a.rim)!=RIM:raise ValueError("Wrong wider physical labelled sample")
    with np.load(a.finite,allow_pickle=False) as z:c=z["centers"]
    with np.load(a.regular,allow_pickle=False) as z:
        if str(z["finite_parent_sha256"])!=whole.exterior.ADDR["finite"]:raise ValueError("Changed finite entropy geometry")
        powers=z["squared_radii"]
    ctx.prec=152;gr=json.loads(a.graft.read_bytes());core=json.loads(a.core.read_bytes())
    frame=whole.di.Frame({"hermite-spec":a.spec,"core-return":a.core,"cloud":a.cloud,"finite-archive":a.finite},core)
    jets=whole.TrueJets(frame);rho=float(hull.D0)/10
    s,u,cs,pairs,used=candidates(a.rim,jets.L,rho,a.curvatures,a.chords)
    whole.recovery.REPORT.clear()
    whole.recovery.REPORT.update(rejected_fast_batches=0,full_site_rescued_queries=0,nested_scalar_profile_calls=0,max_rescued_dual_residual=0.)
    G=whole.wide.NewGraph(jets,whole.recovery.FullSiteSoft(c,powers,float(Q(gr["whole_entropic_analytic_skin"]["tau"]))),.015,.11,0)
    data=G.shape(s,u)
    log=dict(old_sample_indices=used,s=s.tolist(),u=u.tolist(),relocalized_Hermite_frame_error=jets.maxrad,
          midpoint_frame_orthogonality=jets.maxgram,maximum_implicit_residual=float(data["fullzero"].max()),
          raw_curvature_locations=cs,raw_ordered_chord_pairs=pairs,shoulder_dual_recovery=whole.recovery.REPORT)
    return data,cs,pairs,log


def make_rows(P,force,J,cloud,data,cs,pairs,h):
    x=data["x"];B,grid=hull.design_matrix(np.vstack((P,x)),h)
    d=int(h*cloud.scale)
    if Q(d,cloud.scale)!=h:raise ArithmeticError("Lattice does not admit exact integer protection test")
    good=np.array([not cloud.removed(tuple(int(i)*d for i in j),2*d) for j in grid])
    B=B[:len(P),good];grid=grid[good];N=len(grid)
    if not N:raise ArithmeticError("No complete physically protected cubes on this scale")
    U=[-np.asarray(B.T@force)/J];C=[np.asarray(B.T@var.dot(P,force))/J];kind=[{"type":"material_log_energy_decrease"}]
    support={j:jet(y,grid,float(h)) for j,y in enumerate(x)}
    for j in cs:
        k,ts,n=principal(data,j);a=int(np.argmax(abs(k)));v=float(k[a]);t=ts[:,a]
        eig_gap=float(abs(k[1]-k[0]));radius_gap=float(abs(abs(k[1])-abs(k[0])))
        kind.append(dict(type="selected_signed_principal_log_curvature_decrease",index=j,k=v,
            signed_principal_values=k.tolist(),selected_signed_index=a,absolute_spectral_gap=radius_gap,
            nearly_multiple_signed_eigenvalue=eig_gap<1e-6*max(1,abs(v)),
            nearly_tied_spectral_radius=radius_gap<1e-6*max(1,abs(v)),
            first_order_scope="One selected signed direction; the nonlinear trial tests the maximum absolute principal curvature."))
        b,grad,hes=support[j];bt=grad@t;bn=grad@n;btt=np.einsum("i,nij,j->n",t,hes,t)
        U0=(btt+v*bn)[:,None]*n-2*v*bt[:,None]*t
        U.append(-U0/v);C.append(U0@x[j]/v-b)
    for i,j in pairs:
        xx,yy=x[i],x[j];n=data["normal"][i];dxy=yy-xx;r2=dxy@dxy;q=n@dxy
        if abs(q)<1e-13 or r2<=1e-10:continue
        w=2*dxy/r2-n/q;dt=dxy-q*n
        bi,gi,_=support[i];bj,_,_=support[j]
        vy=bj[:,None]*w;vx=-bi[:,None]*w+(gi@dt/q)[:,None]*n
        U.append(vx+vy);C.append(-vx@xx-vy@yy)
        kind.append(dict(type="ordered_log_normal_chord_increase",i=i,j=j,R=float(r2/(2*abs(q)))))
    return B,grid,np.array(U),np.array(C),kind


def optimize(U,C,anchors,budget):
    m,n=C.shape;acts=[np.full(n,-1,int)];values=[np.zeros(m)];seen={acts[0].tobytes()};history=[]
    bestupper=np.inf;best_dual=None;best_assignment=None
    def field(lam):
        coeff=np.tensordot(lam,U,axes=(0,0));d=lam@C
        act=np.full(n,-1,int)
        for left in range(0,n,512):
            score=coeff[left:left+512]@anchors.T+d[left:left+512,None];best=np.argmax(score,axis=1)
            act[left:left+len(best)]=np.where(score[np.arange(len(best)),best]>0,best,-1)
        take=act>=0
        vector=np.sum(C[:,take]+np.einsum("kni,ni->kn",U[:,take],anchors[act[take]]),axis=1)
        return act,vector
    weights=None;lower=None;iters=range(budget+1)
    for it in iters:
        A=np.stack(values,axis=1);k=A.shape[1]
        lp=linprog(np.r_[np.zeros(k),-1.],A_ub=np.c_[-A,np.ones(m)],b_ub=np.zeros(m),
                   A_eq=np.r_[np.ones(k),0.][None,:],b_eq=[1.],bounds=[(0,1)]*k+[(None,None)],method="highs")
        if not lp.success:raise ArithmeticError("Restricted finite shape cone failed to solve")
        weights=np.maximum(lp.x[:-1],0);weights/=weights.sum()
        lower=float((A@weights).min())
        lam=np.maximum(-lp.ineqlin.marginals,0)
        if not lam.sum()>0:raise ArithmeticError("Missing finite shape support weights")
        lam/=lam.sum();act,v=field(lam)
        upper=float(lam@v)
        if upper<bestupper:
            bestupper=upper;best_assignment=act.copy()
            best_dual=dict(iteration=it,row_multipliers=lam.tolist(),oracle_row_gains=v.tolist(),
                           weighted_support_upper=upper,nonempty_oracle_cubes=int(np.sum(act>=0)))
        history.append(dict(iteration=it,restricted_lower=lower,full_oracle_upper=upper,best_running_upper=bestupper))
        code=act.tobytes()
        if code in seen or upper-lower<=1e-7*(1+abs(upper)) or it==budget:break
        seen.add(code);acts.append(act);values.append(v)
    positive=[(i,Q.from_float(float(w))) for i,w in enumerate(weights) if w>0]
    total=sum(w for _,w in positive)
    mix=[(i,w/total) for i,w in positive]
    if len(anchors)>np.iinfo(np.int16).max:
        raise ValueError("Too many anchor ranks for the recovery representation")
    master=dict(restricted_actions=np.asarray(acts,dtype=np.int16),restricted_row_gains=A,
        restricted_float_weights=weights,restricted_positive_action_ids=np.array([i for i,w in mix],int),
        restricted_positive_rational_weights=np.array([str(w) for i,w in mix]),
        best_support_assignment=best_assignment.astype(np.int16),
        terminal_assignment=act.astype(np.int16),terminal_row_gains=v,terminal_row_multipliers=lam)
    return acts,mix,history,(A@weights).tolist(),best_dual,master


def mixed_design(P,B,grid,cloud,indices,acts,mix,h):
    n=len(grid);mass=np.zeros(n);weighted=np.zeros((n,3));dist=Q(0);D=int(h*cloud.scale);md=0
    design=[];rounderr=Q(0)
    for ident,fraction in mix:
        selected=acts[ident];take=np.flatnonzero(selected>=0);anchor=indices[selected[take]];wf=float(fraction)
        mass[take]+=wf;weighted[take]+=wf*cloud.display[anchor]
        rounderr+=abs(Q.from_float(wf)-fraction)
        if not len(take):continue
        design.append((fraction,take,anchor));md+=len(take)
        for j,a in zip(take,anchor,strict=True):
            center=grid[j];y=cloud.points[a]
            dist=max(dist,Q(hull.root_up(sum((int(z)*D-v)**2 for z,v in zip(center,y,strict=True))),cloud.scale))
    R=dist+cloud.error+7*h/2;K=1+6*R/h
    if not md:return None
    tick=(Q(4,5)/K)*(1<<34);eps=Q(tick.numerator//tick.denominator,1<<34)
    if not (eps>0 and eps*K<1):raise ArithmeticError("Exact complete-space Lipschitz budget failed")
    V=B@weighted-(B@mass)[:,None]*P
    anchor_error=(1+rounderr)*(cloud.error+cloud.rounderr)+rounderr*R
    info=dict(exact_step_cap=str(eps),global_true_diameter_upper=str(hull.D0),true_all_space_co_Lipschitz_lower=str(1-eps*K),
              exact_open_ribbon_clearance=str(hull.ETA),true_position_error_due_to_anchor_and_mixture_representations=str(eps*anchor_error),
              total_nonempty_oracle_assignments=md,nonzero_controls=int(np.sum(mass>0)),true_enclosing_Dstar=str(R))
    return V,mass,weighted,design,eps,info


def transformed(data,grid,mass,weighted,h,step):
    out={a:[] for a in ("x","Xs","Xu","Xss","Xsu","Xuu","normal")}
    for j,x in enumerate(data["x"]):
        b,d,dd=jet(x,grid,float(h));delta=weighted-mass[:,None]*x
        V=b@delta;DV=delta.T@d-(mass@b)*np.eye(3)
        J=np.eye(3)+step*DV
        def second(v,w):
            a=np.einsum("i,nij,j->n",v,dd,w)
            return a@delta-((d@v)*mass).sum()*w-((d@w)*mass).sum()*v
        xs=data["Xs"][j];xu=data["Xu"][j];ps=J@xs;pu=J@xu
        norm=np.cross(pu,ps);norm/=var.length(norm)
        out["x"].append(x+step*V);out["Xs"].append(ps);out["Xu"].append(pu);out["normal"].append(norm)
        for key,v,w in (("Xss",xs,xs),("Xsu",xs,xu),("Xuu",xu,xu)):
            out[key].append(J@data[key][j]+step*second(v,w))
    return {key:np.array(v) for key,v in out.items()}


def readings(data,kind):
    vals=[]
    for key in kind[1:]:
        if "index" in key:
            k,_,_=principal(data,key["index"]);vals.append(float(max(abs(k))))
        else:
            a,b=key["i"],key["j"];d=data["x"][b]-data["x"][a];q=abs(data["normal"][a]@d)
            vals.append(float(d@d/(2*q)) if q else None)
    return vals


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("--kind",choices=("whole",),required=True)
    for key in ("parent","parent-source","harmonic","force","rim","core","spec","finite","regular","cloud","graft","output"):
        ap.add_argument("--"+key,required=True,type=Path)
    for key in ("parent-sha","harmonic-sha","force-sha"):ap.add_argument("--"+key,required=True)
    ap.add_argument("--curvatures",type=int,default=6);ap.add_argument("--chords",type=int,default=6)
    ap.add_argument("--oracle-budget",type=int,default=22)
    a=ap.parse_args();out=a.output;out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    if not (1<=a.curvatures<=16 and 1<=a.chords<=16 and 3<=a.oracle_budget<=48):raise ValueError("Unsupported finite row budget")
    raw=a.parent_source.read_bytes()
    if (sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()!=WHOLE_SOURCE or
        [hull.sha(p) for p in (a.parent,a.harmonic,a.force)]!=[a.parent_sha,a.harmonic_sha,a.force_sha]):
        raise ValueError("Wrong actual harmonic force parent or archive")
    parent=json.loads(a.parent.read_bytes())
    if parent["source_sha256"]!=hull.sha(a.parent_source):raise ValueError("Wrong generating physics source")
    h0,f0=parent["whole_harmonic_state"]["sha256"],parent["ambient_shape_state"]["sha256"]
    name="force";val=parent["finite_profile"]
    if (h0,f0)!=(a.harmonic_sha,a.force_sha):raise ValueError("Different linearization and initial mesh")
    with np.load(a.harmonic,allow_pickle=False) as z:P=z["p"];faces=z["f"];tags=z["tags"];n0=z["face_normal"]
    with np.load(a.force,allow_pickle=False) as z:F=z[name]
    if F.shape!=P.shape:raise ValueError("Mismatched nodal gradient")
    report=dict(parent_type=a.kind,source_sha256=hull.sha(Path(__file__)),actual_input_sha256=dict(
       parent=a.parent_sha,harmonic=a.harmonic_sha,force=a.force_sha,rim=RIM),old_finite_profile=val,scales=[],trials=[])
    def save():
        report["science_ns"]=time.perf_counter_ns()-start
        tmp=out/"return.tmp";tmp.write_text(json.dumps(report,separators=(",",":"),allow_nan=False)+"\n");tmp.replace(out/"return.json")
    save()
    try:
        data,curv,pairs,log=witness_data(a);report["physical_witness_relocation"]=log;save()
        cloud=hull.TrueCloud(a.cloud);indices=np.arange(0,cloud.n,32);pool=[]
        for h in (Q(1,64),Q(1,32),Q(1,16)):
            B,grid,U,C,kind=make_rows(P,F,val["finite_energy"],cloud,data,curv,pairs,h)
            acts,mix,trace,gains,dual,master=optimize(U,C,cloud.display[indices],a.oracle_budget)
            # Preserve the actual supporting functional before any zero-step decision.
            # A wider true-anchor domain may then be tested without repeating the prior LP or physics.
            multipliers=np.asarray(dual["row_multipliers"],float)
            combined=np.tensordot(multipliers,U,axes=(0,0));offset=multipliers@C
            dual_file=out/("joint_anchor_support_"+str(h.denominator)+".npz")
            ri,ci=np.nonzero(np.any(U!=0,axis=2)|(C!=0))
            np.savez_compressed(dual_file,grid_indices=grid,anchor_linear=combined,anchor_constant=offset,
                row_count=np.array(len(kind)),row_definitions=np.array(json.dumps(kind,separators=(",",":"))),
                sparse_row_indices=ri.astype(np.int16),sparse_cube_indices=ci.astype(np.int32),
                sparse_linear=U[ri,ci],sparse_constant=C[ri,ci],**master,
                row_multipliers=multipliers,old_core_station_indices=indices,spacing=np.array(str(h)),
                harmonic_parent=np.array(a.harmonic_sha),force_parent=np.array(a.force_sha))
            dual.update(field_state=dual_file.name,field_state_sha256=hull.sha(dual_file),field_state_bytes=dual_file.stat().st_size,
                sparse_nonzero_row_cube_pairs=len(ri),restricted_columns=len(acts),
                stored_anchor_functional="Sum of positive parts of anchor_linear[j] dot Y_j plus anchor_constant[j]; binary64 coefficients of this particular finite dual.")
            chosen=mixed_design(P,B,grid,cloud,indices,acts,mix,h)
            line=dict(spacing=str(h),protected_lattice_cubes=len(grid),addressed_tests=kind,finite_oracle=trace,best_support_dual=dual,
                      final_displayed_improvements=gains,restricted_minimum=min(gains),genuine_geometry_selection=chosen is not None)
            report["scales"].append(line)
            if chosen is None:save();continue
            V,mass,weighted,terms,eps,dia=chosen;line["true_geometry"]=dia
            state={"grid_indices":grid,"mixture_weights":np.array([str(w) for w,_,_ in terms]),"spacing":np.array(str(h)),
                   "true_step_limit":np.array(str(eps)),"cloud_sha":np.array(hull.CLOUD),"old_input":np.array(a.harmonic_sha)}
            for j,(_,loc,ai) in enumerate(terms):state["cube_"+str(j)]=loc;state["true_station_"+str(j)]=ai
            path=out/("joint_convex_design_"+str(h.denominator)+".npz");np.savez_compressed(path,**state)
            line.update(design_state=path.name,design_sha256=hull.sha(path));save()
            if min(gains)>1e-10:pool.append((float(eps)*min(gains),h,grid,kind,V,mass,weighted,eps))
        if not pool:
            report["status"]="held without a positive simultaneous finite linearized step";save();print("JOINT_CONVEX_HELD "+json.dumps(report),flush=True);return
        _,h,grid,kind,V,mass,weighted,eps=max(pool,key=lambda row:row[0])
        report["selected_spacing"]=str(h);base=readings(data,kind);report["baseline_physical_readings"]=base
        for rr in (Q(1,4),Q(1,2),Q(1)):
            step=eps*rr;d=float(step);source=transformed(data,grid,mass,weighted,h,d);new=readings(source,kind)
            pos=P+d*V;G=var.Geometry(pos,faces,tags);normal=float(var.dot(n0,G.normal).min())
            result=dict(step=str(step),physical_readings=new,minimum_chord_face_normal_agreement=normal,
                          strict_finite_witness_improvements=[None if y is None or x is None else (y<x if "index" in k else y>x)
                              for x,y,k in zip(base,new,kind[1:],strict=True)])
            if normal>0:
                H=G.harmonic();vv,lp=var.profile(G,H,val["profile_degree"],val["positive_Duffy_order"])
                result.update(new_finite_profile=vv,energy_change=vv["finite_energy"]-val["finite_energy"])
                if result["energy_change"]<0 and all(result["strict_finite_witness_improvements"]):
                    path=out/("jointly_improved_physical_"+str(rr.denominator)+".npz")
                    np.savez_compressed(path,p=pos,f=faces,tags=tags,H=H,profile=lp,source_step=str(step))
                    result.update(improved_state=path.name,improved_sha256=hull.sha(path))
            report["trials"].append(result);save()
        report["status"]="completed one shared nonlinear geometry and material variation on the active measurements"
        report["scope"]="Genuine anchor convex-hull and global map bounds survive the exact rational mixtures. Linear cone supports, nonlinear sampled curvatures and normal chords, and the chord-mesh harmonic objectives are numerical readings. All-surface reach and an exact fixed metric remain independent."
        save();print("JOINT_CONVEX_RETURN "+json.dumps(report),flush=True)
    except Exception as exc:
        report["status"]="partial";report["error"]=repr(exc);save();raise


if __name__=="__main__":
    main()
