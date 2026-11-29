"""Small correction of the actual 48 weighted terminal equations at fixed parameters."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from resume_f9f458c8_newton import make_model

def main():
    parser=ArgumentParser(description=__doc__)
    for key in ('inputs','state','out'):parser.add_argument(key,type=Path)
    args=parser.parse_args()
    opt=json.loads(args.inputs.read_text())['options']
    model=make_model(opt)
    with np.load(args.state) as raw:
        y,p=raw['y'],raw['p']
        ya,yb0=y[:,0],y[:,-1]
    model.initial(p)
    yb=yb0.copy(); rows=[]
    for k in range(6):
        weighted=model.bc(ya,yb,p)[len(ya):]
        idx=int(np.argmax(np.abs(weighted)));bn=float(abs(weighted[idx]))
        row=dict(k=k,weighted_peak=idx,weighted_inf=bn,physical_inf=float(abs(weighted*model.bcweights).max()),total_dy_inf=float(abs(yb-yb0).max()))
        if bn<=1e-12 or k==5: rows.append(row);print(row,flush=True);break
        _,B,_=model.bc_jac(ya,yb,p)
        A=B[len(ya):]
        corr,_,rank,s=np.linalg.lstsq(A,-weighted,rcond=None)
        row.update(rank=int(rank),s_top=float(s[0]),s_last=float(s[-1]),step_inf=float(abs(corr).max()),step_component=int(np.argmax(abs(corr))),step_l2=float(np.linalg.norm(corr)),
                linear_error=float(abs(A@corr+weighted).max()))
        rows.append(row);print(row,flush=True)
        yb+=corr
    out=dict(state_sha256=sha256(args.state.read_bytes()).hexdigest(),input_sha256=sha256(args.inputs.read_bytes()).hexdigest(),unchanged_parameter=True,rows=rows)
    args.out.write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':main()
