"""Three forward PDE variations measure the effect of freeing a common marked period tensor and area."""
from pathlib import Path
import json
import numpy as np
from canonical_joint_normal import K,B,material,moment,report
from coupled_physical_world import CoupledPhysicalWorld
from return_jets import PeriodAreaReturn,invariants,Retract,variation
from exact_periods import minusdiv


def moment_differential(o,shape,S):
    rho,G,U,D=o.density,o.inverse,o.U,o.D
    d=S[:,1:3].reshape(*shape,2,3);T=o.T
    dg=d@T.swapaxes(-1,-2)+T@d.swapaxes(-1,-2)
    dl=.5*np.sum(G*dg,axis=(-1,-2))
    dc=rho[...,None,None]*(dl[...,None,None]*G-G@dg@G)
    flux=dc@D
    du=np.stack([o.solve(-minusdiv(flux[:,:,:,j],o.k,o.l)) for j in range(2)],axis=-1)
    z=np.exp(2j*np.pi*(U.reshape(-1,2)@K.T))
    w=rho.ravel()/rho.sum();center=w@z
    return (w*dl.ravel())@(z-center)+np.einsum('n,nk,nk->k',w,z,2j*np.pi*(du.reshape(-1,2)@K.T))


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    reference=np.load(p/'full-temporal-positive-physical-area-measure-and-its-compact-torus-shape-responses.npz')
    world=CoupledPhysicalWorld(p,'verified_endpoint_compensation')
    log=[];D=[];vals=[];work=material((67,73),0.);hg=material((77,89),0.)
    perm=reference['shift'];times=reference['times']
    for i,t in enumerate(times):
        Y=world.jets(t,work);H=world.jets(t,hg);op=PeriodAreaReturn(Y,np.zeros_like(Y),B,1.,(67,73))
        _,o=invariants(H,(77,89));m=moment(o)
        _,S=Retract(H,B,1.).apply(np.zeros(6),op.R)
        v=np.column_stack([moment_differential(o,(77,89),s) for s in S])
        phase=np.exp(2j*np.pi*(K@perm[i]))/reference['scale']
        vals.append(phase*m);D.append(phase[:,None]*v)
        if i in (0,19,41,len(times)-1):
            d=np.array([.17,-.37,.29]);h=3e-6;moved=[];errs=[]
            for sign in (-1,1):
                op.target+=sign*h*d
                c,res,_=op.return_to_target(Y,B,1.)
                Z=Retract(H,B,1.).apply(c);moved.append(moment(invariants(Z,(77,89))[1]))
                errs.append(float(np.max(abs(res))))
                op.target-=sign*h*d
            fd=(moved[1]-moved[0])/(2*h)
            error=float(np.max(abs(fd-v@d)))
            if error>4.e-7:raise ArithmeticError(('shared H and area derivative mismatch',i,error))
            log.append(dict(i=i,actual_retracted_FD=error,period_area_residual=max(errs)))
        if (i+1)%12==0 or i+1==len(times):
            np.savez_compressed(out/'new-three-shared-harmonic-period-and-area-responses.npz',
                    times=times[:i+1],k=K,shift=perm[:i+1],derivative=np.array(D),moments=np.array(vals))
            print('actual new shared invariant physical shape and full marked characters',i+1,len(times),flush=True)
    error=float(np.max(abs(np.array(vals)-reference['Z'])))
    if error>4.e-10:raise ArithmeticError(('different registered physical input',error))
    report(out,'shared-invariant-torus-shape-to-the-whole-character-bank.json',
           dict(times=len(times),modes=len(K),new_controls=['H00','H01','log_area'],old_reproduction=error,
                independent_nonlinear_checks=log,max_new_response=float(np.max(abs(np.asarray(D))))))
    print('true three invariant release directions checked',error,log,flush=True)


if __name__=='__main__':main()
