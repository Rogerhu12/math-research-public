"""Check all three independent physical period/area variables by symmetric differences on true world two-jets, reusing a single return object in shuffled order."""
from pathlib import Path
import numpy as np
from joint_curved_target import JointTrial
from canonical_joint_normal import at_coeff,B,report
from return_jets import PeriodAreaReturn,Retract,invariants,variation


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    model=JointTrial(p);d=model.field;rows=[];I=np.eye(3)
    probes=np.array([0,7,161,499,1363,5011,6585],dtype=int)
    from geometry import Basis
    basis=Basis(model.held[probes],*model.shape,2)
    for t in (0.,.347,.731,1.):
        h=.125;b=at_coeff(t,d['times'],d['xyz'])
        W=model.parent.jets(t,model.work);X=model.parent.jets(t,model.held[probes])
        Y=W+h*model.work_basis.jets(b);Z=X+h*basis.jets(b)
        op=PeriodAreaReturn(W,np.zeros_like(W),B,1.,(67,73))
        target=op.target.copy()+h*d['shared_period_area_increment']
        op.target=target.copy();c,rr,_=op.return_to_target(Y,B,1.)
        U=Retract(Y,B,1.);V=Retract(Z,B,1.);Q,dQ=U.apply(c,op.R)
        actual,ref=invariants(Q,(67,73));J=np.column_stack([variation(ref,u,(67,73)) for u in dQ])
        right=op.R@np.linalg.inv(J);F,DF=V.apply(c,right)
        for col in (2,0,1,2):
            for e in (1.e-5,2.e-6):
                ww=[];gg=[];rc=[]
                for sgn in (1.,-1.):
                    op.target=target+sgn*e*I[col];cc,res,_=op.return_to_target(Y,B,1.)
                    ww.append(V.apply(cc));gg.append(invariants(U.apply(cc),(67,73))[0]);rc.append(cc)
                grad=(ww[0]-ww[1])/(2*e);Di=(gg[0]-gg[1])/(2*e);dc=(rc[0]-rc[1])/(2*e)
                rows.append(dict(t=t,variable=col,h=e,return_base=float(max(abs(actual-target))),
                    invariant_jac_error=float(max(abs(Di-I[col]))),coefficient_jac_error=float(max(abs(dc-right[:,col]))),
                    world_jac_error=float(np.max(abs(grad-DF[col]))),world_scale=float(np.max(abs(DF[col]))),
                    true_work_smin=float(np.linalg.svd(J,compute_uv=False)[-1])))
        op.target=target.copy();again,_,_=op.return_to_target(Y,B,1.)
        if max(abs(again-c))>2.e-13:raise ArithmeticError('cached physical invariant target')
    ratios=[v['world_jac_error']/max(v['world_scale'],1.) for v in rows]
    emax=max(v['invariant_jac_error'] for v in rows)
    if max(ratios)>2.e-5 or emax>8.e-6:raise ArithmeticError(('physical return derivative',max(ratios),emax,rows))
    obj=dict(components=['H00','H01','log A'],checks=len(rows),all_six_jets_relative_error=max(ratios),invariant_jacobian_error=emax,
             minimum_work_derivative_singular_value=min(v['true_work_smin'] for v in rows),rows=rows)
    report(out,'three-independent-released-period-and-area-variables-in-the-actual-torus-return.json',obj)
    print('all three real harmonic-period and area return derivatives',max(ratios),emax,obj['minimum_work_derivative_singular_value'],flush=True)


if __name__=='__main__':main()
