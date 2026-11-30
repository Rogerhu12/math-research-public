"""Apply full-space physical Sobolev minimax updates to the actual marked strong bridge."""
import argparse
import importlib.util
import inspect
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from types import SimpleNamespace

for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np

ROOT=Path(__file__).resolve().parent
START=time.monotonic()


def module(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/(name+".py"))
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


read=module("3f95_strong_99958_signed_history")
prod=read.prod
marked_fix=prod.load("3f95_strong_99958_marked_generator", "b2291dae53bab8519015c6076b7f966bbfe1fde37adfef941d5bab0cdda33934")
marked_fix.install(prod.step)
legacy=prod.legacy
# inspect.getsource(class) consults sys.modules. The historical scientific
# loader constructed this module without registering it. Bind its verified
# source before assembling either the physical Field or its Observer.
if (Path(legacy.__file__).resolve()!=ROOT/"3f95_strong_99958_fixed_chart_step.py"
        or prod.digest(Path(legacy.__file__))!=prod.canon.HIST
        or legacy.Field.__module__!=legacy.__name__ or legacy.Observer.__module__!=legacy.__name__):
    raise ValueError("Unexpected historical Field or Observer class source")
sys.modules[legacy.__name__]=legacy
full=module("3f95_strong_99958_full_group")
ring=module("3f95_strong_99958_ring_centers")
nest=module("3f95_strong_99958_exact_nesting")
kernel=prod.load("3f95_strong_99958_sobolev_exchange","d73536eca14d37fc568f3fd13a71840427b1598a6875babb66af00386b9a455d")
green=prod.load("3f95_strong_99958_green_controls","574248dafbc9c8e6902f01e85b6715b9136b8aa72f2bdce1b04e5fa3006492af")
recorded_kernel=green.recorded(kernel)
digest=prod.digest
def emit(event,**payload):
    def convert(x):
        if isinstance(x,np.generic):
            return x.item()
        if isinstance(x,np.ndarray):
            return x.tolist()
        raise TypeError("Nonserializable scientific output: "+type(x).__name__)
    prod.say(event,**json.loads(json.dumps(payload,allow_nan=False,default=convert)))



def physical_class(background=None):
    source=inspect.getsource(legacy.Field)
    source=prod.once(source,'str(z["physicalSHA"])!=self.ids[5]',
        '(str(z["physicalSHA"])!=self.ids[5] and str(self.meta.get("fixedMaterialChartSHA",""))!=self.ids[6])')
    source=prod.once(source,'half=np.pi/3;n=self.nw;seed=self.seed;',
                     'half=np.pi/3;n=96;seed=self.seed;')
    marker='        out.append(tuple(np.asarray(HOT).T));return out'
    if background is not None:
        source=prod.once(source,"seed=self.seed;frozen=self.frozen;cap=self.cap","seed=self.seed;frozen=self.frozen;cap=.72")
    fine='''        if self.nw>96:
            if self.nw!=192:
                raise ValueError("Unsupported fine physical order")
            extra=np.unique(np.r_[np.linspace(0.,cap,193),cap*(np.arange(192)+.5)/192])
            out.append(tensor(extra,angles))
'''
    if background is not None:
        fine='''        extra=np.unique(np.r_[np.linspace(0.,1.,self.nw+1),(np.arange(self.nw)+.5)/self.nw])
        out.append(tensor(extra,angles))
'''
    source=prod.once(source,marker,fine+marker)
    env=dict(legacy.__dict__)
    exec(compile(source,str(legacy.__file__),"exec"),env)
    return env["Field"]


def actual_field(o):
    field=physical_class(getattr(o,"background",None))(o,o.physical,o.chart)
    return full.augment_field(field,getattr(o,"background",None),module("3f95_strong_local_bridge"))


