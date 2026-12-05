"""Waist-normal geodesics and Jacobi separation on the R1324 world, in native coordinates."""
import argparse
import importlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

from c9e73f4a_native_cartesian import Frame, ORDER, world
from c9e73f4a_postcompose import BANDS_ALL, M, profiles

collar = importlib.import_module("199e704e_construction_collar")


def dot(a, b):
    return np.einsum("...i,...i->...", a, b)


def spatial_jet(model, t, u):
    # Up to t=.23 the R1324 replacement vanishes. Reuse its Cartesian state.
    radial = np.atleast_1d(t)
    base = world(model.g, radial, u)
    base[..., 0] += np.stack([model.f.ax.jets(radial, u, *ij) for ij in ORDER])
    return Frame(radial, u, base, None, BANDS_ALL, M).full(model.z)[:, 0]


def curvature_and_acceleration(jet, slope):
    _, xt, xu, xtt, xtu, xuu = jet
    co = np.cross(xt, xu)
    det = dot(co, co)
    if np.min(det) <= 0:
        raise ValueError("singular world chart")
    E, F, G = dot(xt, xt), dot(xt, xu), dot(xu, xu)
    b = slope[:, None]
    velocity = xt + b*xu
    speed = np.sqrt(dot(velocity, velocity))
    acc = xtt + 2*b*xtu + b*b*xuu
    a, c = dot(xt, acc), dot(xu, acc)
    gt = (G*a - F*c)/det
    gu = (E*c - F*a)/det
    K = (dot(co, xtt)*dot(co, xuu) - dot(co, xtu)**2)/det**2
    return K, speed, slope*gt-gu


def trace(model, angles, stations, max_step, rtol):
    n = len(angles)
    R0 = float(model.ch.fixed_radius)
    X0 = spatial_jet(model, 0., angles)
    xt, xu = X0[1:3]
    slope = -dot(xt, xu)/dot(xu, xu)
    velocity = xt+slope[:, None]*xu
    velocity /= np.sqrt(dot(velocity, velocity))[:, None]
    geod_curvature = dot(X0[5], velocity)/dot(xu,xu)
    zero = np.zeros(n)
    native = np.r_[angles, slope, zero, R0+zero, zero]
    if np.max(abs(geod_curvature)) > 1.e-7:
        raise ValueError("the waist is not a geodesic of the world")

    reported = [-1]
    def rhs(t, y):
        block = int(t/.025)
        if block > reported[0]:
            print(json.dumps(dict(stage="geodesic",t=float(t),max_step=max_step)),flush=True)
            reported[0] = block
        u, beta, s, j, p = y.reshape(5,n)
        K, speed, d_beta = curvature_and_acceleration(spatial_jet(model, t, u), beta)
        return np.r_[beta, d_beta, speed, p*speed, -K*j*speed]

    result = solve_ivp(rhs, (0.,.23), native, method="DOP853", rtol=rtol,
                       atol=rtol*1.e-3, max_step=max_step, dense_output=True)
    if not result.success or min(result.y[2*n:3*n,-1]) < stations[-1]:
        raise RuntimeError(result.message + " before last station")
    if np.min(result.y[3*n:4*n]) <= 0:
        raise RuntimeError("focal point along sampled ray")
    rows=[]
    for station in stations:
        ts = [brentq(lambda t: result.sol(t)[2*n+i]-station, 0., .23,
                     xtol=4.e-15) for i in range(n)]
        state = np.array([result.sol(t).reshape(5,n)[:,i] for i,t in enumerate(ts)])
        rows.append(dict(s=float(station),t=ts,u=state[:,0].tolist(),
                         j=state[:,3].tolist(),dj_ds=state[:,4].tolist()))
    return rows, result.nfev


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--rays",type=int,default=9)
    parser.add_argument("--step",type=float,default=.003)
    parser.add_argument("--rtol",type=float,default=3.e-7)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--single",action="store_true")
    args = parser.parse_args()
    if args.rays < 2 or not 0<args.step<.1 or not 0<args.rtol<.01:
        raise ValueError("invalid ray integration parameters")
    model = collar.Collar(args.inputs)
    angles=np.linspace(0.,np.pi/2,args.rays)
    reference,actual,_,W,P=model.evaluate(np.array([0.,.025,.1,.22,.23]),angles)
    for i,t in enumerate([0.,.025,.1,.22,.23]):
        if np.max(abs(spatial_jet(model,t,angles)-actual[:,i]))>2.e-10:
            raise ValueError("Cartesian six-jet disagrees with R1324")
    if P[...,0].max() >= collar.START:
        raise ValueError("new cap entered before last integration time")
    R0 = float(model.ch.fixed_radius)
    material_angular=np.linalg.inv(W[0])[:,1,1]/R0
    speed0=np.sqrt(dot(actual[2,0],actual[2,0]))
    if max(abs(speed0/abs(material_angular)-R0))>1.e-8:
        raise ValueError("material arclength at the waist")

    stations=np.array([.005,.01,.02,.03,.04,.05,.075,.1,.15,.2,.25])
    def dv_ds(s,v):
        A,R = profiles(model.f,v)
        return 1./A
    ref=solve_ivp(dv_ds,(0.,stations[-1]),[0.],method="DOP853",
                  t_eval=stations,max_step=.0005,rtol=1.e-11,atol=1.e-13)
    if not ref.success:
        raise RuntimeError(ref.message)
    vv=ref.y[0]
    _,rr=profiles(model.f,vv)
    rows,coarse_calls=trace(model,angles,stations,args.step,args.rtol)
    delta=None
    if not args.single:
        checked,fine_calls=trace(model,angles,stations,args.step/2,args.rtol/4)
        delta={k:max(np.max(np.abs(np.array(a[k])-b[k])) for a,b in zip(rows,checked))
               for k in ("t","u","j","dj_ds")}
        rows=checked
    else:
        fine_calls=None
    for row,v,r in zip(rows,vv,rr):
        j=np.asarray(row["j"])
        row.update(v_target=float(v),r_target=float(r),j_min=float(j.min()),
                   j_max=float(j.max()),j_mid=float((j.min()+j.max())/2),
                   radius_half_range_rel=float(np.ptp(j)/(2*r)),
                   max_fixed_radius_error_rel=float(np.max(abs(j-r))/r))
    doc=dict(world="R1324/8bb",world_state=collar.XYZ,radial_gram_metric=collar.SHOULDER,
             initial_native=angles.tolist(),initial_material=P[0,:,1].tolist(),
             R0=R0,method="DOP853 on native t; exact six-jets; Jacobi fields per material radian",
             max_step=args.step,rtol=args.rtol,coarse_calls=coarse_calls,fine_calls=fine_calls,
             refinement_max_delta=delta,stations=rows)
    args.out.write_text(json.dumps(doc,indent=1,allow_nan=False)+"\n")
    for row in rows:
        print(*(row[k] for k in ("s","r_target","j_min","j_max",
                                "radius_half_range_rel","max_fixed_radius_error_rel")),flush=True)
    print(json.dumps(dict(refinement_max_delta=delta,nfev=[coarse_calls,fine_calls])))


if __name__ == "__main__":
    main()
