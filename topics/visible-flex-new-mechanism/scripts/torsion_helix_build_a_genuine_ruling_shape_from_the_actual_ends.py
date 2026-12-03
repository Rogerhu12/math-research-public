"""Construct a different true-ribbon shoulder on the original safe entropy exterior."""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import ctx
import torsion_helix_saved_ruling_endpoint_curvature_budget as end
import torsion_helix_smooth_endpoint_ruling_operators as op

post=end.post
whole=post.whole
sha=post.hull.sha


def mesh_jets(g,T,N,B,k,kp,s,u,z):
    u=u[:,None]; kk=k[:,None]
    Np=-kk*T+B; Npp=-kp[:,None]*T-(1+kk*kk)*N
    def col(key):return z[key][:,None]
    raw=dict(x=g+u*B+col("z")*N,Xs=T-u*N+col("zs")*N+col("z")*Np,
             Xu=B+col("zu")*N,Xss=kk*N-u*Np+col("zss")*N+2*col("zs")*Np+col("z")*Npp,
             Xsu=-N+col("zsu")*N+col("zu")*Np,Xuu=col("zuu")*N)
    ds=np.stack((raw["Xs"],raw["Xu"]),axis=1)
    n=np.cross(raw["Xu"],raw["Xs"]);area=end.norm(n);n/=area[:,None]
    I=ds@ds.transpose(0,2,1)
    II=np.empty_like(I);II[:,0,0]=end.dot(n,raw["Xss"]);II[:,0,1]=II[:,1,0]=end.dot(n,raw["Xsu"])
    II[:,1,1]=end.dot(n,raw["Xuu"]);L=np.linalg.cholesky(I)
    W=np.linalg.solve(L,II);W=np.linalg.solve(L,W.transpose(0,2,1)).transpose(0,2,1)
    kv=np.linalg.eigvalsh((W+W.transpose(0,2,1))/2)
    raw.update(normal=n,area=area,kvals=kv,kmax=np.max(abs(kv),axis=1),s=s,u=u[:,0])
    return raw


def restore_old(a,state):
    parent=json.loads(a.post.read_bytes())
    if sha(a.post)!=end.PARENT or parent["inputs"]!=post.EXACT:raise ValueError("Wrong first real map return")
    cloud=post.hull.TrueCloud(a.cloud);mapping=post.ActualMap(a.design,cloud,end.STEP)
    want=(*post.BASEKEYS,"x_before","normal_before","k_before","s","u")
    blocks=[]
    for r in parent["new_shoulder_blocks"]:
        path=a.parts/r["name"]
        if sha(path)!=r["sha256"] or path.stat().st_size!=r["bytes"]:raise ValueError("Unlisted original shoulder block")
        with np.load(path,allow_pickle=False) as z:
            if str(z["design_sha"])!=post.EXACT["design"] or str(z["changed_sha"])!=post.EXACT["changed"]:raise ValueError("Wrong original shoulder ancestry")
            blocks.append({k:z[k] for k in want})
    arrays={k:np.concatenate([r[k] for r in blocks]) for k in want}
    s=arrays["s"];u=arrays["u"];nodes=state["s"]
    si=np.searchsorted(nodes,s)
    if len(s)!=192*53 or not np.array_equal(nodes[si],s):raise ValueError("Different stored ruling stations")
    # The boundary reader already recovered both end rings. Only missing original interiors need inverse jets.
    active=(abs(u)>end.INNER+1e-12)&(abs(u)<end.WIDTH-1e-12)
    ids=np.flatnonzero(active)
    old={k:np.zeros(len(u)) for k in ("z","zs","zt","zss","zst","ztt")}
    for first in range(0,len(ids),256):
        jj=ids[first:first+256];q=si[jj];v=u[jj];sg=np.sign(v)
        row,_=end.invert_saved(mapping,arrays,jj)
        N,B,g=state["N"][q],state["B"][q],state["gamma"][q];k=state["signed_kappa"][q]
        z=end.dot(row["x"]-g-v[:,None]*B,N)
        old["z"][jj]=z;old["zs"][jj]=end.dot(row["Xs"],N)+v
        old["zt"][jj]=sg*end.dot(row["Xu"],N)
        old["zss"][jj]=end.dot(row["Xss"],N)-k+z*(1+k*k)
        old["zst"][jj]=sg*(end.dot(row["Xsu"],N)+1);old["ztt"][jj]=end.dot(row["Xuu"],N)
    for sg,name in ((-1,"negative"),(1,"positive")):
        outer=np.flatnonzero(abs(u-sg*end.WIDTH)<1e-12);q=si[outer]
        for key,stored in (("z","Z"),("zs","Z_s"),("zt","v"),("zss","Z_ss"),("zst","v_s"),("ztt","z_tt")):
            old[key][outer]=state[name+"_"+stored][q]
    return arrays,si,old


