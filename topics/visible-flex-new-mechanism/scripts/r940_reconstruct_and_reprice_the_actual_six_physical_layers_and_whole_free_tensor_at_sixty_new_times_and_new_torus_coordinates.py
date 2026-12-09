"""Evaluate every physical layer and the full comparison at new time and material coordinates."""
from fractions import Fraction as Q
from pathlib import Path
import json
import numpy as np
from flint import ctx
import r940_fit_a_two_landmark_harmonic_coordinate_transport_by_positive_periodic_material_shears_of_the_selected_expanded_physical_torus as shared
import r940_continue_the_actual_smaller_diameter_torus_with_a_complete_free_tensor_and_world_bumps_vanishing_at_the_two_macro_landmarks as latest
critical=latest.critical;base=latest.base;physical=shared.physical;fine=physical.fine
OUT="complete-independent-301-phase-torus-and-all-supported-world-and-tensor-layers"
def payload(folder):
    return np.load(base.file(folder,".npz"))
def metadata(folder):
    return json.loads(base.file(folder,".json").read_text())
def f_basis(z,centers):
    zz=np.row_stack((z,centers));return base.density(zz,np.arange(len(z),len(zz)))[:len(z)]
def apply(w,t,q,co,scale,f):
    z=float(t)*(base.KNOTS-1);k=min(int(np.floor(z)),base.KNOTS-2);n=z-k
    y=w.copy()
    for kt,a in ((k,1-n),(k+1,n)):
        if not a:continue
        y+=a*scale[kt]*w
        for j in np.flatnonzero(co[kt]):
            y+=a*co[kt,j]*f(q,w,kt,j)
    return y
def first(q,w,k,j):
    return base.local_field(w,q[0][k,j],q[1][k,j],q[2][k,j],q[3][k,j],q[4][j])
class Model:
    def __init__(self,z):
        self.parent=shared.Chosen(z);self.layers=[]
        d=payload("supported-first");g=payload("normalized-second");h=payload("full-four")
        self.layers.append(((d["centers"],d["world_linear"],d["world_quadratic"],d["world_normal"],d["radii"]),d["positive_physical_coefficients"],d["similarity_increment"],first))
        self.layers.append(((g["centers"],g["linear"],g["quadratic"],g["normal"],g["support"],g["translation"]),g["physical_coefficients"],g["scale_increment"],critical.templates))
        self.dens=[(z[d["metric_centers"]],d["log_density_coefficients"]),(z[g["metric_centers"]],g["metric_coefficients"])]
        self.full=[]
        for k in range(int(h["accepted_layer_count"])):
            get=lambda n:h["stage_"+str(k)+"_"+n]
            q=tuple(get(n) for n in ("centers","linear","quadratic","normal","radius","translation","anchor_xy"))
            self.layers.append((q,get("world_co"),get("sim"),latest.template))
            self.full.append((z[get("shared_basis_material")],get("full_shared_coeff")))
        if len(self.layers)!=6:raise ValueError("the selected four-stage physical continuation is incomplete")
    def at(self,t,z):
        y=self.parent.at(t,z)
        for q,c,s,f in self.layers:y=apply(y,t,q,c,s,f)
        return y
    def target(self,z):
        h=physical.full_target(z)
        with np.load(shared.one(physical.OUT+".npz")) as a:
            h=physical.surface.metric_correction(h,z,a["shared_metric_coefficients"].reshape(9,6,3),True)
        g=payload("first-density")
        basis=shared.s.tensor.fit.spline_all(z,15,9)[:6]
        log_six=np.column_stack([matrix@g["log_density_coefficients"] for matrix in basis])
        h=base.change_metric(h,log_six[:,:,None],np.ones(1))
        for centers,c in self.dens:h=base.change_metric(h,f_basis(z,centers),c)
        for centers,c in self.full:h=h+latest.delta_metric(latest.make_full(h,f_basis(z,centers)),c)
        return h
def material_points(z,w,h):
    T=w[:,:,1:3];G=T@base.transpose(T);K=np.linalg.inv(np.linalg.cholesky(h[:,0]))
    e=np.log(np.linalg.eigvalsh(K@G@base.transpose(K)));_,_,_,_,kk,_=base.shape(w)
    ids=base.top_sites(abs(e).max(axis=(0,2)),z,8,.05)
    ids=base.top_sites(abs(kk).max(axis=(0,2)),z,8,.045,ids)
    extra=list(physical.raw.surface.family.chart.grid(31,23,(.7183,.2973)))
    phi=np.arange(8)*np.pi/4+.113
    for i in ids:
        for r in (.0021,.0065):
            extra.extend((z[i]+r*np.column_stack((np.cos(phi),np.sin(phi))))%1)
    a=np.asarray(extra)
    if len(np.unique(np.row_stack((z,a)),axis=0))!=len(z)+len(a):raise ValueError("new material bank overlaps")
    return a,ids
