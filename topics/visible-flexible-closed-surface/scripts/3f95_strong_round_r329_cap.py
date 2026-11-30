"""The opposite-slope rotational isometry of the same complete R329 disk and its native bridge germ."""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import hashlib
import json
import os
import subprocess

import numpy as np


S=Path(__file__).resolve().parent
HEIGHT=Q(31,20)
RAD=Q(27,40)
A=Q(1,2)
W0=Q(55,1000000)
L=Q.from_float(1.23)
END_GERM=Q(1,30000)
NODE_SHA=("6e2eae62d8f6ef80c7aece733ef7c535259c38b09bf46a16b65d9d82532fe6cf",
          "7c200e062b2b00036050930dc68dad556e3b4b6c9bb51d8b76b7ae52961fde11")


def macro(r):
    """Exact for a Fraction input. Return height and two derivatives in outward disk radius."""
    w=W0*(A/r)**17
    z=HEIGHT+W0*A**17*(r**-16-RAD**-16)/16
    return z,-w,17*w/r


def exact_certificate():
    # R329 proves w<.0011 and R_c>.838; R332 bounds normalized |w_R|<3.178.
    rc=Q(419,1000);slope=Q(11,10000);radial=Q(3178,1000)/A
    last=RAD+L*END_GERM
    zmin=macro(last)[0];zmax=HEIGHT+(RAD-rc)*slope
    K=max(radial,slope/rc)
    norm=last**2+zmax**2
    mixed=(last+Q(2197,1000))**2+(zmax+Q(233,1000))**2
    z0,dz,dzz=macro(RAD)
    assert z0==HEIGHT and dz<0 and dzz>0
    assert K==Q(1589,250) and 1/K>Q(1573,10000)
    assert zmin>Q(1549999,1000000) and zmax<Q(155029,100000)
    assert zmin**2>Q(15499,10000)**2*(1+slope**2)
    assert norm<Q(1691,1000)**2 and mixed<Q(3382,1000)**2
    # Actual correlated-Gram code represents the old right switch constants
    # as binary64; compare them with the R329 rational circle without changing
    # its endpoint or the original frozen reference.
    radial_gap=abs(Q.from_float(.675)-RAD)
    wb=Q.from_float(.000055);rate_max=max(wb,W0)*(A/RAD)**17
    rate_gap=abs(wb-W0)*(A/RAD)**17+17*rate_max*radial_gap/RAD
    g_error=(2*RAD*radial_gap+radial_gap**2)/RAD**2
    e_error=(2*rate_max+rate_gap)*rate_gap
    assert (Q.from_float(.0001)>=Q(1,10000) and Q.from_float(.675)>=RAD and
            g_error<Q(14,10**17) and e_error<Q(4,10**28))
    return dict(physical_target="R329 a^2[(1+w^2)dR^2+R^2du^2] and R362 exact outer germ",
                cap_signature="upper graph Z_r=-w, lower z reflection, both rotations cancel under the material action",
                radial_domain_upper=str(last),native_germ_t_lower=str(1-END_GERM),
                curvature_upper=str(K),reach_lower=str(1/K),height_upper=str(zmax),
                height_lower=str(zmin),norm_squared_upper=str(norm),mixed_squared_upper=str(mixed),
                mean_endpoint_Z_s=str(-dz),mean_endpoint_Z_ss=str(dzz),
                disk_gram_error=0,original_binary_target_outer_germ_relative_Gram_upper=str(max(g_error,e_error)),
                exact_decimal_convention_outer_germ_Gram_error=0,complete_bridge_included=False)


def macro_curve(r,u):
    r=np.asarray(r);u=np.asarray(u)
    a=float(A); r0=float(RAD);w=float(W0)*(a/r)**17
    z=float(HEIGHT)+float(W0)*a**17*(r**-16-r0**-16)/16
    e=np.stack((np.cos(u),np.sin(u),np.zeros_like(u)),axis=1)
    t=np.stack((-np.sin(u),np.cos(u),np.zeros_like(u)),axis=1)
    v=np.array([0.,0.,1.])
    return (r[:,None,None]*e+z[:,None,None]*v,
            -e[None]+w[:,None,None]*v,
            r[:,None,None]*t,
            np.broadcast_to((17*w/r)[:,None,None]*v,(len(r),len(u),3)),
            np.broadcast_to(-t,(len(r),len(u),3)),
            -r[:,None,None]*e)


def native_height_samples():
    src=(S/"2ecf-prufer-d3-normalized-nodes.mjs",S/"2ecf-slow-prufer-packet-tail.mjs")
    if tuple(hashlib.sha256(p.read_bytes()).hexdigest() for p in src)!=NODE_SHA:
        raise ValueError("Unknown original target packet or radial clock")
    js="""
import {pathToFileURL} from 'node:url';
const {d3Samples}=await import(pathToFileURL(process.env.CD_ROWS));
const {pruferPackets}=await import(pathToFileURL(process.env.CD_PK));
const pk=pruferPackets({cuff:1,Z:0,shrink:1.5,prefix:0,delta:.018,slope:.000055,levels:46});
const approx=Math.exp(-pk.cells.reduce((a,c)=>a+c.xlen,0)/Math.sqrt(72));
const {rows}=d3Samples(20,24,0,8192,1.35);
const out=Buffer.alloc(8+16*rows.length);
out.writeDoubleLE(approx,0);
for(let i=0;i<rows.length;i++){
  out.writeDoubleLE(rows[i][3],8+16*i);
  out.writeDoubleLE(rows[i][4],16+16*i);
}
process.stdout.write(out);
"""
    raw=subprocess.check_output(["node","--input-type=module","-e",js,"round-r329-disk"],
                                env=dict(os.environ,CD_ROWS=str(src[0]),CD_PK=str(src[1])))
    data=np.frombuffer(raw,dtype="<f8")
    R,w=data[1:].reshape(-1,2).T
    if np.any(np.diff(R)<=0) or R[-1]!=1.35 or np.max(w)>=.0011:raise ArithmeticError("Invalid native radial table")
    d=np.diff(R)
    z=float(HEIGHT)+.5*np.r_[np.cumsum((d*(w[1:]+w[:-1])/2)[::-1])[::-1],0.]
    # A Lipschitz trapezoid error on each actual numerical panel; additional
    # radial-clock evaluation / endpoint roundoff is separate from this term.
    remainder=float(.5*3.178*(d@d)/4)
    omitted=float(.5*.0011*27.6*.018*1.5**(-20)/((1-1/1.5)*np.sqrt(72)))
    return R*.5,z,dict(approximate_normalized_flat_cuff=float(data[0]),native_quadrature_sites=len(R),
                        trapezoid_Lipschitz_bound_on_sampled_clock=remainder,
                        omitted_true_packet_height_bound=omitted,position_interpolation_is_numerical=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--render-samples",action="store_true")
    opts=parser.parse_args();out=exact_certificate()
    if opts.render_samples:
        r,z,report=native_height_samples()
        out["sampled_native_profile"]={**report,"minimum":float(z.min()),"maximum":float(z.max()),
                                      "profile_sha":hashlib.sha256(np.column_stack((r,z)).astype("<f8").tobytes()).hexdigest()}
    print(json.dumps(out,allow_nan=False))
