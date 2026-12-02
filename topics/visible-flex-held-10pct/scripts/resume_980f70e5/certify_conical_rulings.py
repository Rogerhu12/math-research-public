"""Enclose the full exact ruled extension of the normalized keep rim on the true constant-slope shoulder."""
import argparse,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import tensor_interval_geometry as I
from arc_port_domain import components,length,dot
from cartesian_rim_registration import table,number
from cartesian_band_domain import sha,read,up,low
from true_profile import TrueTurns,low as ilow,high as ihigh


def times(a,u):
    return I.mul(tuple(np.asarray(x)[...,None] for x in a),u)


def select(a,i):
    return tuple(x[...,i] for x in a)


def bounds(a):
    return [float(np.min(a[0])),float(np.max(a[1]))]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('raw','domain','wiener','shoulder','fixed','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--quarter',type=int,default=768);a=p.parse_args()
    raw,domain,win=map(read,(a.raw,a.domain,a.wiener))
    assert sha(a.wiener)=='6bd677fb78821dbfd56272a8f24ab7e3b7c37375ab502f122ba81bc338e94c90'
    assert win['rim']==sha(a.raw) and win['domain']==sha(a.domain) and domain['shoulder']==raw['source_shoulder_sha256']==sha(a.shoulder)
    assert sha(a.fixed)=='8653df55c241b30f7bab14d0441816e6e0b60a20d4eb296ec9ea8e80c5a1b77b'
    hx=float.fromhex;R=F(hx(raw['R_hex']));W=F(hx(raw['W_hex']));E=1+W*W
    E1=I.sqrt(number(E));odd=raw['odd'];even=raw['even']
    values=[hx(z) for z in raw['x_odd_cos_hex']+raw['y_odd_sin_hex']+[raw['z_mean_hex']]+raw['z_even_cos_hex']]
    with np.load(a.shoulder) as z:
        assert np.array_equal(values,z['jets'][0,:,-1]) and np.array_equal(z['odd'],odd) and np.array_equal(z['even'],even)
        assert (hx(raw['R_hex']),hx(raw['W_hex']))==tuple(read(a.fixed)['physical_cut'][k] for k in ('radius','backgroundSlope'))
        profile=TrueTurns(read(a.fixed),z);row=profile.pieces[-1];assert ilow(row['p'])==ihigh(row['p'])==ilow(row['q'])==ihigh(row['q'])==0
        rlast=(low(ilow(row['radius'])),up(ihigh(row['radius'])))
        lfirst=(low(ilow(row['start'])),up(ihigh(row['start'])))
        lend=(low(ilow(profile.end)),up(ihigh(profile.end)))
    U=lambda key:F(int(win[key]['upper']),10**30)
    L=lambda key:F(int(win[key]['lower']),10**30)
    norm_v,norm_vd,norm_c=map(U,('v_Wiener','dv_Wiener','c_Wiener'))
    bmax=up(norm_v);b=(-bmax,bmax)
    J=(low(1-norm_vd*norm_c),up(1+norm_vd*norm_c))
    assert J[0]>.39649
    # Positive arctangent shear is at most atan(|b|), so these simple intervals cover cos and sin throughout.
    cosdelta=(low(1-norm_v**2/2),1.);sindelta=b
    mu=(low(L('precise_mu_lower')),up(U('precise_mu_upper')))
    cb=table(a.quarter)
    X,p1,p2=[components(values,odd,even,j,cb) for j in range(3)]
    speed=length(p1);T=times(I.div(number(F(1)),speed),p1);D=I.cross(p1,p2);dmag=length(D)
    B=times(I.div(number(F(1)),dmag),D);N=I.cross(B,T);k=I.div(dmag,I.mul(I.square(speed),speed))
    A=I.neg(I.div(number(F(1)),I.mul(mu,k)));Bf=I.neg(I.sqrt(I.sub(number(E),I.square(A))))
    V=I.add(times(A,N),times(Bf,B));V0=times(I.div(number(F(1)),E1),V)
    normal=times(I.div(number(F(1)),E1),I.sub(times(Bf,N),times(A,B)))
    ctr=I.exact(np.array((0.,0.,hx(raw['z_mean_hex']))));X=I.add(ctr,times(I.div(number(R),mu),I.sub(X,ctr)))
    # t>=0 and r^2=(R+t)^2+b^2*t^2 give t<=r-R.
    t=(0.,up(F(rlast[1])-R))
    ray=times(E1,I.add(V0,times(b,T)));Y=I.add(X,times(t,ray))
    Dphi=I.sub(times(cosdelta,T),times(sindelta,V0))
    angular_cross=select(I.cross(Y,Dphi),2)
    polar_ray=select(Y,0)
    support=dot(X,normal);nz=select(normal,2)
    assert bounds(angular_cross)[0]>0 and bounds(polar_ray)[0]>0 and bounds(nz)[0]>0 and bounds(support)[0]>0
    C0=I.div(I.mul(I.mul(mu,k),Bf),E1)
    principal=I.div(I.mul(I.neg(C0),I.add(number(F(1)),I.square(b))),I.mul(number(R),I.mul(J,cosdelta)))
    res=dict(source=sha(Path(__file__)),raw=sha(a.raw),domain=sha(a.domain),wiener=sha(a.wiener),shoulder=sha(a.shoulder),
             physical_meridian=sha(a.fixed),metric=win['metric'],quarter=a.quarter,fixed_R=str(R),fixed_W=str(W),
             initial_arclength=lfirst,terminal_arclength=lend,terminal_outward_radius=rlast,
             arclength_angular_jacobian=J,upper_abs_ruling_shear=bmax,
             positive_vertical_normal=bounds(nz),positive_rotating_radial_projection=bounds(polar_ray),
             positive_polar_angle_numerator=bounds(angular_cross),support=bounds(support),radius_upper=bounds(length(Y))[1],
             principal_abs_upper=bounds(principal)[1],gaussian=0,
             scope='Whole exact constant-slope shoulder annulus with the analytic R208 rim. Power-series/finite fitted numerical endpoints are independent data.')
    a.out.write_text(json.dumps(res,indent=2)+'\n')
    print(res['terminal_outward_radius'],res['positive_polar_angle_numerator'],res['positive_vertical_normal'],res['support'],res['principal_abs_upper'])
if __name__=='__main__':main()
