"""Compute actual signed material half-chords on a returned field and shoulder, with an explicit inner-disk allowance."""
import argparse
import json
from pathlib import Path
import sys
from fractions import Fraction as Q
import numpy as np
from scipy.interpolate import PPoly
from cartesian_axis_collar import UNIT, Poly, atoms, background, ceil, floor, fl, field_data, mean_slope, node_height, quintic, restricted, scalar_range, down, up
from cartesian_axis_columns import read, sha


def regular_square_root(z):
    zl,zh=scalar_range(z)
    mag=max(abs(zl),abs(zh))
    assert mag<Q(1,4)
    exact=[Q(v[0],z.den) for v in z.a]
    c=[int(v*UNIT//1) for v in exact]
    e=sum(v-Q(w,UNIT) for v,w in zip(exact,c))
    x=mag+e
    assert x<Q(1,4)
    mid=Q(0);power=np.array([1],dtype=object)
    for j,k in enumerate((Q(1,2),Q(-1,8),Q(1,16),Q(-5,128)),1):
        power=np.convolve(power,np.asarray(c,dtype=object))
        mid+=k*sum(Q(int(v),i+1) for i,v in enumerate(power))/UNIT**j
    err=e+x**5/(1-x)
    return mid-err,mid+err,mag


def integrate(r,jets,means,controls,axis):
    m=jets[0].shape[1];sign=[1 if axis==0 else (-1)**(i+1) for i in range(m)]
    heights=[node_height(jets,i,sign) for i in range(1,len(r))]
    first=next(i for i,v in enumerate(r) if Q(v)>=Q(1,100000))
    R=Q(r[-1]);lo=Q(0);hi=Q(0);micro=Q(0);maxz=Q(0);atoms_count=0
    for i in range(1,len(r)-1):
        l,u=Q(r[i]),Q(r[i+1]);h=u-l
        hh=Poly.rational([[a] for a in quintic(heights[i-1],heights[i],h)])
        v=mean_slope(means,i,h)+hh.radial_derivative(h)
        if i<first:
            vp=max(map(abs,scalar_range(v)))
            # All log Bernstein coefficients and the adjacent regular w/r are below three.
            # The positive square root then gives |a-1|<=|2wv+v^2|.
            z=vp*(6*u+vp);assert z<Q(1,2)
            micro=ceil(micro+h*z)
        else:
            for a,b in atoms(l,u):
                w,_=background(a,b,fl.K,R,controls)
                vv=restricted(v,(a-l)/h,(b-a)/h)
                bot,top,z=regular_square_root(-vv*(w*2+vv))
                lo=floor(lo+(b-a)*bot);hi=ceil(hi+(b-a)*top)
                maxz=max(maxz,z);atoms_count+=1
    # The shared inner template has |w|<1 before the first full annular node.
    # Any candidate meeting the full metric gate 1e-6 bounds the radial arclength
    # by r1*sqrt((1+1e-6)*2). This in turn bounds the absolute horizontal projection.
    assert Q(2)*(1+Q(1,10**6))<Q(3,2)**2
    core=Q(5,2)*Q(r[1])
    return R+lo-micro-core,R+hi+micro+core,dict(micro_curve_allowance=up(micro),inner_metric_gate_allowance=up(core),regular_max_abs_z=up(maxz),regular_atoms=atoms_count)


def shoulder_radius(folder,reference_tensor,reference_tag):
    meta=read(folder/'summary.json')
    for k in ('config_sha256','profile_sha256','requested_q','meridian_length','peak','turn_caps'):
        assert meta[k]==reference_tag[k]
    with np.load(reference_tensor) as src:
        rbase=src['radius_jets'][0,0,-1];odd=src['odd'];even=src['even']
        assert src['knots'][-1]==meta['meridian_length']
    with np.load(folder/'physical.npz') as p:
        x=p['s'];c=p['coeff'];Y=PPoly(c,x)(x[-1])*meta['requested_q']
        assert x[-1]==meta['meridian_length'] and len(Y)==97
    n=len(odd);rx=np.zeros(n);ry=np.zeros(n);rx[0]=ry[0]=rbase
    rx[0]+=Y[0];ry[0]+=Y[0]
    # CartesianTensor at the zero-warp end, retaining the original binary64 arithmetic.
    for j,m in enumerate(even):
        R=Y[1+j];T=Y[1+len(even)+j];k=(int(m)-2)//2
        rx[k]+=(R-T)/2;rx[k+1]+=(R+T)/2
        ry[k]+=(T-R)/2;ry[k+1]+=(R+T)/2
    return [sum(map(Q,rx)),sum(Q(v)*(-1)**j for j,v in enumerate(ry))],(rx,ry)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('field','geometry','shoulder','anchor','axis-packet','center-tensor','out'):
        p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();ax=read(a.axis_packet);base=a.anchor/'spectral-strong-return/field-001.npz'
    sh0=a.anchor/'spectral-strong-shoulder/shoulder/dirichlet-001'
    frozen=read(sh0/'summary.json');sm=read(a.shoulder/'summary.json')
    assert sm['solver_success'] and sm['fixed'] and sm['terminal_kind']=='prescribed-physical-Dirichlet-height'
    assert sha(a.field)==sm['angular_source_field'] and sha(a.geometry)==sm['angular_geometry_file']
    assert sha(a.shoulder/'physical.npz')==sm['quintic_sha256'] and sha(a.shoulder/'state.npz')==sm['raw_sha256']
    assert sha(base)==ax['field']
    bb,ref=shoulder_radius(sh0,a.center_tensor,frozen)
    with np.load(a.center_tensor) as t:
        n=len(t['odd']);assert np.array_equal(t['jets'][0,:n,-1],ref[0]) and np.array_equal(t['jets'][0,n:2*n,-1],ref[1])
    rho,_=shoulder_radius(a.shoulder,a.center_tensor,frozen)
    f,cells,controls,r,jets,means,hsha=field_data(a.field,a.geometry)
    assert np.array_equal(f['Hphysical'],sm['imposed_height']) and f['geometry'].item()==sm['annular_metric']
    assert max(abs(c) for l,u,cs in cells for c in cs)<3 and fl.K<3 and r[1]<1e-30
    with np.load(base) as old:
        dc=f['coefficients']-old['coefficients'];dh=f['Hphysical']-old['Hphysical'];delta=np.r_[dc,dh]
    predicted=np.asarray(ax['center'])+np.asarray(ax['rows'])@delta
    obs=[]
    for i in range(2):
        l,u,info=integrate(r,jets,means,controls,i)
        result=[down(l-rho[i]),up(u-rho[i])]
        obs.append(dict(angle=ax['angles'][i],signed_half_chord=result,center_linear_prediction=float(predicted[i]),
                    shoulder_radial_coordinate=str(rho[i]),**info))
    report=dict(field=sha(a.field),geometry=sha(a.geometry),metric=sm['annular_metric'],physical_height_jets=hsha,
        physical_shoulder=sm['quintic_sha256'],state=sm['raw_sha256'],shoulder_summary=sha(a.shoulder/'summary.json'),
        shared_shoulder_profile=sm['profile_sha256'],profile_source_tensor=sha(a.center_tensor),source=sha(Path(__file__)),
        center_rows=sha(a.axis_packet),axes=obs,
        scope='Genuine finite annular field and same-height shoulder. The fixed inner template has |w|<1. For any qualifying completion on [0,r1] its unknown signed horizontal displacement differs from r1 by at most 2.5r1. Values use this explicit necessary envelope; a returned candidate native core and cap certificate are separate.')
    a.out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n');print([(x['signed_half_chord'],x['center_linear_prediction']) for x in obs],flush=True)


if __name__=='__main__':main()
