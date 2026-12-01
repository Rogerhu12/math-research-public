"""Use the actual right common frame of the corrected first physical span on the unchanged outer annulus."""
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from affine_macro_cartan import field_data
from annulus_lobatto import digest,R,fl


def read(p):return json.loads(p.read_text())
def up(x):return float(np.nextafter(float(x),np.inf))
def dyad(x):
    unit=1<<768
    return F(-((-x.numerator*unit)//x.denominator),unit)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('field','geometry','cartan','curvature','deep-frame','native-return','corrected-first-span','out'):
        p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();data,cells,controls,r,jets,means,jsha=field_data(a.field,a.geometry)
    cur=read(a.curvature);cart=read(a.cartan);seam=read(a.corrected_first_span);native=read(a.native_return);deep=read(a.deep_frame)
    sha=digest(a.field);key=data['geometry'].item();N=2*len(data['Hphysical'])
    assert N==64 and sha==seam['field']==deep['field']==native['field']==cart['field_sha256']==cur['field_sha256']
    assert key==seam['metric']==deep['metric']==native['metric']==cart['geometry_sha256']==cur['geometry_sha256']
    assert seam['source_state']==deep['source_state']==native['saved_root'] and native['verified']
    assert min(native['min_A'],native['min_D'])>0 and max(native['root_blocks'].values())<1e-9
    assert seam['deep_frame_sha256']==digest(a.deep_frame) and cart['geometry_file_sha256']==deep['scientific_inputs']['full_metric']==digest(a.geometry)
    assert seam['physical_radius_height_jets_sha256']==cur['physical_radius_height_jets_sha256']==cart['physical_radius_height_jets_sha256']==jsha
    assert digest(a.cartan)==cur['cartan_sha256']
    assert seam['right_index']==1 and seam['modes']==N//2 and seam['radial_nodes']==len(r)
    assert seam['left_common_vertical_twojet'] and seam['right_common_vertical_twojet']
    assert seam['exact_target_meridian_common_twojet'] and F(seam['exact_target_AA'])==fl.AA
    assert (seam['exact_target_w_at_cut'],seam['exact_target_dwr_at_cut'],seam['exact_target_ddwr_at_cut'])==('AA*r_i','0','0')
    j=1;r0=F(r[j]);assert F(seam['frame_radius'])==r0<F(1,10**30)
    # The radius and five arrays are original knot words. The exact common rotational
    # background is included separately on both sides by the physical definition.
    hh,hp,hpp=[v[j] for v in jets];mp,mpp=[v[j] for v in means]
    words=np.asarray([r[j],*hh,*hp,*hpp,mp,mpp],dtype='<f8')
    expected=hashlib.sha256(words.tobytes()).hexdigest()
    assert seam['right_jet_sha256']==expected
    fr=seam['outer_common_frame'];phi=F(fr['phi_W2']);C=F(fr['C_W2'])
    assert min(phi,C)>=0 and F(deep['exact_cut_B'])==cells[-1][1]
    modes=np.arange(2,N+1,2)
    H=[F(x) for x in hh];Hp=[F(x) for x in hp];Hpp=[F(x) for x in hpp]
    bg=max(abs(w) for _,_,co in cells for w in co)
    wp=max(abs(w+d) for l,u,co in cells for w,d in zip(co,fl.lift(fl.derivative(co,u-l))))
    s1=abs(F(mp))+sum(map(abs,Hp))+bg*r0
    q1=sum(int(n)*abs(w) for n,w in zip(modes,H))/r0
    ds1=wp+abs(F(mpp))+sum(map(abs,Hpp))
    dq1=sum(int(n)*abs(dh-h/r0) for n,dh,h in zip(modes,Hp,H))/r0
    assert bg<3 and wp<6 and s1<15*r0 and q1<15*r0 and ds1<20 and dq1<20
    # R161 circular-reference estimates are local jet inequalities at this radius.
    ch=11000*r0**2;vv=4000*r0**3
    chi=dyad(ch+phi);chit=dyad(N*ch+phi)
    V=dyad(vv+2*C+r0*phi)
    Vt=dyad(N*vv+4*C+phi*(2*r0+(1+N)*vv))
    # Include the new initial data in the complete annular bounds. Adding the
    # old circular contribution a second time gives a safe upper bound.
    D=F(cart['lower_D']);W=F(cart['max_abs_background_slope']);sqrtE=1+W*W/2;rim=F(R)
    et=dyad(F(cart['eta_upper'])+V/r0+sqrtE*chi);metric=dyad(F(5,2)*et+2*et**2)
    h=max(map(F,cur['micro_and_regular_hessian']));WP=max(map(F,cur['max_abs_wprime']))
    FR=W+rim*F(cur['fr_correction_over_r']);Q=rim*F(cur['ftheta_over_r2']);b0=FR*Q/D
    ar=(W*WP+FR*h)/D;br=(h*Q+FR*h+b0*ar)/D;c_r=(Q*h+b0*br)/D
    orr=Q*sqrtE*(h+W*WP*FR)/D**3;ot=(1+rim*c_r+rim*b0*orr)/D
    ce=dyad(F(cur['chi_over_r'])+chi/r0);ct=dyad(F(cur['dtheta_chi_over_r'])+chit/r0)
    ve=dyad(V/r0**2+sqrtE*ce/2);aet=FR*(Q+rim*h)/D+sqrtE*(ot+rim*ce)
    vt=dyad(Vt/r0**2+(aet*ce+sqrtE*ct)/2)
    # The radial-radial frame error vanishes. For a unit v the other two
    # covariant slots contribute at most 2 b |v1*v2| + d*v2**2.
    # A majorant lambda satisfies lambda>=d and lambda*(lambda-d)>=b*b.
    b=sqrtE*ce+ve;d=ce+vt
    vbound=min(d+b,d+b*b/d) if d else b
    fe=dyad(vbound);assert fe>=d and fe*(fe-d)>=b*b
    formal=max(map(F,cur['micro_and_regular_formal_shape']))
    if metric>=1:raise ArithmeticError('Actual incoming frame is too large for positive metric lower bound')
    K=dyad((formal+fe)/(1-metric))
    sm=F(seam['metric_upper_exact']);sk=F(seam['principal_upper_exact'])
    assert 0<=sm<=F(seam['continuous_relative_metric_upper']) and 0<=sk<=F(seam['continuous_actual_principal_upper'])
    old=dict(metric_sha=digest(a.cartan),curvature_sha=digest(a.curvature))
    out=dict(field=sha,metric=key,source_state=native['saved_root'],corrected_first_span=digest(a.corrected_first_span),
             unchanged_outer_certificates=old,first_original_knot=float(r[0]),outer_restart_radius=str(r0),right_jet_sha256=expected,
             actual_initial_normalized=dict(V_over_r2=up(V/r0**2),V_theta_over_r2=up(Vt/r0**2),chi_over_r=up(chi/r0),chi_theta_over_r=up(chit/r0)),
             actual_unchanged_remainder_metric_upper=up(metric),actual_unchanged_remainder_curvature_upper=up(K),
             complete_registered_annular_metric_upper=up(max(metric,sm)),complete_registered_annular_curvature_upper=up(max(K,sk)),
             scope='Exact same scalar height from r[1] to R developed with the common horizontal frame of the reconstructed first span. Old nonnegative weighted and prefix integrals over the unchanged scalar field from r[0] bound their restrictions to r[1] through R. Only the new segment contributes over the analytic cut through r[1]. Deep region and outer-shoulder seam must be accounted separately.')
    a.out.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n');print(json.dumps(out),flush=True)
if __name__=='__main__':main()
