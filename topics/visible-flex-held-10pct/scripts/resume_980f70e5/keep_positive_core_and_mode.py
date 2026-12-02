"""Bind the connected original positive-curvature macro annulus and a true nonrotational keep Cauchy coefficient."""
import argparse,json,math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from keep_characteristic_windows import metric,CAP
from keep_codazzi_collar import read,sha,en

def main(a):
    g=read(a.geometry);core=read(a.core);curve=read(a.collar);raw=read(a.raw)
    assert sha(a.geometry)==core['original_inputs']['geometry']==curve['original_geometry']=='80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30'
    assert sha(a.raw)==curve['original_rim'] and core['metric']==curve['original_metric'] and sha(a.collar)=='93658436f1620ebc100f3bde04d4342997f652bc60baaa626ac49e988f004b8e' and sha(a.ref)==curve['original_signed_reference']
    R,W=(Q(float.fromhex(raw[k])) for k in ('R_hex','W_hex'));win=[(k,Q(l),Q(h),Q(v)) for k,l,h,v in g['macro_affine']['windows']];assert len(win)==13
    lo=Q(float(1e-5));r0=Q(core['ordered_changes']['original_rotational_window']);hi=Q(53,200);assert Q(1,100000)<=lo<r0<hi and r0-lo==Q(1,590295810358705651712)
    bounds=sorted({lo,hi,*[v for _,l,h,_ in win for v in (l,h) if lo<v<hi]});qmin=None;wmin=None;count=0
    for left,right in zip(bounds,bounds[1:]):
        N=math.ceil((right-left)*5000)
        for j in range(N):
            x=left+(right-left)*j/N;y=left+(right-left)*(j+1)/N;w,q,_,_=metric(R,W,win,x,y);assert w.l>0 and q.l>0
            qmin=q.l if qmin is None else min(qmin,q.l);wmin=w.l if wmin is None else min(wmin,w.l);count+=1
    s=next(v for v in curve['samples'] if v[0]==123);assert curve['sample_columns'][4]=='endpoint_error' and s[2]=='T';err=Q(13111,1000000);assert Q(float(np.nextafter(s[4],np.inf)))<err
    with np.load(a.ref) as f:
        r=Q(f['r'][124]);amp=Q(f['y'][124,1,1]);assert r==Q(curve['positive_chart_starts'])==Q(s[1]) and r0<r<hi
    assert abs(amp)-err>Q('.07797');out=dict(source=sha(Path(__file__)),geometry=sha(a.geometry),raw=sha(a.raw),original_metric=core['metric'],R209_definition=sha(a.core),R221=sha(a.collar),R219_reference=sha(a.ref),macro_lower=str(lo),retained_rotational_upper=str(r0),rotational_positive_open_width=str(r0-lo),positive_annulus_upper=str(hi),cells=count,radial_q_lower=en(Q(qmin,CAP)),radial_w_lower=en(Q(wmin,CAP)),mode_witness_radius=str(r),mode_raw_frequency=2,signed_reference_imag_coefficient=str(amp),certified_error_upper=str(err),true_mode_absolute_lower=en(abs(amp)-err));a.out.write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('raw','geometry','core','collar','ref','out'):p.add_argument('--'+k,type=Path,required=True)
    main(p.parse_args())
