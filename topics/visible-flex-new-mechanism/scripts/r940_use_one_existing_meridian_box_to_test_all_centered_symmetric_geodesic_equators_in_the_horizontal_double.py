"""Test the entire symmetric-receiver range from one interior meridian and the certified rim."""
from pathlib import Path
import json
import numpy as np
from flint import arb

S=10_000_000
r=arb(41)/100
h=-arb(8214752)/S

def main():
    with np.load('source.npz') as d:
        i=int(np.flatnonzero(d['polar_index']==0)[0])
        j=780
        X=d['scaled_local_xyz_n'][i,j,:3]
        E=arb(int(d['scaled_radius_errors'][i,j,0]))/S
        P=arb(int(d['price_radius'][j]))/S
    phi=arb.pi()/1536
    z=arb(int(X[2]))/S
    x=(phi.cos()*int(X[0])-phi.sin()*int(X[1]))/S
    err=E+P*phi
    lower,upper=arb(41)/100,arb(56)/100
    d2=max((x-lower).abs_upper(),(x-upper).abs_upper())**2+(z-h)**2
    first=d2.sqrt()+err
    assert first<2*r
    # Rim observations and tangent angle from 47655433487, same true circle and orientation.
    xr=arb('1.167752 +/- .000042')
    zr=arb('-.394854 +/- .000026')
    angle=arb('-.541634 +/- .000003')
    center_x=xr+r*angle.sin()
    center_z=zr-r*angle.cos()
    dx=max((center_x-(upper-r)).abs_upper(),(center_x-4*r).abs_upper())
    second=(dx**2+(center_z-h)**2).sqrt()
    assert second<2*r
    row=dict(index=j,meridian_x=[float((x-err).lower()),float((x+err).upper())],
        meridian_z=[float((z-err).lower()),float((z+err).upper())],
        small_radius_chord=float(first.upper()),larger_radius_opposite_distance=float(second.upper()))
    print('WHOLE_SYMMETRIC_EQUATOR_EXCLUSION',json.dumps(row))
    Path('result').mkdir(exist_ok=True)
    Path('result/entire-centered-axis-cut.json').write_text(json.dumps(row,indent=1)+'\n')

if __name__=='__main__':main()
