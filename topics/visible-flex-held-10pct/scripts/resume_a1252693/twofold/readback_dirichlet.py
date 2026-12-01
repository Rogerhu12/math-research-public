"""Re-enter the full Dirichlet BVP at its saved state and verify the identical physical quintic."""
import argparse
from pathlib import Path
import sys

import numpy as np

import shoulder_dirichlet as entry
from physical_port import audit


def main():
    p=argparse.ArgumentParser(add_help=False)
    p.add_argument('--readback',required=True,type=Path)
    p.add_argument('--raw-sha',required=True)
    p.add_argument('--physical-sha',required=True)
    args,remaining=p.parse_known_args()
    if (entry.digest(args.readback/'state.npz')!=args.raw_sha or
            entry.digest(args.readback/'physical.npz')!=args.physical_sha):
        raise ValueError('The requested original coefficient files differ')
    with np.load(args.readback/'state.npz') as z:
        states=z['x'],z['y'],z['p']
    def warm(cls,port,obj,prior):
        if states[1].shape!=(obj.n,len(states[0])) or len(states[2])!=obj.M:
            raise ValueError('Different full original frequency or radial mesh')
        return states
    setup,native=entry.solve.setup,entry.solve.solve_bvp
    def read_only_bvp(fun,bc,x,y,p,**options):
        def no_correction(*args,**kwargs):
            raise ArithmeticError('The saved original field would require a further Newton correction')
        def bounded(s,v,p):
            return np.column_stack([fun(s[j:j+12],v[:,j:j+12],p) for j in range(0,len(s),12)])
        options.update(fun_jac=no_correction,max_nodes=len(x))
        answer=native(bounded,bc,x,y,p,**options)
        if not (answer.success and np.array_equal(answer.x,x) and np.array_equal(answer.y,y)
                and np.array_equal(answer.p,p)):
            raise ArithmeticError('SciPy did not accept the original state intact')
        return answer
    def finite_readback(obj,physical,angular):
        f=obj.flow(physical.p[0]);obj.initial(physical.p)
        angles=max(512,16*obj.M)
        basis=f.basis(angles)
        error=0.
        for radial in np.linspace(0.,f.end,17):
            s=np.array([radial]);_,fs,ft,_,_,_=audit.jets(obj,f,physical,s,np.zeros(1),angles,basis)
            a=f.profile(s)[0][0]
            gram=np.array([np.sum(fs**2,axis=2)-1,np.sum(fs*ft,axis=2)/a,np.sum(ft**2,axis=2)/a**2-1])
            error=max(error,float(np.max(abs(gram))))
        return dict(scope='Separate finite Cartesian readback at 17 physical sections; the legacy full spatial diagnostic was interrupted.',
                    angular=angles,radial=17,max_metric_component_sampled=error)
    def prepared(source):
        adaptive,cls=setup(source)
        adaptive.audit=finite_readback
        return adaptive,cls
    entry.solve.setup,entry.solve.warm,entry.solve.solve_bvp=prepared,warm,read_only_bvp
    sys.argv=[sys.argv[0],*remaining]
    if '--steps' not in remaining or remaining[remaining.index('--steps')+1]!='1':
        raise ValueError('A readback must use just its recorded terminal height')
    entry.main()
    out=Path(remaining[remaining.index('--out')+1])/'dirichlet-001'
    if entry.digest(out/'state.npz')!=args.raw_sha or entry.digest(out/'physical.npz')!=args.physical_sha:
        raise ArithmeticError('The recalled original state or physical quintic differs at the byte level')
    print('Identical original coefficients',args.raw_sha,args.physical_sha,flush=True)


if __name__=='__main__':
    main()
