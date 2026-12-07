"""Transfer the two incoming initial conditions to either moderate quintic field."""
import argparse,json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball, Scalar, root_table
from r508_material_inner import J
from r518_pointwise_root_body import projected,root_only,trace_coefficients,T0

def bump(jets):
    # Ordinary conformal-time derivatives on both true quintic root elements.
    sizes=np.array([2.85e-12,3.54e-11,3.07e-9,.000141,1.939,10081.])*(1+1e-14)
    def band(k,l):
        if k==0 and l:return 4.202e-12*21**(l-1)
        return sizes[k]*21**l
    return [tuple(v+J(*[Ball(0.,band(k+d,l)*(1+1e-14)/(2 if d==2 else 1)) for d in range(3)]) for k,v in enumerate(row)) for l,row in enumerate(jets)]

def measure(data,side,N):
    Z=Scalar(data/'meta.json',data/'jets.bin');row=json.loads((data/'roots.json').read_text())[side]
    cs=root_table(N);root=Ball.endpoints(*row['root']);trace=trace_coefficients(Z,root)
    ep=1-2*side;cap=root_only(row,side)
    tube=np.nextafter(np.pi/N+7.53*4*T0+1e-14,np.inf);start=np.nextafter(np.pi/N+1e-14,np.inf)
    result=np.zeros(5)
    for j in range(0,N,128):
        ids=np.arange(j,min(j+128,N))
        G,b,m=projected(row,trace,Z,side,ids,N,cs,tube,(0.,T0),perturb=bump)
        G0,_,_,f1,df1=projected(cap,trace,Z,side,ids,N,cs,start,(0.,0.),details=True)
        mmax=np.max(m.mag()); bmax=np.max(b.mag());ex=mmax*T0*(1+1e-13)
        if bmax>=4 or ex>.5:raise ArithmeticError('initial characteristic tube')
        err=(np.max((G-G0).mag())+ex/(1-ex)*np.max(G.mag()))*np.sqrt(T0)
        result=np.maximum(result,[err,mmax,bmax,np.max(f1.mag()),np.max(df1.mag())])
    return dict(side=side,initialVsOldCenter=float(result[0]*(1+1e-12)+1e-12),
                initialMass=float(result[1]*(1+1e-12)),initialSpeed=float(result[2]*(1+1e-12)),
                oldAbsF1=float(result[3]*(1+1e-12)),oldThetaF1=float(result[4]*(1+1e-12)))
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('directory',type=Path);a.add_argument('--angles',type=int,default=8192);q=a.parse_args()
    print(json.dumps([measure(q.directory,s,q.angles) for s in (0,1)],indent=2))
