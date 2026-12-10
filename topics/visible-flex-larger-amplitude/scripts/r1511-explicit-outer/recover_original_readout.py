"""Read completed original R1511 b12 arrays; never run an optimizer or IVP.
The original reports failed JSON serialization after finite-curvature NaNs.
Every original NPZ and checkpoint is retained; this producer repairs only
the necessary geometric readout and preserves the failed direct determinant.
"""
import ast,hashlib,json,math,os,warnings
from pathlib import Path
import numpy as np
import mpmath as mp
ROOT=Path(os.environ["ORIGINAL_DIRECTORY"])
OUT=Path(os.environ.get("LARGER_RESULT_DIR","result"))
OUT.mkdir(parents=True,exist_ok=True)
case=os.environ["SCIENCE_INPUT"]
assert case in ("n3-b12","n4-b12")
n0=int(case[1])
parent=ROOT/"actual_r1511_outer.py"
raw=parent.read_bytes()
assert len(raw)==14032 and hashlib.sha1(b"blob 14032\0"+raw).hexdigest()=="0a70e12a293c8ae62aef4a8cd343c671a1e160f9"
continued=(ROOT/"stable_original_continuation.py").read_bytes()
assert len(continued)==12726 and hashlib.sha1(b"blob 12726\0"+continued).hexdigest()=="3c60f3fdf5a447b14019a7514cec7e920e17a5c1"
tree=ast.parse(raw.decode())
node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=="finite_first_field")
literal=ast.get_source_segment(raw.decode(),node)
assert literal.count("det=E*G-F*F")==1
old_namespace={"np":np}
exec(compile(literal,"original-finite-first-field-only","exec"),old_namespace)
corrected=literal.replace("def finite_first_field(","def corrected_finite_first_field(")
corrected=corrected.replace("    q=2*np.pi*np.arange(nq)/nq",
    "    r,w,k,fs,fps=(np.asarray(v,dtype=np.longdouble) for v in (r,w,k,fs,fps))\n"
    "    q=2*np.arccos(np.longdouble(-1))*np.arange(nq,dtype=np.longdouble)/nq")
corrected=corrected.replace("det=E*G-F*F","det=area*area")
corrected=corrected.replace("    return dict(epsilon=epsilon",
    "    finite=np.isfinite(C)\n"
    "    worst=np.unravel_index(np.argmax(np.where(finite,C,-np.inf)),C.shape)\n"
    "    return dict(worst_sample=[int(v) for v in worst],nonfinite_curvature_samples=int(np.count_nonzero(~finite)),"
    "minimum_cross_area_squared=float(det.min()),epsilon=epsilon")
new_namespace={"np":np}
exec(compile(corrected,"cross-area-long-double-readout-only","exec"),new_namespace)
original=old_namespace["finite_first_field"]
fixed=new_namespace["corrected_finite_first_field"]
def clean(v):
    if isinstance(v,dict):return {str(k):clean(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)):return [clean(x) for x in v]
    if isinstance(v,(float,np.floating)):
        x=float(v)
        return x if math.isfinite(x) else {"nonfinite":str(x)}
    if isinstance(v,np.integer):return int(v)
    return v
