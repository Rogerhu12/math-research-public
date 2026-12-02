"""Compare two real arithmetic interpretations of the same saved stage Jacobian entries."""
import argparse
import json
import subprocess
import tempfile
from decimal import Decimal, localcontext
from pathlib import Path

import numpy as np
from scipy.linalg import qr, solve
from threadpoolctl import threadpool_limits

from native_grassmann import digest, original_system


def run(args):
    records,rho,_,_,_,far,_,identity=original_system(args.native,args.root,args.wire,args.reference_native or args.native)
    m=len(far); n=len(records)
    args.out.mkdir(parents=True,exist_ok=False)
    source=Path(__file__).with_name("native_ratio_graph.cpp")
    with tempfile.TemporaryDirectory() as temp:
        binary=Path(temp)/"ratio-chart"
        subprocess.run(["g++","-O2","-std=c++17",f"-DHELD_MODES={m}","-DHELD_QUAD=1",
                        str(source),"-lquadmath","-o",str(binary)],check=True)
        proc=subprocess.Popen([str(binary),str(n),str(args.out)],stdin=subprocess.PIPE)
        def send(a):
            proc.stdin.write(np.ascontiguousarray(a).tobytes())
        def chart(v, i):
            indices=np.arange(m) if i==0 else qr(v.T,mode="economic",pivoting=True,check_finite=False)[2][:m]
            send(np.asarray(indices,dtype="<i4"))
            return solve(v[indices].T,v.T,check_finite=False).T
        try:
            send(far)
            frame=chart(np.vstack((np.eye(m),np.diag(far))),n)
            for i in reversed(range(n)):
                raw=records["jac"][i,:2*m].copy()
                send(np.array([rho[i]],dtype="<f8"))
                send(raw)
                raw[m:]/=rho[i]
                frame=chart(raw@frame,i)
            proc.stdin.close()
            if proc.wait()!=0:
                raise RuntimeError("comparison of original row assemblies failed")
        finally:
            if proc.poll() is None:
                proc.kill()
                proc.wait()
    files=[args.out/x for x in ("graph-assembled-decimal.txt","graph-raw-decimal.txt")]
    if args.previous_graph:
        assert digest(files[0])==digest(args.previous_graph)
    with localcontext() as ctx:
        ctx.prec=60
        base,new=[[Decimal(x) for x in p.read_text().splitlines()] for p in files]
        differences=[b-a for a,b in zip(base,new,strict=True)]
        assert len(differences)==m*m
        ij=max(range(len(differences)),key=lambda j:abs(differences[j]))
    result=dict(**identity,graph_order=m,stages=n,finite_accepted_root_unchanged=True,
                assembled_chart_graph=digest(files[0]),raw_division_chart_graph=digest(files[1]),
                largest_raw_minus_assembled_at=list(divmod(ij,m)),
                largest_raw_minus_assembled_signed=str(differences[ij]),
                source=digest(source),shared_full_tangent_source=digest(source.with_name("native_grassmann.cpp")))
    (args.out/"return.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("native","root","wire","out"):
        p.add_argument("--"+name,required=True,type=Path)
    p.add_argument("--previous-graph",type=Path)
    p.add_argument("--reference-native",type=Path)
    with threadpool_limits(limits=1):
        run(p.parse_args())
