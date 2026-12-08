"""Complete positive diagonal radial majorants after a genuine change of field."""
import argparse
import json
from pathlib import Path
import numpy as np
from material_terminal_complete_dilation import read_midpoints
from material_terminal_load_budget import radial_file
from material_terminal_matched_radial_transfer import checked_table

def construct(o):
    rd=radial_file(o.radial)
    old=checked_table(o.old,"eb2144198e18b67149e8bc52e410aaf0a75a6e78c39e7145d53ba30f1aeb7fa0")
    new=checked_table(o.new,"e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848")
    H=read_midpoints(o.midpoint,rd).reshape(-1,7,3)
    if not np.all(np.isfinite(H)) or np.min(H)<0:raise ValueError("invalid positive original majorant")
    # Absolute Gram row sums for 1,P1,(Pk-Pk-2)/(2k-1) in L2(-1,1)/2.
    T=np.zeros((7,7));T[0,0]=T[1,1]=1.
    for k in range(2,7):
        T[k,k]=1/(2*k-1);T[k,k-2]=-T[k,k]
    mv=np.sum(abs((T/(2*np.arange(7)+1))@T.T),axis=1)*(1+1e-12)
    md=np.r_[0.,4./np.arange(1,12,2)]*(1+1e-12)
    freq2=(3*np.arange(355))**2
    out=np.empty_like(H);scales=[];gaps=[];budgets=[]
    for i,(l,r,*_) in enumerate(rd):
        h=r-l;L=h*(1+1e-12)/11;corr=1062*L
        e=(old(l,r)[:4]+new(l,r)[:4])*(1+1e-10)+1e-145
        d,m,g,v=e
        shift=(d+2*corr*m+corr*corr*g+L*L*v)*(1+1e-12)+1e-140
        c=.09990270;gap=c-shift-1e-12
        if gap<=.0998:raise ArithmeticError("failed true zero-end transfer")
        # L_New <= (1+b)R L_Old + (1+1/b)L_Delta
        # L_Delta <= B_delta^* B_delta / .0998 in the derivative dual.
        delta=np.zeros((7,3))
        delta[:,0]=3/.0998*((d+corr*m)**2*md/h+(L*v)**2*h*mv)
        delta[:,1]=3/.0998*(m+corr*g)**2*h*mv
        delta=delta*(1+1e-10)+1e-137
        # The chosen balancing number is just an exact binary64 positive input.
        # Norms below select this number and do not enter the certified price.
        mass=(md/h+h*mv)[:,None]+h*mv[:,None]*freq2
        prev=H[i,:,0,None]+(H[i,:,1,None]+H[i,:,2,None]*freq2)*freq2
        dr=(delta[:,0,None]+delta[:,1,None]*freq2)/mass
        b=float(np.clip(np.sqrt(np.max(dr)/max(1e-100,np.max(prev/mass))),1e-5,.20))
        beta=(1+b)*c/gap
        out[i]=(beta*H[i]+(1+1/b)*delta)*(1+1e-10)+1e-135
        scales.append(b);gaps.append(gap);budgets.append(float(np.max(dr)))
    result=np.column_stack((rd[:,:2],out.reshape(-1,21))).astype("<f8")
    o.output.write_bytes(b"MIDN0001"+result.tobytes())
    import hashlib
    receipt=dict(cells=len(out),minimumTrueZeroCoercivity=min(gaps),maximumChangeEnergy=max(budgets),
                 selectionRange=[min(scales),max(scales)],sha256=hashlib.sha256(o.output.read_bytes()).hexdigest())
    print(json.dumps(receipt),flush=True)
    o.output.with_suffix(".json").write_text(json.dumps(receipt)+"\n")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("old","new","radial","output"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--midpoint",type=Path,action="append",required=True)
    construct(p.parse_args())
