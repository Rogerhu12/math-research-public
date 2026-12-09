"""Tighten the two previously measured northern mixed physical form radii.

The original signed 355-mode arrays are retained. Only true coefficient
differences and the common angular synthesis error are bounded here.
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np

from r607_south_physical_dtn import CollarBank, digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_native_reference_material_defects import only
from r623_north_material_mixed_centers import FILES, M, opnorm
from r623_north_material_turn_basis import VALUES, SLOPES, mesh
from r623_north_weak_gauss_and_polar import physical_data, T0, T1
from r623_physical_correction_and_passive_differences import scalar_jets
from r623_positive_native_material_source_prices import positive_rates
from r623_remote_equilibrated_residuals import bound_coeff
from r623_remote_positive_ports import real_geometry, PADS
from r623_zero_turn_physical_pairings import Primal

UP = 1.000004
TINY = 1.e-96
WMIN = 1.1245
WEAK = 1.220e-15
OLD = "14e01f6bbab38e4ff9b886a3879c682539d657e9f882d6bdceeb1ef32ed41273"
LOW = "9a9b6113d836ee86a6c0a4b9572c9e8e8e5a6eaae53ba039b56497887fec317f"


def physical_rows(base, kind, side="north", high=None, nodes=None):
    north = side == "north"
    if nodes is None:
        nodes = mesh()
    face = nodes[0] if north else nodes[-1]
    inward = 1 if north else -1
    wmin = WMIN if north else .6443
    data = physical_data(base)
    native,ratios,smooth,area,rows,groups,coeff = data
    model = base / "model"
    geom = base / "geometry"
    if high is None:
        high = Primal(side, kind=="incident", model, geom,
                      only(base/"base","remote-positive-trial.npz"), only(base/kind,FILES[kind]))
    bank = CollarBank(model,nodes[0],nodes[-1])
    if sorted(bank.files.values()) != sorted(BANK_SHA):
        raise ValueError("wrong native signed coefficient banks")
    transfer = real_geometry(geom,side)
    stops = np.unique(np.r_[nodes,native,high.nodes,groups,
                            face+inward*np.array([T0,T1,.06249]),
                            [6.757,6.86,7.11] if north else [4.29,4.54,4.647]])
    stops = stops[(stops>=nodes[0]) & (stops<=nodes[-1])]
    if stops[0]!=nodes[0] or stops[-1]!=nodes[-1]:
        raise ValueError("incomplete positive domain")
    ordinary = np.zeros((len(nodes)-1,3))
    weak = np.zeros((len(nodes)-1,3,3))
    previous = -1
    hits = 0
    # No signed integral is recomputed. Each high evaluation supplies
    # radial Bernstein/Legendre envelopes on its entire conforming element.
    x = np.array([.5])
    for left0,right0 in zip(stops,stops[1:]):
        left = left0
        e = np.searchsorted(nodes,left,side="right")-1
        i = np.searchsorted(native,left,side="right")-1
        if not native[i]<=left<right0<=native[i+1]:raise ValueError("geometry clock gap")
        if i!=previous:
            jet = scalar_jets(native,i,rows,ratios)
            sm = scalar_jets(native,i,rows,smooth)[3]
            previous=i
        while left<right0:
            j = np.searchsorted(bank.starts,left,side="right")-1
            hdr = bank.rows[j][0]
            right = min(right0,hdr[1])
            if not hdr[0]<=left<right<=hdr[1]:raise ValueError("native clock gap")
            datum = high.evaluate(left,right,x)
            if datum is not None:
                _,_,h,t,_,_=datum
                freq=3*np.arange(len(h))
                H=float(np.linalg.norm(h))*UP+TINY
                A=float(np.linalg.norm(freq*h))*UP+TINY
                T=float(np.linalg.norm(t))*UP+TINY
                dx=right-left
                delta,_,_,_,_,bank_err=bound_coeff(bank.coeff(j)[:,:,:709],hdr,left,right,
                           max(abs(left-face),abs(right-face))+PADS[side]<.06249,side,transfer)
                # Per-panel L1 average of the supported Hessian is at most
                # min(peak,sqrt(peak * integral / dx)). The original rate's
                # factor of seven is therefore not required on a supremum pair.
                eq=np.longdouble(native[i+1]-native[i])*area[i]/(49*np.longdouble(dx))*UP+TINY
                phys,_=positive_rates(native,np.longdouble(left),np.longdouble(right),i,int(north),
                                       jet,sm,eq,groups,coeff)
                phys=np.asarray(phys,dtype=float)
                phys[3:]+=2.e-9
                dd,ds,dg=np.minimum(delta[:3],bank_err[:3]+phys[:3]*UP)
                closer=left if north else right
                t0ref=face+inward*T0
                t1ref=face+inward*T1
                eta_min=max(0.,min(1.,inward*(closer-t0ref)/(T1-T0))-1.e-12)
                regular=bank_err[3]+phys[4]*UP
                dv=min(max(delta[3],regular)*UP,bank_err[3]+
                       (phys[4]+(1-eta_min)*max(0.,phys[3]-phys[4]))*UP)
                ordinary[e]+=dx*np.array([dd*T+ds*A,ds*T+dg*A,dv*H])*UP+TINY
                if inward*((right if north else left)-t0ref)>0:
                    if inward*(closer-t0ref)<0:raise ValueError("unresolved Gauss cutoff")
                    slope=1/(T1-T0)+1.e-9 if inward*(closer-t1ref)<0 else 0.
                    term=3/wmin*np.array([T+A+(1+slope+120/wmin)*H,H,H])
                    weak[e]+=dx*term[:,None]*term[None,:]*UP+TINY
                hits+=1
            left=right
    return ordinary*UP+TINY,weak*UP+TINY,hits


def main(base,out):
    with np.load(only(base/"joined","north-all-material-mixed-centers.npz",OLD)) as q:
        K=q["kernels"];old=q["all23BlockErrors"];meas=q["trueFormTrialCenter"]
        native=q["nativePositiveTau"];ref=q["originalEncodedRow"];cor=q["correction"]
    if K.shape!=(4,355) or old.shape!=(23,4,2,6):raise ValueError("incompatible previous measurements")
    # The earlier join appended groups in lexicographic filename order.
    # Restore the original block identifier before applying a per-block min.
    groups=[]
    for first in range(0,23,3):
        lo=16*first
        hi=min(355,16*(first+3))-1
        groups.append((f"signed-north-material-form-{lo}-{hi}.npz",first))
    perm=[j for _,first in sorted(groups) for j in range(first,min(23,first+3))]
    old=old[np.argsort(perm)]
    delta=np.zeros((23,4,2))
    weakfee=np.zeros_like(delta)
    stats=[physical_rows(base,c) for c in ("remote","incident")]
    nodes=mesh()
    rec=json.loads(only(base/"basis","north-material-turn-trials.json").read_text())
    if rec["mother"]["sha256"]!=LOW:raise ValueError("different 355 trial family")
    for n,entry in enumerate(rec["bands"]):
        path=only(base/"fields",f"north-material-turn-trials-{n:02d}.npz",entry["sha256"])
        with np.load(path,allow_pickle=False) as f:
            J,ms,y=f["launches"],f["modes"],f["coefficients"]
        rad=np.sqrt(K[:,J])
        hz=3*ms
        for k,scale in enumerate(rad):
            ds=np.zeros(2)
            ws=np.zeros(2)
            for e,dx in enumerate(np.diff(nodes)):
                c=y[e]*scale
                v=np.einsum("dp,djb->pjb",VALUES,c)
                p=np.einsum("dp,djb->pjb",SLOPES,c)/dx
                t=sum(opnorm(a) for a in p)
                a=sum(opnorm(b*hz[:,None]) for b in v)
                z=sum(opnorm(b) for b in v)
                # Each operator above acts in physical L2. Pointwise
                # angular bounds below are used only in the raw Gauss test.
                def point(b):
                    return np.linalg.norm(1.415*np.sum(abs(b),axis=(0,1)))*UP+TINY
                su=np.array([point(v),point(p),point(v*hz[None,:,None])])
                for u,(ordinary,weak,_) in enumerate(stats):
                    ds[u]+=ordinary[e]@np.array([t,a,z])
                    ws[u]+=su@weak[e]@su
            delta[n,k]=ds*UP+TINY
            weakfee[n,k]=WEAK*np.sqrt(ws)*UP+TINY
    # The original synthesis entry included an explicit sqrt(403) for
    # independently bounding 403 scalar Fourier observations. Ten rather
    # than sqrt(403) is removed, leaving a factor >2 for the reflected
    # analysis step (including its two endpoint rows).
    improved=old.copy()
    improved[:,:,:,0]=np.minimum(old[:,:,:,0],delta+weakfee)*UP+TINY
    improved[:,:,:,2]=old[:,:,:,2]/10*UP+TINY
    ar=2.e-13*(1+abs(meas)+abs(native)+abs(ref))*UP
    er=np.sqrt(np.sum(np.sum(improved,axis=-1)**2,axis=0))*UP+np.sqrt(K@(ar**2))*UP+TINY
    rays=np.array([[33/64,1],[1,-5/8]]*2)
    center=np.sqrt(np.sum(K*(rays@cor.T)**2,axis=1))*UP+TINY
    errors=np.sum(er*abs(rays),axis=1)*UP+TINY
    low=np.array([15.247393,15.250442,16.114779,16.116629])
    high=np.array([.00003489798,.036499158/math.sqrt(1134226)])
    dual=low*(abs(rays)@high)*UP+TINY
    final=(center+errors+dual)*UP+TINY
    normsq=final**2/np.sum(rays*rays,axis=1)*UP+TINY
    out.mkdir(parents=True,exist_ok=True)
    dest=out/"north-tight-mixed-evaluation.npz"
    np.savez_compressed(dest,physical=delta,weakGauss=weakfee,old=old,improved=improved,
                        rowRadii=er,center=center,evaluation=errors,poisson=dual,
                        total=final,unitSquared=normsq,oldSignedMember=OLD)
    report=dict(sha256=digest(dest),center=center.tolist(),form=errors.tolist(),poisson=dual.tolist(),
                 total=final.tolist(),unitSquared=normsq.tolist(),rootToRepresentative="separate",
                 components=np.sqrt(np.sum(improved**2,axis=0)).tolist(),steps=[s[2] for s in stats])
    (out/"north-tight-mixed-evaluation.json").write_text(json.dumps(report,sort_keys=True))
    print("NORTH_TIGHT_MIXED_FORM",json.dumps(report,sort_keys=True),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("base",type=Path)
    p.add_argument("out",type=Path)
    main(**vars(p.parse_args()))
