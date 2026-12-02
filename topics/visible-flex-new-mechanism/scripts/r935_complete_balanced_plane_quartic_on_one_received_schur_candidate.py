"""Reconstruct the full balanced four-mode plane quartic on a received candidate.

Six fixed-metric second fields give its fifteen coefficients and independent
cubic-gradient reciprocity checks. The runner reads one already returned
Schur row on the requested ray. There is no repeated profile scan or refit.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np

from r935_four_kernel_quartic_schur_seventh_scan import SchurWorks
from r935_longdouble_refined_meridian_and_rotation_fields import LD, LongDoubleRefinedGrid


def _simplex(degree):
    return [(degree-i-j,i,j) for i in range(degree+1) for j in range(degree-i+1)]


def _pack(poly):
    return {",".join(map(str,key)):float(value) for key,value in sorted(poly.items())}


def _product(a,b):
    out={}
    for (i,j),v in a.items():
        for (k,l),w in b.items():
            key=i+k,j+l
            out[key]=out.get(key,LD(0))+v*w
    return out


def _composition(p,z,order):
    powers=[np.zeros(order+1,dtype=LD) for _ in range(5)]
    powers[0][0]=1
    for i in range(1,5):
        powers[i]=np.convolve(powers[i-1],z)[:order+1]
    out=np.zeros(order+1,dtype=LD)
    for (i,j),value in p.items():
        if j<=order:
            out[j:] += value*powers[i][:order+1-j]
    return out


def _plane_tests(p,scale,physical_C):
    c=lambda i,j:p.get((i,j),LD(0))
    pk={(i-1,j):i*v for (i,j),v in p.items() if i}
    Hkk,Hkt,Htt=2*c(2,0),c(1,1),2*c(0,2)
    if Hkk==0:
        raise ArithmeticError("zero primary angular Hessian in the complete quartic")
    slope=-Hkt/Hkk
    chi=Htt-Hkt*Hkt/Hkk
    # z is the shifted primary ratio and t multiplies the UNIT secondary.
    # Base value/gradient residuals are retained: the stationary series below
    # sets z(0)=0 and removes nonconstant coefficients of p_z successively.
    z=np.zeros(13,dtype=LD)
    for n in range(1,13):
        z[n]=-_composition(pk,z,n)[n]/Hkk
    contact=_composition(p,z,12)
    stationarity=_composition(pk,z,12)
    lin=np.array([0,slope],dtype=LD)
    on_line=_composition(p,lin,4)
    dx_line=_composition(pk,lin,3)
    b=c(3,0)/(2*c(2,0))
    d=c(2,1)/(2*c(2,0))+slope*b
    e=c(1,2)/(2*c(2,0))+slope*d
    conic={(1,0):LD(1),(0,1):-slope,(2,0):b,(1,1):d,(0,2):e}
    square={k:c(2,0)*v for k,v in _product(conic,conic).items()}
    residual={k:p.get(k,LD(0))-square.get(k,LD(0)) for k in set(p)|set(square)}
    size=max(LD("1e-100"),max(abs(v) for v in p.values()))
    third=6*on_line[3]*scale**3
    return dict(primary_angular_hessian=float(Hkk),unit_H_xS=float(Hkt),unit_H_SS=float(Htt),
        unit_ratio_slope=float(slope),actual_chi=float(chi*scale**2),
        predicted_eps2_O7=float(8*physical_C*chi*scale**2),
        actual_cubic_on_stationary_tangent=float(third),
        predicted_eps3_O9_if_chi_zero=float(LD(20)*physical_C*third/6),
        base_work_residuals=dict(p=float(c(0,0)),p_x=float(c(1,0)),p_t=float(c(0,1))),
        stationary_ratio_series=[float(v) for v in z],
        stationary_contact=[float(v) for v in contact],
        relative_stationary_contact=[float(v/size) for v in contact],
        p_x_after_ratio_substitution=[float(v) for v in stationarity],
        repeated_line=dict(value_coefficients=[float(v) for v in on_line],
                           derivative_coefficients=[float(v) for v in dx_line],
                           largest_relative=float(max(np.max(abs(on_line)),np.max(abs(dx_line)))/size)),
        square_conic=dict(candidate=_pack(conic),coefficient_residuals=_pack(residual),
                          largest_relative=float(max(abs(v) for v in residual.values())/size)),
        polynomial_scale=float(size))


class PlaneWorks(SchurWorks):
    def plane(self,x,q,extra):
        k,l=extra
        X=LD(x)
        tensor=np.array([LD(self.sigma)+LD(q),LD(self.sigma)-LD(q),LD(1)])
        if min(tensor)<=0:
            raise ValueError("the fixed tensor has lost positive definiteness")
        E=self.first[3]+X*self.first[13]
        K=self.first[13]
        # Reuse the original E,E solve for the first of the six fields.
        W0=self.second(self.strain(E,E,tensor,True))
        base_source=self._bilinear(E,W0,tensor)
        A={mode:self._pair_ld(base_source,mode) for mode in (3,13,k,l)}
        weights={j:(j*j-1)*A[j]**2 for j in extra}
        if min(weights.values())<=0:
            raise ArithmeticError("both balanced secondary couplings must be nonzero")
        s0=weights[k]/sum(weights.values())
        coeff={k:-k*A[k]/s0,l:l*A[l]/(1-s0)}
        scale=np.sqrt(sum(c*c for c in coeff.values()))
        J=sum((coeff[j]/scale)*self.first_field(j) for j in extra)
        fields=[E,K,J]
        freq=[13,13,max(extra)]
        names=["base_primary","primary_13","unit_secondary"]
        gradients=[{a:LD(0) for a in _simplex(3)} for _ in fields]
        second_info=[]
        for a in range(3):
            for b in range(a,3):
                max_mode=freq[a]+freq[b]+2
                if a==b==0:
                    W=W0
                    solved=list(self.even)
                else:
                    previous=self.even
                    self.even=tuple(range(0,max_mode+1,2))
                    solved=list(self.even)
                    try:
                        W=self.second(self.strain(fields[a],fields[b],tensor,a==b))
                    finally:
                        self.even=previous
                second_info.append(dict(fields=[names[a],names[b]],solved_modes=solved))
                for i,F in enumerate(fields):
                    strain=self._bilinear(F,W,tensor)
                    f={j:LD(j*j-1)*self._pair_ld(strain,j)/j for j in (3,13,k,l)}
                    projected=[f[3]+X*f[13],f[13],sum(coeff[j]*f[j] for j in extra)/scale]
                    exponent=[0,0,0]
                    for h in (a,b,i):
                        exponent[h]+=1
                    exp=tuple(exponent)
                    for row,value in zip(gradients,projected,strict=True):
                        row[exp]+=value
        quartic={}
        for exp in _simplex(4):
            total=LD(0)
            for h,m in enumerate(exp):
                if m:
                    beta=list(exp)
                    beta[h]-=1
                    total+=gradients[h][tuple(beta)]
            quartic[exp]=total/4
        residual=[]
        for h,cov in enumerate(gradients):
            diff={}
            for beta,v in cov.items():
                alpha=list(beta)
                alpha[h]+=1
                diff[beta]=v-alpha[h]*quartic[tuple(alpha)]
            residual.append(diff)
        rawmax=max(abs(v) for g in gradients for v in g.values())
        errmax=max(abs(v) for r in residual for v in r.values())
        p={(i,j):quartic[4-i-j,i,j] for i in range(5) for j in range(5-i)}
        C=2*np.arccos(LD(-1))*np.sqrt(tensor[0]*tensor[1])
        return dict(x=float(x),q=float(q),balanced_s=float(s0),
            base_cubic_projection={str(j):float(v) for j,v in A.items()},
            secondary_coefficients={str(j):float(v) for j,v in coeff.items()},
            secondary_scale=float(scale),physical_quartic_factor=float(C),
            variable_order=names,second_fields=second_info,
            cubic_covectors=[_pack(g) for g in gradients],
            reciprocity_residuals=[_pack(r) for r in residual],
            reciprocity_absolute=float(errmax),reciprocity_relative=float(errmax/max(LD(1),rawmax)),
            homogeneous_quartic=_pack(quartic),shifted_plane_quartic=_pack(p),
            tests=_plane_tests(p,scale,C))


def run(old,received,cfg,out,ray,parameter):
    start,excluded=monotonic_ns(),0
    doc=dict(identity=cfg["identity"],source_identity=received["identity"],
             source_group=received["group"],source_grid=received["grid"],ray=ray,
             source_science_ns=received["exclusive_science_ns"],readings=[],status="continuing")
    def io(fn):
        nonlocal excluded
        now=monotonic_ns()
        try:
            return fn()
        finally:
            excluded+=monotonic_ns()-now
    def emit(label,value):
        io(lambda:print("R935_PLANE_QUARTIC",label,
                        json.dumps(value,separators=(",",":"),allow_nan=False),flush=True))
    def save():
        doc["exclusive_science_ns"]=monotonic_ns()-start-excluded
        def write():
            out.mkdir(parents=True,exist_ok=True)
            raw=(json.dumps(doc,separators=(",",":"),allow_nan=False)+"\n").encode()
            (out/"summary.tmp").write_bytes(raw)
            (out/"summary.tmp").replace(out/"summary.json")
        io(write)
    try:
        rows=[r for r in received["rows"] if r.get("spectral_fit",{}).get("converged")
              and "chi" in r.get("rays",{}).get(ray,{})]
        if parameter is None:
            selected=min(rows,key=lambda r:abs(r["rays"][ray]["chi"]))
        else:
            matches=[r for r in rows if abs(r["parameter"]-parameter)<=
                     2.e-13*(1+abs(parameter))]
            if not matches:
                raise ValueError("the requested parameter is absent from the returned Schur rows")
            selected=matches[-1]
        rec=selected["rays"][ray]
        c=np.asarray(selected["coefficients"],dtype=LD)
        doc["selected"]=dict(parameter=selected["parameter"],role=selected.get("role","scan"),
            coefficients=selected["coefficients"],x=rec["x"],q=rec["q"],
            previous_chi=rec["chi"],previous_eps2_O7=rec["predicted_eps2_O7"])
        emit("selected",doc["selected"])
        modes,indices=received["modes"],received["indices"]
        for n,L,angles in cfg["search"].get("quartic_grids",[received["grid"]]):
            grid=LongDoubleRefinedGrid(old,cfg,n,L)
            grid.set(c)
            eig,_=grid.equations(modes,indices)
            work=PlaneWorks(grid,angles,modes,indices,Fraction(old["sigma"]))
            result=work.plane(rec["x"],rec["q"],modes[2:])
            test=result["tests"]
            row=dict(grid=[n,L,angles],normalized_eigenvalues=eig.tolist(),
                     eigenpair_energy={str(j):grid.energy_records[j,i]
                                       for j,i in zip(modes,indices,strict=True)},
                     complete=result,chi_minus_received=test["actual_chi"]-rec["chi"],
                     eps2_O7_minus_received=test["predicted_eps2_O7"]-rec["predicted_eps2_O7"])
            doc["readings"].append(row)
            emit("frozen",dict(grid=row["grid"],parameter=selected["parameter"],ray=ray,
                 chi=test["actual_chi"],chi_minus_received=row["chi_minus_received"],
                 reciprocal=result["reciprocity_relative"],
                 line=test["repeated_line"]["largest_relative"],
                 square=test["square_conic"]["largest_relative"],
                 conditional_eps3_O9=test["predicted_eps3_O9_if_chi_zero"]))
            save()
        doc["status"]="complete quartic read on frozen candidate; no repeated factor certified"
    except (ArithmeticError,ValueError,OverflowError,np.linalg.LinAlgError) as err:
        doc["status"]="complete quartic reading incomplete"
        doc["error"]=repr(err)
        emit("failure",doc["error"])
    finally:
        save()
        raw=(out/"summary.json").read_bytes()
        emit("receipt",dict(exclusive_science_ns=doc["exclusive_science_ns"],
             summary_sha256=hashlib.sha256(raw).hexdigest(),summary_bytes=len(raw)))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for key in ("static","received","config","out"):
        p.add_argument("--"+key,type=Path,required=True)
    p.add_argument("--ray",choices=("negative","positive"),required=True)
    p.add_argument("--parameter",type=float)
    args=p.parse_args()
    run(json.loads(args.static.read_text()),json.loads(args.received.read_text()),
        json.loads(args.config.read_text()),args.out,args.ray,args.parameter)
