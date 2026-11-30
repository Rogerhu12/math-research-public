"""Bind a real inner cuff sector, its noncharacteristic Cauchy data, and its first changed normal position term."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib, importlib.util, json

def prove():
    path=Path(__file__).with_name('3f95_r262_spatial_pulse_descent.py')
    if hashlib.sha256(path.read_bytes()).hexdigest()!='2f0700c583c4a062d66838e2c91a66ba666bedb21b3674519b057418827c8d47':
        raise ValueError('Different true two-sleeve initial metric')
    spec=importlib.util.spec_from_file_location('pulse',path)
    D=importlib.util.module_from_spec(spec);spec.loader.exec_module(D)
    p=D.pulse();o=D.model(p); d=Q(3,20);a=Q(47,200)
    k0,k1,J,h=o['kbarlo'],o['kbarhi'],o['J'],o['h']
    Fmin=1-o['w']*k1
    err=((o['z']+o['w']*J)*h+o['w']*o['I'])/Fmin
    # For theta=2*pi+v here, integral P=-e_*-n*v, and Qcut gives <=2*pi*xi.
    assert D.PI0/2-a>D.C+D.E
    xi=Q(44,7)*o['c']
    lo=-a+err+d*max(Q(0),-p['quarter_end_lo']+p['negative_hi']*a+xi)/Fmin
    hi=a-err-d*(p['quarter_end_hi']+p['negative_hi']*a+xi)/Fmin
    left=-Q(19,200);right=-Q(13,200)
    assert lo<left<right<hi
    rem=1-d*(p['m']+o['c'])-o['w']*k1*(1+h*h)-o['jac']
    assert 0<rem<Q(1,1000)
    # All t/angles, lower m and true normal curvature along the given rim.
    mhi=1+d*(p['m']+o['c'])+rem
    Cmin=Fmin*Fmin*k0/mhi
    assert Cmin>Q(1,3)
    e0=D.M.S.E; blo=(1-e0)*(1-(D.PI1*e0/(2*(1-e0)))**2/2)/D.PI1
    old0=o['jac']+d*(p['m']+o['c'])
    old1=1-d*(p['negative_lo']-o['c'])+rem-blo*k0
    ratio=k0*old0/(k1*old1)
    assert ratio>Q(197,100)
    first=10*D.PI0/((1-e0)*e0**3)*(1-1/ratio)
    assert first/20>Q(99000)
    return dict(all_phases_material_offsets=[str(left),str(right)],actual_sector_half_width=str(a),
        uniform_rim_II_uu_lower=str(Q(1,3)),terminal_over_initial_intrinsic_cubic_ratio_lower=str(Q(197,100)),
        true_fifth_normal_position_coefficient_lower=99000,units='sigma=distance in original shoulder material from inner cuff',
        complete_physical_collar_width_computed=False)
if __name__=='__main__':print(json.dumps(prove(),sort_keys=True))
