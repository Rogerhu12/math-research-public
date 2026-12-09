"""Return the physical torus to its released per-phase period/area target and check that exact operation before pricing the five whole families."""
from pathlib import Path
import hashlib
import json
import numpy as np
from joint_curved_target import JointTrial
from physical_matched_measure import main as evaluate
from return_jets import Retract,PeriodAreaReturn,invariants
from canonical_joint_normal import at_coeff,B,report


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    module=Path(__file__).with_name('nonlinear_world.py').read_bytes()
    pin=hashlib.sha1(b'blob '+str(len(module)).encode()+b'\0'+module).hexdigest()
    if pin!='b0df9953813deee6584375b4d8b5b7d0dba53361':raise ArithmeticError(('unbound returned-world source',pin))
    if b'op.target=period_target+h*' not in module:raise ArithmeticError('physical period increment absent')
    evaluate()
    data=np.load(out/'complete-physical-forward-parameter-frames-at-all-newly-validated-torus-times.npz')
    f=JointTrial(p);d=f.field;ts=data['times'];ds=d['shared_period_area_increment'];errs=[];linear=[]
    for i in np.unique([0,len(ts)//3,2*len(ts)//3,len(ts)-1]):
        t=float(ts[i]);W=f.parent.jets(t,f.work);g,_=invariants(W,(67,73));u=at_coeff(t,d['times'],d['xyz'])
        dw=f.work_basis.jets(u)
        for j,h in enumerate(data['steps']):
            Y=Retract(W+h*dw,B,1.).apply(data['physical_returns'][j,i])
            gg,_=invariants(Y,(67,73));errs.append(float(max(abs(gg-(g+h*ds)))))
            linear.append(float(max(abs(gg-g))))
    if max(errs)>4.e-9:raise ArithmeticError(('released physical period and area target',max(errs)))
    obj=dict(source_blob=pin,times=len(ts),inner_grid=[67,73],independent_phase_step_checks=len(errs),
             max_residual_at_release_target=max(errs),maximum_actual_invariant_increment=max(linear),
             shared_direction=ds.tolist())
    report(out,'explicit-return-of-the-physical-period-and-area-increments-at-the-true-world-steps.json',obj)
    print('explicit paired physical-period and target direction',obj,flush=True)


if __name__=='__main__':main()
