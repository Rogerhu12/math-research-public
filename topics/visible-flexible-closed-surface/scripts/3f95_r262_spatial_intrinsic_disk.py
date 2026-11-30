"""Intrinsic disk areas separate all two-dimensional markings of the fixed terminal pulse image."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib, importlib.util, json

def proof():
    path=Path(__file__).with_name('3f95_r262_spatial_pulse_descent.py')
    if hashlib.sha256(path.read_bytes()).hexdigest()!='2f0700c583c4a062d66838e2c91a66ba666bedb21b3674519b057418827c8d47':
        raise ValueError('The complete spatial pulse must match the frozen input')
    spec=importlib.util.spec_from_file_location('pulse',path)
    D=importlib.util.module_from_spec(spec);spec.loader.exec_module(D)
    p=D.pulse();o=D.model(p)
    pi0,pi1=D.PI0,D.PI1
    e0=D.M.S.E;d=Q(3,20)
    J=o['J'];h=o['h']; kl=o['kbarlo']; ku=o['kbarhi']
    # Here kl and ku bound K(theta) pointwise, as well as its average.
    # The original expression for jac subtracts (z+bJ) sup|h'|.
    expansion='jac=rr-d*xi-(z+width*J[0])*h[1]-width*(1+K[0])*(1+h[0]**2)'
    if Path(D.M.__file__).read_text().count(expansion)!=1:
        # The module M exposes its own file through __file__; see input SHA above.
        raise ValueError('The inverse derivative bound changed')
    rem=1-d*(p['m']+o['c'])-o['w']*ku*(1+h*h)-o['jac']
    assert 0<rem<Q(1,1000)
    m0=o['jac']+d*(p['m']+o['c'])
    K0=ku*(1+J)*pi1/((1-e0)*m0*(1-J)**4)
    k0=Q(24,5);k1=Q(15,2)
    assert K0<k0
    # One true upper shoulder; the central affine-angle segment begins at .02.
    # On [.86,.98], beta=pi*(s-e0/2)/(1-e0), r=-cos(beta)*(1-e0)/pi.
    low,high=Q(86,100),Q(98,100)
    assert e0<=low<high<=1-e0
    alpha=pi1*(1-(low-e0/2)/(1-e0))
    beta_cos=Q(9,10)
    assert 1-alpha**2/2>beta_cos
    rmin=beta_cos*(1-e0)/pi1
    angle_width=Q(1,5)
    assert pi0/2-angle_width>D.C+D.E
    mmax=1-d*(p['negative_lo']-o['c'])+rem-rmin*kl
    Kfinal=kl*(beta_cos-J)*pi0/((1-e0)*mmax*(1+J)**4)
    assert mmax>0 and Kfinal>k1
    R=Q(59,1000);mid=(low+high)/2
    ds=R/(1-J)
    dt=R*(1+h*(1+J)/(1-J))/o['jac']
    assert mid-low>ds and high-mid>ds and dt<angle_width
    # The terminal radius-R disk is in a simply connected negative rectangle.
    # Negative curvature excludes a geodesic bigon by Gauss-Bonnet there.
    eps=Q(3,8000)
    # exp_0 may overlap; integrating its Jacobian is always an area upper bound.
    # The lower absolute-curvature bound prevents conjugacy to this radius.
    assert k0*R**2/(1-eps)<1
    large=1+k1*R**2/12
    small=(1+eps)/(1-eps-k0*R**2/12)
    assert 1<small<large
    return {k:str(v) for k,v in dict(
        curvature_initial_abs_upper=k0, terminal_negative_curvature_magnitude_lower=k1,
        disk_radius=R, ruled_out_relative_Gram=eps,
        terminal_over_pi_R_squared_lower=large, allowed_over_pi_R_squared_upper=small,
        strict_normalized_area_gap=large-small).items()}
if __name__=='__main__':print(json.dumps(proof(),sort_keys=True))
