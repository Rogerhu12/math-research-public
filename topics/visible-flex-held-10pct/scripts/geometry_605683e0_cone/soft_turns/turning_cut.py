"""Audit actual twofold cut turning in the common physical angular chart."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np


def sha(path):
    with path.open("rb") as handle:return hashlib.file_digest(handle,"sha256").hexdigest()


def audit(packet,port):
    response=json.loads((packet/"response.json").read_text())
    summary=json.loads((packet/"summary.json").read_text())
    meta=json.loads((port/"port.json").read_text())
    path=port/"cut-cartesian.npz"
    assert sha(path)==meta["cartesian_sha256"] and summary["raw_sha256"]==meta["source_state_sha256"]
    assert sha(packet/"response.json")==summary["cap_response_sha256"]
    assert sha(packet/"cap-field.npz")==response["cap_field_sha256"]
    assert response["metric_sha256"]==summary["cap_metric_sha256"] and response["radius"]==meta["cut_r"]
    r,w=response["radius"],response["background_slope"]
    E=1+w*w;tE=np.sqrt(E)
    with np.load(path,allow_pickle=False) as f:
        theta=f["theta"];xt=f["Xt"];xtt=f["Xtt"];xr=f["Xr"];xrr=f["Xrr"];xrt=f["Xrt"]
    N=len(theta)
    assert N==4096 and np.allclose(theta,2*np.pi*np.arange(N)/N,atol=2e-15,rtol=0)
    h=np.asarray(response["height"])
    orders=2*np.arange(1,len(h)+1,dtype=float)
    co=np.cos(orders[:,None]*theta);si=np.sin(orders[:,None]*theta)
    ac=-(orders*h)@si/r
    act=-(orders**2*h)@co/r
    av=-xt[:,2]/r;at=-xtt[:,2]/r
    bc=(response["mean_total_outward_slope"]+np.asarray(response["slope"])@co)/tE
    bs=-xr[:,2]/tE
    # Take the disk height itself as the common angular Dirichlet datum.
    def integrands(a,at,b):
        q=1-a*a
        disc=q-b*b
        if min(disc)<=0:raise ValueError("Horizontal graph leaves its domain")
        turn=(1/tE+b*at/q)/np.sqrt(disc)
        weight=(at+b/tE)/disc**1.5
        return turn,weight,disc
    ts,ws,ds=integrands(ac,act,bs);tc,wc,dc=integrands(ac,act,bc)
    tx,wv,_=integrands(av,at,bs)
    ambient=(xt[:,0]*xtt[:,1]-xt[:,1]*xtt[:,0])/(xt[:,0]**2+xt[:,1]**2)
    mean=float(np.mean(bs-bc));osc=bs-bc-mean
    # D<=1, and positive numerator throughout the whole pointwise b segment.
    local=np.minimum(act+bs/tE,act+bc/tE);floor=float(min(local))
    assert floor>0
    dT=float(np.mean(ts-tc))
    mean_bound=float(np.max(abs(osc))+abs(dT)/floor)
    gp,gw=np.polynomial.legendre.leggauss(8)
    weighted=np.zeros(N)
    for x,k in zip((gp+1)/2,gw/2):
        weighted+=k*integrands(ac,act,(1-x)*bc+x*bs)[1]
    rhs=float(np.mean(weighted*(mean+osc)))
    assert abs(dT-rhs)<3e-15
    assert abs(mean)<=mean_bound+1e-14
    output=dict(source_q=meta["source_q"],source_modes=meta["source_modes"],cap_modes=len(h),
                cut_sha256=sha(path),joint_response_sha256=sha(packet/"response.json"),
                metric_sha256=response["metric_sha256"],angles=N,
                D_min_on_segment_sample=float(min(dc.min(),ds.min())),derivative_weight_floor_sample=floor,
                angular_height_first_gap=float(max(abs(ac-av))),angular_height_second_gap=float(max(abs(act-at))),
                input_height_nonconstant_slope_gap=float(max(abs(osc))*tE),mean_slope_gap=mean*tE,
                prefix_one_winding_defect=float(np.mean(ambient)-1),prefix_model_turn_defect=float(np.mean(tx)-1),
                cap_model_turn_defect=float(np.mean(tc)-1),common_height_turn_difference=dT,
                sampled_mean_gap_upper=mean_bound*tE,mean_via_turn_and_weighted_oscillation=float((dT-np.mean(weighted*osc))/np.mean(weighted)*tE),
                prefix_pointwise_turn_identity_defect=float(np.max(abs(ambient-tx))),
                sample_identity_error=float(abs(rhs-dT)),
                scope="4096 material angles of the bound full return. The theorem is continuous; these floating trapezoid values provide a diagnostic.")
    # Both fixed metrics have E_r=0, K=0 exactly at this physical cone/cap cut.
    # The zero K model predicts f_rr=(f_rt-f_t/r)^2/(f_tt+r*f_r/E).
    ms=-xrt[:,2]-av
    mc=-(orders*np.asarray(response["slope"]))@si-ac
    ns=r*(at+bs/tE);nc=r*(act+bc/tE)
    if min(ns.min(),nc.min())<=0:raise ValueError("Characteristic rim")
    zrrs=-xrr[:,2]
    zrrc=response["mean_second"]+np.asarray(response["second"])@co
    ps,pc=ms*ms/ns,mc*mc/nc
    rs,rc=zrrs-ps,zrrc-pc
    difference=zrrs-zrrc
    assert np.max(abs(difference-(rs-rc+ps-pc)))<5e-14
    output["radial_second"]=dict(actual_gap=float(np.max(abs(difference))),
        noncharacteristic_floor=float(min(ns.min(),nc.min())),
        differential_prediction_gap=float(np.max(abs(ps-pc))),
        prefix_darboux_solved_for_rr_defect=float(np.max(abs(rs))),
        cap_darboux_solved_for_rr_defect=float(np.max(abs(rc))),
        prefix_Darboux_determinant_max=float(np.max(abs(rs*ns))),
        cap_Darboux_determinant_max=float(np.max(abs(rc*nc))),
        remaining_mixed_term_gap=float(np.max(abs(ms-mc))),
        remainder_identity_gap=float(np.max(abs(difference-(rs-rc+ps-pc)))),
        actual_gap_angle=float(theta[np.argmax(abs(difference))]))
    return output


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--field",type=Path,required=True);p.add_argument("--cut",type=Path,required=True);p.add_argument("--out",type=Path,required=True)
    a=p.parse_args();o=audit(a.field,a.cut)
    a.out.write_text(json.dumps(o,indent=2,allow_nan=False)+"\n");print(json.dumps(o),flush=True)
