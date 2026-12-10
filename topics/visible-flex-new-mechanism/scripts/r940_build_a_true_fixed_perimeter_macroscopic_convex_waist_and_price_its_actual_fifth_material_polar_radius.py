"""Exact perimeter-preserving flat strip motion on the fifth world and its first common-pole support test."""
from pathlib import Path
import sys,json,hashlib
import numpy as np
from flint import arb,ctx
from r940_check_every_analytic_fifth_cap_cell_for_a_nonflat_point_before_spatially_bending_its_only_open_flat_waist import q,low
ctx.prec=160
def up(x):
    z=float(x.upper())
    while q(z)<x.upper():z=np.nextafter(z,np.inf)
    return z
def main():
    root,out=map(Path,sys.argv[1:3]);out.mkdir(exist_ok=True);p,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz')
    if hashlib.sha256(p.read_bytes()).hexdigest()!='6294025bcd79e5f60379490a225512f5602a152249345c412e8a860c510470ae':raise ValueError('wrong original state')
    x=np.load(p);coef=x['mass'];H=x['H'][0,0];n=len(coef);k=x['horizontal_modes'];pi=arb.pi()
    em=q(json.loads((p.parent/'certified-frozen-mass.json').read_text())['complete_mass_absolute_error'])
    eps=arb(1205)/10**10;per=2*pi*arb.union((1-eps).sqrt(),(1+eps).sqrt())
    d0up=arb(207808)/100000;r=d0up/10
    dx=2*abs(1+sum(q(u) for u in H));dy=2*abs(1+sum(q(u)*(-1)**((int(f)-1)//2) for f,u in zip(k,H)))
    a1=sum(abs(q(u)*int(f)) for f,u in zip(k,H));a2=sum(abs(q(u)*int(f)**2) for f,u in zip(k,H))
    kmax=(1+a2)/(1-a1)**2
    L=arb(0)
    for j,c0 in enumerate(coef):
        c=[q(v) for v in c0];err=em+sum(abs(z) for z in c[1:])
        cm=arb.union(c[0]-err,c[0]+err);h=8*n
        for v in range(8):
            ya=arb(j*8+v)/h;yb=arb(j*8+v+1)/h;y=arb.union(ya,yb);ta=(1-yb).sqrt();tb=(1-ya).sqrt();t=arb.union(ta,tb)
            L+=4*(tb-ta)*(cm**2*t*t+y**6/(1+y+y*y+y**3)).sqrt()
    # A convex closed planar section of curvature radius >=r is the r-offset of its inner body.
    # The pole can move; opposite anchors with vertical transverse tangents bound their half distance.
    R=L-r*(pi/2-1)
    rows=[];N=3072
    for den in (50,100,200):
        eps_e=arb(1)/den;h=pi/(2*N);I=arb(0)
        for j in range(N):
            # sqrt(cos^2+epsilon^2 sin^2) decreases on the first quadrant.
            ca=(h*j).cos();cb=(h*(j+1)).cos()
            lo=(eps_e**2+(1-eps_e**2)*cb**2).sqrt()
            hi=(eps_e**2+(1-eps_e**2)*ca**2).sqrt()
            I+=4*h*arb.union(lo,hi)
        for aa in (216,225):
            rad=arb(aa)/1000
            for bb in (110,125,140):
                minor=arb(bb)/1000;major=(per-2*pi*rad)/I-minor
                ry=rad+eps_e*major+minor;rx=rad+major+eps_e*minor
                Rmax=rad+((major+eps_e*minor)**2+(minor+eps_e*major)**2).sqrt()
                # Normal angle pi/4, giving signed principal radius at an actual open waist point.
                rho=rad+(major+minor)*eps_e**2/(((1+eps_e**2)/2).sqrt()**3)
                rows.append(dict(epsilon_denominator=den,round_radius=aa,minor_segment=bb,major_bounds=[low(major),up(major)],half_width=[low(ry),up(ry)],long_axis_radius_lower=low(rx),circumradius_upper=up(Rmax),material_witness_lower=low(dy/2-ry),macro_margin=low(dy/2-ry-3*d0up/10),pole_necessary_cut_available=bool(rx<R),entire_curve_strictly_within_horizontal_budget=bool(Rmax<R),waist_focal_radius_lower=low(rad),at_pi_over_4_curvature_lower=low(1/rho)))
    stat=dict(true_initial_diam_upper=up(d0up),initial_waist_opposite_x=[low(dx),up(dx)],initial_waist_opposite_y=[low(dy),up(dy)],closed_perimeter=[low(per),up(per)],pole_length=[low(L),up(L)],max_horizontal_radius_necessary_at_test_r=[low(R),up(R)],original_waist_curvature_upper=up(kmax),choices=rows)
    print('FIFTH FIXED PERIMETER TRUE MACRO WAIST',json.dumps(stat,separators=(',',':')),flush=True)
    (out/'eighteen-prescribed-macroscopic-waists.json').write_text(json.dumps(stat,separators=(',',':')))
if __name__=='__main__':main()
