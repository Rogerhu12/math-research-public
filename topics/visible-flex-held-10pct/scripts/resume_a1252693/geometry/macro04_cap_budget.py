"""Combine authenticated finite annular and shoulder certificates for the frozen 0.4 macro metric."""
import argparse
import json
import math
from fractions import Fraction as F
from pathlib import Path
import hashlib

import numpy as np


def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_text())
def up(x):return float(np.nextafter(float(x),np.inf))
def down(x):return float(np.nextafter(float(x),-np.inf))
def root(x,above):
    assert x>=0
    y=F(math.sqrt(float(x)))
    while (y*y<x if above else y*y>x):y=F(float(np.nextafter(float(y),np.inf if above else -np.inf)))
    return y


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('field','geometry','cartan','diameter','tensor','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--curvature',type=Path);p.add_argument('--shoulder-geometry',type=Path)
    a=p.parse_args();f=np.load(a.field);tensor=np.load(a.tensor);c=read(a.cartan);d=read(a.diameter)
    metric='7dbece97bee21ef7c3c7ea5c340752e391896712bd0edc115d6dd1c910ca077c'
    assert digest(a.field)==c['field_sha256']=='f51939c9c9f83bab8a58f7c5a8d73b9f006daf5ffb86827d19f1b0105cb42975'
    assert digest(a.geometry)==c['geometry_file_sha256']=='c915f8a843b67377461ac500c1b3b0681316d45d02a9f346afd794b31bbc10b1'
    assert f['geometry'].item()==c['geometry_sha256']==d['source_metric']==metric
    assert digest(a.tensor)==d['tensor_sha256']
    assert d['source_raw_sha256']=='0180993252f0a8396e87223cfee0d8b79d1d5435e2876ab83467b14b3970f06e'
    assert d['source_physical_sha256']=='de5ba9a3b537445861d7da4b81b1c5d69142d81ac3056efabf055cf4012d4dd0'
    assert hashlib.sha256(np.asarray(f['Hphysical'],dtype='<f8').tobytes()).hexdigest()==d['source_H_sha256']
    # The lifting is supported near the equator and vanishes identically at this outer shoulder rim.
    assert tensor['knots'][-1]>tensor['lift_width'] and np.all(tensor['even']%2==0)
    iz=2*len(tensor['odd']);zrim=tensor['jets'][0,iz:,-1]
    zlo=F(float(zrim[0]))-sum(F(abs(float(v))) for v in zrim[1:])
    assert zlo>0
    R=F(float(f['R']));w=F(c['max_abs_background_slope']);det=F(c['lower_D']);err=F(c['relative_metric_upper'])
    assert 0<det<=1 and 0<=err<det and 0<w
    tangent=R*root(1+w*w,True)
    vertical=R*root((1+w*w)*(1-det),True)
    x=F(d['rim_xy_upper'])+tangent
    zhi=F(d['rim_abs_z_upper'])+vertical
    z=zlo-vertical
    assert z>0
    radius=root(x*x+zhi*zhi,True);b=root((1-det)/(1-err),True)
    assert b<1
    support=z*root(1-b*b,False)-x*b
    G=F(d['analytic_core_axis_gap_exact']);sh=F(d['shoulder_diameter_upper'])/2
    cutoff=R*F.from_float(float(np.exp(-f['x'][-1])))
    out=dict(metric=metric,field_sha256=digest(a.field),geometry_sha256=digest(a.geometry),cartan_sha256=digest(a.cartan),
             finite_shoulder_tensor_sha256=digest(a.tensor),finite_shoulder_diameter_receipt=digest(a.diameter),
             shoulder_diameter_upper=up(2*sh),material_G_exact=str(G),material_G_lower=down(G),
             signed_shoulder_rim_height_lower=down(zlo),rim_horizontal_upper=d['rim_xy_upper'],rim_absolute_height_upper=d['rim_abs_z_upper'],
             maximum_annular_background_slope=up(w),annular_domain_factor_lower=down(det),annular_relative_metric_upper=up(err),
             annular_radial_curve_length_upper=up(tangent),vertical_change_upper=up(vertical),cap_horizontal_position_upper=up(x),
             cap_signed_height_lower=down(z),cap_absolute_height_upper=up(zhi),annular_position_radius_upper_if_registered=up(radius),
             upper_cap_horizontal_unit_normal_upper=up(b),annular_support_lower_if_registered_and_oriented=down(support),
             remaining_C0_seam_and_inner_length_to_keep_shoulder_diameter=down(sh-radius),
             remaining_C0_seam_and_inner_length_for_material_threshold=down(5*G-radius),
             numerical_inner_cut_radius=float(cutoff),
             scope='Finite shoulder and positive-radius annulus; a common vertical axis and outer rim are required. For a positional seam mismatch eta0 add eta0 to the cap radius. The omitted inner patch needs its own radial length, normal, and reach estimates. A controlled radius does not certify its normals.')
    if a.curvature:
        k=read(a.curvature)
        assert k['field_sha256']==digest(a.field) and k['geometry_sha256']==metric and k['cartan_sha256']==digest(a.cartan)
        out['actual_annular_principal_upper']=k['continuous_actual_absolute_principal']
        out['curvature_receipt']=digest(a.curvature)
    if a.shoulder_geometry:
        t=read(a.shoulder_geometry);assert t['data_sha256']==digest(a.tensor) and t['excluded_center_width']==0
        bb=t['bounds'];K=F(t['thresholds']['curvature'])
        out['shoulder_continuous_geometry']=dict(artifact=digest(a.shoulder_geometry),boxes=t['boxes'],support_lower=bb['support_lower'],
             curvature_psd_diagonal_lower=bb['curvature_psd_diagonal_lower'],curvature_psd_det_lower=bb['curvature_psd_det_lower'],
             curvature_limit=float(K),curvature_bound_paid=bool(min(bb['curvature_psd_diagonal_lower'],bb['curvature_psd_det_lower'])>0),
             radial_projection_lower=bb['planar_radial_projection_lower'],azimuth_lower=bb['azimuth_numerator_lower'])
    a.out.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n');print(json.dumps(out),flush=True)

if __name__=='__main__':main()
