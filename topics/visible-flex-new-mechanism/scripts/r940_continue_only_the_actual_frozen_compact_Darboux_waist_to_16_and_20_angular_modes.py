"""Refine just the saved nonzero K12 waist. The material parameter remains bitwise fixed."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from r940_solve_the_full_retained_darboux_equation_on_the_compact_free_waist import (
    Profile,FiniteProblem,lift_state,fixed_material_refinement,independently_audit,independent_differential_identity)
from r940_reconstruct_the_frozen_compact_Darboux_waist_in_Cartesian_coordinates_without_projecting_the_returns import reconstruct
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def write(out,name,row):
    (out/(name+".json")).write_text(json.dumps(row,indent=2,allow_nan=False)+"\n");print(name,json.dumps(row,separators=(",",":"),allow_nan=False),flush=True)
def main():
    source,out=Path(sys.argv[1]),Path(sys.argv[2]);out.mkdir(exist_ok=True)
    expected={(12,224):"bdead93bee12fb41fe7c242c0fad9aaf98e5e865dbdd46b9a51dc6658ffeb490",(16,256):"9808e44fc26e4a1433f5f3e90f8cdffc582de10449f53b3216166e3f1b285532"}
    beta=.09176558865438002;profile=Profile()
    with np.load(source) as z:
        state=z["state"].copy();oldK,oldN=int(z["K"]),int(z["N"])
        if sha(source)!=expected.get((oldK,oldN)) or float(z["beta"])!=beta or state[-1]!=beta or float(z["q"])!=1:raise ArithmeticError("wrong frozen checkpoint")
    for K,N in (((16,256),(20,288)) if oldK==12 else ((20,288),)):
        t=time.perf_counter();problem=FiniteProblem(profile,K,N);start=lift_state(state,oldK,oldN,K,N)
        original=problem.jacobian;first=original(start,1.);check=[];ind=np.arange(len(start));direction=np.sin(.73*ind)+.29*np.cos(.19*ind)
        direction/=np.linalg.norm(direction)
        for label,vec in (("full",direction),("coefficients",np.r_[direction[:-1],0.]),("beta",np.r_[np.zeros(len(start)-1),1.])):
            fd=problem.residual(start.astype(complex)+1e-25j*vec,1.).imag/1e-25;diff=first@vec-fd
            check.append([label,float(np.linalg.norm(diff)/max(1.,np.linalg.norm(fd))),float(abs(diff).max())])
        write(out,"jacobian-check-K"+str(K),dict(check=check,starting_peak=float(abs(problem.residual(start,1.)[:-1]).max())))
        if max(a[1] for a in check)>2e-7:raise ArithmeticError("frozen Jacobian directional verification failed")
        cache=[first];del first
        def reuse(v,q):
            if cache and q==1. and np.array_equal(v,start):return cache.pop()
            cache.clear();return original(v,q)
        problem.jacobian=reuse
        state,ok,history=fixed_material_refinement(problem,start,beta,3e-9,24);cache.clear();problem.jacobian=original
        if state[-1]!=beta:raise ArithmeticError("material changed")
        finalpeak=float(abs(problem.residual(state,1.)[:-1]).max());ok=bool(ok or finalpeak<3e-9)
        f=out/("frozen-material-K-"+str(K)+"-N-"+str(N)+".npz");np.savez_compressed(f,state=state,K=K,N=N,q=1.,beta=beta)
        scalar=independently_audit(problem,state,1.);differential=independent_differential_identity(problem,state,1.)
        res=dict(K=K,N=N,beta=beta,retained=ok,final_collocation=finalpeak,history=history,independent=scalar,raw_identity=differential,
                 previous=[oldK,oldN],state_file=f.name,state_sha256=sha(f),seconds=time.perf_counter()-t)
        # Price the saved exact binary coefficients again by a long-double Chebyshev recurrence.
        # Only equation evaluation precision changes; the reference mass/derivative are still the saved binary64 profile calls.
        from numpy.polynomial import chebyshev as ch
        from r940_solve_the_full_retained_darboux_equation_on_the_compact_free_waist import coefficient_fields,nonlinear_bilinear
        yld=problem.y.astype(np.longdouble);sld=(1-yld)*(1+yld)*(1+yld*yld);co=state[:-1].reshape(K+1,N).astype(np.longdouble)
        a0,a1,a2=[ch.chebval(2*yld-1,v.T) for v in (co,2*ch.chebder(co,axis=1),4*ch.chebder(co,m=2,axis=1))]
        m,ms=problem.material(beta);m=m.astype(np.longdouble);ms=ms.astype(np.longdouble)
        kr=np.arange(K+1)[:,None];l2=yld*sld;l1=8*sld-4*yld**4*sld*ms-(8*kr+4)*yld**4
        l0=-(24*kr*kr+44*kr+28)*yld**3-28*yld**3*sld*ms+16*kr*(1-2*kr)*yld**7*ms
        ff=coefficient_fields(yld,a0[:,:,None],a1[:,:,None],a2[:,:,None]);nonlin=nonlinear_bilinear(yld,m,ms,ff,ff)[:K+1,:,0]
        revised=l0*a0+l1*a1+l2*a2-nonlin;ri=np.unravel_index(abs(revised).argmax(),revised.shape)
        res["independent_longdouble_collocation"]=dict(bits=int(np.finfo(np.longdouble).nmant),peak=float(abs(revised[ri])),mode=int(ri[0]),y=float(yld[ri[1]]),
            factor_magnitude=float(abs(nonlin[ri])),coefficient_dtype=str(co.dtype))
        write(out,"scalar-K"+str(K),res)
        if scalar["positive_horizontal_metric"]:
            for label,count,nt,order,shift in (("first",2*N+9,16*(K+1),10,.371),("independent",3*N+23,24*(K+1),16,.653)):
                y=np.r_[0.,(1-np.cos(np.pi*(np.arange(count)+shift)/count))/2,1.]
                values,record=reconstruct(profile,state,K,N,y,nt,order)
                table=out/("single-position-"+label+"-K"+str(K)+".npz");np.savez_compressed(table,**values)
                record.update(world_file=table.name,world_sha256=sha(table),elapsed=time.perf_counter()-t)
                write(out,"Cartesian-"+label+"-K"+str(K),record)
        if not ok or not scalar["positive_horizontal_metric"]:break
        oldK,oldN=K,N
if __name__=="__main__":main()
