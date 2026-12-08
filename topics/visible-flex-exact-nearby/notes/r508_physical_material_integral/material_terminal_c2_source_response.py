"""C2 reconstruction of the three complete signed reference responses, preserving both cut heights."""
import argparse
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball
from r602_c2_meridian_frames import (center_jets,coefficients,derivative,digest,energy,
    bsum,field_parts,hermite_delta,original_legendre,original_power,physical_prices,
    power_legendre,root_lower,root_upper,spatial_prices)


def components(v,dt,h):
    j=3*np.arange(355)[:,None];mass=np.where(j,.5,1.)
    vv=Ball(np.zeros_like(v[0].c));dd=Ball(np.zeros_like(v[0].c))
    for k,q in enumerate(v):vv=vv+q*q/(2*k+1)
    for k,q in enumerate(dt):dd=dd+q*q/(2*k+1)
    parts=(dd*mass/h,h*vv*mass*j*j,h*vv*mass)
    result=np.empty((3,3,3))
    for g,(a,b) in enumerate(((0,355),(0,47),(47,355))):
        for n,z in enumerate(parts):
            squared=bsum(Ball(z.c[a:b],z.r[a:b]))
            result[g,n]=root_upper(squared)
    return result


def main(o):
    summary=json.loads((o.trace/"summary.json").read_text())
    for f,sha in summary["files"].items():
        if digest(o.trace/f)!=sha:raise ValueError("changed nodal response")
    values=np.load(o.trace/"values.npy",mmap_mode="r",allow_pickle=False)
    nodes=np.load(o.trace/"nodes.npy",allow_pickle=False)
    if values.shape!=(4120,355,3) or nodes.shape!=(4120,) or not np.all(np.diff(nodes)>0):
        raise ValueError("incomplete reference body")
    pieces=field_parts(o.interiors)
    pt=np.empty_like(values);at=np.empty_like(values)
    edge_res=np.zeros_like(values)
    last=0;manifest=[]
    for a,d,s in pieces:
        if a!=last or s["nodalTraceSHA"]!=summary["files"]["values.npy"]:
            raise ValueError("different interior and nodal responses")
        if digest(d/"interiors.npy")!=s["interiorSha256"] or digest(d/"endpoint-residuals.npy")!=s["endpointResidualSHA"]:
            raise ValueError("changed physical interior response")
        last=s["end"];x=np.load(d/"interiors.npy",mmap_mode="r",allow_pickle=False)
        edge_res[a:last+1]+=np.load(d/"endpoint-residuals.npy",allow_pickle=False)
        manifest.append([a,last,s["interiorSha256"]])
        for i in range(a,last):
            v=coefficients(values,i,x,a)
            pl,pr,al,ar=center_jets(v,nodes[i+1]-nodes[i])
            if i:
                pt[i]=(pt[i]+pl)*.5;at[i]=(at[i]+al)*.5
            else:
                pt[0]=pl;at[0]=al
            pt[i+1]=pr;at[i+1]=ar
    if last!=4119:raise ValueError("missing endpoint")
    # All three Bernstein coefficient functions use the same two-sided node
    # rule. The two exterior heights and their one-sided selected jets stay.
    weights=[]
    for num,den in ((1,1),(129,128),(65,64)):
        vals=[Ball(1.)]
        for j in range(354):vals.append(vals[-1]*num/den)
        weights.append(Ball(np.array([v.c for v in vals])[None,:,None],np.array([v.r for v in vals])[None,:,None]))
    o.out.mkdir(exist_ok=True,parents=True)
    np.save(o.out/"selected-first.npy",pt,allow_pickle=False)
    np.save(o.out/"selected-second.npy",at,allow_pickle=False)
    raw=np.empty((4119,3,2,6,3));phys=np.empty((4119,3,2,8,3))
    local_energy=np.empty((4119,3,3,3));component_energy=np.empty((4119,2,3,3,3))
    totals=[Ball(np.zeros((3,3))) for _ in range(3)]
    note=Path(__file__).resolve().parents[1]
    mid=json.loads((note/"2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json").read_text())
    groups=np.array(mid["groups"]);upper=np.array(mid["upper"])
    for a,d,s in pieces:
        x=np.load(d/"interiors.npy",mmap_mode="r",allow_pickle=False)
        for i in range(a,s["end"]):
            l,r=nodes[i:i+2];width=Ball(r)-l
            z=Ball(coefficients(values,i,x,a))
            delta=hermite_delta(z,width,pt[i:i+2],at[i:i+2],False,False)
            dl=power_legendre(delta);dl1=power_legendre(derivative(delta))
            ol,ol1=original_legendre(z)
            zl=[q+(dl[k] if k<len(dl) else 0) for k,q in enumerate(ol)]
            zl1=[q+(dl1[k] if k<len(dl1) else 0) for k,q in enumerate(ol1)]
            for t,(y,dy) in enumerate(((ol,ol1),(dl,dl1),(zl,zl1))):
                e=energy(y,dy,width);totals[t]=totals[t]+e
                local_energy[i,t]=root_upper(e)
            component_energy[i,0]=components(ol,ol1,width)
            component_energy[i,1]=components(zl,zl1,width)
            power=original_power(z)
            for k,val in enumerate(delta):power[k]=power[k]+val
            raw[i]=spatial_prices(power,width,weights)
            invw=(1/.00973327)*(1+1e-10);u=1.002
            if l>=groups[0] and r<=groups[-1]:
                ids=np.flatnonzero((groups[:-1]<r)&(groups[1:]>l))
                invw=float(np.max(upper[ids,8]))*(1+1e-10)
            for level in range(3):
                for mode in range(2):
                    phys[i,level,mode]=physical_prices(raw[i,level,mode],invw,u)
        print("priced complete intervals",s["end"],flush=True)
    for name,data in (("material-jets.npy",raw),("physical-jets.npy",phys),("local-h1.npy",local_energy),("component-norms.npy",component_energy)):
        np.save(o.out/name,data,allow_pickle=False)
    report=dict(operator=summary["operator"],sourceSign=summary["sign"],parameter=summary["scaledParameters"],
                normsUpper=[root_upper(e).tolist() for e in totals],normsLower=[root_lower(e).tolist() for e in totals],
                physicalMax=phys.max(axis=0).tolist(),rawMax=raw.max(axis=0).tolist(),
                maximumUnshiftedNodalResidual=np.max(abs(edge_res),axis=(0,1)).tolist(),
                signedGaugeResidual=summary["actualGaugeResidual"],
                boundary="both true reference nodal heights retained; selected one-sided derivative and acceleration retained",
                scope="exact C2 polynomial trial; the R596 operator and phase need their own residual",
                traceSHA=summary["files"]["values.npy"],interiors=manifest,
                physicalAxes=["cell","real/0.00225/0.005 in theta","full/high47","eight R602 physical jet slots","left/mid/right Bernstein"],
                componentNormAxes=["cell","original/C2","full/low46/high47","tau/theta/value L2 norm","Bernstein"],
                localH1Axes=["cell","original/difference/C2","full/low46/high47","Bernstein"],
                files={p.name:digest(p) for p in o.out.glob("*.npy")})
    (o.out/"summary.json").write_text(json.dumps(report)+"\n")
    print(json.dumps(report),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for key in ("trace","interiors","out"):p.add_argument("--"+key,type=Path,required=True)
    main(p.parse_args())
