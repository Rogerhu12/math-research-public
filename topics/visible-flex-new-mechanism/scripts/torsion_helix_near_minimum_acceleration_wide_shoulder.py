"""Read a new width-0.11 near-minimum-acceleration C-infinity shoulder on the genuine entropy torus."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import time

import numpy as np
from numpy.polynomial.legendre import leggauss

import torsion_helix_entropic_graft_shoulders as sh
from torsion_helix_actual_rim_killing_jet import fixed_rim_bounds
from torsion_helix_actual_free_leaf_shoulders import material_read,chord_radius

SHA={
    "local":"036b25bb2157eba739bedc2d528cc5170d68a43de247a645a550f6e0838537ff",
    "graft":"8adf343032fc4a71349952752478d94bcb91944b8d55abb6cadeb169d57a55c8",
    "cloud":"2d41d7d918d4fde56076d3cf0e2777ba607b1da60c10bd403883f9b371706732",
    "regular":"4807f06b0eaa938c264ebba95f75776b66cfd30c7a47562384fa3c04ff93abce",
    "finite":"b1da22b8cc8747063059ee777dc1387c3908cb785eaa23c1fdc400abe695556f",
    "wide":"517004079aee15755037173ae70ce08dd0bf201e58ca57f0bf62c594d27c6c0e",
    "jets":"cdea0fe47186d9d5fdd300f9d9f97f7f91cfa201b8d8da36f501cfb72dc46d52"}
I,W,Z=Q(3,200),Q(11,100),Q(9,200)
EPS=Q(1,50)
PHASE=Q(2351055684150053,2251799813685248)


def exact(row,name):
    return Q(row[name]["exact"])


def width_certificate(local,graft,wide):
    old,=[row for row in local["rows"] if Q(row["width"])==I]
    base,=[row for row in graft["exact_true_ribbon_replacement"] if Q(row["shoulder_width"])==Q(3,50)]
    soft=graft["whole_entropic_analytic_skin"];R=Q(local["K_upper"]);z0=Q(old["zcap"]);d=W-I
    E=exact(old,"all_label_abs_S")+Q(soft["softening_value_error_upper"])+exact(old,"all_label_grad_deviation")*d+d*d
    m=exact(old,"uniform_vertical_increase")-exact(soft,"gradient_change_upper")-2*sh.upper_sqrt(d*d+(Z-z0)**2)
    far=exact(old,"nonlocal_curve_center_distance_lower");pool=sh.upper_sqrt(W*W+Z*Z)
    local_gap=1-R*R*Q(1,4)**2/6-R*pool;far_gap=far-2*pool;jac=1-R*Z
    if min(local_gap,far_gap,jac,m*Z-E)<=0 or not soft["entropic_analytic_closed_torus_proved"]:
        raise ArithmeticError("The global genuine normal domain or the one-sided column test did not pass")
    if wide["wider_existence"]["source"]!={k:SHA[k] for k in ("local","graft","cloud","regular","finite")}:
        raise ValueError("Mismatched genuine analytic/ribbon inputs")
    geom=base["diameter_sources"];D=Q(geom["center_pair_with_balls"]);extra=W-Q(3,50)
    pp=Q(geom["extrapolated_true_ribbon_diameter"])+2*extra+2*Z
    pc=Q(geom["true_ribbon_to_center_ball"])+extra+Z
    if max(pp,pc)>D or D!=Q(9651569049619,4398046511104):raise ArithmeticError("The open height domain exceeds the prior diameter")
    ru=base["true_ribbon_material_over_all_graft_diameters_lower"]
    if Q(ru["exact"])<=Q(3,10):raise ArithmeticError("The prescribed protected phase lost its diameter margin")
    return dict(width=str(W),zcap=str(Z),E=str(E),m=str(m),root_abs_bound=str(E/m),cutoff_plateau="43/1000",
         root_inside_plateau=E/m<Q(43,1000),one_sided_margin=str(m*Z-E),physical_tube_local=str(local_gap),
         physical_tube_far=str(far_gap),physical_tube_jacobian=str(jac),all_true_free_graph_D_upper=str(D),
         two_shoulder_bound=str(pp),shoulder_to_rest_bound=str(pc),true_material_lower_over_D=ru["exact"],
         true_protected_Dlower=wide["true_protected_Dlower"],new_static_closed_torus=True)


class RoundedStep:
    def __init__(self,n):
        self.z,self.weights=leggauss(n)
        self.e=float(EPS);self.a=1+2*self.e
        self.normal=float(self.weights@np.exp(-1/(1-self.z**2)))
    def one(self,t):
        if t<=0:return (1.,0.,0.)
        if t>=1:return (0.,0.,0.)
        x=self.a*t-self.e
        cuts=np.unique(np.clip(np.r_[-1.,1.,(x-np.array([0.,.5,1.]))/self.e],-1,1))
        area=np.zeros(3)
        for l,r in zip(cuts[:-1],cuts[1:],strict=True):
            z=(r+l)/2+(r-l)*self.z/2
            k=(r-l)/2*self.weights*np.exp(-1/(1-z*z))
            v=x-self.e*z
            first=(v>0)&(v<.5);second=(v>=.5)&(v<1)
            h=np.where(v>=1,1.,np.where(first,2*v*v,np.where(second,1-2*(1-v)**2,0.)))
            hp=np.where(first,4*v,np.where(second,4*(1-v),0.))
            hpp=4*first.astype(float)-4*second.astype(float)
            area+=np.array([k@h,k@hp,k@hpp])
        H,H1,H2=area/self.normal
        return 1-H,-self.a*H1,-self.a*self.a*H2
    def many(self,vals):
        u,index=np.unique(vals,return_inverse=True)
        return np.array([self.one(x) for x in u])[index].T


class NewGraph(sh.Graft):
    def __init__(self,*args):
        super().__init__(*args);self.step=RoundedStep(96)
    def cutoff(self,u):
        t=(abs(u)-self.i)/(self.w-self.i)
        c,one,two=self.step.many(t)
        return c,one*np.sign(u)/(self.w-self.i),two/(self.w-self.i)**2


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in [*SHA,"output"]:ap.add_argument("--"+key,required=True,type=Path)
    a=ap.parse_args();out=a.output;out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    for k,v in SHA.items():
        if sh.sha(getattr(a,k))!=v:raise ValueError("Unexpected archive for "+k)
    local,graft,wide=[json.loads(p.read_bytes()) for p in (a.local,a.graft,a.wide)]
    identity=width_certificate(local,graft,wide)
    if not identity["root_inside_plateau"]:raise ArithmeticError("The true physical root escaped the constant normal cutoff")
    if graft["new_weight_regular_geometry"]["state_sha256"]!=SHA["regular"]:raise ValueError("Wrong corrected weights")
    with np.load(a.finite,allow_pickle=False) as z:sites=z["centers"]
    with np.load(a.regular,allow_pickle=False) as z:
        if str(z["finite_parent_sha256"])!=SHA["finite"]:raise ValueError("The analytic sites have a different finite parent")
        weights=z["squared_radii"]
    fr=sh.Frames(a.cloud);soft=sh.Soft(sites,weights,float(Q(graft["whole_entropic_analytic_skin"]["tau"])))
    obj=NewGraph(fr,soft,float(I),float(W),0.)
    eps=float(EPS)
    left=eps/(1+2*eps)
    rel=np.unique(np.r_[(np.arange(17)+.5)/17,left,2*left,.5-left,.5+left,1-2*left,1-left,1.])
    ref=RoundedStep(48).many(rel);fine=obj.step.many(rel)
    diff=np.max(abs(ref-fine),axis=1)
    if max(diff)>2e-7:raise ArithmeticError("Two independent cutoff quadratures disagree")
    res=dict(source_sha256=sh.sha(Path(__file__)),input_addresses=SHA,certified_closed_height_domain=identity,
             smooth_cutoff_second_sup_upper=str(4*(1+2*EPS)**2),smooth_cutoff_first_sup_upper=str(2*(1+2*EPS)),
             cutoff_48_96_differences=diff.tolist(),physical_outer_only=True,status="entered")
    def save():
        res["science_ns"]=time.perf_counter_ns()-start
        p=out/"return.tmp";p.write_text(json.dumps(res,allow_nan=False,separators=(",",":"))+"\n");p.replace(out/"return.json")
    save()
    try:
        with np.load(a.jets,allow_pickle=False) as z:
            old_s=z["s"];old_u=z["u"];mask=abs(old_u)<=float(I)+1e-12
            ss=np.unique(old_s);inner={k:z[k][mask] for k in z.files}
        if len(ss)!=72 or len(inner["u"])!=7*len(ss):raise ValueError("Expected the exact original protected seven rows")
        us=(float(I)+(float(W)-float(I))*rel);us[-1]=float(W);uu=np.r_[-us[::-1],us]
        s,u=[x.ravel() for x in np.meshgrid(ss,uu,indexing="ij")]
        new=obj.shape(s,u)
        if set(inner)!=set(new):raise ValueError("Native physical position-jet keys differ")
        raw={k:np.concatenate([inner[k],new[k]]) for k in inner}
        order=np.lexsort((raw["u"],raw["s"]))
        data={k:v[order] for k,v in raw.items()}
        shape_path=out/"width_011_near_minimum_acceleration.npz"
        np.savez_compressed(shape_path,**data)
        us=np.unique(data["u"]);Dlo=Q(identity["true_protected_Dlower"]);D=Q(identity["all_true_free_graph_D_upper"])
        X={k:data[k].reshape(len(ss),len(us),3) for k in ("x","Xs","Xu","Xss","Xsu","Xuu")}
        leaf,normal=material_read(X,ss,us,fr.L,float(PHASE)/fr.L)
        j=int(np.argmax(data["kmax"]))
        res.update(status="completed one new wider flat-ended physical graph",preserved_old_protected_positions=len(inner["u"]),
            new_physical_count=len(s),state=dict(name=shape_path.name,sha256=sh.sha(shape_path),bytes=shape_path.stat().st_size),
            sampled_max_principal=float(data["kmax"][j]),curvature_label=[float(data["s"][j]),float(data["u"][j])],
            sampled_local_radius_over_true_Dlower=float(1/(float(Dlo)*data["kmax"][j])),
            sampled_local_radius_over_Dupper=float(1/(float(D)*data["kmax"][j])),
            max_abs_height=float(np.max(abs(data["z"]))),min_area=float(data["area"].min()),max_dual_residual=soft.maxres,
            max_dual_gap=soft.maxgap,zero_rms=float(np.sqrt(np.mean(data["fullzero"]**2))),
            fixed_seams=fixed_rim_bounds(data,float(I),float(W),Dlo),shoulder_ordered_chords=chord_radius(X["x"],normal),
            normalized_leaf_metric=leaf,scope="The true graph, protected registration and upper diameter are certified. "
            "Position jets, phase distortion and curvature of this new profile are floating readings on the stored material rings. "
            "No global post-graft reach or common metric is inferred.")
        save()
        brief={k:res[k] for k in ("state","sampled_max_principal","curvature_label","sampled_local_radius_over_true_Dlower",
            "sampled_local_radius_over_Dupper","max_abs_height","min_area","max_dual_residual","zero_rms","shoulder_ordered_chords")}
        brief["fixed_seam"]=res["fixed_seams"]["minimum_sample"]
        brief["leaf"]={k:v for k,v in leaf.items() if k!="individual_rulings"}
        print("WIDE_MINIMUM_ACCELERATION_RETURN "+json.dumps(brief),flush=True)
    except Exception as exc:
        res["status"]="partial";res["error"]=repr(exc);save();raise


if __name__=="__main__":
    main()
