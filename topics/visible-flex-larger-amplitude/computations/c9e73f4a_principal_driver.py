"""Continue a frozen genuine whole-shoulder parent with checked physical principal values and its literal streamed C2 world."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from c9e73f4a_fixed_shoulder import Nested,Directional,fourth_order,global_area
from c9e73f4a_frozen_port import fixed_world
from c9e73f4a_variational_shoulder import solve
from c9e73f4a_ring_audit import audit_world
def emit(**kwargs):print(json.dumps(kwargs,allow_nan=False),flush=True)
def main():
    p=argparse.ArgumentParser()
    for k in ('source','shape','mixed','parent','output'):p.add_argument(k,type=Path)
    p.add_argument('--waist',choices=('original','ellipse'),default='original')
    a=p.parse_args();out=a.output;out.mkdir(parents=True,exist_ok=True)
    with np.load(a.parent,allow_pickle=False) as f:archive={k:f[k] for k in f}
    if archive['source_field'].shape!=(3,334,85) or len(archive['metric_and_cap'])!=14:raise ValueError('wrong fixed whole-world parent')
    b,identity=fixed_world(a.source,a.shape,a.mixed,archive,a.waist=='ellipse',out/'fixed-reference.npz')
    emit(stage='reference',identity=identity,archive=hashlib.sha256(a.parent.read_bytes()).hexdigest())
    Directional.shoot=fourth_order
    for level,(split,ns,tail,active,nq,ncol,nsource) in enumerate([(0,285,84,12,120,170,369),(1,361,96,14,144,200,417)]):
        m=Nested(b,archive,19,split,ns,tail,active,gauss=11);z=np.zeros(m.length)
        def field(z):return dict(source_field=m.fields(z),H=z,metric_and_cap=archive['metric_and_cap'],radial_grid=m.s,H_knots=m.H_knots,frequency=m.ks,radius=m.r,radial_second=m.rpp)
        def save(z,it,history):
            path=out/f'level{level}-latest.npz';tmp=path.with_suffix('.part.npz')
            np.savez_compressed(tmp,**field(z),accepted_step=it+1);tmp.replace(path)
            emit(stage='accepted',level=level,iteration=it+1,guard=history[-1])
        initial=audit_world(m,z,nsource,nsource+30,3)
        emit(stage='prolonged',level=level,unknowns=m.length,radial_stations=len(m.s),spectral_tail=tail,transfer_error=m.transfer_error,endpoint_H_change=m.projected_H_change,**initial)
        z,log=solve(m,z,5,nq,ncol,save,seed=22026+level);st=field(z)
        np.savez_compressed(out/f'level{level}-field.npz',**st)
        for name,nt,ss in [('first',nsource+30,3),('second',2*nsource+9,5)]:
            a0=audit_world(m,z,nsource,nt,ss,mesh=out/f'level{level}-world.npz' if name=='second' else None)
            emit(stage='physical',level=level,density=name,frozen_reference=identity,**a0)
        emit(stage='state',level=level,iterations=log,area=global_area(m,z),**m.audit(z,max(769,9*tail))[0])
        archive=st
if __name__=='__main__':main()
