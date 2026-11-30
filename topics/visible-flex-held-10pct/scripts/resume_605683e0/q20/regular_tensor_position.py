"""Bound the full radius and the unavoidable boundary metric of the same exact joined Cartesian disk."""
import argparse
import json
from pathlib import Path

import numpy as np
from mpmath import iv
from regular_cap_certify import box
from regular_cap_darboux import digest,write
from regular_cap_factory import RegularDiskMetric
from regular_tensor_cap import polynomials
from regular_tensor_certificate import Audit,hi,interval


def scalar_witness(entries,angular):
    best=None
    for label,q in entries:
        separated=np.maximum(q.l,-q.h)
        index=int(np.argmax(separated))
        lo=float(separated[index])
        if best is None or lo>best["absolute_lower"]:
            best={"entry":label,"theta_over_two_pi":[index,angular],"interval":[float(q.l[index]),float(q.h[index])],
                  "absolute_lower":max(0.,lo)}
    return best


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("config","tensor","field","basis","certificate","out"):
        p.add_argument("--"+key,type=Path,required=True)
    a=p.parse_args();m=RegularDiskMetric.read(a.config,digest(a.config));prev=json.loads(a.certificate.read_text())
    assert prev["tensor_sha256"]==digest(a.tensor) and prev["basis_sha256"]==digest(a.basis)
    assert prev["cap_state_sha256"]==digest(a.field) and prev["metric_sha256"]==m.sha256
    polys,_=polynomials(a.tensor,a.field,a.basis,radius=m.radius,slope=m.slope,metric_sha=m.sha256)
    checks=[]
    for n in (2048,4096,8192):
        q=Audit(polys,theta=n,radius=m.radius)
        r2=sum((q.field(k,"position").sq() for k in range(3)),box(0.))
        shift=float((r2.l.min()+r2.h.max())/2)
        deviation=q.bound(r2-shift,2*q.D,2*q.M)
        radius=hi(iv.sqrt(interval(shift)+interval(deviation["upper"])))
        checks.append(dict(angular_grid=n,radial_grid=q.phi,shift=shift,difference=deviation,upper=radius))
        if radius<1.54 or float(r2.l.max())>1.54**2:break
    # q.radial[0] has cos(phi)=1, so its physical radius is exactly R.
    G=sum((q.field(k,"angular").sq() for k in range(3)),box(0.))-1
    rim=scalar_witness([("g_theta_theta/R^2 - 1",type(G)(G.l[0],G.h[0]))],q.theta)
    result=dict(tensor_sha256=digest(a.tensor),field_sha256=digest(a.field),basis_sha256=digest(a.basis),
        source_certificate_sha256=digest(a.certificate),all_point_radius_upper=radius,centered_squares=checks,
        prescribed_rim_metric_lower= rim,reference_radius_upper=prev["global_radius_upper"],
        scope="The complete exact Cartesian polynomial and the angular metric of its fixed shoulder cut.")
    write(a.out,result);print(json.dumps(result),flush=True)

if __name__=="__main__":main()
