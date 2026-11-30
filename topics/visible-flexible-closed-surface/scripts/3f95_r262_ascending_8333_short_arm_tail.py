"""Recheck the final two physical spans of the 8333 field at the separate 9.41 curvature budget."""
import argparse
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

HERE=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location("field",HERE/"3f95_r262_ascending_child_directed.py")
c=importlib.util.module_from_spec(s);s.loader.exec_module(c)
F=c.F
BASE="c4b3713f461de59034b6744fb7197f5af6de70c003b0f6a045341896adf3a36d"
FIELD="8333366613f6b9b4ffdd6b7effcf2aafea75a77fb979e1650b071aaefe554dec"
COEF="4465d6609e10d66ef1934dbfe9658969fa2c43d2ceb707fb4945609913773ea0"
PARENT_RECEIPT="3db2f384edf220a3949ca032193994729961b63b47442660aa02998b0abc4590"


def run(o):
    x,shape,coef,observer,_=c.field_data(o.field)
    if (F.sha(o.field),coef,F.sha(o.base),tuple(shape))!=(FIELD,COEF,BASE,(64,16)):
        raise ValueError("Only the specific previously covered actual physical position is admissible")
    native,_,span=c.base.coefficients(o.manifest)
    if F.sha(o.frame)!="5a642b771439799ec13dd279145de1e8d599dee6639d6c8418de88575f2ad304" or span!=344:
        raise ValueError("The original covered angular frame or actual source span differs")
    right=c.base.crown();nu=4096;gamma=c.true_frame(o.frame,nu)
    df=F.DirectedDFT(2*nu);phase=df.phase(962,1,2*nu)
    cv=c.subcells(c.exact_radial_tables(native),6)
    sv,authentication=c.complete_spline_tables(o.field,x,shape,o.base)
    rows=[];total=0;minimum=1e4
    def visit(t,depth,reg,w):
        nonlocal total,minimum
        l,h=Q(t,2**depth),Q(1,2**depth)
        jets=c.physical(reg,w,right,gamma,df,phase,nu,l,h)
        k=c.G.raw_measure(jets,float(np.nextafter(o.curvature,-np.inf)))["raw_K_Sylvester_min"]
        if k>0 or depth>=14:
            total+=nu;minimum=min(minimum,k)
            rows.append([t,depth,k])
            return
        aa,ab=c.split(reg);ba,bb=c.split(w)
        visit(2*t,depth+1,aa,ba);visit(2*t+1,depth+1,ab,bb)
    for i in (62,63):visit(i,6,cv[i],sv[i])
    units=sum(2**(14-depth) for _,depth,_ in rows)
    if units!=512 or not all(31*2**depth<=32*t<32*2**depth for t,depth,_ in rows):
        raise ArithmeticError("Incomplete exact final-two-span partition")
    result=dict(source=F.sha(Path(__file__)),physical=FIELD,coefficient=COEF,base=BASE,metric=observer,
                original_full_receipt=PARENT_RECEIPT,original_full_partition=[64,1424,5832704],
                angular_halfsector=nu,original_R358_span=span,frame=F.sha(o.frame),actual_root_spans=[62,63],
                actual_spline_authentication=authentication,threshold=o.curvature,minimum_sylvester=float(minimum),
                cells=total,leaves=len(rows),depth14_units=units,failed=sum(k<=0 for _,_,k in rows),
                proves_original_stricter_curvature=False)
    o.out.write_text(json.dumps(result,allow_nan=False)+"\n")
    print(json.dumps(dict(stage="separate_8333_two_terminal_spans_real_curvature",**result,receipt=F.sha(o.out))),flush=True)
    if result["failed"]:raise ArithmeticError("The separate wider curvature budget has unresolved physical cells")

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for n in ("manifest","frame","field","base","out"):ap.add_argument("--"+n,type=Path,required=True)
    ap.add_argument("--curvature",type=float,choices=(9.34,9.41),default=9.41)
    run(ap.parse_args())
