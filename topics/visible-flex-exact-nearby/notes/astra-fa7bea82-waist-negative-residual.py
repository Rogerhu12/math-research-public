"""Directed residual of an R200 negative 192-mode trial segment after the R210 root union.

Run the restoration stages first. Shards start and end at saved R200 anchors.
All verification is local with pinned original symbolic inputs and no remote target calls.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import platform
import sys
import tempfile
from fractions import Fraction as F
from importlib.metadata import version
from pathlib import Path


def module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def require(test, message):
    if not test:
        raise ValueError(message)


def context(repo, work):
    top = repo/"topics/visible-flex-exact-nearby"
    restore = module(Path(__file__).with_name("astra-fa7bea82-waist-restore-inputs.py"), "waist_restore")
    r210 = module(top/"scripts/fourfold_codazzi_complete192_first_root_residual.py", "waist_r210")
    v = module(repo/r210.VOL, "waist_volume")
    b = module(repo/v.BASE, "waist_field")
    dense = module(repo/r210.DENSE, "waist_dense")
    orig = module(top/"scripts/fourfold_codazzi_finite_whole_cayley_waist.py", "waist_nominal")
    owner = restore.manifest(repo, restore.OWNER, restore.OWNER_SHA)
    roles = {item["role"]:item for item in owner["files"]}
    source = (work/"source").resolve()
    admit_owner = module(source/roles["science"]["path"], "waist_source_owner")
    raw = restore.git(repo, "show", restore.PIN+":"+restore.OWNER)
    admitted = admit_owner.admit(source, raw, restore.OWNER_SHA, source/"original-row-parts-index.json")[-1]
    for k, val in {r210.VOL:"6549bb5ec052619a6954807bb800a49a3800252fccbca5d6aa2104e6b0920d1f",
                   r210.DENSE:"bc551e035256cc97a109106ab0396dd83b1a0a7c74e9ebea685f06b497a0e224",
                   v.BASE:"bd7caf54ae1b6ed219fa5e6dba6b5629005ae64ece1e3e4ca7b39e0394819e8a",
                   r210.OWN:"270366cd50e7204853ada2da2d10452b74e465e35d9536a3bfc880e16b84e1ea",
                   restore.TOP+"scripts/fourfold_codazzi_finite_whole_cayley_waist.py":"cb8e3e5e30658f45a147db0ff825f3fc81b04bf45507d191607d548d48b4e569"}.items():
        require(restore.sha((repo/k).read_bytes()) == val, "pinned physical science "+k)
    import numpy as np
    import flint
    require(platform.python_version() == "3.12.14" and version("numpy") == "2.3.5"
            and version("python-flint") == "0.9.0" and version("scipy") == "1.17.0"
            and os.environ.get("OPENBLAS_CORETYPE") == "Haswell"
            and all(os.environ.get(k) == "1" for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS")),
            "original certified arithmetic environment")
    flint.ctx.prec = 320
    with tempfile.TemporaryDirectory(dir=work) as tmp:
        data = b.make_context(np, flint, source, Path(tmp), owner, roles, admitted)
    c,tc,pos,_,helper,base,direction,offs,rows,read,chosen,identity = data
    field = module(source/roles["wss_carrier"]["path"], "waist_partition")
    plan = field.partition(helper, rows, base, direction)
    wholehash = restore.sha(restore.canonical([[i,t,str(l),str(r)] for i,t,l,r in plan]))
    require(wholehash == "1d5b40e32b82f1db5e82a6a66c15b7dc9eb4f43a335c61e7ff27a5101300711f", "complete true partition")
    return r210,v,b,dense,orig,np,c,tc,pos,helper,base,direction,offs,rows,read,plan,list(reversed(chosen))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument("--stop", type=int, required=True)
    parser.add_argument("--columns", type=int, nargs=2, default=[0,128])
    args = parser.parse_args()
    repo,work = args.repo.resolve(), args.work.resolve()
    r210,v,b,dense,orig,np,c,tc,pos,helper,base,direction,offs,rows,read,plan,neg = context(repo,work)
    s,t = args.start,args.stop
    j0,j1 = args.columns
    require(32 <= s < t <= 3073 and 0 <= j0 < j1 <= 128, "disjoint unreceived domain and original inputs")
    anchors = work/"anchors/negative_state_192"
    cuts = {int(p.stem) for p in anchors.glob("*.bin")}
    require(s in cuts and t in cuts and len(neg) == 3073, "the real R200 chart endpoints")
    angular = b.Angular(c,tc)
    orig.N = 192

    class Nominal192(orig.Nominal):
        grid = 1024

    nominal = None
    if any(i not in cuts for i in range(s+1,t)):
        nominal = Nominal192(np,rows,base,offs,helper,read)
    def anchor(i):
        body = (anchors/(str(i)+".bin")).read_bytes()
        state = np.frombuffer(body,dtype="<f8").reshape(385,128)[:,j0:j1].copy()
        require(np.isfinite(state).all(), "original finite state at cut "+str(i))
        return state
    y = anchor(s)
    weights = []
    for p in (-c.exact(2)/3,c.exact(-1)):
        vals = [c.arb_box((c.exact(1+16*int(j)**2).log()*p).exp()) for j in c.modes]
        weights.append(c.Box(np.array([float(a.lo) for a in vals]),np.array([float(a.hi) for a in vals])))
    masks = r210.modal_masks(c)
    out = work/"residual"
    out.mkdir(exist_ok=True)
    file = out/("negative-%d-%d-%d-%d.jsonl"%(s,t,j0,j1))
    totals = {k:[F(0)]*(j1-j0) for k in ("raw","high97","mean","joint_root")}
    with file.open("x") as log:
        for i in range(s,t):
            row,piece,lo,hi = neg[i]
            width = hi-lo
            require(hi <= helper.NEGATIVE_CUT or lo >= helper.NEGATIVE_CUT, "original short/strict cut")
            near = lo >= helper.NEGATIVE_CUT
            op = angular.coeffs(pos,helper,base,direction,offs,rows[row],piece,lo,hi,read)
            end = anchor(i+1) if i+1 in cuts else orig.negative_step(np,nominal,neg[i],y)
            # Exact dyadic endpoints including the old graph state at every saved cut.
            states = r210.closed_centers(v,b,c,tc,op,y,end,width,-1)
            nodes = [hi-width*F(q,7) for q in range(8)]
            mat = v.lagrange(nodes,(lo+hi)/2,width/2)
            values = {key:[] for key in (("mixed",) if near else ("whole","primitive","mean"))}
            for left in range(0,j1-j0,8):
                right = min(left+8,j1-j0)
                pp = r210.poly(c,tc,mat,states,width/2,(lo+hi)/2,lo,None,left,right)
                dpp = [field.radial_derivative(c.exact(2/width)) for field in pp]
                g = tuple(angular.add(par,der,-act) for par,der,act in zip((-1,1),dpp,angular.apply(op,pp)))
                require(all(z.degree<=384 and z.error_degree<=384 for z in g), "full ordered source support")
                cost = r210.modal_costs(v,c,tc,g,masks,weights) if near else dense.observations(v,c,tc,g)
                for key in values:
                    values[key].extend(cost[key][0])
            for j in range(j1-j0):
                if near:
                    mix = width*values["mixed"][j]
                    fee = F("7.83")/F(".73524916")*mix
                    totals["raw"][j] += fee
                    totals["high97"][j] += fee
                    totals["mean"][j] += F("15.85")*mix
                    totals["joint_root"][j] += F("15.85")*mix
                else:
                    I,M,G = (width*values[k][j] for k in ("primitive","mean","whole"))
                    fee = min(F("3.24")*F("1.03")*(F("1.461990")*I+F(".275255")*M),F("2.055")*G)
                    totals["raw"][j] += fee
                    totals["high97"][j] += min(fee,F("8.22")/388*G)
                    totals["mean"][j] += F(".73524954")*F("3.24")*F("1.03")*(F("1.055655")*I+F("1.163902")*M)
            record = {"cell":i,"r":[str(lo),str(hi)],"root_window":near,"source":{k:list(map(str,val)) for k,val in values.items()},
                      "left_sha":hashlib.sha256(end.astype("<f8").tobytes()).hexdigest(),"right_sha":hashlib.sha256(y.astype("<f8").tobytes()).hexdigest()}
            log.write(v.canon(record).decode())
            log.flush()
            y = end
            print("Received negative cell",i,"of",t,"columns",j0,j1,flush=True)
    detail = {"range":[s,t],"columns":[j0,j1],"whole_partial_log_sha256":hashlib.sha256(file.read_bytes()).hexdigest(),
              "individual":{k:list(map(str,xs)) for k,xs in totals.items()}}
    receipt = file.with_suffix(".receipt.json")
    receipt.write_bytes(v.canon(detail))
    print("Scientific terminal",str(receipt),hashlib.sha256(receipt.read_bytes()).hexdigest(),flush=True)


if __name__ == "__main__":
    main()
