"""Evaluate the original endpoint conditions along two stored damped Newton rays."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
import sys
import numpy as np
from resume_f9f458c8_newton import make_model

def measure(v):
    idx=int(np.argmax(np.abs(v)))
    return {'inf':float(abs(v[idx])),'peak':idx,'signed':float(v[idx])}

def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('inputs',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('steps',nargs='+',type=int)
    args=parser.parse_args()
    base=args.inputs.parent/'original-prefix'
    checkpoints={e['local_Newton_iteration']:e for e in (json.loads(row) for row in (base/'accepted-newton-nodal-checkpoints.jsonl').read_text().splitlines()) if e['original_Newton_call']==1}
    model=make_model(json.loads(args.inputs.read_text())['options'])
    results=[]
    for i in args.steps:
        left,right=checkpoints[i],checkpoints[i+1];alpha=right['alpha']
        def load(row):
            path=base/row['file']
            if sha256(path.read_bytes()).hexdigest()!=row['sha256']:raise ValueError('Nodal checkpoint hash changed')
            with np.load(path) as ar:
                return ar['y'][:,[0,-1]],ar['p']
        y,p=load(left);yn,pn=load(right)
        uy=(yn-y)/alpha;up=(pn-p)/alpha
        model.initial(p)
        bc0=model.bc(y[:,0],y[:,1],p)
        M0,M1,Mp=model.bc_jac(y[:,0],y[:,1],p)
        Jv=M0@uy[:,0]+M1@uy[:,1]+Mp@up
        rows=[]
        for a in (0.,1/64,1/32,1/16,1/8,1/4,1/2,1.):
            pp=p+a*up;yy=y+a*uy
            try:
                model.initial(pp)
                bc=model.bc(yy[:,0],yy[:,1],pp)
                departure=bc-(bc0+a*Jv)
                row={'alpha':a,'inlet':measure(bc[:145]),'terminal':measure(bc[145:]),
                    'inlet_remainder':measure(departure[:145]),'terminal_remainder':measure(departure[145:])}
            except (ValueError,ArithmeticError,RuntimeError) as error:
                row={'alpha':a,'error':str(error)}
            rows.append(row)
            print('ray',i,'alpha',a,'outlet',row.get('terminal'),'nonlinear',row.get('terminal_remainder'),row.get('error',''),flush=True)
        results.append({'start_sha256':left['sha256'],'end_sha256':right['sha256'],
            'iteration':i,'accepted_alpha':alpha,'linear_equation_error':measure(bc0+Jv),'trials':rows})
        args.out.write_text(json.dumps(results,indent=2)+'\n')

if __name__=='__main__': main()
