"""Recover all tangents of an existing true finite native shooting root in balanced coordinate charts."""
import argparse
import gzip
import hashlib
import importlib.util
import json
import mmap
import shutil
import struct
import subprocess
import tempfile
from decimal import Decimal
from pathlib import Path

import numpy as np
from scipy.linalg import qr, solve
from threadpoolctl import threadpool_limits


def read(path):
    return json.loads(path.read_text())


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def original_system(native, root, wire, reference):
    hist = read(root/"history.json")[-1]
    assert hist["fresh_jacobian"] and hist["norm"] == max(hist["blocks"].values()) < 1e-9
    assert min(hist["A"], hist["D"]) > 0
    source = root/"verified-state.npz"
    with np.load(source) as z:
        y = z["states"]
        height = z["physical_computational_H"]
    b = read(native/"binding.json")
    cfg = read(native/"runtime.json")
    ready = read(native/"ready.json")
    m, n = cfg["modes"], 144*cfg["depth"]
    k = 2*m
    assert y.shape == (n+1,k)
    q = np.asarray(b["computational_H"]) / ready["cut"]["radius"]**4
    assert np.array_equal(y[0,:m],q) and np.array_equal(height,q*ready["cut"]["radius"]**4)
    graph_path = reference/"graph.json"
    graph = read(graph_path)
    actual_binding = read(reference/"binding.json")
    for key in ("h","template","actual_graph","graph"):
        assert b[key] == actual_binding[key], key
    if (native/"graph.json").exists():
        assert digest(native/"graph.json") == digest(graph_path)
    else:
        assert read(root.parent/"circles/return.json")["input"]["graph"] == digest(graph_path)
    gains = np.asarray(graph["gains"])[:,0]
    g = np.asarray(graph["graphs"][-1],dtype="<f8")
    assert g.shape == (m,) and gains.shape == (n,)
    scales = np.empty(n+1)
    scales[0] = max(1e-250, max(abs(q)))
    for i in range(n):
        scales[i+1] = scales[i]/abs(gains[i])
    assert np.all(np.isfinite(scales)) and np.all(scales>0)

    packet = read(wire.with_suffix(".output.parallel.json"))
    assert packet["success"] and packet["with_jacobian"] and packet["stages"]==n and packet["modes"]==m
    assert packet["complete_output"]["sha256"] == digest(wire) == hist["output_sha256"]
    inp = wire.with_suffix(".input")
    assert packet["original_input"]["sha256"] == digest(inp)
    parser_path = reference/"native-source-template/parallel_native_batch.py"
    spec = importlib.util.spec_from_file_location("native_source_parser",parser_path)
    parser = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(parser)
    with inp.open("rb") as src, mmap.mmap(src.fileno(),0,access=mmap.ACCESS_READ) as mem:
        spans = parser.split_wire(mem)
        token = spans["token"].decode()
        assert spans["jac"] and (spans["count"],spans["modes"])==(n,m) and token==hist["input_fingerprint"]
        for i,(start,end) in enumerate(spans["spans"]):
            assert np.array_equal(np.frombuffer(mem[start+8:start+8+8*k],"<f8"),y[i+1])

    metadata = reference/"native-fields/static-metadata.json.gz"
    stage = json.loads(gzip.decompress(metadata.read_bytes()))["stages"]
    rho = np.array([s["portRatio"] for s in stage])
    assert np.array_equal([s["stage"] for s in stage],np.arange(n))
    dtype = np.dtype([("idx","<i4",(2,)),("ys","<f8",(k+2,)),
                      ("jac","<f8",(k+2,k)),("stats","u1",(64,))])
    with wire.open("rb") as src:
        header = src.read(88)
    assert header == b"VFN4OUT1"+struct.pack("<4i",1,m,n,1)+token.encode()
    records = np.memmap(wire,mode="r",offset=88,dtype=dtype)
    assert len(records)==n and np.array_equal(records["idx"][:,0],np.arange(n))
    assert np.all(records["idx"][:,1]==0)
    values = records["ys"][:,:k].copy()
    values[:,m:] /= rho[:,None]
    blocks = dict(shooting=float(np.max(abs(values-y[:-1])/scales[:-1,None])),
                  cut=float(np.max(abs(q-y[0,:m]))/scales[0]),
                  far=float(np.max(abs(y[-1,m:]-g*y[-1,:m]))/scales[-1]))
    assert blocks==hist["blocks"]
    provenance = dict(source_root=digest(source),native_binding=digest(native/"binding.json"),
                      native_graph=digest(graph_path),reference_stage_metadata=digest(metadata),
                      final_original_input=digest(inp),final_original_output=digest(wire),
                      original_fingerprint=token,field=b["annulus_sha256"],metric=b["annulus_geometry"],
                      original_blocks=blocks)
    return records,rho,y,height,scales,g,ready["cut"]["radius"],provenance


