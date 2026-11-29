"""Fit independent smooth radial metric factors to a literal saved bridge.

The new target multiplies the previous positive E and G by two compact C2
quintic splines. Solve a sampled Chebyshev problem over the actual full
two-by-two first form and test it on independent angular/radial nodes.
The saved former target and its history keep their original identities.
"""
import argparse
import importlib.util
import json
import os
from pathlib import Path

for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[name]="1"
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,block_diag,hstack,vstack
HERE=Path(__file__).resolve().parent


def module(path):
    sp=importlib.util.spec_from_file_location(path.stem,path)
    obj=importlib.util.module_from_spec(sp);sp.loader.exec_module(obj)
    return obj


class Factors:
    def __init__(self,L,guard,spans):
        self.left,self.right=guard/L,1-guard/L
        grid=np.linspace(self.left,self.right,spans+1)
        knots=np.r_[[self.left]*5,grid,[self.right]*5]
        n=len(knots)-6
        self.inner=n-6
        self.spline=BSpline(knots,np.eye(n)[:,3:-3],5,extrapolate=False)
        self.L=L

    def at(self,t,order=0):
        t=np.asarray(t)
        b=np.zeros((len(t),self.inner))
        use=(t>=self.left)&(t<=self.right)
        if np.any(use):b[use]=self.spline(t[use],nu=order)/self.L**order
        return b

    def factors(self,t,c):
        val=1+self.at(t)@np.asarray(c).reshape(2,-1).T
        if np.min(val)<.979:raise ArithmeticError("The new radial metric is not positive")
        return val

    def derivative_bounds(self):
        # Each B-spline derivative is a convex combination of its controls.
        return [self.spline.derivative(o).c/self.L**o for o in (1,2)]


def forms(base,ports,d,t,u,frozen,sp,x):
    values=[]
    for j in range(0,len(t),24):
        q=t[j:j+24]
        field=base.design.Field(ports,d,q,u,*sp)
        V,U=[v.reshape(field.shape+(3,)) for v in field.jets(x,((1,0),(0,1)))]
        g=base.metric.target(base.design,ports,d,q,*frozen)
        values.append(np.stack(((V*V).sum(2)/g[:,0,None],
          (V*U).sum(2)/np.sqrt(g[:,0]*g[:,1])[:,None],(U*U).sum(2)/g[:,1,None]),axis=-1))
        ports.left_fields.clear();ports._full_lift.clear()
    return np.concatenate(values)


def rayleigh(A,phi):
    E,F,G=A.transpose(2,0,1)
    cs,sn=np.cos(phi),np.sin(phi)
    top=[];low=[]
    for c,s in zip(cs,sn):
        eig=c*c*E+2*c*s*F+s*s*G
        top.append(eig.max(axis=1)-1)
        low.append(1-eig.min(axis=1))
    return np.asarray(top).T,np.asarray(low).T


def global_error(A,factors,t,u):
    E=A[:,:,0]/factors[:,0,None]-1
    F=A[:,:,1]/np.sqrt(factors[:,0]*factors[:,1])[:,None]
    G=A[:,:,2]/factors[:,1,None]-1
    d=np.hypot((E-G)/2,F);m=(E+G)/2
    peak=np.maximum(abs(m-d),abs(m+d))
    i,j=np.unravel_index(np.argmax(peak),peak.shape)
    return dict(peak=float(peak[i,j]),t=float(t[i]),u=float(u[j]),
        eigen=[float(m[i,j]-d[i,j]),float(m[i,j]+d[i,j])])


