"""Search the actual returned torus at off-grid space-time contacts and restore their complete rectangular control bank."""
from fractions import Fraction as Q
from pathlib import Path
import json
import numpy as np
import r940_reconstruct_and_reprice_the_actual_six_physical_layers_and_whole_free_tensor_at_sixty_new_times_and_new_torus_coordinates as first
import r940_change_the_actual_two_time_physical_gram_rays_while_fixing_both_landmark_positions_and_releasing_their_tangent_jets as released

base=first.base;critical=first.critical;latest=first.latest
OUT="true-adaptive-time-and-material-contacts-on-the-returned-cross-time-physical-torus"
CLOCK=12288
def bundle(folder):
    return json.loads(base.file(folder,".json").read_text())
class World:
    def __init__(self):
        with np.load(base.file("full-four",".npz")) as src:self.initial=first.Model(src["material"])
        self.tail=[];self.records=[];self.sizes=[]
        for folder,pattern,fun in (("physical-pair-support","layer_",latest.template),("physical-radius","stage_",latest.template),
                                  ("physical-latest","stage_",released.marked_template)):
            data=bundle(folder);n=int(data["accepted"])
            if not data["complete"]:raise ValueError(("partial physical source",folder))
            self.records.append(data);self.sizes.append(n)
            if not n:continue
            with np.load(base.file(folder,".npz")) as f:
                material=f["material"]
                for j in range(n):
                    get=lambda key:f[pattern+str(j)+"_"+key]
                    q=tuple(get(k) for k in ("centers","linear","quadratic","normal","radius","translation","anchor_xy"))
                    self.tail.append((q,get("world_co"),get("sim"),fun))
                    self.initial.full.append((material[get("shared_basis_material")],get("full_shared_coeff")))
                self.folder=folder
        if not self.tail:raise ValueError("no returned two-step physical layer")
    def at(self,t,z):
        stamp=Q(int(t),CLOCK)
        w=self.initial.at(stamp,z)
        for q,c,s,fn in self.tail:w=first.apply(w,stamp,q,c,s,fn)
        return w
    def target(self,z):return self.initial.target(z)
