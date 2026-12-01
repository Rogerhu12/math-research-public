"""Measure how much of a paid Cartan absolute residual bound is forced by the exact finite macro height itself."""
import argparse
import json
from fractions import Fraction as F
from math import comb, isqrt, lcm
from pathlib import Path

import numpy as np

from affine_macro_cartan import field_data
from affine_macro_polynomials import atoms, background, restricted, to_fixed
from annulus_lobatto import R, digest, fl
from bernstein_laurent import angular_height, mean_slope
from fixed_laurent import FixedPoly


def outer(x):
    return float(np.nextafter(float(x), np.inf))


def lower(x):
    return max(0.,float(np.nextafter(float(x), -np.inf)))


def bernstein(p):
    n=len(p.a)-1
    den=lcm(*(comb(n,k) for k in range(n+1)))
    a=p.a*np.array([den//comb(n,k) for k in range(n+1)],dtype=object)[:,None]
    b=np.array([sum(comb(j,k)*a[k] for k in range(j+1)) for j in range(n+1)],dtype=object)
    return b,den*p.one,F(p.error,p.one)


def halves(a):
    n=len(a)-1;v=a;left=[a[0]*(1<<n)];right=[a[-1]*(1<<n)]
    for j in range(1,n+1):
        v=v[1:]+v[:-1];factor=1<<(n-j)
        left.append(v[0]*factor);right.append(v[-1]*factor)
    return np.stack(left),np.stack(right[::-1]),1<<n


def partition(a,den,l,u,depth):
    if not depth:
        yield a,den,l,u
        return
    b,c,k=halves(a);m=(l+u)/2
    yield from partition(b,k*den,l,m,depth-1)
    yield from partition(c,k*den,m,u,depth-1)


def numerator(hp,mn,aa,bb,controls,rim):
    d=bb-aa;wq,wpq=background(aa,bb,fl.K,rim,controls);w,wp=to_fixed(wq),to_fixed(wpq)
    r=FixedPoly.rational([[aa],[d]]);hr=hp.radial_derivative(d);p=mn+hr+w;T=hp.angular()
    rr=r*r;r3=rr*r;E=1+w*w;B=hr.angular()*r-T;L=E*p.radial_derivative(d)-w*wp*p
    C=-E*T.angular()+r*p;ww=w*wp
    return rr*L*C+E*E*B*B-r3*E*ww-r*E*ww*T*T+r3*ww*p*p


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('field','geometry','cartan','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--levels',type=int,default=2,help='Dyadic subdivisions of each polynomial atom')
    a=p.parse_args();assert 0<=a.levels<=5
    z,cells,controls,r,jets,means,hsha=field_data(a.field,a.geometry)
    rec=json.loads(a.cartan.read_text());assert digest(a.field)==rec['field_sha256'] and digest(a.geometry)==rec['geometry_file_sha256']
    assert hsha==rec['physical_radius_height_jets_sha256'] and z['geometry'].item()==rec['geometry_sha256']
    FixedPoly.bits=rec['fixed_bits'];FixedPoly.one=1<<FixedPoly.bits
    rim=F(R);emax=(1+F(rec['max_abs_background_slope'])**2)**3
    first=next(i for i,v in enumerate(r) if F(v)>=fl.RO)
    group=[];totals=[F(0)]*4;point=[F(0)]*3;M=len(z['Hphysical'])
    for i in range(first,len(r)-1):
        l,u=F(r[i]),F(r[i+1]);d=u-l
        h=angular_height(jets,i,d);mean=mean_slope(means,i,d)
        local=[F(0)]*4;peaks=[F(0)]*3
        for aa,bb in atoms(l,u):
            alpha=(aa-l)/d;beta=(bb-aa)/d
            hp=to_fixed(restricted(h,alpha,beta));mn=to_fixed(restricted(mean,alpha,beta))
            b,den,err=bernstein(numerator(hp,mn,aa,bb,controls,rim))
            # Frequencies are physical frequencies, so this distinguishes the
            # M retained even harmonics from the full quadratic determinant.
            freq=2*np.arange(-(b.shape[1]//2),b.shape[1]//2+1)
            masks=(np.ones(len(freq),bool),np.abs(freq)<=2*M,np.abs(freq)>2*M)
            for co,dd,left,right in partition(b,den,aa,bb,a.levels):
                lo,hi=np.min(co,axis=0),np.max(co,axis=0)
                # For every material radius each Fourier coefficient belongs to
                # its Bernstein hull. Parseval gives three all-angle RMS lower
                # bounds; subtract the outward l1 coefficient-ball error once.
                dist=np.maximum(0,np.maximum(lo,-hi))
                mass=(right**2-left**2)/2-(right**3-left**3)/(3*rim)
                low=[max(F(0),F(isqrt(int(sum(x*x for x in dist[mask]))),dd)-err)/(right**4*emax) for mask in masks]
                up=(F(max(sum(abs(row)) for row in co),dd)+err)/left**4
                assert max(low)<=up
                for j,v in enumerate(low):local[j]+=mass*v;peaks[j]=max(peaks[j],v)
                local[-1]+=mass*up
        for j,v in enumerate(local):totals[j]+=v
        for j,v in enumerate(peaks):point[j]=max(point[j],v)
        group.append(dict(span=i,left=float(l),right=float(u),absolute_mass_floor=lower(local[0]),projected_mass_floor=lower(local[1]),
                          unprojected_mass_floor=lower(local[2]),absolute_mass_upper=outer(local[-1]),
                          positive_domain_darboux_rms_lower=lower(peaks[0])))
    old=F(rec['macro_weighted_upper']);weighted_hi=min(old,totals[-1]);assert totals[0]<=weighted_hi
    total_hi=F(rec['micro_weighted_upper'])+weighted_hi
    eta=F(rec['initial_circular_eta'])+F(rec['metric_factor'])*total_hi
    report=dict(field=digest(a.field),metric=rec['geometry_sha256'],cartan=digest(a.cartan),height_jets=hsha,
                dyadic_levels=a.levels,radial_nodes=len(r),modes=M,macro_weighted_upper=outer(weighted_hi),
                actual_macro_weighted_supremum_lower=lower(totals[0]),retained_angle_weighted_rms_lower=lower(totals[1]),
                higher_angle_weighted_rms_lower=lower(totals[2]),macro_supremum_lower=lower(point[0]),
                retained_angle_supremum_lower=lower(point[1]),higher_angle_supremum_lower=lower(point[2]),
                circular_metric_upper_by_absolute_cartan=outer(F(5,2)*eta+2*eta**2),
                retained_upper_fraction=outer(weighted_hi/old),forced_fraction_of_old_bound=lower(totals[0]/old),
                worst_source_spans=sorted(group,key=lambda v:-v['absolute_mass_upper'])[:12],
                scope='Continuous in angle and radius for the actual fixed-height polynomial. Lower bounds measure Darboux curvature residual or its integral of absolute angular amplitude, not induced metric error. A large genuine residual can still have radial sign cancellation in the signed Cartan primitive.')
    a.out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n');print(json.dumps(report),flush=True)


if __name__=='__main__':main()
