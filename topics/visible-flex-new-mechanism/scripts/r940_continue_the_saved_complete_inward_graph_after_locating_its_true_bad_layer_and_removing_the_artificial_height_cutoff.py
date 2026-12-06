"""Read the retained actual bad layers, remove one artificial height cutoff,
and continue the same accepted inward-core graph on its true segmented collar.
No old fit is restarted and no stored field is silently accepted as a tube proof.
"""
import argparse,hashlib,io,json,os,time,urllib.request,urllib.error,zipfile
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
import r940_build_the_complete_inward_core_as_a_true_graph_and_round_its_actual_saddle_rim_before_fitting_the_whole_ball_conditions as base

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):return None
def get_artifact(c,out):
    api="https://api.github.com/repos/Rogerhu12/math-research-public/actions/artifacts/"+str(c["parent_artifact"])+"/zip"
    token=os.environ["GH_TOKEN"]
    request=urllib.request.Request(api,headers={"Authorization":"Bearer "+token,"Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28"})
    op=urllib.request.build_opener(NoRedirect)
    for attempt in range(7):
        try:
            try:
                resp=op.open(request,timeout=90);raw=resp.read()
            except urllib.error.HTTPError as e:
                if e.code not in (301,302,303,307,308):raise
                location=e.headers["Location"]
                if not location.startswith("https://"):raise ValueError("Non-HTTPS artifact redirect")
                with urllib.request.urlopen(urllib.request.Request(location),timeout=120) as f:raw=f.read()
            digest=hashlib.sha256(raw).hexdigest()
            if digest!=c["parent_archive_sha256"]:raise ValueError("Parent artifact digest mismatch "+digest)
            z=zipfile.ZipFile(io.BytesIO(raw))
            selected={}
            for key,wanted in c["parent_members"].items():
                names=[n for n in z.namelist() if n.rsplit("/",1)[-1]==key]
                if len(names)!=1:raise ValueError("Ambiguous parent member "+key)
                data=z.read(names[0])
                if hashlib.sha256(data).hexdigest()!=wanted:raise ValueError("Parent member mismatch "+key)
                selected[key]=data
            print("RESTORED_ORIGINAL_PARENT",c["parent_artifact"],len(raw),digest,flush=True)
            return selected
        except (urllib.error.URLError,TimeoutError) as e:
            if attempt==6:raise
            print("ARTIFACT_RETRY",attempt+1,type(e).__name__,flush=True);time.sleep(min(60,5*2**attempt))
def retained_audit(data,out,c):
    z=np.load(io.BytesIO(data["independent-complete-core-and-rim.npz"]),allow_pickle=False)
    cj=z["actual_core_third_jets"];labels=z["core_labels"]
    N,G,k,area=base.geometry(cj[:6],-1)
    threshold=1/(c["offset_radius"]+c["target_reach"]);bad=k[:,1]>threshold
    p0=c["core_neck"];layer=(labels[:,0]>=p0+.025)&(labels[:,0]<=p0+.05)
    ids=np.argsort(k[:,1])[-24:][::-1]
    radial=[]
    for p in np.unique(labels[:,0]):
        use=labels[:,0]==p;j=np.flatnonzero(use)[np.argmax(k[use,1])]
        radial.append(dict(p=float(p),max_positive_curvature=float(k[j,1]),angle=float(labels[j,1]),bad_points=int(np.sum(bad&use))))
    rows=[dict(index=int(j),p=float(labels[j,0]),u=float(labels[j,1]),positive_curvature=float(k[j,1]),in_old_height_cutoff=bool(layer[j])) for j in ids]
    report=dict(total_points=len(labels),bad_points=int(bad.sum()),inside_old_height_cutoff=int(np.sum(bad&layer)),
       outside_old_height_cutoff=int(np.sum(bad&~layer)),maximum=rows[0],worst_points=rows,radial_layers=radial,
       audit_only="All curvatures come from the retained original physical core jets; no original source or inverse is resolved here.")
    (out/"retained-actual-collar-audit.json").write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    np.savez_compressed(out/"retained-actual-bad-layer-indices.npz",indices=np.flatnonzero(bad),labels=labels[bad],core_curvatures=k[bad])
    print("RETAINED_ACTUAL_BAD_LAYERS",json.dumps(report,allow_nan=False),flush=True)
    return report
class UncutCoreModel(base.CoreModel):
    def __init__(self,c,p,u,exponent,do_inverse=True):
        self.c=c.copy();self.p=p;self.u=u;self.nr=len(p);self.nu=len(u);self.exponent=exponent
        pp,uu=np.meshgrid(p,u,indexing="ij");self.labels=np.column_stack((pp.ravel(),uu.ravel()))
        pj=base.J.var(pp.ravel(),1);uj=base.J.var(uu.ravel(),2)
        A,self.planar_scale=base.amplitude_j(pj,c);ramp=base.smooth((pj-c["core_neck"])/c["planar_ramp"]);B=pj**3/3*ramp
        X=pj*base.cos(uj)+A*base.cos(uj)-B*base.cos(3*uj)
        Y=pj*base.sin(uj)-A*base.sin(uj)+B*base.sin(3*uj)
        rho=base.sqrt(X*X+Y*Y);floor=base.floor_j(rho,c)
        rim,_=base.rim_j(uj,c);rh=base.sqrt(rim[0]*rim[0]+rim[1]*rim[1]);h=rim[2]-base.floor_j(rh,c)
        t=(pj-c["core_neck"])/(c["rho"]-c["core_neck"])
        # At the actual flat-curvature neck p-p0=O(l^4). These powers already
        # preserve the physical two-jet: no separate .025--.05 height cutoff.
        Z=floor+t**exponent*h
        self.base=base.true_derivatives([X,Y,Z]);self.floor=floor.a[0]
        degree=c["radial_degree"];K=c["angular_degree"];modes=[base.J.const(np.ones_like(pp.ravel()))]
        for j in range(1,K+1):modes += [base.cos(2*j*uj),base.sin(2*j*uj)]
        bases=[]
        for i in range(degree+1):
            br=base.math.comb(degree,i)*t**i*(1-t)**(degree-i)*t**4*(1-t)
            for mo in modes:bases.append((br*mo).a*base.FAC[:,None])
        self.B=np.stack(bases,axis=-1);self.nvar=len(bases)
        self.top,self.inverse_error=base.invert_hard_core(self.base[0,:,:2],dict(c,angular_shift=float(u[0])),len(p),len(u)) if do_inverse else (np.zeros_like(pp.ravel()),0.)
        self.rim_index=(len(p)-1)*len(u)+np.arange(len(u))
