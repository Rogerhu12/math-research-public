#!/usr/bin/env python3
"""Project the actual R21 covariant Hessian onto its true normal in selected continuous packet rows."""
import argparse
from fractions import Fraction
import gzip
import importlib.util
import json
from pathlib import Path

import numpy as np


HERE=Path(__file__).resolve().parent
def load(name):
    p=HERE/(name+".py");sp=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
old=load("3f95_short_r349_local_tail_curvature")
OLD="e334ed1e081a27811ab5bd350d5253a0d4ed6739449f6bbb9798eb60f52a1c8d"


def intersection(I,a,b):
    lo=np.maximum(a.lo,b.lo);hi=np.minimum(a.hi,b.hi)
    if np.any(lo>hi):raise ArithmeticError("Incompatible true directed enclosures")
    return I(lo,hi)


def projected(f,fields,radius,w,wr,trig,eps,signed_radial=None):
    I,B=f.I,f.base
    R,T,Z=fields[0];Rr,Tr,Zr=fields[1];Rrr,Trr,Zrr=fields[2]
    vr=[Rr,Tr,Zr];vrr=[Rrr,Trr,Zrr]
    vt=[R.theta()-T,R+T.theta(),Z.theta()]
    vrt=[Rr.theta()-Tr,Rr+Tr.theta(),Zr.theta()]
    vtt=[R.theta().theta()-2*T.theta()-R,2*R.theta()+T.theta().theta()-T,Z.theta().theta()]
    P=f.vector_range([1+Rr,Tr,w+Zr],trig)
    Q=f.vector_range([vt[0],radius+vt[1],vt[2]],trig)
    r=f.value_range(radius);ww=f.value_range(w);wwr=f.value_range(wr)
    E=1+ww.square();root=E.sqrt();inv=I(1)/E;ir=I(1)/r
    area=B.cross(P,Q);size=B.norm(area);lower=r*root*(1-I(eps))
    if np.any(size.hi<lower.lo) or np.any(lower.lo<=0):raise ArithmeticError("Invalid original metric area")
    size=I(np.maximum(size.lo,lower.lo),size.hi)
    normal=intersection(I,area/size[...,None],I(-1.,1.))
    c=intersection(I,(normal[...,2]-ww*normal[...,0])/root,I(-1.,1.))
    # The old source certificate bounds both physical reference
    # principal curvatures by six at every real radius.
    kr=intersection(I,wwr/(E*root),I(-6.,6.))
    if signed_radial is not None:
        kr=intersection(I,kr,I(*signed_radial))
    kt=intersection(I,ww/(r*root),I(-6.,6.))
    gamma=intersection(I,ww*wwr*inv,ww*root*kr)
    hs=[[(a-b*gamma)*inv for a,b in zip(vrr,vr)],
        [(a-b*ir)*(ir/root) for a,b in zip(vrt,vt)],
        [(a+radius*b*inv)*ir.square() for a,b in zip(vtt,vr)]]
    h=[B.dot(f.vector_range(v,trig),normal) for v in hs]
    l=c*kr+h[0];m=h[1];p=c*kt+h[2]
    # Independently use the clipped meridian curvature in the raw second
    # derivative before dividing by E. Both formulas bound the same value.
    l=intersection(I,l,kr*root*normal[...,2]+B.dot(f.vector_range(vrr,trig),normal)*inv)
    def op(a,b,d):
        gap=(a-d).square()+4*b.square()
        gap=I(np.maximum(0.,gap.lo),gap.hi)
        eig=((a+d).abs()+gap.sqrt())/2
        gersh=np.maximum((a.abs()+b.abs()).hi,(d.abs()+b.abs()).hi)
        return I(np.minimum(eig.hi,gersh).max())/(1-I(eps))
    value=float(op(l,m,p).hi)
    # Absolute entry majorant is another valid, often sharper positive
    # matrix comparison when one diagonal component has uncertain sign.
    av,bv,pv=l.abs().hi,m.abs().hi,p.abs().hi
    agap=(I(av)-I(pv)).square()+4*I(bv).square()
    agap=I(np.maximum(0.,agap.lo),agap.hi)
    major=(I(av)+I(pv)+agap.sqrt())/2
    value=min(value,float((I(major.hi.max())/(1-I(eps))).hi))
    return dict(bound=value,reference_radial=[float(kr.lo),float(kr.hi)],
                reference_angular=[float(kt.lo),float(kt.hi)],
                normal_cosine=[float(c.lo.min()),float(c.hi.max())],
                normal_hessian=[float(y.abs().hi.max()) for y in h],
                normalized_second=[float(y.abs().hi.max()) for y in (l,m,p)])


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--work",type=Path,required=True);ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--source-directory",type=Path,action="append",default=[])
    ap.add_argument("--original-weighted-source",action="store_true")
    ap.add_argument("--rows",type=int,nargs="+",default=[28228])
    ap.add_argument("--angular",type=int,default=256);ap.add_argument("--radial",type=int,default=4)
    a=ap.parse_args()
    if old.sha(Path(old.__file__))!=OLD or min(a.angular,a.radial)<1:raise ValueError("Wrong original checker")
    a.work.mkdir(parents=True,exist_ok=True);nearby=[*a.source_directory,old.NOTES]
    for name,digest in old.EXPECTED.items():old.material(a.work,name,digest,nearby)
    meta=json.loads((a.work/old.MANIFEST).read_text());pk=json.loads((a.work/old.PACKET).read_text())
    cert=json.loads((a.work/old.CERT).read_text())
    if (cert["manifest_sha256"]!=old.EXPECTED[old.MANIFEST] or cert["packet_sha256"]!=old.EXPECTED[old.PACKET]
        or pk["data_sha256"]!=old.PACKET_SHA or cert["packet_data_sha256"]!=old.PACKET_SHA
        or cert["row_data_sha256"]!=old.ROWS_SHA):raise ValueError("Different original signed packet chain")
    with gzip.open(old.material(a.work,cert["row_data_file"],old.ROWS_SHA,nearby),"rt") as fd:rows=json.load(fd)
    if len(rows)!=29023 or any(row["packet_row"]!=i or not row["curvature_resolved"] for i,row in enumerate(rows)):
        raise ValueError("Incomplete original all-row curvature ledger")
    for item in meta["files"]:old.material(a.work,Path(item["path"]).name,item["sha256"],nearby)
    old.material(a.work,pk["data_file"],old.PACKET_SHA,nearby)
    stream=old.source();f=stream.frozen
    for name,key in (("db6f-audit-tail-metric-curvature.py","script_sha256"),
                     ("db6f-audit-metric-polynomial.py","polynomial_backend_sha256"),
                     ("db6f-audit-continuous-hermite.py","interval_backend_sha256"),
                     ("db6f_tail_integrated.py","reader_sha256")):
        if old.sha(HERE/name)!=cert[key]:raise ValueError("Different original outward arithmetic")
    geom=stream.StreamingExactIntegratedTail(a.work/old.MANIFEST)
    _,archive,_=f.load_packet(a.work/old.PACKET,geom);data={k:archive[k] for k in archive.files};archive.close()
    if geom.N!=18552 or not np.array_equal(data["span_index"],[x["span_index"] for x in rows]):
        raise ValueError("Actual normalized radius spans do not match the ledger")
    signed=(load("3f95_short_r349_signed_background").SignedBackground(old,a.work,pk,nearby)
            if a.original_weighted_source else None)
    trig=f.base.trigonometry(geom.M,a.angular);results=[]
    for k in sorted(set(a.rows)):
        if k<0 or k>=len(rows):raise ValueError("Invalid literal packet row")
        row=rows[k];span=row["span_index"];eps=row["metric_operator_upper"]
        ua,ub=(f.exact(data[name][k]) for name in ("u_left","u_right"))
        w0,wr0=(f.poly.target_scalar(data,name,k) for name in ("w","wr"))
        children=[]
        for j in range(a.radial):
            l,h=Fraction(j,a.radial),Fraction(j+1,a.radial)
            left,right=ua+(ub-ua)*l,ua+(ub-ua)*h
            fields=geom.fields(span,left,right);radius,_,_=geom.interval_radius(span,left,right)
            w,wr=f.restricted(w0,l,h),f.restricted(wr0,l,h)
            signed_values={}
            if signed is not None:
                wl=geom.rq[span]+geom.lq[span]*left;wh=geom.rq[span]+geom.lq[span]*right
                w,wr,signed_values=signed.polynomials(f,wl,wh,w,wr)
            result=projected(f,fields,radius,w,wr,trig,eps,signed_values.get("kr"))
            raw,bg=old.ranges(f,fields,radius,w,wr,trig,eps)
            pert=float(((f.I(bg)+f.I(row["covariant_hessian_upper"]))/(1-f.I(eps))).hi)
            result["min_all"]=min(result["bound"],raw,pert,row["principal_curvature_upper"])
            result["signed_source"]=signed_values
            children.append(result)
        peak=max(children,key=lambda z:z["min_all"])
        results.append(dict(row=k,span=span,old=row["principal_curvature_upper"],new=peak["min_all"],worst=peak))
    report=dict(scope="exact selected R21 packet rows only",source_sha=old.sha(Path(__file__)),old_backend=OLD,
                weighted_background=signed.metadata if signed is not None else None,
                manifest_sha=old.EXPECTED[old.MANIFEST],packet_sha=old.PACKET_SHA,old_rows_sha=old.ROWS_SHA,
                total_original_rows=29023,angular=a.angular,radial=a.radial,selected=results)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    with a.out.open("x") as fd:json.dump(report,fd,allow_nan=False,separators=(",",":"))
    print(json.dumps(report,allow_nan=False,separators=(",",":")),flush=True)


if __name__=="__main__":main()
