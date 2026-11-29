#!/usr/bin/env python3
"""Outward lower curvature of one true R21 physical point near the manifest's reported peak."""
import argparse
import bisect
from fractions import Fraction
import gzip
import importlib.util
import json
from pathlib import Path

import numpy as np


HERE=Path(__file__).resolve().parent
def load(name):
    sp=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
project=load("3f95_short_r349_projected_tail_curvature")
old=project.old


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--work",type=Path,required=True);ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--original-weighted-source",action="store_true")
    ap.add_argument("--radius",type=float,default=.5279640630706416)
    ap.add_argument("--source-directory",type=Path,action="append",default=[])
    a=ap.parse_args();a.work.mkdir(parents=True,exist_ok=True)
    nearby=[*a.source_directory,old.NOTES]
    if old.sha(Path(old.__file__))!=project.OLD:raise ValueError("Wrong directed original backend")
    for name,digest in old.EXPECTED.items():old.material(a.work,name,digest,nearby)
    meta=json.loads((a.work/old.MANIFEST).read_text())
    pk=json.loads((a.work/old.PACKET).read_text());cert=json.loads((a.work/old.CERT).read_text())
    if (cert["manifest_sha256"]!=old.EXPECTED[old.MANIFEST] or cert["packet_sha256"]!=old.EXPECTED[old.PACKET]
        or pk["data_sha256"]!=old.PACKET_SHA or cert["packet_data_sha256"]!=old.PACKET_SHA
        or cert["row_data_sha256"]!=old.ROWS_SHA):raise ValueError("Different original inputs")
    with gzip.open(old.material(a.work,cert["row_data_file"],old.ROWS_SHA,nearby),"rt") as fd:rows=json.load(fd)
    for item in meta["files"]:old.material(a.work,Path(item["path"]).name,item["sha256"],nearby)
    old.material(a.work,pk["data_file"],old.PACKET_SHA,nearby)
    stream=old.source();f=stream.frozen;I,B=f.I,f.base
    for name,key in (("db6f-audit-tail-metric-curvature.py","script_sha256"),
                     ("db6f-audit-metric-polynomial.py","polynomial_backend_sha256"),
                     ("db6f-audit-continuous-hermite.py","interval_backend_sha256"),
                     ("db6f_tail_integrated.py","reader_sha256")):
        if old.sha(HERE/name)!=cert[key]:raise ValueError("Different original outward arithmetic")
    geom=stream.StreamingExactIntegratedTail(a.work/old.MANIFEST)
    _,archive,_=f.load_packet(a.work/old.PACKET,geom);data={k:archive[k] for k in archive.files};archive.close()
    if (geom.N!=18552 or len(rows)!=29023 or not np.array_equal(data["span_index"],[r["span_index"] for r in rows])):
        raise ValueError("Different physical span/packet partition")
    signed=(load("3f95_short_r349_signed_background").SignedBackground(old,a.work,pk,nearby)
            if a.original_weighted_source else None)
    rad=Fraction.from_float(a.radius);i=bisect.bisect_right(geom.rq,rad)-1
    if not 0<=i<geom.N:raise ValueError("Point outside the physical original tail")
    q=(rad-geom.rq[i])/geom.lq[i]
    if not 0<=q<=1:raise ArithmeticError("Fractional point did not belong to its actual physical span")
    source=geom.fields(i,q,q);R,T,Z=source[0];Rr,Tr,Zr=source[1];Rrr,Trr,Zrr=source[2]
    radius,_,_=geom.interval_radius(i,q,q)
    ks=np.arange(1,geom.M+1)[:,None]
    # At the literal physical angle pi all cos(3k*pi)=(-1)^k, all sines vanish.
    trig=(I(np.where(ks%2,-1.,1.)),I(np.zeros_like(ks,dtype=float)))
    records=[]
    for k in np.flatnonzero(data["span_index"]==i):
        k=int(k);l,h=(f.exact(data[key][k]) for key in ("u_left","u_right"))
        if not l<=q<=h:continue
        at=(q-l)/(h-l)
        w,wr=[f.restricted(f.poly.target_scalar(data,key,k),at,at) for key in ("w","wr")]
        signed_values={}
        if signed is not None:
            w,wr,signed_values=signed.polynomials(f,rad,rad,w,wr)
        px=f.vector_range((1+Rr,Tr,w+Zr),trig)
        pu=f.vector_range((R.theta()-T,radius+R+T.theta(),Z.theta()),trig)
        xss=f.vector_range((Rrr,Trr,wr+Zrr),trig)
        xsu=f.vector_range((Rr.theta()-Tr,1+Rr+Tr.theta(),Zr.theta()),trig)
        xuu=f.vector_range((R.theta().theta()-2*T.theta()-R-radius,
                            2*R.theta()+T.theta().theta()-T,Z.theta().theta()),trig)
        cross=B.cross(px,pu);nn=B.norm(cross)
        if np.any(nn.lo<=0):raise ArithmeticError("Pointwise area not positive")
        normal=project.intersection(I,cross/nn[...,None],I(-1.,1.))
        e0=1+f.value_range(w).square();root=e0.sqrt()
        kr=project.intersection(I,f.value_range(wr)/(e0*root),I(-6.,6.))
        alt=kr*root*normal[...,2]+B.dot(normal,f.vector_range((Rrr,Trr,Zrr),trig))/e0
        b11=project.intersection(I,B.dot(normal,xss),alt*e0)
        b12=B.dot(normal,xsu);b22=B.dot(normal,xuu)
        # Any nonzero coordinate vector gives a rigorous lower bound on the
        # actual curvature maximum through the absolute normal curvature.
        point_lower=0.;exhibited=None;enclosures=[]
        for j,z in ((1,0),(0,1),(1,1),(1,-1),(2,1),(2,-1),(1,2),(1,-2)):
            v=px*j+pu*z
            nk=(b11*(j*j)+b12*(2*j*z)+b22*(z*z))/B.dot(v,v)
            lower=float(nk.abs().lo[0]);enclosures.append([j,z,float(nk.lo[0]),float(nk.hi[0])])
            if lower>=point_lower:point_lower=lower;exhibited=[j,z]
        records.append(dict(row=k,signed_source=signed_values,point_lower=point_lower,direction=exhibited,signed_curvatures=enclosures,
                            reference_radial=[float(kr.lo),float(kr.hi)]))
    if not records:raise ValueError("Exact point was not covered by its original packet")
    lower=max(z["point_lower"] for z in records)
    report=dict(scope="true finite R21 curvature lower witness at one material point",source=old.sha(Path(__file__)),
        manifest_sha=old.EXPECTED[old.MANIFEST],packet_sha=old.PACKET_SHA,old_rows_sha=old.ROWS_SHA,
        weighted_background=signed.metadata if signed is not None else None,
        source_peak_locator=meta["worstSamples"]["curvature"],radius_numerator=str(rad.numerator),
        radius_denominator=str(rad.denominator),angle="pi",physical_span=i,
        exact_span_coordinate=[str(q.numerator),str(q.denominator)],observations=records,actual_curvature_lower=lower)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    with a.out.open("x") as fd:json.dump(report,fd,allow_nan=False,separators=(",",":"))
    print(json.dumps(report,allow_nan=False,separators=(",",":")),flush=True)


if __name__=="__main__":main()
