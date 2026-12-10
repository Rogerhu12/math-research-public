"""Verify all positive-cap contacts, thermal geometry and both boundary curvature jets on the exact implicit zero-period port."""
import hashlib,json,sys
from pathlib import Path
from types import SimpleNamespace,FunctionType
import numpy as np
from scipy.interpolate import BSpline
from flint import arb,ctx
from r940_enclose_all_horizontal_rolling_centers_and_test_the_actual_chiral_support_for_two_separated_maximizers import ar,box,diff_table
from r940_enclose_every_real_rolling_contact_and_the_complete_thermal_cap_on_the_constant_geodesic_curvature_port import Orbit
from r940_enclose_every_contact_normal_against_the_entire_actual_chiral_rolling_curve import work
from r940_certify_the_fixed_eighth_order_thermal_support_of_the_actual_chiral_rolling_centers_on_its_entire_cap import cap
from r940_prescribe_the_second_intrinsic_curvature_jet_by_a_true_angular_support_change_on_the_corrected_chiral_orbit import jet

def main():
    ctx.prec=192;cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    path=next(root.rglob('constant-curvature-chiral-rim-with-exact-vanishing-codazzi-period.npz'));assert hashlib.sha256(path.read_bytes()).hexdigest()==cfg['input']
    d=np.load(path);X=BSpline(d['knots'],d['position_controls'],9,extrapolate='periodic');B=BSpline(d['knots'],d['height_direction_controls'],9,extrapolate='periodic')
    S=SimpleNamespace(X=X,raw=B,r0=float(d['r']));tt,t,original,coeff=diff_table(S);lam=box(*map(ar,d['root_interval']));O=Orbit(ar(d['c']));r=ar(S.r0);g=ar(cfg['Kprime'])
    rc={i:(m,[[x,y,z+lam*b] for x,y,z,b in values]) for i,(m,values) in original.items()}
    # Both existing verifiers consume this exact interval polynomial table for every location, derivative, midpoint, and support witness.
    def with_table(f):return FunctionType(f.__code__,dict(f.__globals__,diff_table=lambda unused:(tt,t,rc,coeff)),f.__name__,f.__defaults__,f.__closure__)
    def save(name,o):
        o['parent']=cfg['input'];(out/(name+'.json')).write_text(json.dumps(o));print(json.dumps(o),flush=True)
    E=with_table(work)(S,O.vector);save('all-geometric-exposure-on-the-zero-period-port',E)
    assert E.get('local_gate_unresolved') is None and E['winding_polygon']==1 and E['all_arc_boxes_avoid_origin'] and E['azimuth_numerator_lower']>0 and E['upper_rim_vertical_normal']<0
    assert E['remaining']==0 and not E['unresolved_saved'] and E['negative_witness'] is None and E['certified_far_lower']>0
    H=with_table(cap)(cfg,S,g,ar(cfg['cusp_width']),O.jets,ar(E['centered_outer_ball_radius_upper'])+arb('1e-12'));save('thermal-spatial-cap-on-the-zero-period-port',H)
    assert H['true_flow_lower']>0 and H['complete_regular_radius_lower']>.286 and H['C_lower']>0
    A=[arb(0)]*3;cnt=0;deep=0
    for k,rec in rc.items():
        h=(t[k+1]-t[k])/16;stack=[(t[k]+j*h,t[k]+(j+1)*h,0) for j in range(16)]
        while stack:
            a,b,depth=stack.pop()
            try:_,v,v1,v2=jet(O,rec,box(a,b),r,g)
            except ArithmeticError:
                if depth>=16:raise
                m=(a+b)/2;stack.extend([(a,m,depth+1),(m,b,depth+1)]);continue
            A=[max(s,abs(y).upper()) for s,y in zip(A,(v,v1,v2))];cnt+=1;deep=max(deep,depth)
    B,Bp,Bpp=A;b1,b2=map(ar,H['absolute_boundary_bounds'][:2]);low=ar(H['C_lower']);eps=arb(2)**-160;delta=ar(cfg['delta']);W=ar(cfg['cusp_width'])
    # The previous derivation uses |b(phi)| over the physical second-jet cutoff, which is supported in 0<=y<=.15.
    ang=box(ar(H['z_min'])-arb('1e-12'),ar(H['z_max'])+W+arb('1e-12'));co=ang.cos().lower();tv=abs(ang.tan()).upper();G=(1+(b1/co)**2).sqrt();hz=b2/co**2+tv+b1*tv/co
    cutoff=1-(eps/W)**5*(126+420+540+315+70);dominant=3*low*cutoff/(4*eps.sqrt()*(1+eps/delta)**arb('1.5'))
    L=B*(4*G**2/W+arb('2.4')*hz+arb('.4')*W)+arb('4.8')*Bp*G/co+arb('.4')*W*(Bpp/co**2+Bp*tv/co)
    P=B*(arb('.4')*W+arb('2.4')*G)+arb('.4')*W*Bp/co;jloss=4*B/(3*low)*7*eps.sqrt()
    assert dominant>2*B and jloss<arb('.00001')
    # Inflate printed binary endpoints of older reporting routines by one ulp.
    lo=lambda a:np.nextafter(float(a.lower()),-np.inf)
    hi=lambda a:np.nextafter(float(a.upper()),np.inf)
    q=dict(zeta_cells=cnt,max_depth=deep,B_derivatives=[hi(s) for s in A],radius_lower=lo(ar(np.nextafter(H['complete_regular_radius_lower'],-np.inf))-eps*L),center_radius_upper=hi(ar(np.nextafter(H['centered_radius_upper'],np.inf))+eps*P),flow_lower=lo(ar(np.nextafter(H['true_flow_lower'],-np.inf))-eps*P),support_Q_loss_upper=hi(eps*L),position_loss_upper=hi(eps*P),positive_cusp_lower=lo(dominant),material_jacobian_loss_upper=hi(jloss))
    assert q['radius_lower']>.286 and q['flow_lower']>0;save('corrected-complete-positive-spatial-cap-on-the-zero-period-port',q)
if __name__=='__main__':main()