def current_collar(o):
    if digest(o.collar)==prod.HISTORICAL[0]:
        emit("whole-collar-identity",actual=digest(o.collar),qualification="R334/R339 same physical collar")
        return
    if o.collar_proof is None:
        prod.cg.collar(SimpleNamespace(collar=o.collar,work=o.work/"current-quartic"))
        path=o.work/"current-quartic/whole-collar-summary.json"
    else:
        path=o.collar_proof
    report=json.loads(path.read_text())
    if (report["actualNPZ"]!=digest(o.collar) or report["consumer"]!=digest(Path(prod.cg.__file__))
        or report["spans"]!=256 or report["relativeGram"]>=1e-6 or report["unresolved"]!=0):
        raise ArithmeticError("The complete actual short collar has no matching geometry and Gram receipt")
    emit("whole-collar-identity",actual=digest(o.collar),qualification=digest(path))


def certify(o,physical,path):
    fr=o.work/"frenet.json"
    if not fr.exists():
        subprocess.run(["node",str(ROOT/"3f95_strong_material_frenet.cjs"),str(fr)],check=True)
    args=SimpleNamespace(collar=o.collar,port=o.port,seed=o.seed,frenet=fr,local=o.core,overlap=physical,
        out=path,height=1.55,kappa=8.84,inlet_only=False,angles=320,radial=2000,batch=160,depth=5,collar_modes=320)
    if getattr(o,"background",None) is None:
        result=nest.certify_all(prod.cg,args,o.nest_parent,o.rational_bounds)
    else:
        result=full.geometry(prod.cg,args,o.background,nest,o.nest_parent,o.rational_bounds)
    if (result["checkedAxis"]!=[0,1] or result["overlapSHA"]!=digest(physical)
        or result["actual_inputs"][:3]!=[digest(v) for v in (o.collar,o.port,o.seed)]):
        raise ArithmeticError("The complete geometry was applied to another physical input")
    return result["remaining"]==0


def candidate_lines(D,q,base,old,proposals):
    options=[]
    alpha=np.array([2.**-8,2.**-6,2.**-4,.12,.22,.36,.55,.75,.90,1.,1.22,1.5])
    for i,(desc,d) in enumerate(proposals):
        dv,du=D.delta(d)
        _,j,h=legacy.quadratics(D.V,D.U,dv,du)
        curves=[]
        for a in alpha:
            peaks,sites=D.scores(q+a*j+a*a*h)
            if peaks[0]<old[0]*(1-1e-8) and max(peaks)<base*(1-1e-8):
                curves.append((max(peaks),peaks[0],float(a),peaks,sites))
        if curves:
            best=min(curves)
            emit("Sobolev-actual-full-line",candidate=i,parameters=desc,peaks=best[3],alpha=best[2],sites=best[4])
            for u,p,a,peaks,sites in curves:
                options.append((u,p,i,a,peaks))
    return sorted(options)


