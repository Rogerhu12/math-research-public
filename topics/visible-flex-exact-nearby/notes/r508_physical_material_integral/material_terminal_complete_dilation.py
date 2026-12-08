"""Complete physical scalar bounds and four-dimensional border prices."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from material_terminal_moments import Bank
from material_terminal_envelope_inertia import sweep
from material_terminal_load_budget import field_local,radial_file,prepare

def assemble(B,local,data,which):
    mu_cap=8e-6
    # The slack in the finite material H1 energy is explicit and can absorb
    # a subsequent directed evaluation of the arithmetic error.
    margin=3e-10
    aux,weak,res=prepare(B,local,data)
    extra_eta=1.2e-6
    extra_energy=1.e-7
    aux=(aux+margin+extra_energy)*(1+1e-10)
    weak[0]+=extra_eta**2/extra_energy
    width=np.max(data[:,1]-data[:,0])*(1+1e-12)
    J=(1+(1+1062**2)*(width/11)**2)**.5*(1+1e-12)
    res[0]=(np.sqrt(res[0])+extra_eta*J)**2*(1+1e-11)
    weak[0]+=(8e-6)**2/mu_cap
    gamma=.125
    correction=data[:,2:].reshape(-1,7,3)*(1+gamma)*(1+1e-10)
    nodes=np.r_[data[:,0],data[-1,1]]
    cap=np.array([9e-5,1.7e-5+mu_cap])
    result=sweep(B,lambda l,r:local(l,r)[:4],which,(nodes,aux,correction),cap)
    budget=(2*weak+(1+1/gamma)*res/.0998)*(1+1e-9)
    result.update(extraEtaH1=extra_eta,extraEnergyPerField=extra_energy,model='R580 all material rows with eliminated radial harmonics',
                  allowanceDiagonal=(np.r_[budget,0.,0.]+margin).tolist(),
                  directBorderSquared=weak.tolist(),zeroRadialBorderSquared=res.tolist(),
                  fieldMargin=margin,capTraceRadii=[9e-5,1.7e-5],northScaledEtaUpper=8e-6,
                  omitted='directed spectral factorization and final four-coordinate inertia')
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('clock','head','local','radial','out'):p.add_argument('--'+k,required=True,type=Path)
    for k in ('bank','low-border','high-border'):p.add_argument('--'+k,type=Path,action='append',required=True)
    p.add_argument('--which',required=True,type=int,choices=(-1,1));a=p.parse_args()
    if hashlib.sha256(a.clock.read_bytes()).hexdigest()!='f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d':raise ValueError('different clock')
    B=Bank(a.bank,a.clock,a.head,None,a.low_border,a.high_border)
    out=assemble(B,field_local(a.local),radial_file(a.radial),a.which)
    a.out.write_text(json.dumps(out)+'\n');print(json.dumps(out),flush=True)
