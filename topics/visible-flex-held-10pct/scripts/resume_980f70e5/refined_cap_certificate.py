"""Certify the whole exact polynomial polar cap on its fixed micro/log/macro physical metric."""
import argparse,json,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from coupled_prefix_metric import powers,upper
from affine_macro_cartan import field_data
from affine_macro_polynomials import atoms,background
from annulus_lobatto import fl
from cartesian_band_domain import read,sha
from geometry_f9f458c8_q20_metric_algebra import numerators,iv_column,restrict_power
from interval_prefix_metric import polynomial_l1_range,psub,pmul


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for kw in ('cap','shoulder','field','geometry','deep','out'):
        ap.add_argument('--'+kw,type=Path,required=True)
    a=ap.parse_args();rec=read(a.cap.with_suffix('.json'));sr=read(a.shoulder.with_suffix('.json'))
    assert sha(a.cap)==rec['arrays'] and sha(a.shoulder)==rec['shoulder']==sr['arrays'] and sha(a.field)==rec['field'] and sha(a.geometry)==rec['geometry']
    fd,cells,controls,allr,_,_,_=field_data(a.field,a.geometry)
    assert rec['fixed_metric']==fd['geometry'].item()
    with np.load(a.cap) as z,np.load(a.shoulder) as s:
        r=z['knots'];J=z['jets'];odd=z['odd'];even=z['even'];rs=F(z['rs'].item())
        end=z['terminal_shoulder'];assert np.array_equal(end,s['jets'][:,:,-1]) and rs==F(s['radius_jets'][1,0,-1]) and s['radius_jets'][2,0,-1]==0
        assert np.array_equal(odd,s['odd']) and np.array_equal(even,s['even']);pole=z['pole'].item()
        disk=np.zeros_like(J[:,:,0]);disk[0,0]=disk[0,len(odd)]=r[0];disk[0,2*len(odd)]=pole;disk[1,0]=disk[1,len(odd)]=1
        assert np.array_equal(disk,J[:,:,0]) and np.array_equal(r,allr[allr>=r[0]])
    # The repaired initial collar uses the same finite Bernstein log cell, extended to its analytic cut.
    # The entire still deeper template has a separate physical bound from its own certificate.
    dd=read(a.deep);assert dd['metric']==rec['fixed_metric'] and sha(a.deep)=='e6f243400a8fbd3e432ee25dd1a01ad9dc0aa55d7ca9feb3d1c75e1c0aeaacdb'
    micro_slope=max(abs(F(v)) for l,u,cell in cells for v in cell)*F(r[0])
    diskerr=max(micro_slope,F(dd['background_abs_w']),abs(F(fl.K))*F(r[0]))**2
    eps=[[F(end[b,j])/rs**b-F(J[b,j,-1]) for j in range(J.shape[1])] for b in range(3)]
    de=[sum(map(abs,row),F(0)) for row in eps]
    modes=list(odd)+list(odd)+[0]+list(even)
    dt=[sum((abs(v)*int(f) for v,f in zip(row,modes)),F(0)) for row in eps]
    hlast=F(r[-1])-F(r[-2]);rminlast=F(r[-2]);assert de[0]==0
    # Pointwise bounds for the canonical Hermite lift H_b and its first derivative.
    end_lift=(F(15,8)/hlast*de[0]+2*de[1]+hlast*de[2]/4+
              (dt[0]+F(2,5)*hlast*dt[1]+hlast**2*dt[2]/20)/rminlast)
    results=[]
    for i in range(len(r)-1):
        l,u=F(r[i]),F(r[i+1]);h=u-l
        raw=powers(r[i:i+2],J[:,:,i:i+2])
        for x,y in atoms(l,u):
            cart=restrict_power(raw,(x-l)/h,(y-x)/h)
            rr=iv_column([x,y-x]);A,B,C,_=numerators(cart,iv_column([F(0)]),rr,y-x,odd,even)
            w,_=background(x,y,fl.K,F(r[-1]),controls)
            w=iv_column([F(v,w.den) for v in w.a[:,0]])
            A=psub(A,pmul(w,w))
            # In g-orthonormal coordinates the radial divisors are sqrt(1+w^2)>=1.
            # Exact angular/radial polynomials are bounded before taking any absolute norm.
            av,bv,cv=(F(polynomial_l1_range(v)) for v in (A,B,C))
            value=max(av+bv/x,cv/x**2+bv/x)
            if i==len(r)-2:value+=2*(1+value)*end_lift+end_lift**2
            results.append((value,i))
        if (i+1)%80==0:print(i+1,upper(max(results)[0]),flush=True)
    worst,where=max(results);out=dict(source=sha(Path(__file__)),cap=sha(a.cap),shoulder=sha(a.shoulder),
        metric=rec['fixed_metric'],positive_annular_spans=len(r)-1,macro_atoms=len(results),entire_angle=True,
        euclidean_disk_physical_error=upper(diskerr),end_jet_rounding_l1=[upper(v) for v in de],end_C1_correction=upper(end_lift),
        exact_two_jets_at_both_interfaces=True,regular_Gram_upper=upper(worst),worst_span=where,
        whole_cap_Gram_upper=upper(max(worst,diskerr)),within_threshold=max(worst,diskerr)<F(1,10**6))
    a.out.write_text(json.dumps(out,indent=2)+'\n');print(out['whole_cap_Gram_upper'])


if __name__=='__main__':main()