def solve(o):
    o.work.mkdir(parents=True,exist_ok=True)
    if getattr(o,"open_full",False) and getattr(o,"background",None) is None:
        o.background=o.physical
        o.physical=o.work/"same-image-zero-full-group.npz"
        full.create(o.background,o.chart,o.physical)
        emit("exactly-same-parent-with-full-group",background=digest(o.background),active_zero=digest(o.physical),frozen=digest(o.frozen),chart=digest(o.chart))
    if getattr(o,"background",None) is not None:
        full.group(o.physical,o.background)
    prod.verify_disk(o.port)
    current_collar(o)
    if o.nest192:
        if o.nest_parent is not None:
            raise ValueError("The selected parent has already been declared as nested")
        o.nest_parent=o.physical
        path=o.work/"same-position-exact-W192.npz"
        o.rational_bounds=nest.create(o.physical,o.chart,1.23,path)
        o.physical=path
    else:
        o.rational_bounds=nest.validate(o.physical,o.nest_parent,1.23)
    if o.rational_bounds is not None:
        emit("exact-W192-physical-convention",ancestor=digest(o.nest_parent),selected=digest(o.physical),
             exact_embedding_of_ancestor_now=o.nest192,
             residual_jet_bounds=o.rational_bounds,total_geometry_padding=nest.proof_padding(o.rational_bounds))
    F=actual_field(o)
    D=prod.independent_observer(F)
    selected=o.physical
    W=F.W.copy()
    started=digest(selected)
    if not certify(o,selected,o.work/"entire-parent.json"):
        raise ArithmeticError("Current full physical parent failed its own whole geometry")
    meter=prod.step.PhysicalTrials(F,o)
    accepted=[]
    last_geometry=o.work/"entire-parent.json"
    for level in range(o.steps):
        if (time.monotonic()-START)/60>o.budget_minutes:
            break
        q=legacy.components(D.V,D.U)
        old,oldsites=D.scores(q)
        base=max(old)
        spectral_margin=nest.spectral_roundoff(D,o.rational_bounds,base)
        if level==0:
            # A finer radial basis on the same .72 support cannot change a
            # marked position whose original coordinate lies beyond that support.
            # The last block also controls that the cylindrical endpoint is retained.
            w=kernel.wall(q)
            main_rows=np.arange(D.bounds[0],D.bounds[1])
            profile=[]
            for left,right in ((0.,.095),(.095,.36),(.36,.72),(.72,.82),(.82,.92),(.92,1.00001)):
                ix=main_rows[(D.t[main_rows]>=left)&(D.t[main_rows]<right)]
                if len(ix):
                    i=int(ix[np.argmax(w[ix])])
                    profile.append(dict(t_range=[left,min(right,1.)],peak=float(w[i]),t=float(D.t[i]),u=float(D.u[i]),
                                        radial_and_derivative_zero=not bool(np.any(D.r[i]) or np.any(D.dr[i]))))
            fixed=main_rows[~(np.any(D.r[main_rows]!=0,axis=1)|np.any(D.dr[main_rows]!=0,axis=1))]
            if len(fixed):
                i=int(fixed[np.argmax(w[fixed])])
                emit("actual-physical-position-fixed-outside-the-optimization-support",
                     peak=float(w[i]),t=float(D.t[i]),u=float(D.u[i]),window=[0.,F.cap],
                     actual_input=digest(selected),normalized_components=q[i].tolist(),
                     full_canonical_profile=profile,qualification="point observation on the nominal finite field")
            if getattr(o,"background",None) is not None:
                tail=main_rows[D.t[main_rows]>.72]
                i=int(tail[np.argmax(w[tail])])
                grad=D.gradient(i,1 if (q[i,0]+q[i,2])>=0 else -1,q)
                slope=float(np.linalg.norm(grad))
                if not slope>0:
                    raise ArithmeticError("The new true full-length position cannot move the measured exterior peak")
                emit("new-active-exterior-physical-row",xi=float(D.t[i]),angle=float(D.u[i]),peak=float(w[i]),shape_gradient=slope,profile=profile)
            emit("Sobolev-independent-ring-target-diagnostic",**ring.measure(D,q))
        prior,_=meter.prepare(W)
        emit("Sobolev-actual-parent",level=level+1,field=digest(selected),frozen=F.ids[2],chart=F.ids[-1],
             peaks=old,sites=oldsites,signed_observations=prior.tolist())
        packets={}
        proposals=recorded_kernel(D,q,base,emit,o.active,o.probes,packets)
        lines=candidate_lines(D,q,base,old,proposals)
        success=False
        attempted={}
        trials=0
        for _,_,i,alpha,peaks in lines:
            if trials>=o.geometry_attempts:
                break
            # After a failed full curvature tree use a strictly smaller physical step
            # on that ray. Another candidate still retains all of its own smaller steps.
            if i in attempted and alpha>.8*attempted[i]:
                continue
            desc,P=proposals[i]
            C=W+alpha*P
            now=meter.trial_values(C)
            if not meter.allowed(now,prior):
                continue
            trials+=1
            path=o.work/f"sobolev-{level+1}-{trials}.npz"
            proof=o.work/f"sobolev-{level+1}-{trials}-geometry.json"
            if getattr(o,"background",None) is not None:
                full.save_child(F,path,C,digest(selected),digest(Path(__file__)),o.nest_parent,nest)
            elif o.rational_bounds is None:
                read.history.save_exact(F,path,C,digest(selected),digest(Path(__file__)))
            else:
                nest.save_child(F,path,C,digest(selected),digest(Path(__file__)),o.nest_parent)
            ok=certify(o,path,proof)
            emit("Sobolev-real-entire-geometry",field=digest(path),whole=ok,receipt=digest(proof),
                 level=level+1,alpha=alpha,parameters=desc)
            if not ok:
                attempted[i]=alpha
                continue
            with np.load(path,allow_pickle=False) as z:
                delta=z["overlapC"]-F.W
            v,u=D.delta(delta)
            V,U=D.V0+v,D.U0+u
            score,site=D.scores(legacy.components(V,U))
            if np.max(abs(np.array(score)-peaks))>3e-12:
                raise ArithmeticError("The saved actual position does not reproduce its full spectral line")
            if score[0]+2*spectral_margin>=old[0]*(1-1e-8) or max(score)+2*spectral_margin>=base*(1-1e-8):
                continue
            row=dict(level=level+1,position=digest(path),previous=digest(selected),chart=F.ids[-1],frozen=F.ids[2],
                     frozen_spatial_group=digest(o.background) if getattr(o,"background",None) is not None else None,
                     geometry=digest(proof),source=digest(Path(__file__)),basis_source=digest(Path(kernel.__file__)),
                     candidate=i,parameters=desc,external_alpha_hex=alpha.hex(),peaks=score,sites=site,
                     actual_signed_observations=now.tolist(),signed_observation_domain="finite quadrature of the nominal binary center" if o.rational_bounds is not None else "finite quadrature of the binary field",
                     rational_vs_nominal_spectral_bound=spectral_margin,
                     exact_nest_parent=digest(o.nest_parent) if o.nest_parent is not None else None)
            packet=packets[desc["smoothing"],desc["exchange"],desc["trust"]]
            restored=green.recover(kernel,D,q,packet)
            if green.array_sha(restored)!=green.array_sha(P):
                raise ArithmeticError("The full accepted direction cannot be replayed from its compact controls")
            row["full_space_controls"]=packet
            emit("Sobolev-true-accepted-field",**row)
            accepted.append(row)
            last_geometry=proof
            D.V,D.U=V,U
            W=C
            selected=path
            success=True
            break
        if not success:
            emit("Sobolev-no-accepted-physical-update",level=level+1,full_descending_lines=len(lines),geometry_attempts=trials)
            break
    out=dict(parent=started,position=str(selected.resolve()),physical_sha=digest(selected),frozen=F.ids[2],
             chart_sha=F.ids[-1],chart=str(o.chart.resolve()),history=accepted)
    files={k:str(getattr(o,k).resolve()) for k in ("collar","port","frozen","seed","core","chart")}
    files["physical"]=str(selected.resolve())
    if getattr(o,"background",None) is not None:
        files["background"]=str(o.background.resolve())
    out.update(files=files,sha256={k:digest(Path(v)) for k,v in files.items()},
               exact_nest_parent=str(o.nest_parent.resolve()) if o.nest_parent is not None else None,
               rational_vs_nominal_jets=o.rational_bounds,terminal_whole_geometry=accepted[-1]["geometry"] if accepted else digest(o.work/"entire-parent.json"))
    pred=o.nest_parent if o.nest192 else o.physical
    cp=o.nest_parent if o.nest_parent is not None and pred!=o.nest_parent else None
    cmp=dict(physical=pred,chart=o.chart,background=getattr(o,"background",None),nest_parent=cp)
    out["comparison_parent"]={k:(str(v.resolve()) if v is not None else None) for k,v in cmp.items()}
    out["comparison_parent_sha256"]={k:(digest(v) if v is not None else None) for k,v in cmp.items()}
    out["exact_nest_parent_sha256"]=digest(o.nest_parent) if o.nest_parent is not None else None
    out["terminal_geometry_path"]=str(last_geometry.resolve())
    out["terminal_common_grid_peak"]=float(D.scores(legacy.components(D.V,D.U))[0][0])
    out["terminal_accepted_count"]=len(accepted)
    (o.work/"sobolev-result.json").write_text(json.dumps(out,indent=2)+"\n")
    emit("Sobolev-actual-result",**out)
    if o.fine_steps and o.rational_bounds is None:
        opts=SimpleNamespace(**o.__dict__)
        opts.work=o.work/"same-fixed-g-fine192"
        opts.steps=o.fine_steps
        opts.fine_steps=0
        opts.nest192=True
        opts.nest_parent=None
        opts.physical=selected
        if o.collar_proof is None and F.ids[0]!=prod.HISTORICAL[0]:
            opts.collar_proof=o.work/"current-quartic/whole-collar-summary.json"
        del D,F,W,meter
        return solve(opts)
    if o.gram_whole or o.gram_pilot is not None:
        gram=o.work/"continuous-Gram"
        cmd=[sys.executable,"-u",str(ROOT/"3f95_strong_99958_correlated_gram.py"),
             *[files[k] for k in ("collar","port","frozen","seed","core","physical","chart")],str(gram),
             "--angles",str(o.gram_angles),"--radial",str(o.gram_radial),"--depth",str(o.gram_depth),"--moments","--phase-witness"]
        if getattr(o,"background",None) is not None:
            cmd+=["--background",str(o.background)]
        if not o.gram_whole:
            cmd+=["--pilot-span",str(o.gram_pilot)]
        if o.nest_parent is not None:
            cmd+=["--nest-parent",str(o.nest_parent)]
        if o.compare_initial:
            pred=o.nest_parent if o.nest192 else o.physical
            cmd+=["--coarse-physical",str(pred),"--coarse-chart",str(o.chart),"--coarse-angles",str(o.gram_angles)]
            if getattr(o,"background",None) is not None:
                cmd+=["--coarse-background",str(o.background)]
            if o.nest_parent is not None and pred!=o.nest_parent:
                cmd+=["--coarse-nest-parent",str(o.nest_parent)]
        emit("actual-composed-direct-consumer",physical=digest(selected),frozen=F.ids[2],chart=F.ids[-1],
             whole=o.gram_whole,pilot=o.gram_pilot,method="same-runner actual files")
        del D,F,W,meter
        subprocess.run(cmd,check=True)
    return out