def segmented_grid(c,audit):
    p0,q=c["core_neck"],c["rho"];lo=p0+c["minimum_radial_fraction"]*(q-p0)
    breaks=np.unique(np.r_[lo,p0+np.array([.0125,.025,.03,.05,.075,.12,.2,.3,.45,.65]),q])
    breaks=breaks[(breaks>=lo)&(breaks<=q)]
    x,w=np.polynomial.legendre.leggauss(c["collar_gauss_order"])
    nodes=np.r_[breaks,np.concatenate([(b+a)/2+(b-a)*x/2 for a,b in zip(breaks[:-1],breaks[1:])])]
    # Retain the actual previously missed radial locations as new constraints.
    peaks=[d["p"] for d in audit["radial_layers"] if d["bad_points"]]
    p=np.unique(np.r_[nodes,peaks]);u=2*np.pi*np.arange(c["solve_angles"])/c["solve_angles"]
    return p,u
def main(c,out):
    start=time.monotonic();out=Path(out);out.mkdir(parents=True,exist_ok=True);c=dict(c)
    data=get_artifact(c,out)
    parent=np.load(io.BytesIO(data["accepted-complete-core-and-rim.npz"]),allow_pickle=False)
    old=json.loads(str(parent["source_config_json"]));z=parent["parameters"].copy()
    for k in ("rho","height","target_reach","offset_radius","hole","top_radius","roll","ramp","cylinder","smoothing","eccentricity","radial_degree","angular_degree"):
        if old[k]!=c[k]:raise ValueError("Unexpected old physical parent "+k)
    c["g"]=old["g"];c["core_neck"]=old["core_neck"]
    audit=retained_audit(data,out,c)
    if audit["maximum"]["p"]>c["core_neck"]+c["diagnosis_radius"]:
        result=dict(scientific_seconds=time.monotonic()-start,scope="Retained audit only; worst layer is outside the proposed neck correction.",audit=audit)
        (out/"continuation.json").write_text(json.dumps(result,indent=2)+"\n");print("ACTUAL_COLLAR_CONTINUATION",json.dumps(result),flush=True);return
    base.CoreModel=UncutCoreModel
    p,u=segmented_grid(c,audit);obj=base.Physical(c,p,u,c["parent_power"])
    if len(z)!=obj.model.nvar:raise ValueError("Actual complete parameter dimension changed")
    initial=base.dump(out/"new-input-from-the-original-accepted-field.npz",obj,z)
    derivative=base.actual_jet_check(obj.model,z);print("ACTUAL_UNCUT_CORE_JETS",json.dumps(derivative,allow_nan=False),flush=True)
    def accepted_step(x):
        obj.evaluate(x,True)
        np.savez_compressed(out/"latest-new-accepted-parameters.npz",parameters=x)
        (out/"live-new-accepted-trace.json").write_text(json.dumps(obj.trace,allow_nan=False)+"\n")
    fit=least_squares(obj.residual,z,method="trf",jac="2-point",max_nfev=c["max_nfev"],bounds=(-c["coefficient_bound"],c["coefficient_bound"]),ftol=2e-8,xtol=2e-9,gtol=2e-8,verbose=0,callback=accepted_step)
    accepted=base.dump(out/"accepted-uncut-complete-core-and-rim.npz",obj,fit.x)
    pp,uu=base.mesh(c,c["held_radial"],c["held_angles"],.271)
    held=base.Physical(c,pp,uu,c["parent_power"],True)
    independent=base.dump(out/"independent-uncut-complete-core-and-rim.npz",held,fit.x)
    np.savez_compressed(out/"every-new-accepted-complete-parameter.npz",parameters=np.array(obj.states),original_parent_parameters=z)
    result=dict(scientific_seconds=time.monotonic()-start,actual_solve_radial_nodes=p.tolist(),initial=initial,accepted=accepted,independent=independent,derivative=derivative,audit=audit,
        nfev=fit.nfev,njev=fit.njev,status=fit.status,message=fit.message,trace=obj.trace,
        scope="One changed physical collar input from the original accepted complete parent. True C2 neck is proved by actual arclength orders; outer C1 rim smoothing, common g and continuous reach remain open.")
    (out/"continuation.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    result["files"]=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.iterdir()) if p.is_file()]
    print("ACTUAL_COLLAR_CONTINUATION",json.dumps(result,allow_nan=False),flush=True)
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--config",required=True);ap.add_argument("--out",required=True);a=ap.parse_args()
    main(json.loads(Path(a.config).read_text()),a.out)
