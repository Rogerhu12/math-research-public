"""Connect complete slower-curvature material donors to certified native R349 caps.

Generate each donor with 3f95_short_arc_gentle_donor.cjs. The left seam carries
the same material Gamma and every displacement mode on both sides. The right
seam carries the true native positive radial two-jet in the selected rigid
registration. The optional optimization first moves three physical parameters
and then freezes placement, registration and metric together.
"""
import argparse
import json
import os
from pathlib import Path
import tempfile
import importlib.util

for key in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np

HERE=Path(__file__).resolve().parent


def module(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


placed=module("3f95_short_arc_placed_search")
cut_column=module("3f95_short_r349_native_cut_derivative")
metric=module("3f95_short_r349_c2_metric")
proj,reg,arc,design,geo=placed.proj,placed.reg,placed.arc,placed.design,placed.geo
KINDS={"gentle08":("16/25",.64,.968),"gentle07":("49/100",.49,1.046)}
SOURCE_BLOB="1a25d129fd7ae6acbcb629d00f1ffb06c1ac5991"


class GentlePorts(arc.ArcPorts):
    def __init__(self,manifest,data):
        rec=json.loads(manifest.read_text())
        if rec["version"]!="arc-material-R351-gentle-finite-donor-v1" or rec["input_blob"]!=SOURCE_BLOB:
            raise ValueError("Unknown whole material donor")
        exact,c,end=KINDS[rec["case"]]
        if (rec["exact_ramp_fpp"],rec["physical_end"])!=(exact,end):
            raise ValueError("Different prescribed meridian profile")
        if rec["producer_sha"]!=arc.hashfile(HERE/"3f95_short_arc_gentle_donor.cjs") or rec["observer_sha"]!=arc.hashfile(HERE/"3f95_short_arc_field.cjs"):
            raise ValueError("Different physical field producer")
        n,a,b,k=rec["shape"]
        mesh=np.asarray(rec["s"])
        path=manifest.parent/rec["payload_file"]
        if (n,a,b)!=(len(mesh),3,3) or mesh[0]!=0 or mesh[-1]!=end or not np.all(np.diff(mesh)>0):
            raise ValueError("Invalid complete native meridian")
        if path.stat().st_size!=8*n*9*k or arc.hashfile(path)!=rec["payload_sha256"]:
            raise ValueError("Incomplete or changed full harmonic jets")
        self.manifest_sha,self.payload_sha=arc.hashfile(manifest),rec["payload_sha256"]
        self.analytic=rec
        self.actual=np.memmap(path,mode="r",dtype="<f8",shape=(n,3,3,k))[-1].copy()
        self.u0,self.w,self.amp,self.A=rec["physical_start"],rec["ramp"],rec["amplitude"],rec["axis"]
        self.qn,self.qw=np.polynomial.legendre.leggauss(32)
        self.qn=(self.qn+1)/2
        self.qw=self.qw/2
        raw=cut_column.original_ports(data).raw
        raw.ring_sha=self.payload_sha
        s0,h,eps=.4,.018,.0001
        f0,p0,t0=1+eps*s0**4,4*eps*s0**3,12*eps*s0**2
        j=(c-t0)/h
        f1=f0+p0*h+t0*h*h/2+j*h**3/6
        p1=p0+t0*h+j*h*h/2
        mu=np.sqrt(c/f1)
        v=mu*(end-s0-h)
        raw.f=f1*np.cosh(v)+p1*np.sinh(v)/mu
        raw.p=f1*mu*np.sinh(v)+p1*np.cosh(v)
        raw.mu2=mu*mu
        raw.modes=[(ax,3*m) for m in range(k) for ax in range(3) if ax!=1 or m]
        raw.left_coef=np.stack([self.actual[:,ax,freq//3] for ax,freq in raw.modes],axis=1)
        iz=raw.modes.index((2,0))
        raw.left_coef[0,iz]+=end
        raw.left_coef[1,iz]+=1.
        design.Ports.__init__(self,raw)
        self._full_left,self._full_lift={},{}
        u=np.array([0.,np.pi/3])
        axes=self.left(u)[:,0].transpose(1,0,2)
        mismatch=float(np.max(abs(axes-np.asarray(rec["axes"]))))
        if mismatch>2e-11:raise ArithmeticError(("Independent physical donor axes disagree",mismatch))
        if float(raw.src.common_start/raw.src.metric.lam)<=1.84:
            raise ValueError("The native close-cap endpoint must precede the common cut")


def screen(port,early,out):
    caps=reg.cut_data(port,early)
    lengths=(.22,.29,.37,.46,.55,.65,.76,.89,1.04)
    t=np.unique(np.r_[np.linspace(0,1,37),.007,.021,.979,.993])
    u=np.linspace(0,np.pi/3,53)
    rows=[]
    checks=[]
    for rotate in (0,1):
        p=reg.registered(port,rotate)
        for key in sorted(caps):
            for length in lengths:
                d=(*key,length)
                cap=dict(caps[key],L=length)
                model=design.Field(p,d,t,u,4,2,False)
                obs=design.observe(model,None,design.mean_metric(model,None),cap)
                excess=max(obs["k"]-8.53,0.)+max(.13-obs["support"],0.)+max(obs["norm"]-1.8795,0.)+max(obs["mixed"]-3.759,0.)
                rows.append(dict(registration_half_sector=rotate,design=d,
                                 observed=obs,score=design.score(obs,cap)+2*excess))
        for depth in sorted({key[0] for key in caps}):
            group=[r for r in rows if r["registration_half_sector"]==rotate and r["design"][0]==depth]
            row=min(group,key=lambda r:(not geo.sample_feasible(r["observed"]),r["score"]))
            d=row["design"]
            checks.append(dict(phase=rotate,depth=depth,nine=reg.native_nine(p,d),seams=reg.verify_ports(p,d)))
            proj.emit("gentle_at_cut",case=port.analytic["case"],**row)
    result=dict(schema="whole-cap-two-D3-registrations-screen-v1",donor_sha=port.payload_sha,
        manifest=port.manifest_sha,case=port.analytic["case"],early_sha=arc.hashfile(early),
        source_sha=arc.hashfile(Path(__file__)),checks=checks,rows=rows)
    out.write_bytes(proj.canonical(result)+b"\n")
    return result,caps


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--manifest",type=Path,action="append",required=True)
    ap.add_argument("--early",type=Path,required=True)
    ap.add_argument("--work",type=Path,required=True)
    ap.add_argument("--data",type=Path)
    ap.add_argument("--cut",type=float)
    ap.add_argument("--half-turn",type=int,choices=(0,1))
    ap.add_argument("--screen-only",action="store_true")
    ap.add_argument("--design-steps",type=int,default=65)
    ap.add_argument("--frozen-steps",type=int,default=55)
    ap.add_argument("--top",type=int,default=3)
    args=ap.parse_args()
    args.work.mkdir(parents=True,exist_ok=True)
    out=Path(tempfile.mkdtemp(prefix="whole-gentle-",dir=args.work))
    data=args.data or out/"m12-prefix-data.npz.gz"
    if not data.exists():
        recover=module("2ecf-r262-four-field-reconstruction")
        recover.fetch_blob(recover.PREFIX_BLOB,3112330,recover.PREFIX_SHA,data)
    options=[]
    for manifest in args.manifest:
        p=GentlePorts(manifest,data)
        file=out/(p.analytic["case"]+"-screen.json")
        observed,caps=screen(p,args.early,file)
        row,box=placed.choose(observed,caps,args.cut,args.half_turn,True)
        options.append((not geo.sample_feasible(row["observed"]),row["score"],manifest,row,box,file))
        proj.emit("whole_gentle_screen",case=p.analytic["case"],donor=p.payload_sha,
            manifest=p.manifest_sha,screen_sha=arc.hashfile(file),cut_certificate=arc.hashfile(args.early),
            observations=len(observed["rows"]),selected=row,donor_observed=p.analytic["observed"],
            original_endpoint_curvature=metric.endpoint_jumps(reg.registered(p,row["registration_half_sector"]),row["design"]))
        del p
    if args.screen_only:return
    _,_,manifest,seed,box,screenfile=min(options,key=lambda v:v[:2])
    port=GentlePorts(manifest,data)
    rotation=seed["registration_half_sector"]
    ports=reg.registered(port,rotation)
    d=tuple(seed["design"])
    proj.D=d
    common=proj.common_grid(ports)
    prior=proj.DYNAMIC[0]
    x=np.zeros((prior[0]-1)*(3*prior[1]+2))
    derivative=cut_column.right_cut_derivative
    proj.emit("gentle_live_inlet",case=port.analytic["case"],donor=port.payload_sha,
        screen=arc.hashfile(screenfile),box=box,source=arc.hashfile(Path(__file__)),
        grid=proj.grid_sha(*common),native=placed.native_checks(ports,d,prior,x,derivative))
    for space in proj.DYNAMIC:
        if space!=prior:x=design.transfer(x,prior,space)
        x,d,row=placed.runlevel(ports,d,box,space,x,out/("variable-"+str(space[0])),
                               common,rotation,args.design_steps,args.top,derivative)
        prior=space
    proj.D=d
    old_rule=design.target_frozen
    audit=metric.audit(design,ports,d,prior,x,old_rule)
    proj.emit("complete_germ_freeze_definition",**audit)
    design.target_frozen=lambda *args:metric.target(design,*args)
    original_id=proj.metric_id
    proj.metric_id=lambda *call:proj.identity(dict(original=original_id(*call),phase=rotation,
        generator=port.analytic["producer_sha"],adapter=arc.hashfile(Path(__file__)),
        complete_germs=metric.DEFINITION,physical_width=metric.WIDTH,inner_fraction=metric.INNER,
        germ_source=arc.hashfile(HERE/"3f95_short_r349_c2_metric.py"),
        registration=arc.hashfile(HERE/"3f95_short_arc_registrations.py")))
    frozen=(prior,x.copy())
    target=proj.metric_id(ports,*frozen,"frozen")
    g=design.target_frozen(ports,d,common[0],*frozen)
    packet=design.save_field(out,"fixed-target",x=x,space=prior,physical=d,rotation=rotation,
                             donor=ports.payload_sha,target_sha=target,t=common[0],g=g)
    proj.emit("gentle_freeze_once",physical=d,rotation=rotation,target_sha=target,
        file_sha=packet["sha"],common_target_sha=design.arrsha(g),design_state=row["field_sha"])
    for space in proj.FROZEN:
        warm=design.transfer(x,prior,space)
        stage=proj.Stage(ports,dict(box["cap"],L=d[3]),space,out/("frozen-"+str(space[0])),common,frozen)
        x,row=stage.run(warm,args.frozen_steps,args.top)
        if row["target_sha"]!=target or row["common_target_sha"]!=design.arrsha(g):
            raise ArithmeticError("Frozen metric changed")
        proj.emit("gentle_same_metric",physical=d,registration=rotation,donor=ports.payload_sha,
            target=target,space=space,selected=row,seams=proj.seam(ports,space,x,common[1]))
        prior=space


if __name__=="__main__":
    main()
