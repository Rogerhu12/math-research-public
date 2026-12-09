"""Two true cap incidences on the entire negative material meridian.

The saved polynomial is a trial. The endpoint correction for the named cap
pressure is independent of the complete typed-operator volume defects below.
"""
import argparse
import ctypes
import gzip
import json
import math
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r607_negative_wave_trials import FourierFlow, SOUTH, NORTH
from r607_south_physical_dtn import CollarBank, digest
from r607_negative_wave_reference_residual import bernstein, gauss, power_bernstein
from r623_actual_body_transfer import compression
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Cubic, Synthesis
from r634_physical_midpoint_seeds import certified_geometry, select


MID = Q("5.45176731631273")
ORDER = 128
CAP_PRIMITIVE = {
    "south": "d5830832459a90fc3b31351d20ef22dbed91a1f24637330346175f9ed4f82ced",
    "north": "9d241bb3e5098941b0896a40dae1875b1f7744eb630af31a6d99ef8ce8974129",
}
UP = 1.00001
PAD = 1e-70
FREE = {
    "south": "2010a7c15a8fe2c67f6c233671dc322060abdb6378c4723a81ca35650e556cde",
    "north": "c92a583e6964a0f604fa478582f9cfcbc1b6f31bf23e00dee7622a51c589b24a",
}


def unique(root, name):
    found = list(root.rglob(name))
    if len(found) != 1:
        raise ValueError(("required one input", name, len(found)))
    return found[0]


def rms_norms(control, left, right, cubic, nodes, weights, basis, slope, fft):
    """Verified grid RMS of a named cubic and its three full native defects."""
    width = float(right - left)
    freq = 3 * np.arange(ORDER + 1)
    scale = np.full(ORDER + 1, math.sqrt(2.0))
    scale[0] = 1.0
    rate = 3 * np.diff(control, axis=0) / width
    val = np.einsum("qn,nmks->sqkm", basis, control)
    vel = np.einsum("qn,nmks->sqkm", slope, rate)
    y, p = val
    yt, pt = vel
    data = [y, p, yt, pt, -freq*y, -freq*yt, -(freq**2)*y, -freq*p]
    grid = fft.grid(np.stack(data, axis=2)*scale, [0,0,0,0,1,1,0,1])
    y, p, yt, pt, ya, yta, yaa, pa = grid.transpose(2,0,1,3)
    d, s, g, v, da, sa, ga = cubic.at(left, right, nodes)[:,:,None,:]
    moment = p+d*yt+s*ya
    residual = pt-sa*yt-s*yta-ga*ya-g*yaa+v*y
    moment_a = pa+da*yt+d*yta+sa*ya+s*yaa
    cb = np.max(abs(control), axis=0)*1.415*UP
    ct = np.max(abs(rate), axis=0)*1.415*UP
    yo, po = cb[:,:,0], cb[:,:,1]
    yto, pto = ct[:,:,0], ct[:,:,1]
    f = freq[:,None]
    y0,p0,t0,pt0,y1,t1,y2,p1 = [np.sum(x,axis=0) for x in
        (yo,po,yto,pto,f*yo,f*yto,f*f*yo,f*po)]
    D,S,G,V,Da,Sa,Ga = cubic.maximum
    upper = [p0+D*t0+S*y1,pt0+Sa*t0+S*t1+Ga*y1+G*y2+V*y0,
             p1+Da*t0+D*t1+Sa*y1+S*y2,y0,t0,y1,t1,y2]
    values = [moment,residual,moment_a,y,yt,ya,yta,yaa]
    return UP*np.array([np.sqrt(weights@np.mean(q*q,axis=-1))+
                        5e-10*cap+PAD for q,cap in zip(values,upper)])


