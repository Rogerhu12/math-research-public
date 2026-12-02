"""Continue the received fifth-work candidates using ODE radial jets.

Every frozen row keeps its actual nine profile coefficients, x and q.  The
Rayleigh improvement concerns the same discrete spectral problem; it is not
an interval certificate or a complete nonlinear closed family.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np
from scipy.fft import dct

from r935_spectral_half_line_and_consistent_polar_work import SpectralGrid
from r935_ode_radial_jets_for_the_two_pole_fifth_work import OdeSpectralFifth


class EnergyGrid(SpectralGrid):
    def __init__(self, old, cfg, count, length):
        self.length = length
        super().__init__(old,cfg,count,length)

    def set(self, coefficients):
        super().set(coefficients)
        self.energy_records = {}

    def mode(self, j, index):
        raw, continuous, gradient = super().mode(j, index)
        key = j, index
        if key not in self.energy_records:
            y = continuous.astype(np.longdouble)*np.sqrt(np.longdouble(self.dx))
            coeff = dct(y, type=4, norm="ortho")
            freq = np.arccos(np.longdouble(-1))*(np.arange(self.n,dtype=np.longdouble)+.5)/np.longdouble(self.length)
            potential = np.longdouble(j*j)-np.longdouble(j*j-1)*self.potential.astype(np.longdouble)
            norm = np.sum(y*y,dtype=np.longdouble)
            kinetic = np.sum(freq*freq*coeff*coeff,dtype=np.longdouble)
            energy = np.sum(potential*y*y,dtype=np.longdouble)
            value = (kinetic+energy)/norm
            residual = freq*freq*coeff+dct(potential*y,type=4,norm="ortho")-value*coeff
            self.energy_records[key] = dict(raw_eigh=float(raw),rayleigh=float(value),
                raw_minus_rayleigh=float(raw-value),kinetic=float(kinetic/norm),
                potential=float(energy/norm),norm=float(norm),
                spectral_residual=float(np.sqrt(np.sum(residual*residual)/norm)))
        return self.energy_records[key]["rayleigh"], continuous, gradient


def run(old, received, cfg, out, group):
    started, excluded = monotonic_ns(), 0
    doc = dict(identity=cfg["identity"],group=group,received=cfg["received"][group],
               static=cfg["static"],corrections=[],frozen=[],status="continuing")
    def io(fn):
        nonlocal excluded
        now=monotonic_ns()
        try:return fn()
        finally:excluded+=monotonic_ns()-now
    def emit(label,data):
        io(lambda:print("R935_ODE_FIFTH",group,label,json.dumps(data,separators=(",",":"),allow_nan=False),flush=True))
    def save():
        doc["exclusive_science_ns"]=monotonic_ns()-started-excluded
        def write():
            out.mkdir(parents=True,exist_ok=True)
            raw=(json.dumps(doc,separators=(",",":"),allow_nan=False)+"\n").encode()
            (out/"summary.tmp").write_bytes(raw)
            (out/"summary.tmp").replace(out/"summary.json")
        io(write)

    opts=cfg["search"]
    modes,indices=received["modes"],received["indices"]
    extra=modes[2:]
    c0=np.array(received["source_coefficients"],dtype=float)
    B=np.array(received["affine_slice"],dtype=float)
    selected=received["selected"]
    epsilon=selected["epsilon"]
    sigma=Fraction(old["sigma"])
    n,length,angles=opts["correction_grid"]
    grid=EnergyGrid(old,cfg,n,length)
    grid.length=length
    sign=-1 if selected["x"]<0 else 1
    doc.update(modes=modes,indices=indices,source_coefficients=c0.tolist(),
               affine_slice=B.tolist(),old_selected=selected,
               sigma=str(sigma),correction_grid=[n,length,angles])
    records=[]

    def fit(parameter,guess):
        target=np.array([0.,0.,epsilon*parameter/(extra[0]**2-1),
                         -epsilon*(1-parameter)/(extra[1]**2-1)])
        v=guess.copy()
        best=None
        for iteration in range(opts["iterations"]):
            c=c0+B@v
            grid.set(c)
            values,J=grid.equations(modes,indices)
            residual=values-target
            norm=float(np.linalg.norm(residual))
            if best is None or norm<best[0]:
                best=(norm,v.copy(),c.copy(),values.copy(),iteration)
            if norm<opts["tolerance"]:
                break
            dv=np.linalg.solve(J@B,-residual)
            dc=B@dv
            dv*=min(1.,opts["step"]/(1.e-30+np.linalg.norm(dc)))
            accepted=False
            for step in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                vv=v+step*dv
                cc=c0+B@vv
                if np.max(np.abs(cc))>opts["bound"]:
                    continue
                grid.set(cc)
                ff,_=grid.equations(modes,indices)
                if np.linalg.norm(ff-target)<norm*(1-1.e-4*step):
                    v=vv
                    accepted=True
                    break
            if not accepted:
                break
        norm,v,c,values,iteration=best
        grid.set(c)
        return v,c,dict(norm=norm,iterations=iteration,normalized=values.tolist(),
                        target=target.tolist())

    def evaluate(parameter):
        if records:
            parent=min(records,key=lambda r:abs(r["parameter"]-parameter))
            guess=np.array(parent["coordinates"])
        else:
            guess=np.array(selected["coordinates"])
        v,c,fitted=fit(parameter,guess)
        if fitted["norm"]>opts["response_tolerance"]:
            raise ArithmeticError("actual four-mode fit failed "+str(fitted["norm"]))
        work=OdeSpectralFifth(grid,angles,modes,indices,sigma)
        data=work.data(extra)
        rays=[r for r in data["roots"] if sign*r["x"]>.01]
        if not rays:
            raise ArithmeticError("selected actual quartic ray disappeared")
        ray=min(rays,key=lambda r:abs(r["x"]-selected["x"]))
        value=work.value(ray["x"],float(np.sqrt(ray["s"])),extra)
        rec=dict(parameter=float(parameter),coefficients=c.tolist(),coordinates=v.tolist(),
                 fit=fitted,ray=ray,work=value,reciprocity=data["quartic_reciprocity"],
                 eigenvalue_energy={str(j):grid.energy_records[j,i] for j,i in zip(modes,indices)})
        records.append(rec)
        doc["corrections"].append(rec)
        emit("corrected",dict(parameter=parameter,fit=fitted,x=ray["x"],q_squared=ray["s"],
             H=value["product_objective"],full=value["restored_full_work"],
             regular=value["regular"],metric=value["low_order_metric"],
             energy=rec["eigenvalue_energy"]))
        save()
        return rec

    try:
        center=evaluate(selected["parameter"])
        left=right=center
        best=center
        for width in opts["bracket_widths"]:
            left=evaluate(max(0.,center["parameter"]-width))
            right=evaluate(min(1.,center["parameter"]+width))
            if left["work"]["product_objective"]*right["work"]["product_objective"]<=0:
                break
        else:
            raise ArithmeticError("actual ODE fifth work has no selected local bracket")
        for iteration in range(opts["root_iterations"]):
            fl=left["work"]["product_objective"]
            fr=right["work"]["product_objective"]
            for r in (left,right):
                if abs(r["work"]["product_objective"])<abs(best["work"]["product_objective"]):
                    best=r
            full=best["work"]["restored_full_work"]
            if full is not None and abs(full)<opts["full_work_tolerance"]:
                break
            width=right["parameter"]-left["parameter"]
            if width<opts["parameter_tolerance"]:
                break
            value=(left["parameter"]*fr-right["parameter"]*fl)/(fr-fl)
            if not left["parameter"]+.05*width < value < right["parameter"]-.05*width:
                value=(left["parameter"]+right["parameter"])/2
            middle=evaluate(value)
            fm=middle["work"]["product_objective"]
            if abs(fm)<abs(best["work"]["product_objective"]):
                best=middle
            if fm*fl>0:
                left=middle
            else:
                right=middle
        fixed=dict(coefficients=best["coefficients"],coordinates=best["coordinates"],
                   parameter=best["parameter"],epsilon=epsilon,
                   x=best["ray"]["x"],q=float(np.sqrt(best["ray"]["s"])))
        doc["selected"]=fixed
        doc["final_bracket"]=[left["parameter"],right["parameter"]]
        for nn,LL,aa in opts["fixed_refinements"]:
            g=EnergyGrid(old,cfg,nn,LL)
            g.length=LL
            g.set(np.array(fixed["coefficients"]))
            work=OdeSpectralFifth(g,aa,modes,indices,sigma)
            reading=work.value(fixed["x"],fixed["q"],extra)
            row=dict(count=nn,length=LL,angles=aa,work=reading,
                     eigenvalue_energy={str(j):g.energy_records[j,i] for j,i in zip(modes,indices)},
                     linear=work.linear_diagnostic())
            doc["frozen"].append(row)
            emit("frozen",row);save()
        doc["status"]="actual ODE derivative continuation returned; inspect frozen residuals; no full closed family claimed"
    except (ArithmeticError,ValueError,OverflowError,np.linalg.LinAlgError) as error:
        doc["error"]=repr(error);doc["status"]="actual continuation failed; retain the returned state"
        emit("failure",doc["error"])
    finally:
        save()
        raw=(out/"summary.json").read_bytes()
        emit("receipt",dict(exclusive_science_ns=doc["exclusive_science_ns"],
             summary_sha256=hashlib.sha256(raw).hexdigest(),summary_bytes=len(raw)))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    for key in ("static","received","config","out"):
        parser.add_argument("--"+key,type=Path,required=True)
    parser.add_argument("--group",type=int,required=True)
    a=parser.parse_args()
    run(json.loads(a.static.read_text()),json.loads(a.received.read_text()),
        json.loads(a.config.read_text()),a.out,a.group)
