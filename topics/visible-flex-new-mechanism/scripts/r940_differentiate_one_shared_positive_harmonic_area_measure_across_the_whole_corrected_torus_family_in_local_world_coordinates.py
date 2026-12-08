"""Differentiate measured all-time harmonic area residuals on the corrected torus with a single genuine positive mixture center."""
from pathlib import Path
import json
import numpy as np
from coupled_physical_world import CoupledPhysicalWorld
from sparse_cartesian_world import SiteRows,invariant_tensor_loads
from canonical_joint_normal import K,B,material,moment,report
from return_jets import PeriodAreaReturn,invariants,Retract
from scaled_waves import physical_weights
import geometry as E


def time_weights(t,knots):
    j=int(np.clip(np.searchsorted(knots,t,side='right')-1,0,len(knots)-2))
    x=(t-knots[j])/(knots[j+1]-knots[j]);x=x*x*(3-2*x)
    return j,np.array([1-x,x])


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    model=CoupledPhysicalWorld(p,'verified_endpoint_compensation')
    saved=np.load(p/'one-shared-complex-center-and-continuous-shift-for-physical-bank-physical-endpoint-compensation.npz')
    orig=np.load(p/'actual-whole-compact-endpoint-corrected-torus-samples.npz')
    shape_bank=np.load(p/'complete-sparse-cartesian-torus-stations-and-shared-positive-tensor.npz')
    endpoints=np.load(p/'two-actual-sparse-cartesian-endpoint-character-and-mark-rows.npz')
    info=json.loads((p/'entire-harmonic-bank-one-common-center-and-time-path.json').read_text())['physical-endpoint-compensation']
    ztimes=saved['time'];path=saved['shift'];weight=saved['probability_weights'];knots=shape_bank['times'];shape=tuple(shape_bank['shape'])
    scale=np.array(info['shared_weight']);phase=np.exp(2j*np.pi*(path@K.T))
    coef=orig['moments'];Z=phase*coef/scale;center=weight@Z;diff=Z-center
    cap=float(np.max(abs(diff)))
    if abs(cap-info['positive_mixture_upper'])>2e-11:raise ArithmeticError('saved feasible positive measure was not restored')
    # Keep all near-active actual times, plus each mode's strongest physical
    # station. Every contributing mixture time for each selected mode is required.
    selected=abs(diff)>=.55*cap
    selected[np.argmax(abs(diff),axis=0),np.arange(len(K))]=True
    required=selected.copy();required[weight>0,:]=True
    ng=3*np.prod(shape);work=material((67,73),0.);hg=material((77,89),0.)
    ntime=len(ztimes);der=np.zeros((ntime,len(K),ng),complex);max_error=0.;reproduction=0.
    measured=np.zeros_like(required)
    probe=np.sin(np.arange(ng)*.197+.14);probe/=np.linalg.norm(probe)
    P=probe.reshape(3,*shape).transpose(1,2,0)
    for i,t in enumerate(ztimes):
        modes=np.flatnonzero(required[i]);needed=len(modes)
        if not needed:continue
        if i in (0,ntime-1):
            idx=0 if i==0 else len(knots)-1
            st=np.load(p/f'sparse-actual-phase-{idx:02d}-metric-frame-and-global-multipliers.npz')
            eq=st['eq'];raw=endpoints['derivative'][0 if i==0 else 1,modes]
        else:
            W=model.jets(t,work);op=PeriodAreaReturn(W,np.zeros_like(W),B,1.,(67,73))
            _,o=invariants(W,(67,73));ws=SiteRows(work,W,shape,op,B,1.)
            eq=ws.sum_rows(invariant_tensor_loads(o))
            Y=model.jets(t,hg);_,pde=invariants(Y,(77,89));hs=SiteRows(hg,Y,shape,op,B,1.)
            actual=moment(pde);reproduction=max(reproduction,float(np.max(abs(actual-coef[i]))))
            raw=[]
            for j in modes:
                reim=[]
                for v in (1.,1j):
                    L=physical_weights(pde,K[j:j+1],np.array([v]));F=np.zeros_like(Y)
                    F[:,1:3]=(2*L@pde.T).reshape(-1,2,3);reim.append(F)
                values=hs.sum_rows(np.stack(reim))
                raw.append(values[0]+1j*values[1])
            raw=np.asarray(raw)
        intrinsic=raw[:,:ng]-raw[:,ng:]@np.linalg.solve(eq[:,ng:],eq[:,:ng])
        der[i,modes]=phase[i,modes,None]*intrinsic/scale[modes,None];measured[i,modes]=True
        if i not in (0,ntime-1) and (i%13==0 or needed==len(K) and max_error==0.):
            eps=3e-6;wk=E.Basis(work,*shape,2).jets(P);hf=E.Basis(hg,*shape,2).jets(P)
            measured_values=[]
            for s in (-eps,eps):
                a,res,_=op.return_to_target(W+s*wk,B,1.)
                g=Retract(Y+s*hf,B,1.).apply(a)
                m=moment(invariants(g,(77,89))[1])[modes]
                measured_values.append(phase[i,modes]*m/scale[modes])
            err=float(np.max(abs(der[i,modes]@probe-(measured_values[1]-measured_values[0])/(2*eps))))
            max_error=max(max_error,err)
        if i%12==0:print('shared positive center: true compact world responses',i,needed,reproduction,max_error,flush=True)
    if reproduction>3e-9 or max_error>1e-7 or np.any(required&~measured):
        raise ArithmeticError(('physical harmonic derivative or source mismatch',reproduction,max_error))
    # Store the two compact time neighbors explicitly, so every phase row acts
    # on the same 17 actual world fields as the complete material/geometry cones.
    tw=[time_weights(t,knots) for t in ztimes];neighbors=np.array([a for a,_ in tw]);basis=np.stack([b for _,b in tw])
    np.savez_compressed(out/'full-temporal-positive-physical-area-measure-and-its-compact-torus-shape-responses.npz',
        times=ztimes,knots=knots,knots_index=neighbors,knots_weights=basis,w=weight,Z=Z,center=center,
        residual=diff,k=K,shift=path,shape=shape,selected=selected,derivative=der,computed=measured,scale=scale)
    result=dict(time_count=ntime,used_time_count=int(np.sum(np.any(required,axis=1))),
        physical_mode_cotangents=int(required.sum()),active_complex_rows=int(selected.sum()),
        true_single_measure_support=int((weight>0).sum()),maximum_reproduction=reproduction,
        independent_retracted_wave_FD=max_error,positive_measure_baseline=cap)
    report(out,'sparse-time-harmonic-physical-loads-for-a-single-positive-area-witness.json',result)
    print('full real-time torus density differential with one simultaneous positive probability measure',result,flush=True)


if __name__=='__main__':main()
