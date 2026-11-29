"""Directional differences for the original narrow-window additive-delta Newton operator."""
import os
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[name]='1'
from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
import sys
import time

import numpy as np
from resume_f9f458c8_newton import make_model


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def compare(a,b):
    diff=abs(a-b)
    index=np.unravel_index(np.argmax(diff),diff.shape)
    norm=float(max(np.max(abs(a)),np.max(abs(b))))
    return dict(analytic_inf=float(np.max(abs(a))),finite_diff_inf=float(np.max(abs(b))),
        difference_inf=float(diff[index]),relative_inf=float(diff[index])/norm if norm else 0.,
        peak_index=list(map(int,index)),analytic_at_peak=float(a[index]),finite_at_peak=float(b[index]))


def main():
    parser=ArgumentParser(description=__doc__)
    for name in ('state','previous','inputs','outdir'):
        parser.add_argument(name,type=Path)
    args=parser.parse_args()
    args.outdir.mkdir(parents=True,exist_ok=True)
    with np.load(args.state,allow_pickle=False) as ar:
        x,y,p,sc=[ar[k].copy() for k in ('x','y','p','pscale')]
    with np.load(args.previous,allow_pickle=False) as ar:
        if not np.array_equal(x,ar['x']) or not np.array_equal(sc,ar['pscale']):
            raise ValueError('Previous field does not share this grid and scaling')
        dy=y-ar['y'];dp=p-ar['p']
    opt=json.loads(args.inputs.read_bytes())['options']
    cf=Path(opt[opt.index('--core-config')+1])
    settings=json.loads(cf.read_bytes())
    if settings['halfwidth']!=.36 or settings['homotopy']!=.4 or len(p)!=48:
        raise ValueError('This experiment binds the current narrow-window .40/M48 operator')
    old=Path(opt[opt.index('--core-module')+1]).resolve().parents[1]
    sys.path.insert(0,str(old/'resume_20261128/design'))
    import analytic_delta_jac_adapter
    model=make_model(opt)
    stats=analytic_delta_jac_adapter.install(type(model))
    if not np.array_equal(sc,model.pscale):raise ValueError('Control scales changed')
    ns=np.array([0,178,244,456,735,1357,len(x)-1])
    # Distinct blocks cover the inlet, early flow, taper and terminal/bridge.
    t=x[ns];yy=y[:,ns]
    model.initial(p)
    print('building 7 original analytic node blocks',flush=True)
    J=[];P=[]
    for i in range(len(ns)):
        j,b=model.fun_jac(t[i:i+1],yy[:,i:i+1],p)
        J.append(j[:,:,0]);P.append(b[:,:,0])
    J=np.array(J);P=np.array(P)
    model.initial(p)
    M0,M1,Mp=model.bc_jac(y[:,0],y[:,-1],p)
    print('original derivative blocks returned',flush=True)
    z=np.zeros_like(p);zz=np.zeros_like(y)
    directions=[]
    v=z.copy();v[0]=1
    directions.append(('p0_physical_delta',v,zz,[4e-5,1e-5,2.5e-6,6.25e-7]))
    for index in (1,23,47):
        v=z.copy();v[index]=1/((9*(index+1)**2-1)*sc[index-1])
        directions.append((f'support_mode_{3*(index+1)}',v,zz,[.001,.00025,.0000625,.000015625]))
    directions.append(('actual_step4_minus_step3_state_only',z,dy,[2.,.5,.125,.03125]))
    directions.append(('actual_step4_minus_step3_full',dp,dy,[2.,.5,.125,.03125]))
    def evaluate(v,uy,h):
        pp=p+h*v; model.initial(pp)
        out=[model.fun(t[i:i+1],(yy+h*uy[:,ns])[:,i:i+1],pp)[:,0] for i in range(len(ns))]
        return np.stack(out,axis=1),model.bc(y[:,0]+h*uy[:,0],y[:,-1]+h*uy[:,-1],pp)
    report=dict(state_sha256=digest(args.state),previous_sha256=digest(args.previous),
       inputs_sha256=digest(args.inputs),config_sha256=digest(cf),settings=settings,
       chart_nodes=ns.tolist(),normalized_t=t.tolist(),physical_s=model.chart(t,p[0])[0].tolist(),
       adapter_sha256=digest(Path(analytic_delta_jac_adapter.__file__)),original_delta_adapter=stats,
       state_difference_inf=float(np.max(abs(dy))),scaled_control_difference_inf=float(np.max(abs(dp))),
       p0_difference=float(dp[0]),support_h_units='one in amplitude of its base radius Fourier mode',
       M=len(p),angular=int(opt[opt.index('--angular')+1]),directions=[])
    for name,v,uy,steps in directions:
        active=uy[:,ns].T
        exact=(np.einsum('rij,rj->ri',J,active)+np.einsum('rij,j->ri',P,v)).T
        exact_bc=M0@uy[:,0]+M1@uy[:,-1]+Mp@v
        rows=[]
        for h in steps:
            plus,bp=evaluate(v,uy,h);minus,bm=evaluate(v,uy,-h)
            f=(plus-minus)/(2*h);bc=(bp-bm)/(2*h)
            rows.append(dict(h=h,rhs=compare(exact,f),bc_inlet=compare(exact_bc[:len(y)],bc[:len(y)]),
                    bc_terminal=compare(exact_bc[len(y):],bc[len(y):]),
                    rhs_per_node=[compare(exact[:,i],f[:,i]) for i in range(len(ns))]))
        report['directions'].append(dict(name=name,steps=rows))
        (args.outdir/'probes.json').write_text(json.dumps(report,indent=2)+'\n')
        print(name,[(i['h'],i['rhs']['relative_inf'],i['bc_inlet']['relative_inf'],i['bc_terminal']['relative_inf']) for i in rows],flush=True)
    report['complete']=True
    (args.outdir/'probes.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
