"""Signed energy of the original WVC variable-coefficient low193 finite ODE."""
import argparse
import ast
from fractions import Fraction
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile

HISTORICAL = "8901ab490f31958cca3a1f08c21eed676cde94ea"
TOP = Path("topics/visible-flex-exact-nearby")
MANIFEST = TOP/"notes/2026-11-28-full-physical-multiple-shooting-inputs.json"
MANIFEST_SHA = "fb7f1470d9c7f3ad9463a2135d4864be4f97bac1e89966575423cf3f7496de9d"
CUTOFFS = (1,5,9,17,33,49,65,81,89,96)
SHARDS = 4
MEAN_PROFILES = tuple((c,k) for c in (Fraction(1,4),Fraction(1),Fraction(4)) for k in (Fraction(1,2),Fraction(2),Fraction(8)))


def checked(test, why):
    if not test:
        raise ValueError(why)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def module(path):
    spec = importlib.util.spec_from_file_location(path.stem,path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def original_context(root,temp):
    def git(*args,check_return=True,binary=False):
        return subprocess.run(["git",*args],cwd=root,check=check_return,capture_output=True,text=not binary)

    checked(git("rev-parse","HEAD").stdout.strip()==HISTORICAL,"immutable scientific checkout")
    raw = (root/MANIFEST).read_bytes()
    checked(digest(raw)==MANIFEST_SHA,"whole original manifest")
    manifest = json.loads(raw)
    specs = {r["role"]:r for r in manifest["files"]}
    def load(role):
        desc = specs[role]
        p = root/desc["path"]
        data = p.read_bytes()
        checked(digest(data)==desc["sha256"] and len(data)==desc["bytes"],role)
        return module(p)
    worker = load("worker")
    # Reuse only the original byte restoration. The old public worker and
    # all old MSS/TF/GG scientific entry points are never invoked.
    node, = [n for n in ast.walk(ast.parse(Path(worker.__file__).read_text()))
             if isinstance(n,ast.FunctionDef) and n.name=="restore"]
    def fetch_commit(commit):
        if git("cat-file","-e",commit+"^{commit}",check_return=False).returncode:
            git("fetch","--no-tags","--depth=1","--filter=blob:none","origin",commit)
    scope = dict(vars(worker),root=root,temporary=temp,manifest=manifest,state={},
                 git=git,fetch_commit=fetch_commit)
    exec(compile(ast.Module(body=[node],type_ignores=[]),worker.__file__+"#historical-restoration","exec"),scope)
    args = scope["restore"]()
    files = dict(zip(args[::2],args[1::2]))
    core = load("readonly_core")
    reader = load("readonly_admission")
    admitted = reader.admit(root,root/MANIFEST,MANIFEST_SHA,files["--native"],files["--native-receipts"],
        files["--candidate-index"],files["--centre-repair"],files["--root-germ"],files["--root-budget"],core)
    checked(len(admitted["admission"]["checks"])==18 and all(r["passed"] for r in admitted["admission"]["checks"]),
            "original 18 checks")
    import flint
    checked(platform.python_version()=="3.12.14" and flint.__version__=="0.9.0","original directed backend")
    flint.ctx.prec = 320
    api = load("science").NumericalAPI(flint)
    km,assembly,collar,reference,green,refined,child = map(load,("kernel_math","assembly_math","collar_math",
        "reference_math","low_centre_verified_green_math","low_centre_refined_green_math","true_low193_whole_child_coefficients"))
    old = {}
    for key,value in admitted["same_operator_records"].items():
        if key in ("G_c","L_c_raw"):
            q=Fraction(value)
            value=api.rational(q.numerator,q.denominator)
        else:
            value=api.old_interval(value)
        old[key]=api.upper(value)
    identity = digest(core.canonical(admitted["same_operator_records"]))
    checked(identity=="f1ec45f0f3ddb6ded2856ccc24b04528743aacfbfbfb62a04bb0c39a075ef55b","all 29 same-operator inputs")
    original = assembly.prepare_complete_kernel_context(api,km,reference,collar,admitted,
        admitted["completed_tracefree_inputs"]["complete_original_candidate"],old,core.signed_display_centre,lambda *_:None)
    saved = json.loads((root/specs["completed_signed_loop_actual_readonly"]["path"]).read_text())
    checked(saved["reference_identity"]==original.reference_identity,"same full signed WVC low193")
    counts = saved["certificate"]["refinement"]["counts"]
    checked(len(counts)==155 and sum(counts)==1424,"same physical partition")
    flint.ctx.prec=384
    ctx = refined.RefinedContext(original,counts)
    provider = child.WholeChildSignedCoefficientProvider(api,km,green,assembly,collar,
        admitted,original,ctx,ctx.domain.to_parent_box)
    roots = tuple(map(Fraction, admitted["literals"]["rstar_interval"]))
    checked(roots==(Fraction(1191984371497,5000000000000),Fraction(2383968743003,10000000000000)),"both actual root bounds")
    return flint,api,green.HEAD,ctx,provider,roots


def radial_form(api,A,cover,roots):
    # Q = [[0,Id],[Id,b Id]] on all original nonmean pairs.
    lo=max(Fraction(0),cover[0]-roots[1]); hi=max(Fraction(0),cover[1]-roots[0])
    def b(s):
        return s/(8*(Fraction(1,64)+s))
    def db(s):
        return 1/(512*(Fraction(1,64)+s)**2)
    def arb_q(q):
        return api.rational(q.numerator,q.denominator)
    bval=api.interval(arb_q(b(lo)),arb_q(b(hi)))
    bder=api.interval(arb_q(db(hi)),arb_q(db(lo)))
    # Interleave (u_j,v_j), omitting the single mean only in this explicitly compressed equation.
    order=[a for j in range(1,97) for a in (j-1,96+j)]
    E=[]
    for i,a in enumerate(order):
        mate=order[i^1]
        E.append([A.values[mate][b]+(bval*A.values[a][b] if i%2 else 0) for b in order])
    form = [[E[i][j]+E[j][i]+(bder if i==j and i%2 else 0)
             for j in range(192)] for i in range(192)]
    return form,bval,order


def lower_bound(flint,np,raw,m):
    start=2*(m-1)
    B=[row[start:] for row in raw[start:]]
    n=len(B)
    # Gershgorin on the actual intervals, after signed assembly.
    def gersh(rows):
        return min((row[i].lower()-sum((abs(v).upper() for j,v in enumerate(row) if j!=i),flint.arb(0))).lower()
                   for i,row in enumerate(rows))
    lo=gersh(B)
    if lo<=0:
        mid=np.array([[float(x.mid()) for x in row] for row in B],dtype=float)
        lam=float(np.linalg.eigvalsh(mid)[0])
        shift=lam-1e-8*max(1.,float(np.max(np.sum(abs(mid),axis=1))))
        try:
            factor=np.linalg.cholesky(mid-shift*np.eye(n))
        except np.linalg.LinAlgError:
            factor=None
        if factor is not None:
            L=flint.arb_mat([[float(v) for v in row] for row in factor])
            residual=flint.arb_mat(B)-L*L.transpose()
            candidate=gersh([[residual[i,j] for j in range(n)] for i in range(n)])
            lo=max(lo,candidate)
    checked(lo.is_finite(),"full signed-form lower bound")
    return math.nextafter(float(lo.lower()),-math.inf)


def whole_mean_bounds(flint,np,api,A,form,bval,order,cover,gnum):
    """Border the signed 192-form by the actual independent state mean."""
    if gnum<=0:
        return {profile:None for profile in MEAN_PROFILES}
    g=flint.arb(gnum)
    H=flint.arb_mat(form)
    mid=np.array([[float(x.mid()) for x in row] for row in form])
    rhs=[]; diag=[]
    for c,k in MEAN_PROFILES:
        def q(v):
            return api.rational(v.numerator,v.denominator)
        sigma=q(c)*api.interval(q(k*(cover[0]-Fraction(25,8))),q(k*(cover[1]-Fraction(25,8)))).exp()
        rhs.append([A.values[order[i^1]][96]+(bval*A.values[row][96] if i%2 else 0)
                    +sigma*A.values[96][row] for i,row in enumerate(order)])
        diag.append(sigma*(q(k)+2*A.values[96][96]))
    proposal=np.linalg.solve(mid,np.array([[float(x.mid()) for x in row] for row in rhs]).T)
    z=flint.arb_mat([[float(x) for x in row] for row in proposal])
    hz=H*z
    bounds={}
    for k,profile in enumerate(MEAN_PROFILES):
        b=rhs[k]
        zz=[z[j,k] for j in range(192)]
        delta=(diag[k]+sum((x*(hz[j,k]-2*b[j]) for j,x in enumerate(zz)),api.zero)).lower()
        err2=sum((abs(b[j]-hz[j,k]).upper()**2 for j in range(192)),api.zero).upper()
        det=(g*delta-err2).lower()
        if delta<=0 or det<=0:
            bounds[profile]=None
            continue
        zn=sum((x*x for x in zz),api.zero).sqrt().upper()
        low=(det/((g+delta)*(1+zn)**2)).lower()
        bounds[profile]=math.nextafter(float(low),-math.inf) if low>0 else None
    return bounds


def main():
    a=argparse.ArgumentParser()
    a.add_argument("--original-repo",required=True,type=Path)
    a.add_argument("--shard",required=True,type=int)
    g=a.parse_args()
    checked(0<=g.shard<SHARDS,"a single disjoint shard")
    root=g.original_repo.resolve()
    sys.path.insert(0,str(root/TOP/"scripts"))
    with tempfile.TemporaryDirectory(dir=os.getenv("RUNNER_TEMP")) as t:
        flint,api,head,ctx,provider,roots=original_context(root,Path(t))
        import numpy as np
        checked(np.__version__=="2.3.5","proposal backend")
        first=1424*g.shard//SHARDS
        end=1424*(g.shard+1)//SHARDS
        minima={m:math.inf for m in CUTOFFS}
        passed={m:0 for m in CUTOFFS}
        worst={m:None for m in CUTOFFS}
        mean_min={p:math.inf for p in MEAN_PROFILES}; mean_pass={p:0 for p in MEAN_PROFILES}
        first_unpaid={p:None for p in MEAN_PROFILES}
        h=hashlib.sha256(b"R150-physical-quadratic-form-v1\\0").digest()
        for i in range(first,end):
            box=ctx.domain.whole_cell_box(i)
            cover=tuple(ctx.domain.exact_physical_cover(box))
            A=provider.centre_matrix(head,head,box)
            checked(A.shape==(193,193),"actual unaltered low193 coefficient")
            form,bval,order=radial_form(api,A,cover,roots)
            lower=-math.inf
            records=[]
            for m in CUTOFFS:
                if lower<=0:
                    lower=max(lower,lower_bound(flint,np,form,m))
                # Principal restriction preserves the certified lower bound.
                passed[m]+=int(lower>0)
                if lower<minima[m]:
                    minima[m],worst[m]=lower,i
                records.append(lower.hex())
            means=whole_mean_bounds(flint,np,api,A,form,bval,order,cover,float.fromhex(records[0]))
            mean_record=[]
            for p,val in means.items():
                good=val is not None and val>0
                if good:
                    mean_pass[p]+=1
                    mean_min[p]=min(mean_min[p],val)
                elif first_unpaid[p] is None:
                    first_unpaid[p]=i
                mean_record.append(val.hex() if good else None)
            h=hashlib.sha256(h+json.dumps([i,records,mean_record],separators=(",",":")).encode()).digest()
            if (i-first+1)%40==0:
                print("ENERGY_PROGRESS",i+1,passed,flush=True)
        ans=dict(first=first,end=end,shard=g.shard,all_cells=end-first,passed=passed,worst_cell=worst,
                 lower_hex={m:x.hex() for m,x in minima.items()},signed_row_chain=h.hex(),
                 original_rstar=list(map(str,roots)),old_targets_called=0)
        ans["whole193_mean_profiles"]=[dict(c=str(p[0]),k=str(p[1]),positive_cells=mean_pass[p],
            first_unpaid=first_unpaid[p],minimum_paid_lower_hex=mean_min[p].hex() if mean_pass[p] else None)
            for p in MEAN_PROFILES]
        print("R150_ENERGY",json.dumps(ans,separators=(",",":"),sort_keys=True),flush=True)


if __name__=="__main__":
    main()