def main(o):
    if o.mode=="manifest":
        data=json.loads(o.manifest.read_text())
        if data["files"].get("background"):
            fp=Path(data["files"]["background"])
            if digest(fp)!=data["sha256"]["background"]:
                raise ValueError("The immutable spatial correction differs")
            o.background=fp
        if o.nest_parent is None and data.get("exact_nest_parent"):
            o.nest_parent=Path(data["exact_nest_parent"])
        for k in ("collar","port","frozen","seed","core","physical","chart"):
            path=Path(data["files"][k])
            if digest(path)!=data["sha256"][k]:
                raise ValueError(("The verified physical manifest no longer matches",k))
            setattr(o,k,path)
    if o.mode!="production":
        return solve(o)
    def dispatched(args):
        for k in ("open_full","background","compare_initial","fine_steps","gram_whole","gram_pilot","gram_angles","gram_radial","gram_depth","nest192","nest_parent","steps","budget_minutes","active","probes","geometry_attempts","collar_proof","radial_degree",
                  "energy_angles","energy_modes","marker_angles","momenta","mark_limit","minimum_violation"):
            setattr(args,k,getattr(o,k))
        phase=args.work
        ids=[digest(getattr(args,k)) for k in ("collar","port","frozen","seed","core","overlay")]
        original=read.only(read.log_rows(o.receipt),"physical-backend-branch")
        matched=False
        if original["identities"]==ids:
            hist=SimpleNamespace(**args.__dict__)
            hist.work=phase/"signed-predecessor"
            hist.receipt=o.receipt
            hist.expect=o.expect
            hist.live=None
            try:
                manifest=read.restore(hist)
                args.physical=Path(manifest["files"]["physical"])
                args.chart=Path(manifest["files"]["chart"])
                matched=True
            except (ArithmeticError,ValueError) as exc:
                # Different floating position on the SAME input archives may be
                # considered only as a separately certified literal. Malformed
                # logs, source hash failures or missing controls remain errors.
                allowed=("Actual selected joint identities differ","Literal replay changed position",
                         "Literal stored physical score differs","Actual canonical predecessor mismatch",
                         "The exact starting position or material chart could not be reproduced")
                if not o.new_physical or not any(x in str(exc) for x in allowed):
                    raise
                emit("same-six-recorded-parent-not-reproduced",requested=o.expect,reason=str(exc))
        if not matched:
            if not o.new_physical:
                raise ArithmeticError("Six upstream arrays differ from the requested physical family")
            # Start directly from this runner's own six physical sources. The
            # phase below independently consumes its disk, collar and entire
            # actual bridge once. No historical LP or geometry is substituted.
            own=phase/"own-start"
            own.mkdir(parents=True,exist_ok=True)
            args.physical=prod.nested(args.overlay,own)
            args.chart=own/"actual-identity-chart.npz"
            with args.chart.open("xb") as f:
                np.savez_compressed(f,C=np.zeros((11,13)),cap=.72,L=1.23,spans=12,modes=6,
                                    physicalSHA=digest(args.physical),frozenSHA=ids[2],sourceSHA=digest(Path(__file__)))
            args.collar_proof=None
            emit("Sobolev-distinct-actual-family",identities=ids,physical=digest(args.physical),
                 fixed_chart=digest(args.chart),same_frozen=ids[2]==original["identities"][2],
                 qualification="current disk, collar, actual entire bridge and marked observations follow")
        args.work=phase/"Sobolev-actual"
        return solve(args)
    prev=prod.canon.main
    prod.canon.main=dispatched
    try:
        return prod.canon.production(o)
    finally:
        prod.canon.main=prev


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="mode",required=True)
    a=sub.add_parser("inputs")
    for name in ("collar","port","frozen","seed","core","physical","chart","work"):
        a.add_argument(name,type=Path)
    b=sub.add_parser("manifest")
    b.add_argument("manifest",type=Path)
    b.add_argument("work",type=Path)
    c=sub.add_parser("production")
    c.add_argument("work",type=Path)
    c.add_argument("--legacy-source",type=Path,required=True)
    c.add_argument("--frame-source",type=Path,required=True)
    c.add_argument("--receipt",type=Path,required=True)
    c.add_argument("--expect",required=True)
    c.add_argument("--new-physical",action="store_true")
    c.set_defaults(continuation_steps=0)
    for pars in (a,b,c):
        pars.add_argument("--open-full",action="store_true",help="Freeze the current compact position and add a true full-length physical group")
        pars.add_argument("--background",type=Path,help="The immutable compact group for an existing full-length position")
        pars.add_argument("--nest192",action="store_true",help="Start at the same exact position in the 192-span space")
        pars.add_argument("--nest-parent",type=Path,help="Original 96-span ancestor of an already nested physical field")
        pars.add_argument("--fine-steps",type=int,default=0,help="After 96 spans continue this actual winner at 192 on the same runner")
        pars.add_argument("--gram-whole",action="store_true")
        pars.add_argument("--compare-initial",action="store_true",help="Compare with a true material point of this physical starting field as well as h24")
        pars.add_argument("--gram-pilot",type=int,help="Run one canonical proof span of the actual terminal position")
        pars.add_argument("--gram-angles",type=int,default=256)
        pars.add_argument("--gram-radial",type=int,default=500)
        pars.add_argument("--gram-depth",type=int,default=2)
        pars.add_argument("--steps",type=int,default=5)
        pars.add_argument("--budget-minutes",type=float,default=220.)
        pars.add_argument("--active",type=int,default=240)
        pars.add_argument("--probes",type=int,default=18000)
        pars.add_argument("--geometry-attempts",type=int,default=5)
        pars.add_argument("--collar-proof",type=Path)
        pars.add_argument("--radial-degree",type=int,default=4)
        pars.add_argument("--energy-angles",type=int,default=379)
        pars.add_argument("--energy-modes",type=int,nargs="+",default=list(prod.step.shape.DEFAULT_MODES))
        pars.add_argument("--marker-angles",type=int,default=91)
        pars.add_argument("--momenta",type=float,nargs="+",default=[0.,.22,-.22])
        pars.add_argument("--mark-limit",type=int,default=4)
        pars.add_argument("--minimum-violation",type=float,default=7.5e-7)
    main(p.parse_args())
