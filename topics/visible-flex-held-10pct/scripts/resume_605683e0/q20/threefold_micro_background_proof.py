"""Certify the continuous fixed microscopic rotational metric used by the accepted coupled threefold field."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import subprocess
import sys

from old_metric_curvature import INTERVALS,change,digest
from threefold_micro_connector import Connector,R,W

ORIGINAL="fcee905733016eff919ff6ca42bd3b345aefb2fd547435332ee8ef5b679ddd51"
DESIGN="efd1eb8c266fbd4756d1a0a64df97e1d93623c831adccd8c7b305c682d0eb88f"

def integrator():
    orig=INTERVALS/"certify_background_integrals_v2.py"
    assert digest(orig)=="2fb5d74212176efd8229133b3439b6f083ea96d8b26a7e95240d58620cdc7249"
    s=orig.read_text();s=change(s,"cfg['curvatureBound'] == 8","cfg['curvatureBound'] == 3.2")
    s=change(s,"A = rx*j0*(1-chi)+chi*abs(w*dz)/(8*E*iv.sqrt(E))","A = rx*j0*(1-chi)+chi*abs(w*dz)/(q(cfg['curvatureBound'])*E*iv.sqrt(E))")
    s=change(s,"Arest = TV/8+radial_rest","Arest = TV/q(cfg['curvatureBound'])+radial_rest")
    s=change(s,"started = time.monotonic()","started = time.monotonic()\nmaximum_w=mp.mpf(0)")
    lo=s.index("            S, Sp = smooth(x)");hi=s.index("            vals = [A,B,w*A,w*B]",lo);body=s[lo:hi]
    s=change(s,"        for panel in range(a.panels):\n            x = interval(mp.mpf(panel)/a.panels, mp.mpf(panel+1)/a.panels)\n"+body,
             "        def field(x):\n"+body+"""            return w,dz,E,A,B
        def flux(x):
            w,_,E,_,_=field(x)
            return w/iv.sqrt(E)
        ordinary=(n,j)!=(0,8)
        if ordinary:previous=flux(point(0))
        for panel in range(a.panels):
            x=interval(mp.mpf(panel)/a.panels, mp.mpf(panel+1)/a.panels)
            w,dz,E,A,B=field(x)
            maximum_w=max(maximum_w,upper(w))
            if ordinary:
                following=flux(point(upper(x)))
                exact=abs(following-previous)*a.panels/q(cfg['curvatureBound'])
                A=exact if lower(dz)>=0 or upper(dz)<=0 else interval(max(lower(A),lower(exact)),upper(A))
                previous=following
""")
    s=change(s,"result = dict(scope=__doc__,","result = dict(scope=__doc__,maximum_w=bound(interval(0,max(maximum_w,upper(W)))),")
    return s

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("source","config","design","out"):p.add_argument("--"+key,type=Path,required=True)
    a=p.parse_args();w=a.out.resolve();w.mkdir(exist_ok=True,parents=True)
    assert digest(a.config)==ORIGINAL and digest(a.design)==DESIGN
    phys=json.loads(a.design.read_text());cfg=json.loads(a.config.read_text())
    assert cfg["wCut"]==.04 and cfg["rCut"]==.3 and cfg["curvatureBound"]==3.2 and cfg["pulseCaps"]==[[.2,.02]]
    dumper=INTERVALS/"dump_background_constants.mjs"
    assert digest(dumper)=="4eb4a93f98987bf9371c5078d7d713ec350c8d5c3b1900bd8d2af4dfaae1a774"
    export=w/"constants-export.mjs"
    export.write_text(change(dumper.read_text(),"record.config ?? cp.parameters","record.config ?? record"))
    subprocess.run(["node",export,a.source,a.config,w/"constants.json"],check=True)
    f=w/"metric-integrals.py";f.write_text(integrator())
    subprocess.run([sys.executable,f,"--input",w/"constants.json","--out",w/"physical-integrals.json","--cells","16","--panels","128"],check=True)
    v=json.loads((w/"physical-integrals.json").read_text())
    val=lambda key,edge:Q(v[key][edge+"_exact"])
    wup=val("maximum_w","upper");alpha=val("positive_exact_normalization","lower");r1=val("cell0_inner_radius","lower")
    C=Q(3.2);gamma=Q(4,5);a0=Q(.3)-Q(.25)
    assert alpha>0 and wup<Q(".201") and r1>Q(".06")
    ordinary=Q("2.72")
    assert (gamma*C)**2*(1+wup*wup)**3 < ordinary**2
    assert gamma*wup/r1<ordinary and gamma*Q(.02)/a0<ordinary
    # The last original segment is the cut-preserving port w=W_c*(oldcut/r_old)^7.
    # Its raw old-radius derivative O=7w/r_old is positive in absolute value.
    # At fixed s=S5(x), dr/dro >= s(1+cs)+(1-s)*O/C1, c=cut/oldcut-1.
    # Optimizing this quadratic bounds the raw derivative even at the mixed endpoint.
    d0=Q(.006);eta=Q(.05)*d0
    assert 7*eta/Q("3.46")<Q(".00061") and Q(.04)/(1-Q(".00061"))<Q(".041")
    ratio=Q(6)*d0+6*eta/(1-Q(".354"));oldcut=a0/(1-ratio/Q("3.46"))
    assert oldcut<Q(".051") and Q(.3)/oldcut-1>Q("4.8")
    C1=Q("3.21");O=7*Q(".041")/a0
    assert C*C*(1+Q(".041")**2)**3<C1*C1 and C1/O>Q(".54")
    loss=(1-Q(".54"))**2/(4*Q("4.8")*Q(".54"))
    assert gamma*C1/(1-loss)<ordinary
    # R21 universal deep calibration enclosure covers this identical R=64,a=11/4 continuation.
    W160=Q(256)*Q(2)**(-280);H160=17+Q(7,5)*160
    raw=Q(7,2)*Q(15,8)*W160*H160/(Q(1,25)*Q(2)**(-240)/5000)+7*W160/Q(1,25)
    assert raw<Q(".04603")
    # The sole inner mixed port n=159,j=0 has constant source level, and raw derivative 7w/r_old.
    assert 7*Q(256)*Q(2)**(-278)/a0 < 1
    model=Connector(ro=Q(phys["r_outer"]))
    assert model.upper<Q(5,2) and model.alpha==Q(1,10) and model.vertical_factor==gamma
    assert float(model.h)==phys["h"] and float(model.ro*model.alpha)==phys["r_inner"]
    assert W/R*15<Q("2.001")
    result=dict(config_sha256=digest(a.config),design_sha256=digest(a.design),constants_sha256=digest(w/"constants.json"),
        integrator_sha256=digest(f),integrals_sha256=digest(w/"physical-integrals.json"),
        exact_normalization=v["positive_exact_normalization"],first_cell_inner_radius=v["cell0_inner_radius"],
        unscaled_w= float(wup),whole_scaled_w_upper=float(Q(".201")*Q(phys["h"])*Q(".80001")),
        all_background_hessian_operator_upper="2.72",connector_derivative_upper=str(model.upper),outer_disk_hessian_upper="2.001",
        flat_material_radius=str(model.h*a0),domain="Full exact scaled template, its positive connector and outer regular disk. Nonconstant height and horizontal deformation need separate bounds.")
    (w/"actual-background.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result),flush=True)

if __name__=="__main__":main()