def length_constraints(base,ports,d,frozen,basis,source,packet,old):
    """Affine lower estimates for the new trial lengths at observed seam pairs."""
    rec=json.loads(source.read_text())
    if rec["target_sha"]!=old or rec["packet_sha"]!=base.arc.hashfile(packet) or "integral_mesh" not in rec:
        raise ValueError("Use the actual oblique path receipt with its saved material speeds")
    mesh=np.asarray(rec["integral_mesh"]);h=np.diff(mesh);m=(mesh[:-1]+mesh[1:])/2;L=d[3]
    if mesh[0]!=0 or mesh[-1]!=1 or not np.all(h>0):raise ValueError("Different trial path partition")
    oblique=module(HERE/"3f95_short_r349_oblique_chords.py")
    raw=lambda t:oblique.target(base.metric,base.design,ports,d,t,*frozen)
    gm=raw(m);E,G=gm.T
    gx,gw=np.polynomial.legendre.leggauss(8)
    pts=m[:,None]+h[:,None]*gx/2
    gt=raw(pts.ravel()).reshape(len(h),8,2)
    B=basis.at(pts.ravel()).reshape(len(h),8,-1)
    weights=L*h[:,None]*gw/2
    amplitude=.02
    at0=(np.sqrt(1+amplitude)+np.sqrt(1-amplitude))/2
    slope=(np.sqrt(1+amplitude)-np.sqrt(1-amplitude))/(2*amplitude)
    coeff=[];required=[];base_lengths=[]
    for row in rec["rows"]:
        p=float(row["path_parameter"])
        if row["family"]=="piecewise_Clairaut":
            s=p*np.sqrt(E/G)/np.sqrt(G-p*p)
        elif row["family"]=="normalized_warped_linear":
            q=np.sqrt(E)/G;s=p*q/(L*float(h@q))
        else:raise ValueError("Unrecognized material trial path")
        A=gt[:,:,0];C=gt[:,:,1]*s[:,None]**2
        speed=np.sqrt(A+C);length=float((weights*speed).sum())
        if abs(length-row["target_path"])>2e-11:
            raise ArithmeticError("Actual original oblique trial length was not reproduced")
        # For |y|<=.02, sqrt(1+y) >= at0 + slope*y. Apply to both factors
        # pointwise on the path with y=(A*c_E+C*c_G)/(A+C).
        weighted=(weights*slope/speed)[:,:,None]*B
        coeff.append(np.r_[(weighted*A[:,:,None]).sum(axis=(0,1)),(weighted*C[:,:,None]).sum(axis=(0,1))])
        need=max(row[k]["spatial_lower"] for k in ("chord","reach","exact_meridian") if k in row)
        required.append(need-at0*length)
        base_lengths.append(length)
    return np.asarray(coeff),np.asarray(required),dict(count=len(coeff),source=base.arc.hashfile(source),
        largest_original_deficit=float(np.max(np.asarray(required)-(1-at0)*np.asarray(base_lengths))),
        scope="Observed two-port reach and exact meridian direction inequalities, using eight-point quadrature.")


