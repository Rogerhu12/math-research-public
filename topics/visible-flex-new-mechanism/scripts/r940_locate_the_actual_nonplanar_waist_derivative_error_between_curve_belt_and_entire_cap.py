"""Locate the failed nonplanar full-world derivative without repeating prior fields."""
from pathlib import Path
import argparse,hashlib,json,time
import numpy as np
import boundary_adjoint as a
fc=a.fc;wa=a.wa;belt=a.belt;h=a.h

def tangent_initial(maker,raw,ds):
    T=maker.y[:,5:8];Ts=ds(T);along=a.dot(T,Ts)
    K=Ts-T*along[:,None];k=wa.norm(K);N=K/k[:,None]
    V=np.cross(N,T);Vs=ds(V);m=a.dot(Vs,N)
    dT=a.corrected_tangent_variation(maker,raw)
    dTs=ds(dT);dalong=a.dot(dT,Ts)+a.dot(T,dTs)
    dK=dTs-dT*along[:,None]-T*dalong[:,None]
    dk=a.dot(N,dK);dN=(dK-N*dk[:,None])/k[:,None]
    dV=np.cross(dN,T)+np.cross(N,dT)
    dm=a.dot(ds(dV),N)+a.dot(Vs,dN)
    dA=(k*dm-(wa.D+m)*dk)/(k*k+(wa.D+m)**2)
    dB=(-k*dm-(wa.D-m)*dk)/(k*k+(wa.D-m)**2)
    dC=a.antiderivative(dT);dC-=wa.shift(dC,maker.eta)[0]
    return np.column_stack((dA,dB,dC,dT,dV,dN))

def main(cfg):
    start=time.perf_counter();Path("out").mkdir(exist_ok=True)
    old=np.load("boundary_previous/complete-physical-hard-and-waist-cotangents.npz")
    initial=old["initial_state"];s=old["s"];n=len(s);eta=float(old["material_shift"])
    initial_load=old["waist_state_cotangent"];qraw=old["corrected_raw_unit_tangent_cotangent"]
    qJ=old["hard_six_cotangent"];belt.D=wa.D;belt.WIDTH=wa.WIDTH
    frequency=(2j*np.pi*np.fft.fftfreq(n,d=belt.PERIOD/n))[:,None]
    def ds(x):return np.fft.ifft(frequency*np.fft.fft(x,axis=0),axis=0).real
    maker=wa.FourMarks(initial,s,eta,ds)
    problem=fc.FocalProblem(cfg)
    current_coeff=old["baseline_radial_coefficients"];current=problem.solve(current_coeff)
    lift=a.LiftTranspose(problem.bound,problem.xi)
    moving=a.MovingHardCap(problem,lift,current_coeff)
    reports=[]
    for kind,degree in (("binormal",8),("combined",12)):
        direction,meta=a.choose_direction(initial,qraw,maker,ds,degree,kind)
        variation=tangent_initial(maker,direction[:,5:8],ds)
        forward_pair=float(np.sum(initial_load*variation))
        meta["independent_curve_tangent_pairing"]=forward_pair
        meta["curve_forward_reverse_relative_error"]=abs(forward_pair-meta["predicted_derivative"])/max(abs(forward_pair),abs(meta["predicted_derivative"]),1.e-15)
        rows=[];initial_differences=[];hard_differences=[]
        for epsilon in cfg["diagnostic_epsilons"]:
            states=[];hard=[];objectives=[];curves=[]
            for sign in (1,-1):
                y,curve=maker.make(direction,float(sign*epsilon))
                terminal,_,_=wa.march(y,int(cfg["belt_steps"]),ds)
                J=wa.shift(belt.output(wa.WIDTH,terminal,ds)[0],eta)
                solved=moving.solve(J,False)
                if solved is None:raise ArithmeticError("Diagnostic left feasible scalar radius")
                states.append(y);hard.append(J);objectives.append(solved["objective"]);curves.append(curve)
            stage_initial=float(np.sum(initial_load*(states[0]-states[1]))/(2*epsilon))
            stage_hard=float(np.sum(qJ*(hard[0]-hard[1]))/(2*epsilon))
            stage_objective=(objectives[0]-objectives[1])/(2*epsilon)
            prediction=meta["predicted_derivative"]
            row=dict(epsilon=epsilon,curve_map=stage_initial,actual_belt=stage_hard,actual_entire_cap=stage_objective,
                relative_curve=abs(stage_initial-prediction)/max(abs(prediction),1.e-15),
                relative_belt=abs(stage_hard-prediction)/max(abs(prediction),1.e-15),
                relative_entire_cap=abs(stage_objective-prediction)/max(abs(prediction),1.e-15),
                quarter_root_residuals=[x["chord_residual"] for x in curves],
                initial_variation_max_error=float(np.max(abs((states[0]-states[1])/(2*epsilon)-variation))))
            rows.append(row)
            initial_differences.append((states[0]-states[1])/(2*epsilon))
            hard_differences.append((hard[0]-hard[1])/(2*epsilon))
            np.savez_compressed("out/"+kind+"-actual-chain-variations.npz",initial_exact=variation,initial_finite=np.asarray(initial_differences),hard_finite=np.asarray(hard_differences),epsilons=np.asarray(cfg["diagnostic_epsilons"][:len(rows)]),initial_load=initial_load,hard_six_load=qJ)
            print("ACTUAL_NONPLANAR_CHAIN_SCALE_DIAGNOSTIC",json.dumps(dict(direction=meta,**row)),flush=True)
            fc.dump("out/chain-scale-progress.json",dict(finished=reports,current=dict(direction=meta,scales=rows)))
        reports.append(dict(direction=meta,scales=rows))
    summary=dict(reports=reports,seconds=time.perf_counter()-start,
        retained_state_adjoints_recomputed=0,retained_negative_belt_replays=0,
        prior_positive_amplitude_fields_repeated=0,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="Only the two not-yet-accepted nonplanar directions and the concrete failed difference gate are diagnosed; the previously completed normal fields and all original cap optimizations are retained.")
    fc.dump("out/nonplanar-chain-scale-summary.json",summary)
    print("ACTUAL_NONPLANAR_CHAIN_SCALE_FINAL",json.dumps(summary),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True)
    x=p.parse_args();main(json.loads(x.config.read_text()))
