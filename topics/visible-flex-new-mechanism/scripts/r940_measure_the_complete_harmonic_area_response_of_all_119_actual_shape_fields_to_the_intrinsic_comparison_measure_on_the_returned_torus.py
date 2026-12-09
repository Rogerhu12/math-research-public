"""Evaluate all forty harmonic moments, including newly relevant modes, after deforming either neighboring physical control station."""
from pathlib import Path
import numpy as np
from complete_density_world import Data,split
from common_invariant_physical_response import moment_differential
from canonical_joint_normal import material,B,report
from coupled_physical_world import CoupledPhysicalWorld
from sparse_cartesian_world import SiteRows,invariant_tensor_loads
from return_jets import PeriodAreaReturn,invariants


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    data=Data(p);m=data.mo
    model=CoupledPhysicalWorld(p,'verified_endpoint_compensation')
    shape=data.shape;nm=data.nm;nd=data.nd
    work=material((67,73),0.);q=material((77,89),0.)
    values=[];err=0.;active_replay=0;ts=m['times'];origin=m['derivative'];mask=m['computed']
    for i,t in enumerate(ts):
        workjet=model.jets(float(t),work);jet=model.jets(float(t),q)
        op=PeriodAreaReturn(workjet,np.zeros_like(workjet),B,1.,(67,73))
        _,o=invariants(workjet,(67,73));_,harm=invariants(jet,(77,89))
        eq=SiteRows(work,workjet,shape,op,B,1.).sum_rows(invariant_tensor_loads(o))
        fix=np.linalg.solve(eq[:,nm:],eq[:,:nm])
        station=SiteRows(q,jet,shape,op,B,1.)
        # Each knot acts on the entire adjacent interval; this bank intentionally stores pre-interpolation derivatives.
        j=int(m['knots_index'][i]);ph=np.exp(2j*np.pi*(m['k']@m['shift'][i]))/m['scale']
        block=np.zeros((len(m['k']),2,nd),complex)
        for side in (0,1):
            for d,row in enumerate(data.world[:,j+side,:nm]):
                full=np.r_[row,-fix@row];delta=station.eval_coeff(full)
                derivative=moment_differential(harm,(77,89),delta)*ph
                block[:,side,d]=derivative
                if mask[i].any():
                    known=origin[i,mask[i]]@row
                    err=max(err,float(np.max(abs(derivative[mask[i]]-known))))
                    active_replay+=int(mask[i].sum())
        if err>1e-7:raise ArithmeticError(('old compatible moment row or chart mismatch',i,err))
        values.append(block)
        if (i+1)%10==0 or i+1==len(ts):
            np.savez_compressed(out/'complete-forty-mode-geometric-response-at-every-actual-torus-control-time.npz',
                times=ts[:i+1],modes=m['k'],node_time=data.t,knots=m['knots_index'][:i+1],weights=m['knots_weights'][:i+1],
                directions=data.world,derivative=np.asarray(values),phase=m['shift'][:i+1],scale=m['scale'])
            print('measured complete physical torus harmonic area first variation',i+1,len(ts),err,flush=True)
    info=dict(times=len(ts),modes=len(m['k']),physical_nodes=len(data.t),physical_spatial_fields_per_node=nd,
        effective_endpoint_world_fields_per_interval=2*nd,total_complex_measurements=int(np.prod(np.shape(values))),
        maximum_discrepancy_from_existing_sparse_selected_rows=err,previous_complex_entries_checked=active_replay)
    report(out,'all-measured-physical-area-moments-of-the-complete-local-control-space.json',info)
    print('complete actual spatial moment covariance',info,flush=True)

if __name__=='__main__':main()