def fit(basis,t,A,phi,lengths=None):
    upper,lower=rayleigh(A,phi)
    B=basis.at(t)
    cs,sn=np.cos(phi),np.sin(phi)
    L=csr_matrix((B[:,None,:]*(cs*cs)[None,:,None]).reshape(-1,B.shape[1]))
    R=csr_matrix((B[:,None,:]*(sn*sn)[None,:,None]).reshape(-1,B.shape[1]))
    X=hstack((L,R),format="csr")
    op=vstack((-X,X),format="csr")
    M=hstack((op,-np.ones((op.shape[0],1))),format="csr")
    rhs=np.r_[-upper.ravel(),-lower.ravel()]
    for a,bound in zip(basis.derivative_bounds(),(.25,6.)):
        block=block_diag((csr_matrix(a),csr_matrix(a)),format="csr")
        both=vstack((block,-block),format="csr")
        M=vstack((M,hstack((both,csr_matrix((both.shape[0],1))),format="csr")),format="csr")
        rhs=np.r_[rhs,np.full(both.shape[0],bound)]
    if lengths is not None:
        C,needed,_=lengths
        M=vstack((M,hstack((-csr_matrix(C),csr_matrix((len(needed),1))),format="csr")),format="csr")
        rhs=np.r_[rhs,-needed]
    n=2*B.shape[1]
    result=linprog(np.r_[np.zeros(n),1.],A_ub=M,b_ub=rhs,
        bounds=[(-.02,.02)]*n+[(0.,None)],method="highs",
        options=dict(dual_feasibility_tolerance=2e-9,primal_feasibility_tolerance=2e-9))
    if not result.success:raise ArithmeticError(result.message)
    return result.x[:-1].reshape(2,-1),float(result.x[-1])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("baseline-scripts","from-work","data","manifest","out"):
        p.add_argument("--"+arg,type=Path,required=True)
    p.add_argument("--name",default="fixed-target.npz")
    p.add_argument("--level-dir",type=Path)
    p.add_argument("--chords",type=Path,help="Enforce the measured cross-angle reach lengths in the new metric design")
    p.add_argument("--spans",type=int,default=18)
    p.add_argument("--directions",type=int,default=48)
    p.add_argument("--peak-steps",type=int,default=0)
    p.add_argument("--nested-steps",type=int,default=0)
    p.add_argument("--nested-peak-steps",type=int,default=0)
    p.add_argument("--top",type=int,default=3)
    p.add_argument("--early",type=Path);p.add_argument("--cap-box",type=Path)
    replay=module(HERE/"3f95_short_arc_frozen_ports.py")
    replay.arguments(p)
    o=p.parse_args()
    if not 4<=o.spans<=72 or not 12<=o.directions<=180:raise ValueError("Invalid fitting grid")
    if min(o.peak_steps,o.nested_steps,o.nested_peak_steps)<0 or o.top<1:raise ValueError("Invalid actual solve counts")
    if (o.peak_steps or o.nested_steps) and (o.early is None or o.cap_box is None):
        raise ValueError("Actual geometry-constrained continuation needs its full receiving-cap budget")
    base=module(o.baseline_scripts/"3f95_short_arc_gentle_r349.py")
    prev=module(HERE/"3f95_short_arc_gentle_fixed_continue.py")
    design,arc,proj=base.design,base.arc,base.proj
    hits=list(o.from_work.rglob(o.name))
    if len(hits)!=1:raise ValueError("A unique actual previously frozen metric packet is required")
    packet=hits[0]
    with np.load(packet,allow_pickle=False) as z:
        d=tuple(map(float,z["physical"]));phi=int(z["rotation"]);donor=str(z["donor"]);old=str(z["target_sha"])
        frozen=(tuple(map(int,z["space"])),z["x"].copy());tc=z["t"].copy();g=z["g"].copy()
        incoming=float(z["incoming"]) if "incoming" in z else None
    ports=replay.actual(base,o.manifest,o.data,packet,phi,donor,o)
    if not np.array_equal(g,base.metric.target(design,ports,d,tc,*frozen)):
        raise ValueError("Different physical frozen metric")
    sp=(96,30)
    folder=o.level_dir
    if folder is None:
        folders=[packet.parent/x for x in ("frozen-96","fixed-96") if (packet.parent/x/"steps.jsonl").is_file()]
        if len(folders)!=1:raise ValueError("Specify the actual 96 field directory")
        folder=folders[0]
    field,row=prev.selected_field(folder,sp,old)
    if arc.hashfile(field)!=row["field_sha"] or row["common_target_sha"]!=design.arrsha(g):
        raise ValueError("Different 96-level accepted field")
    with np.load(field,allow_pickle=False) as z:
        x=z["x"].copy()
        if str(z["target_sha"])!=old or not np.array_equal(z["physical"],d) or design.arrsha(x)!=row["coefficient_sha"]:
            raise ValueError("The true physical source field differs")
    proj.D=d
    q=base.metric.WIDTH/d[3]
    knots=np.arange(sp[0]+1)/sp[0]
    t=np.unique(np.r_[tc,(np.arange(191)+.47)/191])
    u=np.unique(np.r_[0.,np.pi/3,(np.arange(193)+.28)*np.pi/(3*193),ports.u0,ports.u0+ports.w])
    ti=np.unique(np.r_[0.,1.,(np.arange(347)+.38)/347,knots,np.clip(knots-.000012,0,1),
                np.clip(knots+.000012,0,1),.5*q,q,1-q,1-.5*q])
    ui=np.unique(np.r_[0.,np.pi/3,(np.arange(239)+.59)*np.pi/(3*239),ports.u0,ports.u0+ports.w/2,ports.u0+ports.w])
    A=forms(base,ports,d,t,u,frozen,sp,x);ind=forms(base,ports,d,ti,ui,frozen,sp,x)
    basis=Factors(d[3],base.metric.WIDTH,o.spans)
    directions=np.arange(o.directions)*np.pi/o.directions
    lengths=length_constraints(base,ports,d,frozen,basis,o.chords,packet,old) if o.chords else None
    c,slack=fit(basis,t,A,directions,lengths)
    obs=[]
    for factor in (1.,.75,.5,.25,0.):
        h=c*factor
        gap=None if lengths is None else float(np.min(lengths[0]@h.ravel()-lengths[1]))
        obs.append(dict(fraction=factor,trial_length_margin=gap,fit=global_error(A,basis.factors(t,h),t,u),
                   independent=global_error(ind,basis.factors(ti,h),ti,ui)))
    eligible=[v for v in obs if v["trial_length_margin"] is None or v["trial_length_margin"]>=-3e-9]
    if not eligible:raise ArithmeticError("No actual candidate satisfied the observed necessary length limits")
    best=min(eligible,key=lambda r:max(r["fit"]["peak"],r["independent"]["peak"]))
    controls=c*best["fraction"]
    tid=proj.identity(dict(previous=old,physical=d,rotation=phi,donor=donor,incoming=incoming,
        previous_packet=arc.hashfile(packet),fit_field=arc.hashfile(field),source=arc.hashfile(Path(__file__)),
        spans=o.spans,support=base.metric.WIDTH,controls=design.arrsha(controls)))
    changed=bool(np.any(controls))
    if not changed:tid=old
    o.out.mkdir(parents=True,exist_ok=False)
    new_g=g*basis.factors(tc,controls)
    saved=design.save_field(o.out,"radial-minimax-metric",controls=controls,spans=o.spans,width=base.metric.WIDTH,
        old_packet=arc.hashfile(packet),old_target=old,field_sha=arc.hashfile(field),space=sp,
        physical=d,rotation=phi,donor=donor,target_sha=tid,t=tc,g=new_g)
    report=dict(schema="two-independent-compact-C2-radial-minimax-factors-v1",source=arc.hashfile(Path(__file__)),
        old_target=old,new_target=tid,distinct_metric=changed,old_packet=arc.hashfile(packet),new_packet=saved["sha"],field=arc.hashfile(field),
        coefficients=design.arrsha(x),factor_sha=design.arrsha(controls),radius_spans=o.spans,controls_each=basis.inner,
        rayleigh_directions=o.directions,additive_lp_optimum=slack,physical=d,incoming=incoming,
        beta=best["fraction"],path_constraints=None if lengths is None else lengths[2],observations=obs,old_common=design.arrsha(g),new_common=design.arrsha(new_g),
        exact_shape="Both factors equal one on complete physical endpoint collars. Interior amplitude at most .02.",
        scope="New target design for the same true 96-resolution shape. Spectral observations are sampled.")
    with (o.out/"receipt.json").open("x") as fd:json.dump(report,fd);fd.write("\n")
    print(json.dumps(report),flush=True)
    if not changed or not (o.peak_steps or o.nested_steps):return
    common_module=module(HERE/"3f95_short_r349_common_receiver.py")
    box,cap=common_module.cap_budget(o.cap_box,o.early)
    if (not box["cut_by_restriction"][0]<=d[0]<=box["cut_by_restriction"][1]
        or not box["lambda"][0]<=d[1]<=box["lambda"][1] or not box["height"][0]<=d[2]<=box["height"][1]):
        raise ValueError("Original cap placement does not lie inside the supplied true cap box")
    cap=dict(cap,L=d[3])
    common=(tc,proj.common_grid(ports)[1])
    design.target_frozen=lambda port,dd,ts,ff,xx: base.metric.target(design,port,dd,ts,ff,xx)*basis.factors(ts,controls)
    proj.metric_id=lambda port,ff,xx,mode:tid
    if not np.array_equal(new_g,design.target_frozen(ports,d,tc,*frozen)):raise ValueError("New target identity mismatch")
    stage=proj.Stage(ports,cap,sp,o.out/"fixed-96",common,frozen)
    old_obs=proj.compact(design.observe(stage.common,x,stage.fixed[1],cap))
    proj.emit("radial_metric_true_start",target=tid,field_sha=arc.hashfile(field),true_old_shape_new_g=old_obs)
    if o.peak_steps:
        mm=module(HERE/"3f95_short_arc_frozen_spectral.py")
        x,row=mm.refine(proj,stage,x,o.peak_steps,o.top)
        if row["target_sha"]!=tid or row["common_target_sha"]!=design.arrsha(new_g):
            raise ArithmeticError("The two radial metric factors changed")
        proj.emit("radial_metric_96",target=tid,selected=row,original_seams=proj.seam(ports,sp,x,common[1]))
    if o.nested_steps:
        nested=module(HERE/"3f95_short_arc_nested_level.py")
        item=nested.continue_level(proj,ports,cap,sp,x,common,frozen,o.out/"fixed-192",
                                   o.nested_steps,o.nested_peak_steps,o.top)
        if item is None:
            proj.emit("radial_metric_192_without_improvement",target=tid)
        else:
            y,row=item
            if row["target_sha"]!=tid or row["common_target_sha"]!=design.arrsha(new_g):
                raise ArithmeticError("The new target changed during exact radial nesting")
            proj.emit("radial_metric_192",target=tid,selected=row,
                 original_seams=proj.seam(ports,(192,42),y,common[1]))


if __name__=="__main__":
    main()