def volume(bank, native, left, right, control, half, root_pad, tables, quad):
    """Return E0/E1 forcing integrals before the actual homogeneous gain."""
    edges,delta,geo,physical = tables
    nodes,weights,basis,slope,fft = quad
    select_cells = select(edges,left,right)
    g = np.max(geo[select_cells],axis=0)
    sqrt_a, sqrt_D, inverse_sqrt_D = np.max(physical[select_cells],axis=0)
    A, drift = g[3:5]
    width = float(right-left)
    native_cubic = Cubic(bank,native,fft)
    rates = np.max(delta[select_cells],axis=0)*UP
    compressed,compressed_theta = compression(bank.rows[native][0])
    change = rates+compressed
    # Three-lines on physical theta followed by Cauchy. All three bulk
    # coefficients here use the negative-band type; no radial derivative of F.
    derivative = (UP*2.719/.005 * rates[:3] *
        np.maximum(1.,np.log(5.e9/np.maximum(rates[:3],1e-85)))+
        compressed_theta+PAD)
    mo,re,ma,y,t,ya,ta,yaa = rms_norms(
        control,left,right,native_cubic,nodes,weights,basis,slope,fft)
    moment = mo+change[0]*t+change[1]*ya
    moment_a = ma+derivative[0]*t+change[0]*ta+derivative[1]*ya+change[1]*yaa
    value = re+change[3]*y
    a_theta = A*A*(native_cubic.maximum[4]+derivative[0])
    c_theta = A*(native_cubic.maximum[5]+derivative[1]+
                 drift*(native_cubic.maximum[4]+derivative[0]))
    flux = change[1]*t+change[2]*ya+drift*moment
    force = (value+derivative[1]*t+change[1]*ta+
             derivative[2]*ya+change[2]*yaa+c_theta*moment+drift*moment_a)

    south = half == "south"
    mu = 20.35 if south else 2.1964
    distance = (float(left)-SOUTH[1] if south else NORTH[0]-float(right))
    dist_lo = max(0.,distance-2e-14)
    dist_hi = dist_lo+width+5e-12
    if root_pad:
        # A partial segment of this extended constant trial starts at the
        # actual (unknown) zero. Supremum/RMS is at most 7 for degree six.
        weight = 14*math.sqrt(width/mu)
        assert dist_hi < .0008
    else:
        v = bank.coeff(native)[3,:,:709].copy()
        v[:,1:] *= 2
        angular = np.sum(abs(v)*3*np.arange(709))
        samples = np.max(power_bernstein(native_cubic.physical[:,3,:]))
        bound = samples+1e-10*native_cubic.maximum[3]+UP*np.pi*angular/6144
        z2 = max(0.,(-bound-compressed[3])/4.8/UP-2e-7)
        weight = width/math.sqrt(z2) if z2 > 0. else float("inf")
        if dist_hi < .0008:
            weight = min(weight,14*width/(math.sqrt(mu)*
                                      (math.sqrt(dist_lo)+math.sqrt(dist_lo+width))))
            if dist_lo>0:
                weight = min(weight,math.sqrt(width*math.log1p(width/dist_lo)/mu))
    if not math.isfinite(weight):
        raise ValueError(("unresolved curvature",native,half,float(left),float(right)))
    e0 = width*sqrt_a*moment+weight*(inverse_sqrt_D*(flux+value/3)+value)
    e1 = width*(sqrt_D*(a_theta*moment+A*moment_a)+2*sqrt_a*moment)+weight*sqrt_a*force
    return UP*np.stack((e0,e1))+PAD


def step(flow,native,left,right,state,south):
    sign = 1 if south else -1
    width = float(right-left)
    hs = flow.prepare(native,float(left),float(right),not south)
    start = flow.physical(state)
    x = state.ravel()
    first_rate = flow.physical(flow.fun(0.,x))/(width*sign)
    count = math.ceil(1./hs)
    h = 1./count
    for j in range(count):
        x0 = j/count
        d = flow.fun(x0,x)
        e = flow.fun(x0+h/2,x+h/2*d)
        f = flow.fun(x0+h/2,x+h/2*e)
        g = flow.fun(x0+h,x+h*f)
        x = x+h/6*(d+2*e+2*f+g)
    next_state = x.reshape(state.shape)
    end = flow.physical(next_state)
    last_rate = flow.physical(flow.fun(1.,x))/(width*sign)
    factor = sign*width/3.
    cubic = np.stack((start,start+factor*first_rate,end-factor*last_rate,end))
    if not south:
        cubic = cubic[::-1].copy()
    return next_state,cubic


