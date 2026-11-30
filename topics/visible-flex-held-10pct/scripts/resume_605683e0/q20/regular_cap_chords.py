"""Bound the true developed curvature and all same-disk Federer ordered normal-chord pairs."""
import argparse,json
from pathlib import Path
from mpmath import iv
from regular_cap_darboux import METRIC,R,W
iv.dps=65
I=iv.mpf
def q(v):
    if isinstance(v,int):return I(v)
    a,b=float(v).as_integer_ratio();return I(a)/b
def upper(v):
    import math
    return math.nextafter(float(v.b),math.inf)
def lower(v):
    import math
    return math.nextafter(float(v.a),-math.inf)
def gamma(d):return d*(d+1)

def calculate(c):
    assert c['metric_sha256']==METRIC
    r=q(R);w=q(W);ep=1+w*w;top=iv.sqrt(ep)
    D=q(c['minimum_D']);sd=iv.sqrt(D);eps=q(c['continuous_developed_metric_operator_error'])
    assert lower(D)>0 and upper(eps)<.1
    f=q(c['F_numerator']['absolute']);ederr=q(c['ED_minus1']['absolute'])
    edlo=1-ederr;assert lower(edlo)>0
    d=c['F_numerator']['degrees'][1];m=2*c['mode_count'];formal=q(c['formal_principal_curvature_ceiling'])
    p=iv.sqrt(1-D);fr=top*p;ltheta=fr*gamma(m)*fr/sd;dtheta=gamma(d)*ederr
    wrate=p*top*formal/(D*sd)
    log_inverse=2*ltheta/sd+dtheta/(2*D)
    rate_theta=top*((gamma(m)*p*formal+p*gamma(m)*formal)/(D*sd)+p*formal*log_inverse/(D*sd))
    speed_theta=ltheta+top*(1+r*rate_theta)
    k0=f/(2*edlo*iv.sqrt(edlo))
    k1=(gamma(d)*f/(edlo*iv.sqrt(edlo))+3*f*gamma(d)*ederr/(2*edlo**2*iv.sqrt(edlo)))/2
    delta=top*k0*r*r/3
    cross=(top*k0+top*k0/3)*r
    angular=(k0+(speed_theta*k0+top*k1)/3)*r
    cov=formal+2*cross+angular
    # Lipschitz lower bound of the horizontal map on the convex material disk.
    dl=I(max(upper(top-1),upper(1-sd)))
    drift=r*wrate;radial=dl+top*drift
    theta=fr*p/sd+(1-sd)+drift+delta
    bilip=1-iv.sqrt(radial**2+theta**2);assert lower(bilip)>0
    # The rotational graph Christoffels in the ordinary Cartesian material coordinates.
    chr=w*(15*w/(8*r))
    d2=ep*cov+iv.sqrt(ep*(1+eps))*chr
    return dict(metric_sha256=METRIC,field_sha256=c['field_sha256'],cut_sha256=c['source_cut_sha256'],
        true_maximum_absolute_principal_curvature=upper(cov/(1-eps)),
        cartesian_material_hessian_norm=upper(d2),horizontal_bilipschitz_lower=lower(bilip),
        same_cap_normal_chord_radius=lower(bilip**2/d2),angle_connection_radial=upper(wrate),
        angle_connection_radial_theta=upper(rate_theta),connection_defect_per_r2=upper(k0),
        angular_derivative_defect_per_r2=upper(k1),covariant_mixed_jet_error=upper(cross),covariant_angular_jet_error=upper(angular),
        scope='True radial development, every material point including the pole. All ordered point pairs within this cap tested against its smooth surface normal. Pairs crossing a join and separate cap families are independent.')
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('certificate',type=Path);p.add_argument('out',type=Path);args=p.parse_args()
    ret=calculate(json.loads(args.certificate.read_text()));args.out.write_text(json.dumps(ret,indent=2)+'\n');print(json.dumps(ret))
if __name__=='__main__':main()