def derivative_data(a,state,report):
    expected=whole.exterior.ADDR
    for key in ("spec","core","finite","regular","cloud","graft"):
        if sha(getattr(a,key))!=expected[key]:raise ValueError("Mismatched original analytic parent "+key)
    ctx.prec=152
    frame=whole.di.Frame({"hermite-spec":a.spec,"core-return":a.core,"cloud":a.cloud,"finite-archive":a.finite},json.loads(a.core.read_bytes()))
    kval=[];kp=[]
    for x in state["s"]:
        t=(Q.from_float(float(x))/frame.h)%4;k,dk=frame.kappa(t,t)
        kval.append(float(k.mid()));kp.append(float(dk.mid()))
    if np.max(abs(np.array(kval)-state["signed_kappa"]))>1e-8:raise ValueError("The existing true frame has different signed curvature")
    kp=np.array(kp)
    gr=json.loads(a.graft.read_bytes())
    if gr["new_weight_regular_geometry"]["state_sha256"]!=expected["regular"]:raise ValueError("The Gibbs weights are not the true accepted state")
    with np.load(a.finite,allow_pickle=False) as f:c=f["centers"]
    with np.load(a.regular,allow_pickle=False) as f:
        if str(f["finite_parent_sha256"])!=expected["finite"]:raise ValueError("Wrong power parent")
        w=f["squared_radii"]
    whole.recovery.REPORT.clear();whole.recovery.REPORT.update(rejected_fast_batches=0,full_site_rescued_queries=0,
        nested_scalar_profile_calls=0,max_rescued_dual_residual=0.)
    soft=whole.recovery.FullSiteSoft(c,w,float(Q(gr["whole_entropic_analytic_skin"]["tau"])))
    q2={};checks=[]
    for sg,name in ((-1,"negative"),(1,"positive")):
        def lookup(k):return state[name+"_"+k]
        data,read=op.endpoint_second_s(soft,lookup("X"),lookup("normal"),lookup("X_s"),lookup("X_ss"),
            state["B"],state["N"],state["T"],state["signed_kappa"],kp,sg)
        vgap=float(np.max(abs(read["v"]-lookup("v"))));vsgap=float(np.max(abs(read["vs"]-lookup("v_s"))))
        if vgap>1e-5 or vsgap>3e-4:raise ValueError("The full-site derivative changed the archived true end or mixed jet")
        q2[name]=data
        checks.append(dict(sign=sg,full_site_calls=len(data),same_v_gap=vgap,same_vs_gap=vsgap,
            maximum_kkt=float(np.max(read["kkt"])),maximum_level_residual=float(np.max(abs(read["level"]))),
            maximum_abs_q_ss=read["maximum_abs_q_ss"],Hessian_reconstruction_difference=read["Hessian_reconstruction_difference"]))
    report["new_fixed_position_third_derivatives"]=checks
    report["full_site_rescue"]=dict(whole.recovery.REPORT)
    return kp,q2,soft,float(frame.r)