def file_identity(path):
    data=path.read_bytes()
    return dict(name=path.name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
def vector(a,b,c):return mp.matrix([a,b,c])
def dot(a,b):return sum(a[i]*b[i] for i in range(3))
def cross(a,b):return vector(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def high_precision_point(r0,w0,k0,f0,fp0,epsilon,angular_index,nq=192):
    mp.mp.dps=90
    r,w,k,ep=map(mp.mpf,[float(r0),float(w0),float(k0),float(epsilon)])
    q=2*mp.pi*int(angular_index)/nq
    er=vector(mp.cos(q),mp.sin(q),0);et=vector(-mp.sin(q),mp.cos(q),0);ez=vector(0,0,1)
    XR=er+w*ez;XQ=r*et;XRR=w*k*ez;XRQ=et;XQQ=-r*er
    for i,j in enumerate([2,3]):
        f=mp.mpf(float(f0[i]));fp=mp.mpf(float(fp0[i]))
        fpp=k*(j*j*f/r-fp)
        aa=w*(r*fp-j*j*f)/(j*j-1)
        ap=-w*fp;app=-w*k*fp-w*fpp
        co=mp.cos(j*q);si=mp.sin(j*q)
        XR+=ep*(ap*co*er-ap*si*et/j+fp*co*ez)
        XQ+=ep*(-(mp.mpf(j)-mp.mpf(1)/j)*aa*si*er-j*f*si*ez)
        XRR+=ep*(app*co*er-app*si*et/j+fpp*co*ez)
        XRQ+=ep*(-(mp.mpf(j)-mp.mpf(1)/j)*ap*si*er-j*fp*si*ez)
        XQQ+=ep*(-(j*j-1)*aa*co*er-(mp.mpf(j)-mp.mpf(1)/j)*aa*si*et-j*j*f*co*ez)
    E=dot(XR,XR);F=dot(XR,XQ);G=dot(XQ,XQ)
    N=cross(XR,XQ);det=dot(N,N);area=mp.sqrt(det);N=N/area
    e=dot(N,XRR);ff=dot(N,XRQ);gg=dot(N,XQQ)
    trace=(G*e-2*F*ff+E*gg)/det
    gauss=(e*gg-ff*ff)/det
    disc=mp.sqrt(max(mp.mpf(0),trace*trace-4*gauss))
    C=max(abs((trace+disc)/2),abs((trace-disc)/2))
    return dict(decimal_precision=90,r=float(r),angular_index=int(angular_index),
        cross_area=mp.nstr(area,40),principal_curvatures=[mp.nstr((trace+disc)/2,40),mp.nstr((trace-disc)/2,40)],
        max_abs_curvature=mp.nstr(C,40),metric_determinant_identity_error=mp.nstr(abs(E*G-F*F-det),12),
        scope="Independent arithmetic at one actual saved-array sample; not a directed proof or a global bound.")
result=ROOT/"result"
stage=result/"all-original-stage-checkpoints.jsonl"
records=[json.loads(line) for line in stage.read_text().splitlines() if line.strip()]
core={d["j"]:d["end"] for d in records if d.get("stage")=="propagate_return" and d.get("number") in (2,4)}
assert set(core)=={2,3}
completed=json.loads((result/"completed-original-words.json").read_text())
all_rows=[]
source_inputs=[file_identity(parent),file_identity(ROOT/"stable_original_continuation.py"),file_identity(stage),
    file_identity(result/"stable-evaluation-audit.json"),file_identity(result/"completed-original-words.json")]
for word,seed in enumerate([[0.,0.,0.,0.],[6.,-6.,6.,-6.],[-6.,6.,-6.,6.]]):
    candidates=list(result.glob("n%d-b1e-12-word%d-original.npz"%(n0,word)))
    assert len(candidates)==1,(case,word,candidates)
    npz=candidates[0]
    with np.load(npz,allow_pickle=False) as a:
        r,w,k,f,fp,alpha=[a[name].copy() for name in ("r","w","k","f","fp","alpha")]
    check_path=result/("word%d-latest-evaluation.json"%word)
    checkpoint=json.loads(check_path.read_text())
    assert checkpoint["original_seed"]==seed and checkpoint["word"]==word
    saved=next(d for d in completed if d["seed"]==seed)
    index=np.flatnonzero(r==.609)
    assert len(index)==1
    idx=int(index[0])
    angles=np.arctan2(fp[:,idx],f[:,idx])
    seams=[abs(math.sin(float(angles[i])-core[j][0])) for i,j in enumerate([2,3])]
    fpp=np.stack([k*(j*j*f[i]/r-fp[i]) for i,j in enumerate([2,3])])
    row=dict(word=word,seed=seed,accepted_alpha_from_original_npz=alpha.tolist(),
        original_unique_evaluations=checkpoint["evaluation"],
        original_record=saved,
        original_array=file_identity(npz),original_last_evaluation=file_identity(check_path),
        actual_fixed_core_cauchy_seam_relative=seams,
        mode_max_abs=[float(np.max(np.abs(v))) for v in f],
        mode_max_abs_radial_derivative=[float(np.max(np.abs(v))) for v in fp],
        mode_max_abs_second_radial_derivative=[float(np.max(np.abs(v))) for v in fpp],
        original_last_evaluation_alpha_is_not_assumed_to_equal_accepted_alpha=True,
        finite_first_field=[])
    for ep in [-.01,-.03,-.06,-.1]:
        with np.errstate(divide="ignore",invalid="ignore",over="ignore"):
            legacy=original(r,w,k,f,fp,ep)
            stabilized=fixed(r,w,k,f,fp,ep)
        ri,qi=stabilized["worst_sample"]
        high=high_precision_point(r[ri],w[ri],k[ri],f[:,ri],fp[:,ri],ep,qi)
        row["finite_first_field"].append(dict(epsilon=ep,
            original_direct_gram_determinant_readout=clean(legacy),
            cross_area_long_double_readout=clean(stabilized),
            independent_90_digit_worst_sample=high))
    all_rows.append(row)
    print("RECOVERED_ORIGINAL_WORD",json.dumps(clean(dict(case=case,word=word,
        evaluations=row["original_unique_evaluations"],alpha=alpha.tolist(),seams=seams,
        second_jets=row["mode_max_abs_second_radial_derivative"],
        first_phase=row["finite_first_field"][0])),allow_nan=False),flush=True)
report=dict(case=case,scope="Necessary readout recovery only. All six original b12 optimizers already completed. No optimizer, differential-equation solver or original science budget is rerun.",
    original_run=48492355322,
    original_artifact=int(os.environ["ORIGINAL_ARTIFACT"]),
    original_zip_sha256=os.environ["ORIGINAL_ZIP_SHA256"],
    source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    extended_float_mantissa=int(np.finfo(np.longdouble).nmant),
    original_stage_core_targets=core,
    evaluation_audit=json.loads((result/"stable-evaluation-audit.json").read_text()),
    source_and_checkpoint_inputs=source_inputs,
    words=all_rows,
    interpretation="Nonzero Cauchy seams and enormous actual first-field Gram errors remain failures of these frozen words. The cross-product determinant identity repairs cancellation, not the surface. True infinite endpoint lines, nonlinear same-g geometry, the missing regions and closed-body reach are still open.")
path=OUT/"complete-original-b12-readout-recovery.json"
path.write_text(json.dumps(clean(report),indent=2,allow_nan=False)+"\n")
print("READOUT_RECOVERY_RECEIPT",json.dumps(file_identity(path)),flush=True)
