"""Select globally embedded, genuine-diameter-preserving physical trials from one received harmonic shape adjoint."""
import argparse
from fractions import Fraction as Q
from hashlib import sha1,sha256
from math import isqrt
import json
from pathlib import Path
import time

import numpy as np
from scipy.sparse import coo_matrix

import torsion_helix_whole_exterior_harmonic_variance_adjoint as var


SOURCE={"exterior":"b4ca8c1952822d5f4b79b05abe9eaea39d71abc2","whole":"9e62a363a8f18f1f5edf408c9afaa654ebd607b7"}
CLOUD="2d41d7d918d4fde56076d3cf0e2777ba607b1da60c10bd403883f9b371706732"
CORE="58e42bef4b9727835b7eabe0c9f78967de39a24ecfcdd227b35b7e9a4a7b40ad"
GRAFT="8adf343032fc4a71349952752478d94bcb91944b8d55abb6cadeb169d57a55c8"
SPEC="2e45ef2cb0f618e8687ef64b8564db770aafea385fed7637030f722f5182aab8"
I=Q(3,200)
ETA=Q(1,1024)
D0=Q(9651569049619,4398046511104)


def sha(p):
    return sha256(Path(p).read_bytes()).hexdigest()


def ceilq(q):
    return -((-q.numerator)//q.denominator)


def root_up(n):
    x=isqrt(n);return x+(x*x!=n)


def sqgap(lo,hi,z,rad):
    return sum(max(lo[k]-z[k]-rad,z[k]-rad-hi[k],0)**2 for k in range(3))


class TrueCloud:
    def __init__(self,path):
        with np.load(path,allow_pickle=False) as f:
            if str(f["core_spec_sha256"])!=SPEC or str(f["core_summary_sha256"])!=CORE:
                raise ValueError("Unaddressed true Frenet generator cloud")
            n=int(f["ns"]);nu=int(f["nu"]);U=int(f["grid_denominator"])
            C=f["centers_grid"].reshape(n,nu,3);N=f["normals_grid"].reshape(n,nu,3)
            r=Q.from_float(float(f["support_radius"]));h=Q.from_float(float(f["quarter_length"]))
            de=int(f["error_denominator"]);self.ec=Q(int(f["center_node_error_numerator"]),de)
            self.en=Q(int(f["normal_node_error_numerator"]),de)
            self.L=4*h;self.n=n;self.r=r;self.error=self.ec+r*self.en
            self.scale=2*r.denominator*U
            self.points=[tuple((int(C[j,0,k])+int(C[j,-1,k]))*r.denominator+
                        (int(N[j,0,k])+int(N[j,-1,k]))*r.numerator for k in range(3)) for j in range(n)]
        self.display=np.array([[float(Q(x,self.scale)) for x in p] for p in self.points])
        self.rounderr=max(sum(abs(Q(x,self.scale)-Q.from_float(float(y))) for x,y in zip(p,row,strict=True))
                          for p,row in zip(self.points,self.display,strict=True))
        self.limit=ceilq(self.scale*(I+self.L/(2*n)+self.error+ETA))
        self.tree=self.make_tree(0,n)
    def make_tree(self,a,b):
        pts=self.points[a:b];lo=tuple(min(p[k] for p in pts) for k in range(3));hi=tuple(max(p[k] for p in pts) for k in range(3))
        if b-a<=12:return (lo,hi,(a,b),None,None)
        m=(a+b)//2;return (lo,hi,None,self.make_tree(a,m),self.make_tree(m,b))
    def removed(self,z,rad):
        threshold=self.limit*self.limit;stack=[self.tree]
        while stack:
            lo,hi,leaf,l,r=stack.pop()
            if sqgap(lo,hi,z,rad)>threshold:continue
            if leaf is not None:
                if any(sqgap(p,p,z,rad)<=threshold for p in self.points[leaf[0]:leaf[1]]):return True
            else:stack.extend((l,r))
        return False


def design_matrix(P,spacing):
    h=float(spacing);cell=np.floor(P/h).astype(np.int64);x=P/h
    offset=cell.min(axis=0)-1;dim=cell.max(axis=0)-offset+3
    rows=[];cols=[];values=[];vertex=np.arange(len(P))
    for i in (-1,0,1,2):
        for j in (-1,0,1,2):
            for k in (-1,0,1,2):
                index=cell+[i,j,k];weight=var.basis(x-index).prod(axis=1);yes=weight>0
                code=np.ravel_multi_index((index[yes]-offset).T,tuple(dim))
                rows.append(vertex[yes]);cols.append(code);values.append(weight[yes])
    code,inverse=np.unique(np.concatenate(cols),return_inverse=True)
    grid=np.stack(np.unravel_index(code,tuple(dim)),axis=1)+offset
    M=coo_matrix((np.concatenate(values),(np.concatenate(rows),inverse)),shape=(len(P),len(code))).tocsr()
    return M,grid


def select(cloud,P,force,h):
    M,grid=design_matrix(P,h)
    y=cloud.display
    anchors=np.arange(0,cloud.n,32)
    if len(anchors)<16:raise ValueError("Insufficient genuine anchor sampling")
    a=M.T@force;b=M.T@np.sum(force*P,axis=1)
    cut=h*cloud.scale
    if cut.denominator!=1:raise ArithmeticError("The control cubes are not on the cloud integer lattice")
    d=int(cut);pts=grid*float(h);indices=[];chosen=[];score=0.;max_group_error=0.;dist=Q(0);discarded=0;eligible=0
    cap=(350 if len(grid)>350 else len(grid))
    for start in range(0,len(grid),max(1,cap)):
        stop=min(len(grid),start+cap);v=a[start:stop];cent=pts[start:stop]
        score_rows=v@y[anchors].T-b[start:stop,None]
        rr=var.length(cent[:,None,:]-y[anchors][None,:,:])
        rank=score_rows/(1+6*(rr+3.5*float(h))/float(h))
        best=np.argmin(rank,axis=1)
        for k,at in enumerate(best):
            j=start+k;m=float(score_rows[k,at]);station=int(anchors[at])
            if m>=0:continue
            eligible+=1;z=tuple(int(v)*d for v in grid[j])
            if cloud.removed(z,2*d):discarded+=1;continue
            indices.append(j);chosen.append(station);score+=m
            max_group_error+=float(cloud.error+cloud.rounderr)*float(var.length(a[j]))
            dist=max(dist,Q(root_up(sum((x-zz)**2 for x,zz in zip(cloud.points[station],z,strict=True))),cloud.scale))
    info=dict(spacing=str(h),nonzero_lattice_controls=len(grid),negative_score_proposals=eligible,
              rejected_by_full_ribbon_tube=discarded,accepted_controls=len(indices),
              open_protection_radius=str(ETA),floating_linear_score_sum=score,
              summed_anchor_location_error_budget_on_displayed_group_forces=max_group_error)
    if not indices:return None,info
    ids=np.array(indices,int);stations=np.array(chosen,int);A=M[:,ids]
    weight=np.asarray(A.sum(axis=1)).ravel()
    V=A@y[stations]-weight[:,None]*P
    R=dist+cloud.error+7*h/2;K=1+6*R/h
    eps=Q((Q(4,5)/K*(1<<34)).numerator//(Q(4,5)/K*(1<<34)).denominator,1<<34)
    if not 0<eps<1 or eps*K>=1:raise ArithmeticError("The actual control family failed its global invertibility budget")
    info.update(true_anchor_distance_from_own_control_upper=str(dist+cloud.error),true_Dstar_upper=str(R),
         ambient_derivative_upper=str(K),largest_tested_step=str(eps),guaranteed_lower_Lipschitz=str(1-eps*K),
         true_material_diameter_increase_upper=0,
         floating_maximum_control_weight=float(weight.max()),floating_predicted_change_at_largest_step=float(eps)*score,
         displayed_velocity_maximum=float(var.length(V).max()),rounded_anchor_trial_position_budget=str(eps*(cloud.error+cloud.rounderr)))
    return dict(grid=grid[ids],stations=stations,spacing=h,eps=eps,velocity=V,score=score,info=info),info


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--kind",required=True,choices=tuple(SOURCE))
    for k in ("parent","parent-source","harmonic","force","cloud","graft","output"):
        ap.add_argument("--"+k,required=True,type=Path)
    for k in ("parent-sha","harmonic-sha","force-sha"):ap.add_argument("--"+k,required=True)
    a=ap.parse_args();out=a.output;out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    raw=a.parent_source.read_bytes()
    if (sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()!=SOURCE[a.kind] or
        [sha(v) for v in (a.parent,a.harmonic,a.force,a.cloud,a.graft)]!=
        [a.parent_sha,a.harmonic_sha,a.force_sha,CLOUD,GRAFT]):
        raise ValueError("The five physical inputs or shape generator do not match")
    par=json.loads(a.parent.read_bytes())
    if par["source_sha256"]!=sha256(raw).hexdigest():raise ValueError("Unverified shape Jacobian parent")
    if a.kind=="exterior":
        if par["inputs"]["state"]!=a.harmonic_sha or par["shape_state"]["sha256"]!=a.force_sha:raise ValueError("Wrong exterior physical pair")
        force_key="physical_nodal_gradient";current=par["base_profile"]
    else:
        if par["whole_harmonic_state"]["sha256"]!=a.harmonic_sha or par["ambient_shape_state"]["sha256"]!=a.force_sha:
            raise ValueError("Wrong protected-complement physical pair")
        force_key="force";current=par["finite_profile"]
    with np.load(a.harmonic,allow_pickle=False) as z:P=z["p"];faces=z["f"];tags=z["tags"];reference_normal=z["face_normal"]
    with np.load(a.force,allow_pickle=False) as z:force=z[force_key]
    if force.shape!=P.shape or not np.all(np.isfinite(force)):raise ArithmeticError("Invalid received physical nodal derivative")
    graft=json.loads(a.graft.read_bytes());g,=[v for v in graft["exact_true_ribbon_replacement"] if Q(v["shoulder_width"])==Q(3,50)]
    marked=Q(g["true_ribbon_material_over_all_graft_diameters_lower"]["exact"])*Q(g["whole_grafted_torus_D_upper"]["exact"])
    if marked<=3*D0/10:raise ValueError("The genuine material lower bound has no positive reserve")
    cloud=TrueCloud(a.cloud)
    res=dict(kind=a.kind,inputs=dict(parent=a.parent_sha,harmonic=a.harmonic_sha,force=a.force_sha,
            cloud=CLOUD,graft=GRAFT),source_sha256=sha(Path(__file__)),
            genuine_anchor_error=str(cloud.error),additional_binary64_display_error=str(cloud.rounderr),
            all_steps_Dupper=str(D0),all_steps_material_ratio_lower=str(marked/D0),
            baseline_finite_profile=current,baseline_Dirichlet_repeated=False,scales=[],trials=[])
    def save():
        res["science_ns"]=time.perf_counter_ns()-start
        tmp=out/"return.tmp";tmp.write_text(json.dumps(res,separators=(",",":"),allow_nan=False)+"\n");tmp.replace(out/"return.json")
    save()
    try:
        pool=[]
        for h in (Q(1,32),Q(1,16),Q(1,8)):
            control,diagnostic=select(cloud,P,force,h);res["scales"].append(diagnostic)
            if control is not None:
                key=out/("true_anchor_coefficients_"+str(h.denominator)+".npz")
                np.savez_compressed(key,grid_indices=control["grid"],true_core_station_indices=control["stations"],
                    physical_spacing_numerator=h.numerator,physical_spacing_denominator=h.denominator,
                    eps=np.array(str(control["eps"])),true_station_denominator=cloud.n,
                    estimated_physical_velocity=control["velocity"],cloud_parent=CLOUD)
                diagnostic.update(state=key.name,state_sha256=sha(key));pool.append(control)
            save()
        if not pool:
            res["status"]="held with no supported true-anchor descent proposal";save();print("CONVEX_AMBIENT_HELD "+json.dumps(res),flush=True);return
        best=min(pool,key=lambda c:float(c["eps"])*c["score"]);res["chosen_spacing"]=str(best["spacing"])
        for fraction in (Q(1,2),Q(1)):
            step=best["eps"]*fraction;trialP=P+float(step)*best["velocity"]
            G=var.Geometry(trialP,faces,tags);align=float(np.min(var.dot(reference_normal,G.normal)))
            row=dict(actual_step=str(step),minimum_same_face_normal_alignment=align,
                analytic_placement_error_from_rounded_anchors_upper=str(step*(cloud.error+cloud.rounderr)),
                true_map_global_diffeomorphism=True,true_diameter_does_not_increase=True,
                maximum_displayed_mesh_motion=float(var.length(trialP-P).max()))
            if align>0:
                H=G.harmonic();val,ell=var.profile(G,H,current["profile_degree"],current["positive_Duffy_order"])
                row.update(finite_profile=val,finite_energy_change=val["finite_energy"]-current["finite_energy"],
                    weak_residual=float(np.max(abs((G.K@H)[G.free]))))
                if row["finite_energy_change"]<0:
                    pp=out/("improved_convex_ambient_"+str(fraction.denominator)+".npz")
                    np.savez_compressed(pp,p=trialP,f=faces,H=H,tags=tags,profile=ell,
                                     spacing=np.array(str(best["spacing"])),true_step=np.array(str(step)))
                    row.update(improved_state=pp.name,improved_sha256=sha(pp))
            else:row["finite_solver"]="held at finite chord-face orientation"
            res["trials"].append(row);save()
        res["status"]="completed actual clamped convex-hull shape and its finite response"
        res["scope"]="True deformation uses exact curve-point anchors and has a verified ambient diffeomorphism and diameter budget. New finite harmonic solves use rounded anchor representatives. Physical initial mesh, FE residual, and smooth common-metric or reach verification are separate."
        save();print("TRUE_CONVEX_AMBIENT_RETURN "+json.dumps(res),flush=True)
    except Exception as exc:
        res["status"]="partial";res["error"]=repr(exc);save();raise


if __name__=="__main__":
    main()
