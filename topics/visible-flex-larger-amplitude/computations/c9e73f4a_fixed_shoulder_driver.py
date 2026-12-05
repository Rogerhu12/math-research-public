"""Continue the saved nonzero H without changing the rotational metric, the rolled cap, or the true waist."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from c9e73f4a_true_volterra import Body,Scalar,develop_world
from c9e73f4a_volterra_free import Free
from c9e73f4a_fixed_shoulder import Nested,fourth_order,fit_fixed,Directional,global_area
def emit(**data):print(json.dumps(data,allow_nan=False),flush=True)
def array_hash(a):return hashlib.sha256(np.asarray(a,dtype='<f8').tobytes()).hexdigest()
def main():
    p=argparse.ArgumentParser();[p.add_argument(k,type=Path) for k in ('source','shape','field','state','parent','output')]
    p.add_argument('--waist',required=True,choices=['original','ellipse']);p.add_argument('--steps',type=int,default=5);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
    with np.load(a.parent,allow_pickle=False) as f:archive={k:f[k] for k in f}
    x=archive['metric_and_cap'].copy()
    if len(x)!=14 or archive['source_field'].shape!=(3,165,57):raise ValueError('wrong parent field schema')
    b=Body(a.source,a.shape,a.field,a.state,ellipse=a.waist=='ellipse')
    f=Free(Scalar(b,165,96,56,8,19),9,5);f.bind(x);b.fixed_free_knots=f.R.t
    if not np.allclose(b.radial(archive['radial_grid']),archive['radius'],atol=2e-13,rtol=0.):raise ValueError('archived radial function moved')
    test=np.linspace(0,b.S,4097);captest=np.linspace(-b.rho,b.rho,4097)
    def fingerprint():return [array_hash(b.radial(test,k)) for k in range(3)]+[array_hash(b.cap.turn(captest)[i]) for i in (0,1)]+[array_hash(b.w.base(1025)[0])]
    fixed=fingerprint()
    Directional.shoot=fourth_order
    for stage,(split,ns,tail,active,train,source) in enumerate([(0,217,68,9,87,301),(1,285,84,12,103,369)]):
        m=Nested(b,archive,19,split,ns,tail,active,gauss=11)
        z=np.zeros(m.length)
        baseline=develop_world(m,z,source,source+30,3);flags=m.audit(z,max(769,9*tail))[0]
        emit(stage='transfer',level=stage,frozen= fixed,transfer_error=m.transfer_error,moment_projection_H_change=m.projected_H_change,source_rings=len(m.s),unknowns=m.length,area_balance=global_area(m,z),**flags,**baseline)
        z,steps=fit_fixed(m,z,train,a.steps,seed=20261205+stage)
        for label,angles,sub in [('first',source+30,3),('second',2*source+9,5)]:
            read=develop_world(m,z,source,angles,sub,mesh_path=a.output/f'level{stage}-world.npz' if label=='second' else None)
            emit(stage='physical_audit',level=stage,density=label,iterations=steps,**read)
        audit=m.audit(z,max(769,9*tail))[0];emit(stage='fixed_state',level=stage,metric_and_cap_sha=array_hash(x),area_balance=global_area(m,z),**audit)
        if fixed!=fingerprint() or not np.array_equal(x,archive['metric_and_cap']):raise RuntimeError('fixed boundary or common metric moved')
        archive=dict(source_field=m.fields(z),H=z,metric_and_cap=x,radial_grid=m.s,H_knots=m.H_knots,frequency=m.ks,radius=m.r,radial_second=m.rpp,steps=np.array(steps))
        np.savez_compressed(a.output/f'level{stage}-field.npz',**archive)
if __name__=='__main__':main()