def run(native,root,wire,out,reference,precision):
    records,rho,y,height,scales,far,radius,identity=original_system(native,root,wire,reference)
    n,m=len(records),len(far)
    source=Path(__file__).with_name("native_grassmann.cpp")
    out.mkdir(exist_ok=False, parents=True)
    with tempfile.TemporaryDirectory(dir=out) as scratch:
        work=Path(scratch)
        binary=work/"native-grassmann"
        subprocess.run(["g++","-O2","-std=c++17",f"-DHELD_MODES={m}",f"-DHELD_QUAD={int(precision==128)}",
                        str(source),"-lquadmath","-o",str(binary)], check=True)
        process=subprocess.Popen([str(binary),str(n),str(work)],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
        def send(x):
            process.stdin.write(np.ascontiguousarray(x).tobytes())
        def chart(v, at_cut=False):
            indices=np.arange(m) if at_cut else qr(v.T,mode="economic",pivoting=True,check_finite=False)[2][:m]
            send(np.asarray(indices,dtype="<i4"))
            return solve(v[indices].T,v.T,check_finite=False).T
        try:
            send(far)
            send(scales)
            frame=chart(np.vstack((np.eye(m),np.diag(far))))
            for i in reversed(range(n)):
                transfer=records["jac"][i,:2*m].copy()
                transfer[m:] /= rho[i]
                send(transfer)
                frame=chart(transfer@frame, i==0)
            process.stdin.close()
            metrics=process.stdout.read().decode().splitlines()
            if process.wait()!=0:
                raise RuntimeError("original stage chart solve failed")
        finally:
            if process.poll() is None:
                process.kill()
                process.wait()
        assert len(metrics)==5 and Decimal(metrics[4]) < Decimal("1e-11")
        nodes=np.memmap(work/"tangents.bin",dtype="<f8",mode="r",shape=(n+1,2*m,m))
        assert np.all(np.isfinite(nodes)) and np.max(abs(nodes[0,:m]-np.eye(m))) < 1e-11
        graph=nodes[0,m:].copy()
        history=root/"history.json"
        # This derivative-only recomputation keeps every stored nonlinear nodal state unchanged.
        np.savez_compressed(out/"node-tangents.npz",state_tangent=nodes,
                            input_fingerprint=identity["original_fingerprint"],computational_radius=radius,
                            columns="cut_height_divided_by_working_radius_fourth_power")
        shutil.copyfile(history,out/"history.json")
        shutil.copyfile(work/"graph-decimal.txt",out/"graph-decimal.txt")
        rounded_res = 0
        for i in range(n):
            J=records["jac"][i,:2*m].copy()
            J[m:]/=rho[i]
            residual = nodes[i].astype(np.longdouble)-J.astype(np.longdouble)@nodes[i+1].astype(np.longdouble)
            rounded_res=max(rounded_res,float(np.max(abs(residual))*np.longdouble(scales[0])/scales[i]))
        rounded_res=max(rounded_res,float(np.max(abs(nodes[0,:m]-np.eye(m)))),
                        float(np.max(abs(nodes[-1,m:].astype(np.longdouble)-
                              far.astype(np.longdouble)[:,None]*nodes[-1,:m].astype(np.longdouble)))*
                              scales[0]/scales[-1]))
        rounded_bw = rounded_res/(1+float(metrics[2])*float(metrics[3]))
        assert rounded_bw<1e-11
        np.savez_compressed(out/"verified-state.npz",states=y,graph=graph,physical_computational_H=height,
                            linear_backward_error=rounded_bw)
        with np.load(out/"verified-state.npz") as produced:
            assert produced["states"].tobytes() == y.tobytes()
        del nodes
    with np.load(root/"verified-state.npz") as old:
        graph_delta=graph-old["graph"]
    i,j=np.unravel_index(np.argmax(abs(graph_delta)),graph_delta.shape)
    result=dict(**identity, verified=True, mantissa_precision_bits=(113 if precision==128 else 64),
                original_root_unchanged_nodal_states=True, modes=m,stages=n,
                root=digest(out/"verified-state.npz"),all_node_tangents=digest(out/"node-tangents.npz"),
                graph_decimal=digest(out/"graph-decimal.txt"),source=digest(source),
                scaled_all_row_residual=metrics[0],absolute_interior_residual=metrics[1],
                scaled_solution_max=metrics[2],original_matrix_norm_bound=metrics[3],
                linear_backward_error=metrics[4],rounded_max_scaled_residual=rounded_res,
                rounded_linear_backward_error=rounded_bw,largest_archived_graph_difference=float(abs(graph_delta[i,j])),
                largest_archived_graph_difference_entry=[int(i),int(j)])
    (out/"return.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2),flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("native","root","wire","out"):
        parser.add_argument("--"+name,type=Path,required=True)
    parser.add_argument("--reference-native",type=Path,
                        help="Matching original graph and stage coefficient source when --native is a portable export.")
    parser.add_argument("--precision",type=int,choices=(80,128),default=128)
    a=parser.parse_args()
    with threadpool_limits(limits=1):
        run(a.native,a.root,a.wire,a.out,a.reference_native or a.native,a.precision)