def run(side,work,out):
    south = side=="south"
    out.mkdir(parents=True,exist_ok=True)
    bank_path = unique(work/"original","material-eight-shard-0-47927124421/rows.bin")
    bank = CollarBank(bank_path.parent.parent,SOUTH[0]-1e-13,NORTH[1]+1e-13)
    expected={f"material-eight-shard-{index}-47927124421":sha
              for index,sha in enumerate(BANK_SHA)}
    if len(expected)!=24 or bank.files!=expected:
        raise ValueError("different native coefficient bank")
    source = unique(work/"actual","full-material-coefficient-budgets.json.gz")
    edges,delta,geo = certified_geometry(source,out/"working-adjusted.json.gz")
    with gzip.open(source,"rt") as f:
        ledger=json.load(f)
    physical=[]
    for row in ledger["rows"]:
        g=row["G"]
        sqrt_a=math.sqrt(1/g["amin"])
        physical.append((sqrt_a,sqrt_a*g["iw"]/g["W"],
                         math.sqrt(g["Amax"])*g["w"]*7.279))
    tables=(edges,delta,geo,np.array(physical)*UP+PAD)
    del ledger
    incident_file=unique(work/"free",side+"-cap-trial-and-all-primitive.npz")
    prior=unique(work/"free",side+"-five-complete-wave-cap-rows.npz")
    if digest(prior)!=FREE[side] or digest(incident_file)!=CAP_PRIMITIVE[side]:
        raise ValueError("different physical cap")
    cap=json.loads(unique(work/"free","cap-bilinear-test.json").read_text())
    with np.load(incident_file,allow_pickle=False) as src:
        pressure=src["rootModelFreePressure"]
        if pressure.shape!=(772,5) or not np.array_equal(src["form"],np.array(cap[side]["form"])):
            raise ValueError("different cap primitive")
    flow=FourierFlow(bank,ORDER,2048,5)
    state=np.zeros((ORDER+1,5,2))
    state[np.arange(5),np.arange(5),0]=flow.lam[:5]
    state[:,:,1]=(1 if south else -1)*pressure[:ORDER+1]
    fft=Synthesis(ctypes.CDLL(str((work/"synthesis.so").resolve())),2048)
    nodes,weights=gauss(7)
    quad=(nodes,weights,bernstein(3,nodes),bernstein(2,nodes),fft)
    cuts=list(map(Q,(SOUTH[0],SOUTH[1])))+[MID]+list(map(Q,(NORTH[0],NORTH[1])))
    intervals=[]
    for native,(header,_,_) in enumerate(bank.rows):
        a,b=map(Q,header[:2])
        for k in range(4):
            l,r=max(a,cuts[k]),min(b,cuts[k+1])
            if l<r:intervals.append((native,l,r,k))
    if not south:intervals.reverse()
    previous=cuts[0 if south else -1]
    sums=np.zeros((4,2,5))
    controls=[];blocks=[];middle=None;last=None
    def save():
        if not controls:return
        path=out/("literal-%03d.npz"%len(blocks))
        np.savez_compressed(path,indices=np.array([x[:4] for x in controls]),
                            controls=np.array([x[4] for x in controls]))
        blocks.append((path.name,digest(path),len(controls)))
        controls.clear()
    for native,l,r,k in intervals:
        incoming,exit_=(l,r) if south else (r,l)
        assert previous==incoming
        if k in (0,3):
            fixed=flow.physical(state)
            trial=np.broadcast_to(fixed,(4,)+fixed.shape).copy()
        else:
            state,trial=step(flow,native,l,r,state,south)
        oriented=trial if south else trial[::-1]
        if last is not None and not np.array_equal(oriented[0],last):
            raise ValueError("nonmatching literal wave")
        last=oriented[-1].copy()
        if exit_==MID:middle=last.copy()
        if not np.isfinite(trial).all(): raise ValueError("nonfinite literal")
        half="south" if k<2 else "north"
        sums[k]+=volume(bank,native,l,r,trial,half,k in (0,3),tables,quad)
        controls.append((native,float(l),float(r),k,trial))
        if len(controls)>=64:save()
        previous=exit_
    save()
    if middle is None or previous!=cuts[-1 if south else 0]:
        raise ValueError("incomplete cap-to-cap trial")
    whole=out/(side+"-cap-physical-data.npz")
    np.savez_compressed(whole,middle=middle,opposite=last,energyForcing=UP*sums+PAD,
        truncatedPrimitiveTail=UP*np.linalg.norm(pressure[ORDER+1:],axis=0)+PAD)
    meta=dict(side=side,blocks=blocks,banks=BANK_SHA,bodyGeometry=digest(source),
              capPrimitive=digest(incident_file),freeRows=digest(prior),
              result=digest(whole),spans=[str(x) for x in cuts], cells=len(intervals),
              maxOrder=ORDER,angleSamples=2048,timeGauss=7,quadrature=5e-10,
              total=(UP*sums+PAD).tolist())
    (out/"receipt.json").write_text(json.dumps(meta,sort_keys=True)+"\n")
    print("R634_TRUE_CAP_TO_CAP_PHYSICAL_DEFECTS",json.dumps(meta),flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("side",choices=("south","north"))
    parser.add_argument("work",type=Path)
    parser.add_argument("out",type=Path)
    opt=parser.parse_args()
    run(opt.side,opt.work.resolve(),opt.out.resolve())
