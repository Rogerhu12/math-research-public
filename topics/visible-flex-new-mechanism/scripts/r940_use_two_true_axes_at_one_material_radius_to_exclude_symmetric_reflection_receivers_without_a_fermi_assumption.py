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
        j=1680
        X=d['scaled_local_xyz_n'][i,j,:3]
        E=arb(int(d['scaled_radius_errors'][i,j,0]))/S
        P=arb(int(d['price_radius'][j]))/S
        other=int(np.argmax(d['polar_index']))
        iu=int(d['polar_index'][other])
        Y=d['scaled_local_xyz_n'][other,j,:3]
        EY=arb(int(d['scaled_radius_errors'][other,j,0]))/S
        y_height=int(Y[2])/arb(S)-EY-P*(arb.pi()/2-(2*iu+1)*arb.pi()/1536)
    phi=arb.pi()/1536
    z=arb(int(X[2]))/S
    x=(phi.cos()*int(X[0])-phi.sin()*int(X[1]))/S
    err=E+P*phi
    lower,upper=arb(41)/100,arb(56)/100
    d2=max(abs(x-lower).upper(),abs(x-upper).upper())**2+(z-h)**2
    first=d2.sqrt()+err
    assert first<2*r
    true_final_vertical=y_height-h
    assert true_final_vertical>arb(1000002)/1000000*arb.pi()*r
    # Rim observations and tangent angle from 47655433487, same true circle and orientation.
    xr=arb('1.167752 +/- .000042')
    zr=arb('-.394854 +/- .000026')
    angle=arb('-.541634 +/- .000003')
    center_x=xr+r*angle.sin()
    center_z=zr-r*angle.cos()
    dx=max(abs(center_x-(upper-r)).upper(),abs(center_x-4*r).upper())
    second=(dx**2+(center_z-h)**2).sqrt()
    assert second<2*r
    row=dict(index=j,secondary_angle_block=iu,strict_final_vertical=float(true_final_vertical.lower()),initial_intrinsic_short_upper=float((arb.pi()*r).upper()),meridian_x=[float((x-err).lower()),float((x+err).upper())],
        meridian_z=[float((z-err).lower()),float((z+err).upper())],
        small_radius_chord=float(first.upper()),larger_radius_opposite_distance=float(second.upper()))
    print('WHOLE_SYMMETRIC_EQUATOR_EXCLUSION',json.dumps(row))
    Path('result').mkdir(exist_ok=True)
    Path('result/entire-centered-axis-cut.json').write_text(json.dumps(row,indent=1)+'\n')

if __name__=='__main__':main()