class StoredFrame:
    def __init__(self,E,kp,r):
        self.E=E
        self.kp=kp
        self.r=r

    def data(self,s,u):
        E=self.E
        q=np.searchsorted(E["s"],s)
        if np.any(q>=len(E["s"])) or not np.array_equal(E["s"][q],s):
            raise ValueError("A supplemental probe did not use the addressed material frame")
        T,N,B,g=(E[key][q] for key in ("T","N","B","gamma"))
        k=E["signed_kappa"][q,None]
        u=u[:,None]
        ns=-k*T+B
        nss=-self.kp[q,None]*T-(1+k*k)*N
        return g+u*B,T-u*N,B,k*N-u*ns,-N,np.zeros_like(N),N,ns,nss


def supplement(profile,E,initial,si0,old0,kp,q2,soft,r,a):
    """Evaluate genuinely new material labels in the log collars and moving turn buffers."""
    addresses=[]
    for sign,name in ((-1,"negative"),(1,"positive")):
        for j in range(len(E["s"])):
            b=E[name+"_q"][j]
            params=[b,E[name+"_q_s"][j],q2[name][j]]+[E[name+"_"+key][j] for key in ("Z","Z_s","Z_ss")]
            gate=op.endpoint_gate(profile,*params,time_width=a.time_buffer,height_width=a.height_buffer)
            old_t=sign*initial["u"][(si0==j)&(sign*initial["u"]>=end.INNER-1e-12)]-end.INNER
            extra=[]
            def add(t,kind,level):
                if t<=0 or t>=end.LENGTH or np.min(abs(old_t-t))<1e-12:
                    return
                for row in extra:
                    if abs(row[0]-t)<1e-12:
                        row[1]|=kind
                        if level>=0:row[2]=level
                        return
                extra.append([t,kind,level])
            for ell_idx,x in enumerate(np.linspace(0.,1.,9)):
                ell=a.collar_width*np.exp(-a.log_width*x)
                add(ell,1,ell_idx);add(end.LENGTH-ell,2,ell_idx)
            for center in ((end.LENGTH-b/profile.k)/2,(end.LENGTH+b/profile.k)/2):
                for offset in (-profile.eta,0.,profile.eta):add(center+offset,4,-1)
            for t,kind,level in extra:
                # The original surface is mathematically absent from this formula when
                # A=1 except on the outer log collar; no unnecessary root is queried.
                donor=gate[0]<1 or end.LENGTH-t<=a.collar_width+2e-13
                addresses.append((j,sign*(end.INNER+t),kind,level,donor))
    starts=len(si0)
    si=np.r_[si0,np.asarray([a[0] for a in addresses],int)]
    u=np.r_[initial["u"],[a[1] for a in addresses]]
    kind=np.r_[np.zeros(starts,dtype=np.uint8),np.array([a[2] for a in addresses],np.uint8)]
    level=np.r_[np.full(starts,-1,dtype=np.int8),np.array([a[3] for a in addresses],np.int8)]
    mask=np.r_[np.zeros(starts,bool),[a[4] for a in addresses]].astype(bool)
    old={k:np.r_[v,np.zeros(len(addresses))] for k,v in old0.items()}
    pos=np.vstack((initial["x_before"],np.full((len(addresses),3),np.nan)))
    principal=np.r_[initial["k_before"],np.full(len(addresses),np.nan)]
    graph=whole.wide.NewGraph(StoredFrame(E,kp,r),soft,end.INNER,end.WIDTH,0.)
    ids=np.flatnonzero(mask)
    worstroot=0.
    for slab in range(0,len(ids),80):
        ij=ids[slab:slab+80];js=si[ij];us=u[ij];sign=np.sign(us)
        d=graph.shape(E["s"][js],us)
        n=E["N"][js];k=E["signed_kappa"][js]
        z=d["z"];old["z"][ij]=z
        old["zs"][ij]=end.dot(d["Xs"],n)+us
        old["zt"][ij]=sign*end.dot(d["Xu"],n)
        old["zss"][ij]=end.dot(d["Xss"],n)-k+z*(1+k*k)
        old["zst"][ij]=sign*(end.dot(d["Xsu"],n)+1)
        old["ztt"][ij]=end.dot(d["Xuu"],n)
        pos[ij]=d["x"];principal[ij]=d["kmax"]
        worstroot=max(worstroot,float(np.max(d["fullzero"])))
    arr=dict(s=E["s"][si],u=u,x_before=pos,k_before=principal,probe_kind=kind,
        log_layer=level,prior_observed=np.isfinite(principal))
    return arr,si,old,dict(archived_material_count=starts,added_distinct_material_count=len(addresses),
        new_old_donor_vertical_roots=len(ids),maximum_new_old_donor_equation_residual=worstroot,
        new_inner_log=int(np.sum((kind&1)!=0)),new_outer_log=int(np.sum((kind&2)!=0)),
        new_moving_turn=int(np.sum((kind&4)!=0)),full_site_rescue=dict(whole.recovery.REPORT))


