"""Two new nonzero phases for the shifted-material Cauchy branch.

Save both actual independently developed hard rims. Do not reevaluate any of
the five original strong phases or their expensive full surface diagnostics.
"""
import json
from pathlib import Path
import numpy as np
import belt

def main():
    out=Path('out')
    out.mkdir(exist_ok=True)
    belt.D=.18
    belt.WIDTH=.30
    report=[]
    for index,t in ((5,.025),(6,.10)):
        low=None
        for n,steps in ((1024,180),(2048,360)):
            s,theta,y,ds=belt.prepare(t,n)
            dv=belt.WIDTH/steps
            for j in range(steps):
                v=j*dv
                a=belt.rhs(v,y,ds)
                b=belt.rhs(v+dv/2,y+dv*a/2,ds)
                c=belt.rhs(v+dv/2,y+dv*b/2,ds)
                d=belt.rhs(v+dv,y+dv*c,ds)
                y+=dv*(a+2*b+2*c+d)/6
            jets,N,k,err=belt.output(belt.WIDTH,y,ds)
            if not np.all(np.isfinite(jets)):
                raise ArithmeticError((t,n))
            name=f'd180-phase{index}-negative-belt'
            np.savez_compressed(out/(name+('' if n==2048 else '-1024')+'.npz'),
                s=s,v=np.array([belt.WIDTH]),phase=t,jets=jets[None],N=N[None],
                state=y,curvatures=k,theta=theta,negative_curvature_root=belt.D)
            line=dict(phase=t,n=n,steps=steps,frame_and_derivative_checks=err)
            if low is not None:
                line['six_jet_difference']=np.max(np.linalg.norm(jets[::2]-low,axis=-1),axis=0).tolist()
            else:
                low=jets.copy()
            report.append(line)
            print('NEAR_INITIAL_SHIFTED_HARD_RIM',json.dumps(line),flush=True)
            (out/'summary.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':
    main()