def initial_diameter_lower(model):
    """Carry the same genuine initial chord through every actual affine, registered and supported shape change."""
    from math import isqrt
    raw=json.loads(first.shared.one("all-123-genuine-middle-material-jets-and-15006-normal-chords-of-the-affine-torus.json").read_text())
    if raw["physical_parent"]!=48229319216:raise ValueError("incorrect certified G2 initial object")
    original=Q(raw["actual_initial_diameter_lower"]);D=original
    def exact(a):return np.vectorize(lambda x:Q.from_float(float(x)),otypes=[object])(a)
    def radius(val):
        n=10**12;k=isqrt((val.numerator*n*n)//val.denominator)
        return Q(k+int(k*k*val.denominator<val.numerator*n*n),n)
    def hull(C):
        best=Q(0)
        for j,row in enumerate(C):
            if j:best=max(best,max(np.sum((C[:j]-row)**2,axis=1)))
        return radius(best)
    def determinant(M):
        return sum(M[0,j]*(M[1,(j+1)%3]*M[2,(j+2)%3]-M[1,(j+2)%3]*M[2,(j+1)%3]) for j in range(3))
    eye=np.eye(3,dtype=int).astype(object)
    pre=np.full((135,3),Q(0),dtype=object);post=pre.copy();A=eye.copy()
    chosen=model.initial.parent
    layers=[(False,layer[0]) for layer in chosen.base.before]
    if chosen.base.after is not None:layers.append((True,chosen.base.after[0]))
    if chosen.co is not None:layers.append((True,chosen.co[0]))
    for registered,coeff in layers:
        y=exact(coeff);M=eye+y[135:]
        A=A@M;pre=pre@M;post=post@M
        if registered:post+=y[:135]
        else:pre+=y[:135]
    lo=Q(max(0,int(np.linalg.svd(np.asarray(A,float),compute_uv=False).min()*10**10)-1),10**10)
    C=A.T@A-lo*lo*eye
    if lo<=0 or min(C[0,0],C[0,0]*C[1,1]-C[1,0]**2,determinant(C))<=0:raise ArithmeticError("affine singular-value lower bound")
    diameters=[hull(Ci) for Ci in (pre,post)]
    D=lo*D-sum(diameters);first_d=D;steps=[]
    for q,amp,scale,_ in [*model.initial.layers,*model.tail]:
        mag,_=base.exact_sizes(q) if len(q)==5 else critical.sizes(q[:6])
        loss=sum(m*abs(Q.from_float(float(a))) for m,a in zip(mag[0],amp[0]))
        width=2*max(Q.from_float(float(v)) for v in q[4]);single=D>width
        factor=1+Q.from_float(float(scale[0]))
        if factor<=0:raise ArithmeticError("positive initial scale required")
        D=D*factor-loss*(1 if single else 2)
        steps.append(dict(single_support=single,displacement_upper=str(loss),result_lower=str(D)))
    return dict(G2_diameter_lower=str(original),combined_affine_minimum_singular_value_lower=str(lo),
                two_registered_control_hull_diameters=list(map(str,diameters)),after_affine_layers=str(first_d),
                actual_initial_diameter_lower=str(D),required_radius_lower=str(D/10),display=float(D/10),layers=steps)
def rank(w,h,r):
    T,G,n,II,k,d=base.shape(w);x=np.linalg.inv(np.linalg.cholesky(h[...,0,:,:]))
    log=np.log(np.linalg.eigvalsh(x@G@base.transpose(x)))
    return np.stack((r*abs(k).max(axis=-1),abs(log).max(axis=-1)),axis=-1)
def shortlist(table,t,z):
    active=[]
    for kind in range(2):
        view=table[:,:,kind];items=[]
        for ix in np.argsort(view.ravel())[::-1]:
            a,b=np.unravel_index(ix,view.shape)
            if all(abs(t[a]-old[0])>CLOCK*.04 or np.linalg.norm((z[b]-old[1]+.5)%1-.5)>.035 for old in items):
                items.append((int(t[a]),z[b].copy(),float(view[a,b]),kind))
                if len(items)>=7:break
        active.extend(items)
    return active
def search(model,active,r):
    history=[]
    for dt,du,dv in ((12,.0028,.0043),(6,.0014,.00215),(3,.0007,.001075),(1,.00035,.0005375)):
        candidates={};lookup={}
        for j,(t,z,old,kind) in enumerate(active):
            for stamp in sorted({max(0,min(CLOCK,t+x)) for x in (-dt,0,dt)}):
                for a,b in ((0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
                    uv=(z+[a*du,b*dv])%1
                    if a==b==0:uv=z
                    key=tuple(uv);candidates.setdefault(stamp,{})[key]=uv
                    lookup.setdefault((stamp,key),[]).append(j)
        unique={key:uv for row in candidates.values() for key,uv in row.items()};tags=list(unique);zh=np.asarray([unique[k] for k in tags])
        H=model.target(zh);mapping={k:i for i,k in enumerate(tags)};previous=list(active)
        observations=[]
        for stamp,row in sorted(candidates.items()):
            keys=list(row);loc=np.array([mapping[key] for key in keys]);w=model.at(stamp,zh[loc]);val=rank(w,H[loc],r)
            observations.extend((stamp,*key,*performance) for key,performance in zip(keys,val))
            for k,key in enumerate(keys):
                for j in lookup[(stamp,key)]:
                    old=active[j];kind=old[3];price=float(val[k,kind])
                    if price>old[2]:active[j]=(stamp,zh[loc[k]].copy(),price,kind)
        history.append(dict(step=[dt,du,dv],unique_materials=len(tags),true_new_evaluations=sum(map(len,candidates.values())),
               maxima=[max(a[2] for a in active if a[3]==k) for k in (0,1)]))
        np.savez_compressed(OUT+"-search-pass-"+str(len(history))+".npz",phase_uv_focal_log=np.asarray(observations))
        Path(OUT+"-search-progress.json").write_text(json.dumps(dict(history=history,contacts=[[a[0],a[1].tolist(),a[2],a[3]] for a in active])))
        print("TRUE OFF-LATTICE CONTACT REFINEMENT",history[-1],flush=True)
    return history
def main():
    model=World()
    with np.load(base.file(model.folder,".npz")) as f:
        oldz=f["material"];oldt=np.rint(f["phases"]*CLOCK).astype(int);oldw=f["final_six"];oldh=f["final_common_two"]
    ep=model.records[-1]["endpoint_certificate"];r=float(Q(ep["D0_upper"])/10)
    lower=initial_diameter_lower(model)
    print("RIGOROUS LOWER DIAMETER AT THE TRUE RETURNED TORUS",lower["display"]*10,flush=True)
    selected=[0,1,2714,2328,2981,350]
    hx=model.target(oldz[selected]);defh=float(np.max(abs(hx-oldh[selected])/(1+abs(oldh[selected]))))
    defects=[]
    for i in (0,37,181,len(oldt)-1):
        w=model.at(oldt[i],oldz[selected]);defects.append(float(np.max(abs(w-oldw[i,selected])/(1+abs(oldw[i,selected])))))
    if max([defh,*defects])>3e-7:raise ArithmeticError(("nonmatching actual parent layers",defh,defects))
    prices=rank(oldw,oldh,r);sites=shortlist(prices,oldt,oldz)
    parent_peaks=[float(prices[:,:,j].max()) for j in (0,1)]
    history=search(model,sites,r)
    oldpos={tuple(v):i for i,v in enumerate(oldz)}
    newz=list(dict.fromkeys(tuple(a[1]) for a in sites if tuple(a[1]) not in oldpos))
    z=np.row_stack((oldz,np.array(newz).reshape(-1,2)));h=model.target(z)
    stamps=np.unique(np.r_[oldt,[v[0] for v in sites]]);oldtime={int(v):i for i,v in enumerate(oldt)}
    tempfile=Path(OUT+"-partial-six.npy")
    W=np.lib.format.open_memmap(tempfile,mode="w+",shape=(len(stamps),len(z),6,3),dtype=float);rows=[]
    np.savez_compressed(OUT+"-registry.npz",material=z,phase_ticks=stamps,final_common_two=h)
    for it,stamp in enumerate(stamps):
        if stamp in oldtime:
            W[it,:len(oldz)]=oldw[oldtime[stamp]]
            if newz:W[it,len(oldz):]=model.at(stamp,z[len(oldz):])
        else:W[it]=model.at(stamp,z)
        val=rank(W[it],h,r)
        T= W[it,:,1:3];n=base.unit(np.cross(T[:,0],T[:,1]))
        ordinary,opposite=critical.critical_pairs(W[it],T,n,r)
        rows.append([float(val[:,k].max()) for k in (0,1)]+[ordinary[0][0],opposite[0][0]])
        if it%12==0 or it==len(stamps)-1:
            W.flush();Path(OUT+"-recovery-progress.json").write_text(json.dumps(dict(completed_rows=len(rows),rows=rows)))
    maximum=np.max(rows,axis=0).tolist()
    result=dict(complete=True,field_layer_counts=model.sizes,parent_folder=model.folder,original_phases=len(oldt),original_materials=len(oldz),
       phases=len(stamps),materials=len(z),new_time_count=len(stamps)-len(oldt),new_material_count=len(newz),
       inherited_endpoint=ep,working_radius=r,source_six_check=defects,source_metric_check=defh,
       true_initial_diameter_lower=lower,parent_focal_log=parent_peaks,adaptive_history=history,complete_measured_focal_log_ordinary_opposite=maximum,
       contacts=[dict(phase_tick=v[0],material=v[1].tolist(),value=v[2],kind=("focal","log")[v[3]]) for v in sites])
    Path(OUT+".json").write_text(json.dumps(result,indent=2))
    trace_files=sorted(Path(".").glob(OUT+"-search-pass-*.npz"));trace={}
    for j,fname in enumerate(trace_files):
        with np.load(fname) as rec:trace["search_evaluations_"+str(j+1)]=rec["phase_uv_focal_log"]
    np.savez_compressed(OUT+".npz",final_six=W,final_common_two=h,material=z,phases=stamps/CLOCK,phase_ticks=stamps,**trace)
    for fname in trace_files:fname.unlink()
    for suffix in ("-search-progress.json","-recovery-progress.json"):Path(OUT+suffix).unlink()
    del W
    tempfile.unlink();Path(OUT+"-registry.npz").unlink()
    print("COMPLETE REAL ADAPTIVE TORUS FIELD",json.dumps({k:v for k,v in result.items() if k not in ("inherited_endpoint","contacts","true_initial_diameter_lower")}),flush=True)
if __name__=="__main__":
    main()
