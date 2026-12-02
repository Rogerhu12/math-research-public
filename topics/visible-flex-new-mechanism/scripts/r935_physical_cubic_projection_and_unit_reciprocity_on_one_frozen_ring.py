"""Reread the fifth residue on one frozen continuous ring without fitting a shape.

The direct cubic projection and its integrated-by-parts expression are formed
separately for every quadratic angular mode. A separate unit-fifth response
uses exact product-rule derivatives in the fourth source, avoiding the old
finite-end DCT realization of a weak derivative. The physical m=12 problem
is measured separately, including its actual forcing and continuous phase.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np
from scipy.interpolate import make_interp_spline

from r935_two_ended_polar_work_on_the_continuously_tracked_ring import ContinuousMode,TwoEndGrid,RingWork
from r935_continuous_sturm_phase_and_the_released_ring_width import Profile,match
from r935_longdouble_refined_meridian_and_rotation_fields import LD,_json_numbers


def integrals(g,v):
    v=np.asarray(v,dtype=LD)
    X=np.asarray(g.x,dtype=float)
    k=min(12,len(X))
    xx=np.r_[-X[:k][::-1],X]
    # These projected densities are even. Integrate the physical midpoint
    # data on the whole truncated half-line, including both half-cells.
    sp=make_interp_spline(xx,np.r_[np.asarray(v[:k][::-1],dtype=float),np.asarray(v,dtype=float)],k=9)
    return dict(midpoint=float(g.dx*np.sum(v,dtype=LD)),spline=float(sp.integrate(0.,g.length)),
                absolute=float(g.dx*np.sum(abs(v),dtype=LD)),
                final_two_units=float(g.dx*np.sum(v[g.x>=g.length-2],dtype=LD)))


class Direct(RingWork):
    def meridian_fields(self,T):
        g=self.g
        rates,gxx=self._source_derivatives(T,True)
        zero=np.zeros(g.n,dtype=LD)
        for j in self.even:
            E,ex,J,G,gx,rhs,Gxx=self._scalar_data(j,T,rates,gxx)
            if j:
                beta,_,stat=g._two_end(j,rhs,False)
                field=self._mode(j,beta,rhs,zero,E,ex,J,G,gx,second=(Gxx,zero))
                rec=dict(max_source=float(np.max(abs(rhs))),max_solution=float(np.max(abs(beta))),
                         bvp=stat)
            else:
                a=-G/(2*g.rho)
                ax=(-gx/2-g.rhox*a)/g.rho
                axx=(-Gxx/2-self.rho_xx*a-2*g.rhox*ax)/g.rho
                cx=(-E/2-g.rhox*ax)/g.u**2
                c=g.odd_primitive(cx)
                cxx=(-ex/2-self.rho_xx*ax-g.rhox*axx)/g.u**2+2*g.z*cx
                field=self._harmonic(0,(a,zero,c),(ax,zero,cx),(axx,zero,cxx))
                rec=dict(axisymmetric=True)
            yield j,field,rec

    def projected(self,x,q,prior):
        g=self.g
        P=np.array([LD(self.sigma)+q,LD(self.sigma)-q,LD(1)])
        physical=4*np.arccos(LD(-1))*np.sqrt(P[0]*P[1])
        V=self.first[3]+x*self.first[13]
        lam=LD(g.mode(5,self.indices[5])[0])
        y,yp=self.y[5],self.ys[5]
        zero=np.zeros(g.n,dtype=LD)
        Y=self._mode(5,y,zero,-lam*y,zero,zero,zero,zero,zero,second=(zero,-lam*yp))
        small=self.strain(V,V,P,True)
        cubic={}
        wsum=np.zeros_like(V[:2])
        strong,weak=np.zeros(g.n,dtype=LD),np.zeros(g.n,dtype=LD)
        def primary(T):
            return self._primary_density(T,3,physical)+x*self._primary_density(T,13,physical)
        for j,W,rec in self.meridian_fields(small):
            # Polar modes of V have material angular frequencies 3 and 13;
            # the physical horizontal affine form shifts them by 0,+2,-2.
            # The j=12 row is a diagnostic and has no allowed fifth pair.
            wsum+=W[:2]
            third=self.strain(V,W,P)
            rates,_=self._source_derivatives(third,False)
            E,ex,J,G,gx,rhs,_=self._scalar_data(5,third,rates,None)
            ds=y*rhs
            dw=(5*y*(E+(g.potential-1)*G)/2+(g.l*y-yp)*J)/(g.V*g.u*g.u)
            strong+=ds
            weak+=dw
            rec.update(allowed_in_cubic=j in (0,2,4,6,8,10,16,18,20),
                       direct=integrals(g,ds),ibp=integrals(g,dw))
            cubic[str(j)]=rec
        initial=self._bilinear(wsum,Y,P)
        unit_density=primary(initial)
        unit_terms={"quadratic_times_unit":integrals(g,unit_density)}
        ur=self.strain(V,Y,P)
        for j,Z,rec in self.meridian_fields(ur):
            current=primary(self._bilinear(V,Z,P))
            unit_density+=current
            rec["unit_work"]=integrals(g,current)
            unit_terms[str(j)]=rec
        a=integrals(g,weak)
        b=integrals(g,strong)
        unit=integrals(g,unit_density)
        C=LD(-72)*physical
        ar=LD(a["spline"])
        ur=LD(unit["spline"])
        reg=LD(prior["regular"])
        return dict(continuous_lambda=float(lam),fixed_primary_L2_x=float(x),q=float(q),
            cubic5_strong_by_meridian=b,cubic5_IBP_by_meridian=a,unit_fifth=unit,
            original_root_reading={k:prior[k] for k in ("regular","lambda5","cubic5","unit","residue","restored_full")},
            cubic_modes=cubic,unit_modes=unit_terms,
            exact_reciprocity_coefficient=float(C),measured_unit_over_cubic=float(ur/ar),
            relative_unit_reciprocity_defect=float((ur-C*ar)/(C*ar)),
            updated_work_using_received_regular_and_direct_unit=float(reg+ar*ur/lam),
            updated_work_using_received_regular_and_squared_IBP=float(reg+C*ar*ar/lam),
            strong_vs_IBP=float(b["spline"]-a["spline"]))


def main(old,cfg,ring,previous,out):
    start=monotonic_ns()
    excluded=0
    opt=dict(cfg["search"].get("continuous_ring_residue",{}))
    opt.setdefault("panel_strides",[2,1])
    opt.setdefault("panel_degree",14)
    if previous["eps"]!=ring["eps"] or previous["ray"]!=ring["ray"] or previous["center_columns"]!=ring["center_columns"]:
        raise ValueError("archived interior root and original material chart disagree")
    source=next(v for v in reversed(previous["targets"]) if v["readings"])
    prior=max(source["readings"],key=lambda r:r["grid"][0])["work"]
    par=source["shape"]["fixed_parameters"]
    q=source["frozen_affine_material"]["q"]
    x=source["frozen_affine_material"]["primary_L2_x"]
    ids=previous["material_sturm_indices"]
    shape=source["shape"]
    quality=shape["quality"]
    report=dict(identity=cfg["identity"],static=cfg["static"],received_identity=previous["identity"],
        eps=ring["eps"],ray=ring["ray"],fixed_parameters=par,frozen_affine_material=source["frozen_affine_material"],
        received_regular_meridian_grid=max(source["readings"],key=lambda r:r["grid"][0])["grid"],levels=[])
    def emit(label,rec):
        nonlocal excluded
        t=monotonic_ns()
        print("R935_CONTINUOUS_RESIDUE",label,json.dumps(_json_numbers(rec),separators=(",",":"),allow_nan=False),flush=True)
        excluded+=monotonic_ns()-t
    def save():
        nonlocal excluded
        t=monotonic_ns()
        report["exclusive_science_ns"]=t-start-excluded
        out.mkdir(parents=True,exist_ok=True)
        rr=(json.dumps(_json_numbers(report),separators=(",",":"),allow_nan=False)+"\n").encode()
        (out/"summary.tmp").write_bytes(rr)
        (out/"summary.tmp").replace(out/"summary.json")
        excluded+=monotonic_ns()-t
        return rr
    try:
        prof=Profile(old,ring["center_columns"],ring["eps"],ring["sharpness"],par,quality[1],quality[0])
        modes={j:ContinuousMode(prof,j,k,shape["modes"][str(j)]["eigenvalue"],quality[2])
               for j,k in zip((3,13,5),ids,strict=True)}
        phase=match(prof,12,0,0.,quality[2])
        k=int(round(-phase["phase"]/np.pi))
        phase=match(prof,12,k,0.,quality[2])
        report["mode12_actual_unwrapped_zero_energy"]=dict(nearest_phase_index=k,**phase)
        emit("mode12",report["mode12_actual_unwrapped_zero_energy"])
        for n,L,angles in opt.get("grids",[[1024,12,112],[1536,12,112],[2048,13,112]]):
            g=TwoEndGrid(old,cfg,n,L)
            g.ring(par,ring["center_columns"],ring["eps"],ring["sharpness"])
            g.install(prof,modes,opt)
            w=Direct(g,angles,[3,13,5],ids,Fraction(old["sigma"]))
            data=w.projected(LD(x),LD(q),prior)
            rec=dict(grid=[n,L,angles],physical=data)
            report["levels"].append(rec)
            emit("new_residue",dict(grid=rec["grid"],strong=data["cubic5_strong_by_meridian"],
                ibp=data["cubic5_IBP_by_meridian"],unit=data["unit_fifth"],
                O5_direct=data["updated_work_using_received_regular_and_direct_unit"],
                O5_square=data["updated_work_using_received_regular_and_squared_IBP"],
                reciprocity=data["relative_unit_reciprocity_defect"],mode12=data["cubic_modes"].get("12")))
            save()
        report["status"]="frozen physical cubic and direct unit response reread without any material refit"
    except (ArithmeticError,ValueError,RuntimeError,StopIteration,np.linalg.LinAlgError) as e:
        report.update(status="fixed residue reading incomplete",error=repr(e))
        emit("failure",dict(error=repr(e),completed=len(report["levels"])))
    rr=save()
    emit("receipt",dict(exclusive_science_ns=report["exclusive_science_ns"],summary_bytes=len(rr),
                        summary_sha256=hashlib.sha256(rr).hexdigest()))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("static","config","ring","previous","out"):
        p.add_argument("--"+k,type=Path,required=True)
    a=p.parse_args()
    main(*(json.loads(getattr(a,k).read_text()) for k in ("static","config","ring","previous")),a.out)
