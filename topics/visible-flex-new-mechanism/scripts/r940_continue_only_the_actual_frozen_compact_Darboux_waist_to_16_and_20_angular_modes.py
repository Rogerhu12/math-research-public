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
    if sha(source)!="bdead93bee12fb41fe7c242c0fad9aaf98e5e865dbdd46b9a51dc6658ffeb490":raise ArithmeticError("wrong starting coefficient bytes")
    beta=.09176558865438002;profile=Profile()
    with np.load(source) as z:
        state=z["state"].copy();oldK,oldN=int(z["K"]),int(z["N"])
        if (oldK,oldN)!=(12,224) or float(z["beta"])!=beta or state[-1]!=beta or float(z["q"])!=1:raise ArithmeticError("wrong frozen material")
    for K,N in ((16,256),(20,288)):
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
