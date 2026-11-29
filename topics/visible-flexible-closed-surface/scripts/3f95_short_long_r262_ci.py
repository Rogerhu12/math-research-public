"""Science driver for the fixed W585-to-R262 pre-cut connection. Prints scalars and hashes."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[name]="1"

import numpy as np
import scipy

HERE=Path(__file__).resolve().parent
TOPIC=HERE.parent
def load(stem):
    spec=importlib.util.spec_from_file_location(stem,HERE/(stem+".py"))
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def emit(stage,payload):
    print(json.dumps({"stage":stage,**payload},allow_nan=False),flush=True)


def observe(api,setup,field,rings):
    with np.load(field,allow_pickle=False) as payload:
        x=payload["x"]
        spans=int(payload["spans"])
        modes=int(payload["modes"])
    # The ordinary shifted tensor grid is supplemented by true radial knots,
    # their two one-sided neighbors, and all sharp finite-ring q/b extrema.
    t=np.unique(np.clip(np.r_[0.,1.,(np.arange(151)+.381)/151,
                    np.arange(spans+1)/spans,np.arange(spans+1)/spans-1e-5,
                    np.arange(spans+1)/spans+1e-5],0,1))
    rows=np.asarray(rings["rows"],float)
    rows=rows[rows[:,0]<=np.pi/3+1e-12]
    critical=[]
    for col in (13,14):
        mask=np.diff(np.sign(np.diff(rows[:,col])))!=0
        critical.extend(rows[1:-1,0][mask])
    # Preserve both sides of the prominent turning layers independently of the
    # number of optimizer collocation sites. Cap noise-generated extrema only
    # after ordering them by the actual local second difference in q and b.
    if len(critical)>128:
        score=abs(np.diff(rows[:,13],2))+abs(np.diff(rows[:,14],2))
        critical=list(rows[1:-1,0][np.argsort(score)[-128:]])
    u=np.unique(np.clip(np.r_[0.,np.pi/3,(np.arange(193)+.617)*np.pi/(3*193),
                               critical],0,np.pi/3))
    best={"gram":0.,"curvature":0.,"area_min":float("inf"),"W_support_min":float("inf"),
          "R317_mixed_upper_sample":0.,"R317_norm_upper_sample":0.}
    for first in range(0,len(t),12):
        tb=t[first:first+12]
        model=api.Connector(setup,tb,u,spans,modes)
        xyz,_,peak,_,directions=api.band.arrays(model,x,setup.target(tb))
        P,V,U,A,B,D,N,area=xyz
        rho=np.linalg.norm(P[:,:,:2],axis=2)
        lam=np.maximum(P[:,:,2]-.781,0.)
        support=-(P[:,:,0]*N[:,:,0]+P[:,:,1]*N[:,:,1]+lam*N[:,:,2])
        k=np.maximum(abs(directions[0][-1]),abs(directions[1][-1]))
        for name,array in (("gram",peak),("curvature",k)):
            idx=np.unravel_index(np.argmax(array),array.shape)
            value=float(array[idx])
            if value>best[name]:
                best[name]=value
                best[name+"_material_t_u"]=[float(tb[idx[0]]),float(u[idx[1]])]
        best["area_min"]=min(best["area_min"],float(area.min()))
        best["W_support_min"]=min(best["W_support_min"],float(support.min()))
        best["R317_mixed_upper_sample"]=max(best["R317_mixed_upper_sample"],
                                      float(np.hypot(2.194+rho,.233+abs(P[:,:,2])).max()))
        best["R317_norm_upper_sample"]=max(best["R317_norm_upper_sample"],float(np.linalg.norm(P,axis=2).max()))
    best["W_offset_margin_sample"]=best["W_support_min"]-.115
    best["radial_sites"]=len(t)
    best["angular_sites"]=len(u)
    # Six independent actual endpoint comparisons in the rotating material frame.
    # The finite left representative is defined by its saved M400 P,V,A modes.
    # Compare separately to the unfiltered physical table's Gauss-Weingarten jets.
    seam=[0.]*6
    native=[0.]*6
    filtered=[0.]*6
    for first in range(0,len(rows),64):
        row=rows[first:first+64]
        us=row[:,0]
        end=api.Connector(setup,np.array([0.,1.]),us,spans,modes)
        jets=[a.reshape(2,len(us),3) for a in end.jets(x,api.KEYS)]
        right=setup.point(setup.s1,us)
        q,b=row[:,14],row[:,13]
        n=1/q
        m=b/q
        ell=b*b/q-setup.mu2*q
        V,T,N=row[:,4:7],row[:,7:10],row[:,10:13]
        raw=[row[:,1:4],V,setup.f*T,ell[:,None]*N,
             setup.p*T+setup.f*m[:,None]*N,-setup.f*setup.p*V+setup.f**2*n[:,None]*N]
        for i,(a,j) in enumerate(api.KEYS):
            target=api.base.angular(setup.modes,us,j)@setup.left_coef[a]
            raw_i=api.base.rotate_to_cyl(raw[i],us)
            seam[i]=max(seam[i],float(np.linalg.norm(jets[i][0]-target,axis=-1).max()))
            native[i]=max(native[i],float(np.linalg.norm(jets[i][1]-right[i],axis=-1).max()))
            filtered[i]=max(filtered[i],float(np.linalg.norm(target-raw_i,axis=-1).max()))
    best["left_sixjet_to_defined_M400"]=seam
    best["right_sixjet_to_actual_raw_prefix"]=native
    best["M400_left_to_unfiltered_GW_table"]=filtered
    best["independent_observer"]="shifted union of knots and physical sharp-angle sites; sampled"
    return best


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work",type=Path,required=True)
    parser.add_argument("--data",type=Path)
    arg=parser.parse_args()
    arg.work.mkdir(parents=True,exist_ok=True)
    work=Path(tempfile.mkdtemp(prefix="w585-r262-",dir=arg.work)).resolve()
    start=time.monotonic()
    recover=load("2ecf-r262-four-field-reconstruction")
    data=arg.data.resolve() if arg.data else work/"m12-prefix-data.npz.gz"
    if not arg.data:recover.fetch_blob(recover.PREFIX_BLOB,3112330,recover.PREFIX_SHA,data)
    if sha(data)!=recover.PREFIX_SHA:raise ValueError("Wrong original R262 payload")
    raw,proj=work/"w585-6144.json",work/"w585-6144-projected.json"
    srcs=["3f95_short_long_donor_physical.cjs","3f95_short_long_donor_project.cjs",
          "3f95_short_long_r262_window.py","3f95_short_long_r262_connector.py",
          "3f95_short_long_r262_ci.py","3f95_short_banded_bridge.py","3f95_short_curvature_bridge.py",
          "6a65-m12-global-common-cut-position-recovered.py","6a65-m12-weak-stress-recovered-v2.py"]
    source_commit=os.environ.get("SCIENTIFIC_COMMIT") or os.environ.get("GITHUB_SHA")
    if not source_commit:
        result=subprocess.run(["git","rev-parse","HEAD"],cwd=TOPIC,text=True,capture_output=True)
        source_commit=result.stdout.strip() if result.returncode==0 else "archive-with-file-hashes"
    emit("input",dict(source_sha={s:sha(HERE/s) for s in srcs},git=source_commit,numpy=np.__version__,scipy=scipy.__version__,
        node=subprocess.check_output(["node","-p","JSON.stringify(process.versions)"],text=True).strip(),
        data_sha=sha(data),data_blob=recover.PREFIX_BLOB,physical_parent="raw original prefix; C=W=0; distinct from 5778"))
    subprocess.run(["node",str(HERE/srcs[0]),"6144",".2","1.75",str(raw)],check=True)
    subprocess.run(["node",str(HERE/srcs[1]),str(raw),str(proj)],check=True)
    packet=json.loads(proj.read_text())
    emit("projected_rim",dict(raw_sha=sha(raw),projected_sha=sha(proj),scale=packet["scale"],
         initial_tilt_change=packet["tiltShift"],initial_radius_change=packet["positionShift"],
         reflection_residual=packet["discrepancy"],raw_monodromy=packet["sectorClosure"]))
    api=load("3f95_short_long_r262_connector")
    from types import SimpleNamespace
    common=dict(start=.77,end=1.24,shift=-.04,width=.30,decay=1.2,kw=.02,kappa=8.25,
                weight=4.,damping=.001,inlet_modes=400,ring=proj,data=data)
    setup=api.Setup(SimpleNamespace(**common))
    uc=np.linspace(0,np.pi/3,769)
    initial=api.base.angular(setup.modes,uc,0)@setup.left_coef[0]
    final=setup.point(setup.s1,uc)[0]
    delta=final-initial
    dist=np.linalg.norm(delta,axis=1)
    horizontal=np.linalg.norm(delta[:,:2],axis=1)
    if horizontal.max()<setup.L:
        depth=np.sqrt(setup.L**2-horizontal**2)
        center=setup.height-delta[:,2]
        shift_interval=[float(np.max(center-depth)),float(np.min(center+depth))]
    else:shift_interval=None
    emit("physical_meridian_chords",dict(max_chord=float(dist.max()),material_length=setup.L,
         worst_u=float(uc[dist.argmax()]),lower_strain_from_sample=max(0.,float((dist.max()/setup.L)**2-1)),
         necessary_shift_interval_sample=shift_interval))
    emit("fixed_target",dict(source=setup.ring_sha,physical_m12_window=[setup.s0,setup.s1],
            scale=setup.scale,length=setup.L,axial_shift=setup.height,entrance_width=setup.width,
            f0=setup.f,p0=setup.p,fpp0=setup.mu2*setup.f,native_f_at_start=setup.f/setup.scale,
            target="E=1,Fsu=0,f=scale*fNative + (1-S(min(x/.30,1)))*[(p0-pN)x+(fpp0-fppN/scale)x^2/2], x=L*t",
            phase="entire R341 0<=eta<=1.15 via material rotation; displayed ring/bridge only"))
    seed=None
    for label,spans,modes,nr,nu,steps in (("coarse",14,10,51,61,32),("fine",28,17,97,103,36)):
        out=work/(label+".npz")
        args=dict(common,output=out,seed=seed,spans=spans,modes=modes,radial=nr,angles=nu,steps=steps)
        # Keep full per-step scalars on this runner; publish compact records in stdout.
        cmd=[sys.executable,str(HERE/"3f95_short_long_r262_connector.py")]
        for k,v in args.items():
            if v is not None:cmd.extend(["--"+k.replace("_","-"),str(v)])
        proc=subprocess.run(cmd,capture_output=True,text=True)
        if proc.returncode:
            print(proc.stderr,flush=True)
            raise RuntimeError(f"{label} solve returned {proc.returncode}")
        trace=[json.loads(s) for s in proc.stdout.splitlines() if s.startswith("{")]
        if not trace or not out.is_file():raise ValueError("No actual saved solve")
        emit(label+"_solve",dict(first=trace[0],last=trace[-1],best_peak=min(x["gram"] for x in trace),
             accepted=len(trace)-1,field_sha=sha(out),params={k:v for k,v in args.items()
                             if k not in ("output","seed","ring","data")}))
        emit(label+"_independent",dict(field_sha=sha(out),**observe(api,setup,out,packet)))
        seed=out
    emit("scope",dict(seconds=time.monotonic()-start,no_binary_output=True,
        status="finite new actual W585-to-raw-R262 bridge only; no continuous Gram, no full closed reach, no 5778 transfer"))


if __name__=="__main__":main()
