"""Close just the three remaining physical curvature cells of the original 903c long-arm family."""
import argparse
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

HERE=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location("child",HERE/"3f95_r262_ascending_child_directed.py")
c=importlib.util.module_from_spec(s);s.loader.exec_module(c)
F,I=c.F,c.I
RECEIPT="0938770ea81ff22f0ee7744157859c4676cb865dd022720bb2c29870faf6e14c"
FIELD="903c0ed8f61d45eb646f112188f2e5aa869d12ea8169dae8765f869a303e5328"
COEF="e15f9013894be4a129fca3f56a7b5c0882054d0f884f508494e8b0dcbb309a73"
BASE="c4b3713f461de59034b6744fb7197f5af6de70c003b0f6a045341896adf3a36d"
PARENT="6514c47b6ffa040df0a345a7f8c4e3a5fd73cb57b0487e51bf96a97c65af5d96"
CELLS=(16232,16233,16234)


def select(piece,offset,levels):
    for shift in reversed(range(levels)):
        piece=c.split(piece)[(offset>>shift)&1]
    return piece


def centered_lower(poly,spline,right,gamma,df,phase,nu,t):
    js=c.physical(c.evaluate_control(poly,Q(1,2)),c.evaluate_control(spline,Q(1,2)),
                  right,gamma,df,phase,nu,t,Q(0),True)
    V,U=js[1,0],js[0,1];nn=I.cross(U,V);area=I.iroot(I.normsq(nn))
    best=[0.,0,0.]
    for slope in (-.125,-.0625,-.03125,0.,.03125,.0625,.125):
        w=[F.add(v,F.mul(F.pt(slope),u)) for v,u in zip(V,U,strict=True)]
        J=[F.add(a,F.add(F.mul(F.pt(2*slope),b),F.mul(F.pt(slope*slope),d)))
           for a,b,d in zip(js[2,0],js[1,1],js[0,2],strict=True)]
        lower,upper=F.div(I.dot(nn,J),F.mul(area,I.normsq(w)))
        ab=np.maximum(0.,np.maximum(lower,-upper))
        k=int(np.argmax(ab))
        if ab[k]>best[0]:best=[float(ab[k]),k,slope]
    return best


def run(o):
    if F.sha(o.original)!=RECEIPT or F.sha(o.field)!=FIELD or F.sha(o.base)!=BASE:
        raise ValueError("Different actual parent proof, nonzero field or retained 32-span base")
    prior=json.loads(o.original.read_bytes());tot=prior["summary"]
    if (prior["source"]!=F.sha(Path(c.__file__)) or prior["field"]!=FIELD or prior["coefficient"]!=COEF or
        prior["additive_position"]["field"]!=BASE or prior["nested_parent"]["field"]!=PARENT or
        tot["failed"]!=3 or tot["geometry_failed"]!=3 or tot["metric_failed"]!=0 or
        tot["boxes"]!=10399744 or tot["leaves"]!=2539 or tot["gram"]>=prior["nested_parent"]["witness"] or
        [(j,d) for j,d,_ in prior["failed_examples"]]!=[(j,14) for j in CELLS] or
        not (tot["W"]>.115001 and tot["rho"]>.415001 and tot["z"]>.348001 and
             tot["area"]>0 and tot["norm"]<1.879499 and tot["mixed"]<3.758999)):
        raise ValueError("The original complete coverage has a different unpaid subset")
    x,shape,coef,target,_=c.field_data(o.field)
    if tuple(shape)!=(64,16) or coef!=COEF or target!=prior["observer_target"]:raise ValueError("Different material field")
    native,_,span=c.base.coefficients(o.manifest)
    if span!=344:raise ValueError("Different R358 physical cut")
    npoly=c.exact_radial_tables(native)
    sp,auth=c.complete_spline_tables(o.field,x,shape,o.base)
    if json.loads(json.dumps(auth))!=prior["additive_position"]:raise ValueError("The exact complete additive position changed")
    nu=8192;frame=c.true_frame(o.frame,nu);centers=c.true_frame(o.frame,nu,True)
    df=F.DirectedDFT(2*nu);phase=df.phase(962,1,2*nu);right=c.base.crown()
    rows=[];points=[];threshold=float(np.nextafter(8.69,-np.inf))
    def visit(j,depth,poly,bs):
        l=Q(j,2**depth);h=Q(1,2**depth)
        jets=c.physical(poly,bs,right,frame,df,phase,nu,l,h)
        margin=float(c.G.raw_measure(jets,threshold)["raw_K_Sylvester_min"])
        if margin>0 or depth>=18:
            rows.append((j,depth,margin));return
        pa,pb=c.split(poly);sa,sb=c.split(bs)
        visit(2*j,depth+1,pa,sa);visit(2*j+1,depth+1,pb,sb)
    for j in CELLS:
        a=select(npoly,j,14)
        b=select(sp[j//256],j%256,8)
        points.append([j,centered_lower(a,b,right,centers,df,phase,nu,Q(2*j+1,2**15))])
        visit(j,14,a,b)
    ext=sorted((j<<(18-d),(j+1)<<(18-d)) for j,d,k in rows)
    if (ext[0][0]!=CELLS[0]*16 or ext[-1][1]!=(CELLS[-1]+1)*16 or
        any(x[1]!=y[0] for x,y in zip(ext,ext[1:]))):raise ArithmeticError("Incomplete three-cell subdivision")
    failed=sum(k<=0 for _,_,k in rows)
    result=dict(parent_receipt=RECEIPT,parent_field=PARENT,field=FIELD,base=BASE,coefficient=COEF,
                observer=target,physical_auth=auth,original_cells=list(CELLS),original_depth=14,old_paid_leaves=2536,
                old_all_gram_upper=tot["gram"],true_parent_lower=prior["nested_parent"]["witness"],
                new_angular_halfsector=nu,frame=F.sha(o.frame),source=F.sha(Path(__file__)),physical_kernel=F.sha(Path(c.__file__)),
                new_leaves=len(rows),new_cells=nu*len(rows),finest_units=sum(r-l for l,r in ext),failed=failed,
                minimum_sylvester=min(k for _,_,k in rows),absolute_curvature_threshold=threshold,
                independently_directed_point_curvature_lowers=points,remaining=[[j,d,k] for j,d,k in rows if k<=0],
                whole_original_radius_point115=not failed)
    o.out.write_text(json.dumps(result,allow_nan=False)+"\n")
    print(json.dumps(dict(stage="three_actual_903c_curvature_cells",**result,receipt=F.sha(o.out))),flush=True)
    if failed:raise ArithmeticError("Original 8.69 curvature remains unresolved at the reported physical cells")


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for n in ("manifest","frame","original","field","base","out"):ap.add_argument("--"+n,type=Path,required=True)
    run(ap.parse_args())
