"""Fit closed returns after releasing radial Hermite spans from both R464 wings."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.linalg import solve


def load(name):
    path = Path(__file__).with_name(name + '.py')
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


normal = load('3f95_strong_waist_two_bearing_rims_normal')
physical = normal.P
FINE_TRACES = ['ed48d7a8020ee7eb9476977d505ebe6d292dbcc4ac2f9c311621618eab7f49d6',
               'cc67bf3165f05bcf44013f096662665bb20875267ce6fceae96ac310fb04d75f']


class ReleasedFamily(physical.Family):
    def __init__(self, manifest, keep):
        if not 1 <= keep <= 65:
            raise ValueError('keep must lie between one and 65 true spans')
        if json.loads(Path(manifest).read_text())['ids'] != FINE_TRACES:
            raise ValueError('input is not both literal R464 fine traces')
        self.keep = keep
        self.cut = 1 - (9 * keep) / (25 * 65)
        physical.END = self.cut
        super().__init__(manifest)
        self.identity.update(kept_spans=keep, source_release=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
        self.physical = hashlib.sha256(json.dumps(self.identity, sort_keys=True).encode()).hexdigest()

    def coefficients(self, sign, t):
        return super().coefficients(sign, t)[:self.keep+1]

    def native(self, sign, v, t):
        h = -9 / (25 * 65)
        i = np.clip(np.floor((v - 1) / h).astype(int), 0, self.keep - 1)
        s = ((v-1)/h-i)[:,None,None]
        c = self.coefficients(sign, t)
        p,d,a = np.moveaxis(c[i],1,0)
        q,w,b = np.moveaxis(c[i+1],1,0)
        coeff = [p, h*d, .5*h*h*a, 10*(q-p)-(6*d+4*w)*h+(b-3*a)*h*h/2,
                 -15*(q-p)+(8*d+7*w)*h+(3*a-2*b)*h*h/2, 6*(q-p)-3*(d+w)*h+(b-a)*h*h/2]
        result = []
        for order in range(3):
            val = np.zeros_like(p)
            for k in range(5,order-1,-1):
                factor = 1 if order == 0 else k if order == 1 else k*(k-1)
                val = val*s + factor*coeff[k]
            result.append(val/h**order)
        return np.stack(result)


def compact(report):
    return [report[k] for k in ('peak','K','indefinite_debt','min_det','retained_wings_sample_peak')]


def run(args):
    out = Path(args.out)
    out.mkdir(exist_ok=True,parents=True)
    family = ReleasedFamily(args.manifest,args.keep)
    level = tuple(args.level)
    fit = normal.Grid(family,level,tuple(args.fit),.31)
    guard = normal.Grid(family,level,tuple(args.guard),.713)
    c = np.zeros(fit.shape)
    if args.warm:
        with np.load(args.warm,allow_pickle=False) as warm:
            if int(warm['keep'])!=args.keep:
                raise ValueError('different cut')
            c = normal.nested(warm['c'],level)
    def emit(row):
        print(json.dumps(row),flush=True)
    emit(dict(keep=args.keep,cut=family.cut,level=level,parent=family.physical,fit=compact(fit.evaluate(c)),guard=compact(guard.evaluate(c))))
    for step in range(args.steps):
        base = [fit.evaluate(c),guard.evaluate(c)]
        old_peak = max(r['peak'] for r in base)
        old_k = max(r['K'] for r in base)
        found = False
        for weight,ridge in ((.12,.001),(.045,.0003),(.28,.003),(.025,.0001)):
            _,H,rhs = fit.evaluate(c,weight)
            H.flat[::len(H)+1] += ridge*(1+np.diag(H).copy())
            direction = solve(H,rhs,assume_a='pos').reshape(c.shape)
            del H
            for alpha in (1,.7,.45,.3,.18,.1,.06,.03,.015,.007):
                trial = c+alpha*direction
                reports = []
                for grid in (fit,guard):
                    r = grid.evaluate(trial)
                    if r['peak'] >= old_peak*(1-2e-7) or r['K'] > max(old_k,2.68)*1.0002 or r['min_det']<.0001:
                        break
                    reports.append(r)
                if len(reports)==2:
                    c = trial
                    sha = hashlib.sha256(c.tobytes()).hexdigest()
                    np.savez(out/'latest.npz',c=c,keep=args.keep,level=level,sha=sha)
                    emit(dict(step=step,alpha=alpha,weight=weight,fit=compact(reports[0]),guard=compact(reports[1]),sha=sha))
                    found = True
                    break
            if found:break
        if not found:break
    del fit,guard
    third = normal.Grid(family,level,tuple(args.independent),.487)
    emit(dict(stage='independent',grid=args.independent,field=hashlib.sha256(c.tobytes()).hexdigest(),**third.evaluate(c)))


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('manifest');p.add_argument('out');p.add_argument('--keep',type=int,required=True)
    p.add_argument('--level',nargs=3,type=int,default=[8,4,2]);p.add_argument('--steps',type=int,default=8)
    p.add_argument('--fit',nargs=3,type=int,default=[12,31,5]);p.add_argument('--guard',nargs=3,type=int,default=[15,39,7]);p.add_argument('--independent',nargs=3,type=int,default=[27,61,11]);p.add_argument('--warm')
    run(p.parse_args())