def construct(profile,E,arrays,si,old,kp,q2,a,material):
    u=arrays["u"];sg=np.sign(u)
    z={k:v.copy() for k,v in old.items()}
    sectors=[];changed=0;switches=0;miss=0;minmargin=np.inf;maxres=0.
    gates=np.zeros((2,len(E["s"]),3))
    for sid,(sign,name) in enumerate(((-1,"negative"),(1,"positive"))):
        stats=[]
        for j in range(len(E["s"])):
            ids=np.flatnonzero((si==j)&(sign*u>=end.INNER-1e-13))
            ts=np.clip(sign*u[ids]-end.INNER,0,end.LENGTH)
            p=[E[name+"_"+key][j] for key in ("q","q_s")]+[q2[name][j]]+[E[name+"_"+key][j] for key in ("Z","Z_s","Z_ss")]
            gate=op.endpoint_gate(profile,*p, time_width=a.time_buffer,height_width=a.height_buffer)
            gates[sid,j]=gate
            if gate[0]==0:miss+=1;continue
            candidate,info=profile.one(ts,*p)
            if candidate is None:raise ArithmeticError("Positive analytic cutoff without an interior root")
            minmargin=min(minmargin,info["minimum_height_margin"]);maxres=max(maxres,abs(info["endpoint_residual"]))
            base={k:v[ids] for k,v in old.items()}
            donor={k:np.where(ts<=end.LENGTH/2,0.,val) for k,val in base.items()}
            joined=op.open_collar(donor,op.bounded_height(candidate),ts,end.LENGTH,a.collar_width,a.log_width)
            combined=op.angular_blend(base,joined,gate)
            for k in z:z[k][ids]=combined[k]
            changed+=1;switches+=int(gate[0]<1)
            stats.append([j,info["lambda_value"],info["lambda_s"],info["lambda_ss"],gate[0]])
        sectors.append(stats)
    direct=dict(z=z["z"],zs=z["zs"],zu=sg*z["zt"],zss=z["zss"],zsu=sg*z["zst"],zuu=z["ztt"])
    raw=mesh_jets(*(E[k][si] for k in ("gamma","T","N","B","signed_kappa")),kp[si],arrays["s"],u,direct)
    peak=int(np.argmax(raw["kmax"]));oldpk=arrays["k_before"]
    raw.update(probe_kind=arrays["probe_kind"],log_layer=arrays["log_layer"],prior_observed=arrays["prior_observed"],**direct)
    prior=arrays["prior_observed"];kind=raw["probe_kind"]
    archived=kind==0
    oldcheck=np.flatnonzero(abs(u)<=end.INNER+1e-12)
    near=np.minimum(np.maximum(0,abs(u)-end.INNER),end.WIDTH-abs(u))
    trans=(abs(u)>=end.INNER-1e-12)&(near>0)&(near<a.collar_width)
    sample=dict(planar_budget=profile.k,turn_rounding=profile.eta,full_stations=changed-switches,angular_transition_stations=switches,
        unchanged_stations=miss,min_active_smoothed_height_margin=float(minmargin) if np.isfinite(minmargin) else None,
        maximum_lambda_height_residual=maxres,physical_ribbon_points=len(u),retained_original_exterior_peak=material,
        original_archived_ribbon_peak=float(np.max(oldpk[archived])),original_observed_comparison_peak=float(np.max(oldpk[prior])),new_physical_ribbon_peak=float(raw["kmax"][peak]),
        new_union_peak=float(max(raw["kmax"][peak],material)),worst=dict(index=peak,s=float(raw["s"][peak]),u=float(u[peak]),
        principal=raw["kvals"][peak].tolist(),old_peak=float(oldpk[peak]) if prior[peak] else None,probe_kind=int(kind[peak]),log_layer=int(raw["log_layer"][peak])),
        maximum_stored_site_height=float(np.max(abs(z["z"]))),minimum_area=float(np.min(raw["area"])),
        log_transition_sampled_points=int(np.sum(trans)),sampled_log_transition_peak=float(np.max(raw["kmax"][trans])) if np.any(trans) else None,
        maximum_genuine_protected_point_change=float(np.max(end.norm(raw["x"][oldcheck]-arrays["x_before"][oldcheck]))),
        above_full_principal_target=int(np.sum(raw["kmax"]>end.BUDGET)),
        distinct_changed_positions_on_observed_parent=int(np.sum(end.norm(raw["x"][prior]-arrays["x_before"][prior])>1e-11)))
    sample["actual_global_gate_S_derivative_max"]=[float(x) for x in np.max(abs(gates),axis=(0,1))]
    selected=(abs(u)>=end.INNER-1e-12)
    actual_A=np.zeros(len(u));actual_A[selected]=gates[(sg[selected]>0).astype(int),si[selected],0]
    groups={"archived_10176":archived,"added_turns":(kind&4)!=0,"unchanged_sectors":selected&(actual_A==0),
        "angular_transition":selected&(actual_A>0)&(actual_A<1),"fully_replaced_angular_sectors":selected&(actual_A==1)}
    for bit,side in ((1,"inner"),(2,"outer")):
        for jj in range(9):groups["log_%s_%d"%(side,jj)]=((kind&bit)!=0)&(raw["log_layer"]==jj)
    sample["physical_subsets"]={}
    for name,mask in groups.items():
        ii=np.flatnonzero(mask)
        if len(ii)==0:sample["physical_subsets"][name]={"count":0};continue
        p=int(ii[np.argmax(raw["kmax"][ii])]);sample["physical_subsets"][name]=dict(count=len(ii),
            peak=float(raw["kmax"][p]),worst_s=float(raw["s"][p]),worst_u=float(u[p]),
            two_principal=raw["kvals"][p].tolist(),above_target=int(np.sum(raw["kmax"][ii]>end.BUDGET)),
            max_zss_zsu_zuu=[float(np.max(abs(direct[x][ii]))) for x in ("zss","zsu","zuu")])
    return raw,gates,sectors,sample


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ("manifest","ends","state","post","parts","design","cloud","finite","regular","core","spec","graft","output"):
        ap.add_argument("--"+k,type=Path,required=True)
    ap.add_argument("--budget",type=float,required=True)
    ap.add_argument("--rounding",type=float,default=.004)
    ap.add_argument("--time-buffer",type=float,default=.00008);ap.add_argument("--height-buffer",type=float,default=.000012)
    ap.add_argument("--collar-width",type=float,default=.024);ap.add_argument("--log-width",type=float,default=3.)
    ap.add_argument("--quadrature",type=int,default=24)
    a=ap.parse_args();out=a.output;out.mkdir(parents=True,exist_ok=True);tick=time.perf_counter_ns()
    if not (0<a.budget<16 and .00005<=a.rounding<=.006
            and 8<=a.quadrature<=48 and .003<a.collar_width<end.LENGTH/2 and 1<=a.log_width<=12
            and min(a.time_buffer,a.height_buffer)>0):raise ValueError("Unsupported physical profile settings")
    report=dict(source_sha256=sha(__file__),full_Frenet_integrations=0,old_exterior_vertex_projections_repeated=0,
                old_harmonic_solves=0,new_harmonic_solves=0,status="started",candidates=[])
    def save():
        report["science_ns"]=time.perf_counter_ns()-tick
        (out/"return.json").write_text(json.dumps(report,indent=2,allow_nan=False))
    try:
        pins=json.loads(a.manifest.read_text())["actual_geometry"]
        if sha(a.ends)!=pins["end_summary"] or sha(a.state)!=pins["end_state"]:raise ValueError("Unaddressed physical ruling output")
        first=json.loads(a.ends.read_bytes());st=first["saved_physical_endpoints"]
        if (st["sha256"]!=sha(a.state) or st["bytes"]!=a.state.stat().st_size or first["source_sha256"]!=sha(end.__file__)
                or sha(a.design)!=post.EXACT["design"] or first["input_sha256"]["parent"]!=end.PARENT):
            raise ValueError("The complete ruling state does not come from the actual old jets")
        with np.load(a.state,allow_pickle=False) as f:E={k:f[k] for k in f.files}
        if str(E["parent_sha256"])!=end.PARENT or str(E["map_sha256"])!=post.EXACT["design"]:raise ValueError("Wrong material labels")
        pre=float(first["whole_original_exterior_and_first_map"]["original_max"])
        report["parents"]=dict(end_summary=sha(a.ends),end_state=sha(a.state),first_full_geometry=end.PARENT)
        kp,q2,soft,r=derivative_data(a,E,report);save()
        report["new_endpoint_derivative_state"]=post.records(out/"original_endpoint_angular_second_slopes.npz",
            s=E["s"],negative_q_ss=q2["negative"],positive_q_ss=q2["positive"],kappa_s=kp,end_state=np.array(sha(a.state)))
        save();ini,si0,base=restore_old(a,E)
        j=0;k=a.budget
        profile=op.Profile(end.LENGTH,k,a.rounding,a.quadrature)
        arr,si,old,supp=supplement(profile,E,ini,si0,base,kp,q2,soft,r,a)
        report["new_material_probes"]=supp;save()
        raw,gates,sector,info=construct(profile,E,arr,si,old,kp,q2,a,pre)
        info["actual_new_ruling_second_jets"]=post.records(out/("candidate_%d_all_ruling_jets.npz"%j),**raw,
            sector_gate=gates,old_quarter_ref=np.array(sha(a.state)),curvature_budget=np.array(k))
        info["nonzero_angular_pick"]=post.records(out/("candidate_%d_scalar_geometry.npz"%j),
            negative=np.asarray(sector[0]).reshape(-1,5),positive=np.asarray(sector[1]).reshape(-1,5))
        report["candidates"].append(info);save()
        report["status"]="completed finite true-material ruling profiles; original entropy exterior and exact protected band retained"
        report["scope"]="The globally defined endpoint cutoff and height saturation produce a closed C2 candidate. These finite derivatives sample 192 angles, archived transverse stations, 9 new logarithmic levels per collar and the moving rounded tent switches; no continuum principal-curvature, normal-chord, or common-g conclusion."
        save();print("PHYSICAL_NEW_RULING_RETURN "+json.dumps(report,separators=(",",":"),allow_nan=False))
    except Exception as exc:
        report["status"]="partial";report["error"]=repr(exc);save();raise

if __name__=="__main__":main()