def measure(y,h):
    T,G,N,II,cur,_=base.shape(y);inv=np.linalg.inv(np.linalg.cholesky(h[:,0]));v=np.log(np.linalg.eigvalsh(inv@G@base.transpose(inv)))
    near,opp=critical.critical_pairs(y,T,N,critical.R)
    ii=np.unravel_index(abs(v).argmax(),v.shape);jj=np.unravel_index(abs(cur).argmax(),cur.shape)
    return dict(log=float(abs(v[ii])),log_material=int(ii[0]),focal=float(critical.R*abs(cur[jj])),focal_material=int(jj[0]),rms=float(np.sqrt(np.mean(v*v)),
               ),rolling=near[0][0],rolling_pair=list(near[0][1:3]),opposite=opp[0][0],opposite_pair=list(opp[0][1:3]))
def main():
    ctx.prec=166
    d=payload("full-four");z=d["material"];times=d["phases"];W=d["final_six"];H=d["final_common_two"]
    recent=metadata("full-four")
    if not recent["complete"] or recent["accepted_physical_layers"]!=4 or W.shape!=(241,2125,6,3):raise ValueError("different four-step parent")
    n0=len(z);extra,ids=material_points(z,W,H);zz=np.row_stack((z,extra));model=Model(z)
    target=model.target(zz);hcheck=float(np.max(abs(target[:len(z)]-H)/(1+abs(H))))
    if hcheck>2e-8:raise ArithmeticError(("reconstructed comparison",hcheck))
    idx=np.rint(times*768).astype(int)
    mid=(idx[:-1:4]+idx[1::4])//2
    if len(mid)!=60 or set(mid)&set(idx) or np.max(abs(times-idx/768))>1e-15:raise ValueError("incompatible original time grid")
    tbank=np.sort(np.r_[idx,mid]);old={int(v):i for i,v in enumerate(idx)};seen={}
    ids0=np.array([0,1,77,271,776,927,1372,1724,1761,1829,1959])
    for i in (0,19,120,218,240):
        a=model.at(Q(int(idx[i]),768),z[ids0]);err=float(np.max(abs(a-W[i,ids0])/(1+abs(W[i,ids0]))))
        if err>2e-7:raise ArithmeticError(("unchanged original world is not reconstructed",i,err))
        seen[int(i)]=err
    print("VERIFIED COMPLETE FOUR-LAYER SOURCE",seen,hcheck,len(zz),len(tbank),flush=True)
    rows=[];six=np.empty((len(tbank),len(zz),6,3));fresh=[]
    def dump(payload):
        Path(OUT+".json").write_text(json.dumps(payload,separators=(",",":")))
    for i,ts in enumerate(tbank):
        t=Q(int(ts),768)
        if int(ts) in old:six[i]=np.concatenate((W[old[int(ts)]],model.at(t,extra)))
        else:six[i]=model.at(t,zz);fresh.append(i)
        p=measure(six[i],target);p.update(phase_integer_over_768=int(ts),fresh_time=int(ts) not in old)
        rows.append(p)
        if i%30==0:
            print("ACTUAL NEW COMPLETE PHASE",i,p,flush=True)
            dump(dict(complete=False,count=i+1,phase_rows=rows))
    G=physical.join.gram(six);floor=physical.join.pair_floor(G,six)
    floor["phase_numerator_over_768"]=[int(tbank[j]) for j in floor["phases"]]
    complete={key:max(rows,key=lambda a:a[key]) for key in ("log","focal","opposite","rolling")}
    def m(group):return {kind:max(group,key=lambda a:a[kind])[kind] for kind in complete}
    eps=recent["final"]["endpoint_certificate"]
    results=dict(complete=True,parent=48248867071,scope="actual unmodified four-step body; numerical prices across the expanded table",
       physical_layers=6,source_six_checks=seen,source_comparison_check=hcheck,radius=critical.R,material_count=len(zz),phases=len(tbank),
       fresh_times=len(mid),fresh_materials=len(extra),sites_used_for_local_refinement=ids,extreme=complete,old_times=m([a for a in rows if not a["fresh_time"]]),
       new_times=m([a for a in rows if a["fresh_time"]]),ordinary_epsilon_floor_on_saved_table=floor,
       equal_grid_RMS=float(np.sqrt(np.mean([a["rms"]**2 for a in rows]))),endpoint_certificate_from_the_same_physical_body=eps,phase_rows=rows)
    dump(results)
    np.savez_compressed(OUT+".npz",registered_six=six,material=zz,phase_numerator_768=tbank,common_two=target,
        original_phase_count=len(times),original_material_count=n0)
    print("FINISHED TRUE EXPANDED PHYSICAL FOUR-LAYER AUDIT",json.dumps({k:v for k,v in results.items() if k not in ("phase_rows","endpoint_certificate_from_the_same_physical_body")}),flush=True)
if __name__=="__main__":
    main()
