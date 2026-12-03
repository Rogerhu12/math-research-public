"""Prepare only paid bf5e cap components and finite Cartesian samples.

Both original cap and shoulder words stay fixed.  This adapter restores byte-bound
data and evaluates the existing Cartesian development; it calls no nonlinear or
Jacobian solver.
"""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

IDENTITY = {
    "canonical": "bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9",
    "cap_field": "47297f5f5c5a04616143ed35e617bf4c2ebf9f1998099cd7abe4f69381bf157a",
    "cap_cartesian": "fd5f60390e98c26d30a43f58aff4f800ebf317554d918f6d00e965dd4f050f6c",
    "cap_control": "a3f0ee771648562b31154627b905a6fd99854cd1a44c475243546fb87d9dfe89",
    "shared": "d9c88bfcef4adaab04587444c735d307d2731e09f6ddf5343cbaba1340982d28",
}
TARGETS = {
    "collar.json": "6284a21e6db317a05aaaa23c864a76bcbe5f366bce1eec0b1ba339ab3913c776",
    "inner-interface.json": "66a4b4c0b189cb9c66bbf68eb737c45b7bdbf53ed4dd31adf6ca0ae5e16e6ccb",
    "outer-interface.json": "b250355968e9186407ec8b1bf9a925a54b1e234b0f80756874e2d46d0c02c910",
    "inner-bridge.json": "befc343001d6baa29a9605d5436492d9a2a10a7f25b4e958d8f917a0cb6c5092",
    "outer-bridge.json": "6bc205c2ab8d55e3521044a9cdb6f99d99d4a2e3933db4a04d0f71eedec375e3",
    "collar-receipt.json": "855c68a6a46d70f8ec0c59669aec5e6ac8391e2763f30fd3f4df985c5048072d",
    "collar-lift.json": "7f26d310b97993d0ff9960ba347e93d8f3ba1e41c6eb21b89c7f9d61a02c5f9b",
    "whole-cap-summary.json": "44a1267758044959b551881dc7e4825ee14ec13a6f135e4763ceaf7bfc079b1d",
}

def digest(b):
    return hashlib.sha256(b).hexdigest()

def write(path, b):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b)

def restore(path, expected):
    if path.exists():
        b = path.read_bytes()
    else:
        packed = path.with_name(path.name + ".gz")
        if not packed.exists():
            raise FileNotFoundError(str(path))
        b = gzip.decompress(packed.read_bytes())
    assert digest(b) == expected, (str(path), digest(b), expected)
    write(path, b)
    return b

def paid_components(root, out):
    wanted = {v:k for k,v in TARGETS.items()}
    found = {}
    for path in sorted(root.rglob("*")):
        if not path.is_file() or not path.name.endswith((".json", ".json.gz")):
            continue
        b = gzip.decompress(path.read_bytes()) if path.name.endswith(".gz") else path.read_bytes()
        sha = digest(b)
        if sha not in wanted:
            continue
        name = wanted[sha]
        if name in found:
            assert found[name]["sha256"] == sha
            continue
        write(out/name, b)
        data = json.loads(b)
        found[name] = {"sha256":sha,"parent_member":str(path.relative_to(root)),
                       "top_level_keys":list(data) if isinstance(data,dict) else None}
    assert set(found)==set(TARGETS), sorted(set(TARGETS)-set(found))
    return found

def main():
    p=argparse.ArgumentParser()
    for k in ["scripts","current","cap-proof","out"]:
        p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--runtime",choices=["deno"],default="deno")
    a=p.parse_args()
    s,current,proof,out=[getattr(a,k).resolve() for k in ["scripts","current","cap_proof","out"]]
    out.mkdir(parents=True,exist_ok=True)
    full=current/"full"
    cap_field=restore(full/"cap/quintic.json",IDENTITY["cap_field"])
    cart=restore(full/"cap/cartesian.json",IDENTITY["cap_cartesian"])
    cap_control=full/"parameters/keep-shared-cap/joint-full72-axis-return-cap.json"
    shared=full/"parameters/keep-shared-shoulder/joint-full72-axis-return.json"
    assert digest(cap_control.read_bytes())==IDENTITY["cap_control"] and digest(shared.read_bytes())==IDENTITY["shared"]
    targets=paid_components(proof,out/"own-cap")
    raw=s/"parameters/keep-shared-cap/raw-100.json"
    geo=s/"parameters/null-original-returns/keep/annulus-final.json"
    assert digest(raw.read_bytes())=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"
    assert digest(geo.read_bytes())=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5"
    sample=out/"cartan-preview.json"
    subprocess.run([a.runtime,"run","-A","--v8-flags=--max-old-space-size=1024",str(s/"sample_registered_cap_chart.cjs"),
                    str(raw),str(geo),str(cap_control),str(full/"cap"),
                    str(full/"cap/cartesian.json"),str(sample)],check=True,cwd=s)
    sample_id=digest(sample.read_bytes())
    # Preserve a small independently reconstructible input pack; generated arrays stay in Actions.
    write(out/"inputs/quintic.json.gz",gzip.compress(cap_field,mtime=0))
    write(out/"inputs/paid-cartesian.json.gz",gzip.compress(cart,mtime=0))
    for name,path in [("raw-original.json",raw),("macro-metric.json",geo),
                      ("parameters/keep-shared-cap/joint-full72-axis-return-cap.json",cap_control),
                      ("parameters/keep-shared-shoulder/joint-full72-axis-return.json",shared)]:
        write(out/"inputs"/name,path.read_bytes())
    receipt={"schema":"HELD10-PAID-CAP-PREVIEW-ASSETS-v1","identity":IDENTITY,
             "original_return_artifact":15690460574,"complete_cap_artifact":15690814917,
             "cap_components":targets,"cartan_preview_sha256":sample_id,
             "source_sha256":digest(Path(__file__).read_bytes()),
             "sampler_source_sha256":digest((s/"sample_registered_cap_chart.cjs").read_bytes()),
             "scope":"Authenticated own-field components and finite evaluations only; no field solve, replacement cap, shoulder seam, or completed closed surface is asserted."}
    b=(json.dumps(receipt,indent=2,allow_nan=False)+"\n").encode()
    write(out/"assets.json",b)
    print(json.dumps({"complete":True,"canonical":IDENTITY["canonical"],"cartan_preview":sample_id,
                      "assets_sha256":digest(b),"components":targets},allow_nan=False),flush=True)

if __name__=="__main__":
    main()
