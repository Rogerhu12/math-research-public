"""Give directed lower diameter witnesses on the current shared-interface initial spindle itself."""
import json,sys,time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r939_resolve_the_true_physical_focal_pencil_at_the_tightest_remaining_height_and_normal_angle_addresses_of_the_initial_spindle as focus
phys,p,I=focus.phys,focus.p,focus.I
one=I(1)


def radius(X):
    return sum((X[:,k].sq() for k in range(3)),I(0)).sqrt()


def radial_position(X,op):
    R=radius(X);a=I(op['radial_identity']);w=I(op['radial_width']);s=I(op['outer_slope'])
    if np.all(R.h<=a.l):return X
    t=(R-a)/w;t=I(np.clip(t.l,0,1),np.clip(t.h,0,1))
    d=(R-a-w)/w;positive=I(np.maximum(0,d.l),np.maximum(0,d.h))
    scale=one-(one-s)*w*(t.sq().sq()*(I(5)/2-3*t+t.sq())+positive)/R
    return X*scale[:,None]


def point(z0,axis,mer,fr,terms,weights,tensor,op,budget,width,rad_min):
    tr={k:(I(np.array([float((-1)**k if axis else 1)])),I(np.zeros(1))) for k in (0,1,2,4,6,8,10,12)}
    M=[v.span(z0,z0) for v in mer];W=[v.span(z0,z0) for v in weights]
    H=p.full(M,fr,terms,tr,W,p.angular_corrections(tr));z=p.bound(z0)
    state=phys.transform.start_state(z,H,*tr[1]);X=state[0];rr=H[0].sq()+H[3].sq()
    gauge=((one-I(op['width']))/(one+I(op['width']))).sq()*(I(op['budget']).sq()-z.sq())-rr
    if np.min(gauge.l)<=0:
        state=phys.transform.horizontal(state,I(op['budget']),I(op['width']));X=state[0]
    if tensor.lo<=z0<=tensor.hi:
        if np.any((X[:,0].sq()+X[:,1].sq()).sqrt().l<=rad_min):raise ArithmeticError('The physical position meets an unresolved angular cutoff')
        C=tensor.read(X,z0,z0)[0];t=(budget-radius(X))/width;t=I(np.clip(t.l,0,1),np.clip(t.h,0,1))
        weight=t.sq()*t*(10+t*(-15+6*t));weight=I(np.maximum(0,weight.l),np.minimum(1,weight.h))
        X=X+weight[:,None]*C
    return radial_position(X,op)


def main(cfg,src,out):
    beg=time.perf_counter();ctx.prec=128;op=cfg['support_belt']
    artifact=json.loads((src/'cartesian-old-summary.json').read_text())
    if artifact.get('nonzero_local_fields')!=186 or artifact.get('patch_box_applications')!=0:raise ValueError('Cannot inherit localized-field identity in the certified height range')
    meta=json.loads((src/op['metadata']).read_text());lo,hi=p.q(meta['domain_lo']),p.q(meta['domain_hi'])
    doc=json.loads((src/'rational-shared-hermite-spindle-input.json').read_text())
    mer=[p.Table.hermite(m) for m in doc['meridians']]
    fr=[focus.FocusFrozen(doc[f'angular_{j}'][0]) for j in (0,1)]
    with np.load(src/op['metadata'].replace('.json','.npz')) as a:terms=p.profiles(a,meta);weights=p.controls(a,lo,hi)
    with np.load(src/'bounded-reference-endpoint-0.npz') as a:
        knots=a['knots'];n=int(a['angular']);control=np.zeros((len(knots)-6,n,3));control[3:-3]=a['coeff'].reshape(-1,n,3)
        tensor=phys.Tensor(knots,control,32);budget=I(float(a['initial_radius']));width=I(float(a['initial_cut_width']));rad_min=float(a['radial'][1])
    low,high=Q(3,5),Q(207,200)
    if not (lo<low<high<hi):raise ArithmeticError('Invalid inherited donor subdomain')
    # Use the stored scalar meridian solely to select trial heights. For each selected height
    # the positions of the two different actual physical points are independently enclosed below.
    candidates=[]
    ribs=sorted(set([low,high]+[x for x in mer[0].knots if low<x<high]))
    for left,right in zip(ribs,ribs[1:]):
        for t in range(1,9):
            z=left+(right-left)*Q(2*t-1,16);rank=z*z+mer[0].value(z)**2;candidates.append((rank,z))
    selected=sorted(candidates,reverse=True)[:9]
    table=[]
    for score,z in selected:
        positive=point(z,False,mer,fr,terms,weights,tensor,op,budget,width,rad_min)
        opposite=point(z,True,mer,fr,terms,weights,tensor,op,budget,width,rad_min)*I(np.array([1.,1.,-1.]))
        dist=radius(positive-opposite)
        table.append(dict(z=str(z),positive=[positive.l[0].tolist(),positive.h[0].tolist()],
                            reflected_opposite=[opposite.l[0].tolist(),opposite.h[0].tolist()],distance=[float(dist.l[0]),float(dist.h[0])]))
    highest=max(table,key=lambda row:row['distance'][0])
    report=dict(seconds=time.perf_counter()-beg,rows=table,diameter_lower=highest['distance'][0],witness=highest)
    (out/'two-certified-physical-points-and-the-initial-diameter-lower.json').write_text(json.dumps(report))
    print('REGISTERED_CURRENT_INITIAL_DIAMETER_LOWER',json.dumps(report),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
