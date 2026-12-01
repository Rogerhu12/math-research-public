"""Integrate both nonplanar fronts from the actual 17ff moving space curve.

The returned finite positions are Fourier polynomials in the material angle
and piecewise quintics in the original wall parameter. Every observed tangent
and acceleration is a derivative of those position coefficients.
"""
import argparse
import hashlib
import json
from functools import lru_cache
from importlib import import_module
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly

P = import_module('3f95_strong_waist_equator_physical_cauchy')
F = import_module('3f95_short_waist_equator_codazzi_front')


class Front(F.Cauchy):
    def __init__(self, body, h, side, count, degree):
        self.count = count
        self.k = np.fft.fftfreq(count)*count
        self.mask = abs(self.k) <= degree
        self.flow = F.equator.Flow.__new__(F.equator.Flow)
        self.flow.body = SimpleNamespace(ref=body.original, eps=body.m.eps)
        self.flow.metric = lru_cache(maxsize=4096)(self.flow.metric)
        self.u = 2*np.pi*np.arange(count)/count
        z = body.six(5, [1.], self.u, h)[:, 0]
        e, _, f, _, _ = self.flow.metric(1.)
        sigma = 1. if side == 5 else -1.
        # x=v in the lower chart and x=1-v in the upper. Keep the physical
        # normal common to the two sides, so N starts positive in both.
        n = np.cross(z[1], z[2])
        n /= np.linalg.norm(n, axis=1)[:, None]
        N = np.sum(z[5]*n, axis=1)
        M = sigma*np.sum(z[4]*n, axis=1)/np.sqrt(e)
        self.initial = self.pack(N, M, z[0], sigma*z[1]/np.sqrt(e), z[2]/f, n)

    def coefficients(self, v, y, degree):
        xyz, _ = self.observe(v, y)
        return np.fft.rfft(xyz, axis=1)[:, :degree+1]/self.count


def physical_six(curve, v, angles):
    k = np.arange(curve.c.shape[2])
    angular = np.exp(1j*np.outer(angles, k))
    angular[:, 1:] *= 2
    result = []
    for dr, da in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
        c = curve(v, nu=dr)
        result.append(np.einsum('xkd,uk->xud', c, angular*(1j*k)**da).real)
    return np.stack(result)


def trajectory(body, h, side, count, degree, end, stations, step):
    if count <= 3*degree+2 or not .5 <= end < 1. or stations < 2:
        raise ValueError('invalid Fourier or annulus discretization')
    model = Front(body, h, side, count, degree)
    samples = np.linspace(1., end, stations)
    solution = solve_ivp(model.rhs, (1., end), model.initial, t_eval=samples,
                         rtol=6.e-11, atol=8.e-13, max_step=step, method='DOP853')
    if not solution.success or len(solution.t)!=len(samples):
        raise ArithmeticError(solution.message)
    c = np.stack([model.coefficients(v, y, degree)
                  for v,y in zip(samples,solution.y.T,strict=True)])[::-1]
    breaks = samples[::-1]
    curve = BPoly.from_derivatives(breaks, c)
    test = np.unique(np.r_[breaks, breaks[:-1]+.37*np.diff(breaks)])
    u = 2*np.pi*(np.arange(2*count+1)+.431)/(2*count+1)
    maxima = np.zeros(2)
    arg = [None, None]
    for start in range(0,len(test),4):
        v = test[start:start+4]
        z = physical_six(curve,v,u)
        x = v if side==5 else 1-v
        if side==0:
            z[[1,4]] *= -1
        g,_,_ = body.original.geometry(side,x,u)
        gram,k = P.C.M.S.O.measure(z,g)
        for j,q in enumerate((gram,abs(k).max(axis=-1))):
            ix = np.unravel_index(q.argmax(), q.shape)
            if q[ix] > maxima[j]:
                maxima[j]=q[ix];arg[j]=[float(v[ix[0]]),float(u[ix[1]])]
    return breaks,c,dict(side=side,h=float(h),degree=degree,samples=count,stations=stations,end=end,
                         gram=float(maxima[0]),curvature=float(maxima[1]),where=arg,
                         coefficient_sha256=hashlib.sha256(c.tobytes()).hexdigest())


def main(args):
    model=P.load_family(args.field,args.exterior,args.prior1,args.prior2,.08)
    args.output.mkdir(parents=True,exist_ok=True)
    for degree in args.degrees:
        count=int(np.ceil((3*degree+3)/24))*24
        for ti in args.indices:
            if ti not in range(args.phases):
                raise ValueError('bad time label')
            h=ti*np.pi/(3*(args.phases-1))
            for side in (0,5):
                path=args.output/f'position-{degree}-{side}-{ti}-{args.phases}.npz'
                if path.exists():
                    with np.load(path,allow_pickle=False) as z:
                        if (str(z['parent'])!=model.physical or str(z['g'])!=model.original.metric_id
                            or float(z['end'])!=args.end or int(z['stations'])!=args.stations
                            or str(z['source'])!=P.C.D.C.sha(__file__)):
                            raise ValueError('different position on resume')
                    continue
                try:
                    v,c,row=trajectory(model,h,side,count,degree,args.end,args.stations,args.step)
                except ArithmeticError as error:
                    print(json.dumps(dict(stage='noncharacteristic-front-stopped',degree=degree,
                                          side=side,index=ti,message=str(error))),flush=True)
                    continue
                tmp=path.with_suffix('.partial')
                with tmp.open('wb') as f:
                    np.savez_compressed(f,v=v,c=c,parent=model.physical,g=model.original.metric_id,
                                       source=P.C.D.C.sha(__file__),h=h,side=side,degree=degree,
                                       end=args.end,stations=args.stations)
                tmp.replace(path)
                row.update(stage='actual-finite-front',archive=P.C.D.C.sha(path),parent=model.physical,
                           target=model.original.metric_id,index=ti)
                print(json.dumps(row),flush=True)


if __name__=='__main__':
    a=argparse.ArgumentParser()
    for key in ('field','exterior','prior1','prior2','output'):
        a.add_argument(key,type=Path)
    a.add_argument('--degrees',type=int,nargs='+',default=[24,36])
    a.add_argument('--indices',type=int,nargs='+',default=[0,1,2])
    a.add_argument('--phases',type=int,default=3)
    a.add_argument('--end',type=float,default=.94)
    a.add_argument('--stations',type=int,default=13)
    a.add_argument('--step',type=float,default=.003)
    main(a.parse_args())
