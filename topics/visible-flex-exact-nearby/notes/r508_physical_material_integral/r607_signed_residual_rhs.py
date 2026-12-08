"""Assemble new signed residual centers from immutable complete P6 source tapes.

This is a numerical right hand side, not a zero-residual certificate.  All
unrepresented coefficient, continuous-radial, high-angle, polar and C2 lift
errors remain explicit in the receipt.  No original source producer is rerun.
"""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np

S=2.171e-7
X=1.715474e-7
MESH="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff"
TRACE="b7d6d3af015ef008e48d65becfa9345b5457a081b191d17c6e02e9feff89af6d"
QBODY="05520c5b2c243068c3cc45f9b282dc57a4c8fc51404131948496b47de00ad103"
LOW="81f234f14174265f7697e2d5da3a7efe487cc5cf0b8b373530a699bcc2543c9f"
HIGH="a8a2c032ad2ed54707dc0619ce092431d7687693b0ca4f8ffe3d19ef99507782"
CONTROL="ceb6c3fe742ed7cbfa800e9a22244ccdabfe9505d17c5d25f24aaf6d5b024e35"

def sha(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()

def one(root,name):
    p=list(root.rglob(name))
    if len(p)!=1:raise ValueError(("missing or repeated input",name,len(p)))
    return p[0]

def checked(root,name,want):
    p=one(root,name)
    if sha(p)!=want:raise ValueError(("changed input",name))
    return p

def split(a,t):
    work=a;left=[work[...,0]];right=[work[...,-1]]
    for _ in range(a.shape[-1]-1):
        work=(1-t)*work[...,:-1]+t*work[...,1:]
        left.append(work[...,0]);right.append(work[...,-1])
    return np.stack(left,axis=-1),np.stack(right[::-1],axis=-1)

def narrow(a):
    left=(1-X/S)/2;right=(1+X/S)/2
    _,v=split(a,left)
    return split(v,(right-left)/(1-left))[0]

def elevate(a):
    if a.shape[-1]!=3:raise ValueError("not degree two")
    u,v,w=np.moveaxis(a,-1,0)
    return np.stack((u,(u+v)/2,(u+4*v+w)/6,(v+w)/2,w),axis=-1)

def run(root,out):
    out.mkdir(parents=True,exist_ok=True)
    mesh=checked(root/"trace","nodes.npy",MESH)
    nodes=np.load(mesh,allow_pickle=False)
    path=checked(root/"trace","values.npy",TRACE)
    values=np.load(path,mmap_mode="r",allow_pickle=False)
    ts=json.loads(one(root/"trace","summary.json").read_text())
    if ts["files"]["nodes.npy"]!=MESH or ts["files"]["values.npy"]!=TRACE:
        raise ValueError("unshifted trace receipt")
    if values.shape!=(4120,355,3):raise ValueError("trace shape")
    joined=json.loads(one(root/"joined","joined-physical-load.json").read_text())
    if joined["body"]!="a20ea6cb1ea88c66492187d8f170fc36d12f0b8e1d5c388190afc4e68946d3ff":
        raise ValueError("old physical load")
    if joined["radialMesh"]!=MESH or joined["span"]!=S:
        raise ValueError("source parameter or mesh")
    if ts["bodySHA"]!=joined["body"] or ts["cutSHA"]!=joined["cut"]:
        raise ValueError("reference residual has different original load")
    low=np.load(checked(root/"low","delta-physical-low-body.npy",LOW),mmap_mode="r")
    high=np.load(checked(root/"high","delta-physical-high-body.npy",HIGH),mmap_mode="r")
    q=np.load(checked(root/"quadratic","signed-low-quadratic-body.npy",QBODY),mmap_mode="r")
    qreport=json.loads(one(root/"quadratic","full-wave-source.json").read_text())
    if qreport["bodySha"]!=QBODY:raise ValueError("quadratic receipt")
    if low.shape!=(4119,7,25) or high.shape!=(4119,7,308) or q.shape!=(4119,7,47,5):
        raise ValueError("incomplete signed body")
    with np.load(checked(root/"control","refined-d1-control.npz",CONTROL)) as f:
        first,end=int(f["first"]),int(f["end"]);d1=f["delta"]
        if not np.array_equal(f["nodes"],nodes[first:end+1]) or d1.shape!=(end-first,7,355):
            raise ValueError("control clock")
    residual=np.zeros((4120,355,3));radius=np.zeros_like(residual)
    bubble2=np.zeros(3);manifest=[];last=0
    parts=sorted((int(json.loads(p.read_text())["first"]),p.parent)
        for p in (root/"interiors").rglob("summary.json"))
    if len(parts)!=8:raise ValueError("missing original residual shards")
    for part,(a,d) in enumerate(parts):
        info=json.loads((d/"summary.json").read_text());b=info["end"]
        if a!=last or info["nodalTraceSHA"]!=TRACE:raise ValueError("residual shard order")
        files={}
        for name,key in (("endpoint-residuals.npy","endpointResidualSHA"),
                         ("endpoint-radius.npy","endpointRadiusSHA"),
                         ("retained-bubble-squares.npy","retainedBubbleSHA")):
            checked(d,name,info[key]);files[name]=info[key]
        rr=np.load(d/"endpoint-residuals.npy");er=np.load(d/"endpoint-radius.npy")
        if rr.shape!=(b-a+1,355,3) or er.shape!=rr.shape:raise ValueError("residual axes")
        residual[a:b+1]+=rr
        radius[a:b+1]+=er+3e-15*abs(rr)
        b2=np.load(d/"retained-bubble-squares.npy")
        if b2.shape!=(b-a,3) or np.any(b2<0):raise ValueError("bubble residual")
        bubble2+=b2.sum(axis=0)
        manifest.append(dict(first=a,end=b,files=files))
        last=b
    if last!=4119:raise ValueError("incomplete radial residual")
    qfiles=sorted((int(p.stem.split("-")[-1]),p)
                 for p in (root/"qparts").rglob("quadratic-*.npz"))
    if [i for i,p in qfiles]!=list(range(8)):raise ValueError("quadratic shards")
    qround=np.zeros((4119,7,47,5));qmodel=np.zeros(5)
    cubic=omitted=0.;cutq=None;last=0
    for part,p in qfiles:
        if sha(p)!=qreport["inputs"][str(part)]:raise ValueError("quadratic shard hash")
        with np.load(p,allow_pickle=False) as f:
            b=last+len(f["nodal"])
            if not np.array_equal(f["nodes"],nodes[last:b+1]) or not np.array_equal(f["nodal"],q[last:b]):
                raise ValueError("signed quadratic assembly")
            qround[last:b]=f["rounding"]
            qmodel+=f["model2"].sum(axis=0)
            cubic+=f["cubic2"].sum();omitted+=f["omitted2"].sum()
            if cutq is not None and not np.array_equal(cutq,f["cuts"]):
                raise ValueError("polar quadratic certificate")
            cutq=f["cuts"].copy()
        last=b
    if last!=4119:raise ValueError("quadratic coverage")
    body=np.lib.format.open_memmap(out/"body.npy",mode="w+",dtype="<f8",shape=(4119,7,355,5))
    fee=np.lib.format.open_memmap(out/"coefficient-radius.npy",mode="w+",dtype="<f8",shape=body.shape)
    xi=elevate(np.array([-S,0.,S]))
    ordinary=np.zeros(5);sizes=np.zeros(5)
    h=np.diff(nodes);j=np.arange(355);mass=np.where(j,.5,1.);omega=1+9*j*j
    # Endpoint covectors are assembled globally first and inserted exactly once.
    # The right endpoint of the final cell is the only separate last-node slot.
    for a in range(0,4119,32):
        b=min(4119,a+32);z=np.zeros((b-a,7,355,5));m=np.zeros_like(z);r=np.zeros_like(z)
        z[:,:,:25]+=low[a:b,:,:,None];m[:,:,:25]+=abs(low[a:b,:,:,None])
        z[:,:,47:]+=high[a:b,:,:,None];m[:,:,47:]+=abs(high[a:b,:,:,None])
        z[:,:,:47]+=q[a:b];m[:,:,:47]+=abs(q[a:b]);r[:,:,:47]+=qround[a:b]
        ll,rr=max(a,first),min(b,end)
        if ll<rr:
            v=d1[ll-first:rr-first,:,:,None]*xi
            z[ll-a:rr-a]+=v;m[ll-a:rr-a]+=abs(v)
        v=elevate(residual[a:b])
        z[:,0]-=v;m[:,0]+=elevate(abs(residual[a:b]));r[:,0]+=elevate(radius[a:b])
        if b==4119:
            z[-1,1]-=elevate(residual[-1]);m[-1,1]+=elevate(abs(residual[-1]))
            r[-1,1]+=elevate(radius[-1])
        # All de Casteljau weights are nonnegative. Their floating-point errors,
        # including the two interval endpoints, are enclosed before summation.
        z=narrow(z);r=narrow(r)+1e-12*narrow(m)+1e-140
        body[a:b]=z;fee[a:b]=r
        weight=np.stack([mass*omega*h[a:b,None]/56]*2+
                        [4*mass/(h[a:b,None]*(2*k-1)) for k in range(2,7)],axis=1)
        ordinary+=np.sum(r*r/weight[:,:,:,None],axis=(0,1,2))
        sizes=np.maximum(sizes,np.max(abs(z),axis=(0,1,2)))
    body.flush();fee.flush()
    anchor=int(ts["amplitudeAnchor"])
    if anchor!=2032:raise ValueError("changed physical gauge anchor")
    amp=(1-.43**2)*j*.43**np.maximum(0,j-1)
    direct=np.vstack((values[0,0]-values[-1,0],amp@values[anchor]))
    target=np.asarray(joined["gauges"])
    ports=narrow(elevate(target-direct))
    portfee=narrow(elevate(1e-12*(abs(target)+np.vstack(
        (abs(values[0,0])+abs(values[-1,0]),abs(amp)@abs(values[anchor]))))))+1e-140
    np.save(out/"cut.npy",np.zeros((2,355,5)),allow_pickle=False)
    np.save(out/"ports.npy",ports,allow_pickle=False)
    np.save(out/"port-radius.npy",portfee,allow_pickle=False)
    np.save(out/"nodes.npy",nodes,allow_pickle=False)
    if not np.isfinite(body).all() or not np.isfinite(fee).all() or np.any(fee<0):
        raise ArithmeticError("nonfinite assembly")
    names=("body.npy","cut.npy","ports.npy","port-radius.npy","nodes.npy","coefficient-radius.npy")
    info=dict(status="new signed numerical residual center; unresolved actual errors listed below",
        direction=["normal"]*5,scale=float(2.**-60),originalSpanHex=float(S).hex(),
        restrictedSpanHex=float(X).hex(),bernsteinDegree=4,
        equation="A_reference u+B_reference parameter = center; Cg^T u = ports",
        sign="positive inverse; subtract response in the later Newton candidate",
        bodyFormula="restricted(delta_low+delta_high+xi delta_d1-residual_reference_endpoints+Q_low(t))",
        polarConvention="old reference-cap residual is already in the two endpoint covectors; cut is zero",
        gauges="south mean minus north mean, then Mobius amplitude at node 2032",
        inputHashes=dict(mesh=MESH,trace=TRACE,low=LOW,high=HIGH,compact=CONTROL,quadratic=QBODY),
        oldResidualShards=manifest,quadraticShards=qreport["inputs"],
        coefficientRadiusDiagnostic=(np.sqrt(ordinary)*(1+1e-9)).tolist(),
        oldBubbleDerivativeDual=(np.sqrt(bubble2)*(1+1e-9)).tolist(),
        quadraticModelL2=(np.sqrt(qmodel)*(1+1e-9)).tolist(),
        cubicL2=float(np.sqrt(cubic)*(1+1e-9)),omittedL2=float(np.sqrt(omitted)*(1+1e-9)),
        quadraticCutUpper=np.asarray(cutq).tolist(),largestBodyCoefficient=sizes.tolist(),
        gaugeResidualCenters=ports.tolist(),gaugeRadius=portfee.tolist(),
        unresolved=["actual minus reference field and parameter coefficients on the old response",
                    "continuous radial complement and force interpolation tubes",
                    "quadratic angles 47 and above and signed low quadratic model error",
                    "quadratic mixed terms after subtracting the old response",
                    "true polar rows, C2 narrow sleeves and final exact raw transfer"],
        files={name:sha(out/name) for name in names})
    (out/"summary.json").write_text(json.dumps(info,separators=(",",":"))+"\n")
    print("NEW_SIGNED_RESIDUAL_RHS",json.dumps(info,separators=(",",":")),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("root",type=Path);p.add_argument("out",type=Path)
    a=p.parse_args();run(a.root,a.out)
