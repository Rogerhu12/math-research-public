"""Convert approximate inverse coordinates into signed physical witnesses using a global inverse-chart estimate."""
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
from numba import njit
import r940_certify_the_positive_common_parallel_of_the_changed_full_tensor_sphere_at_all_material_and_physical_times as tube
parent=tube.parent;initial=tube.initial;angular=tube.angular;mass=tube.mass;dy=tube.dy


def unit(v):
    scale=sum(x*x for x in v).sqrt()
    return [x/scale for x in v]


def dot(a,b):return sum(x*y for x,y in zip(a,b))


def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def evaluated(n,c,a,q,bank):
    y=angular.mapped(n,c,bank);aa=dot(a,a);z=dot(a,y);den=1+2*z+aa
    y=[((1-aa)*v+2*(1+z)*b)/den for v,b in zip(y,a)]
    # The stored row action y @ R is the inverse unit-quaternion action on column y.
    axis=[-x for x in q[:3]];first=cross(axis,y);second=cross(axis,[v+q[3]*w for v,w in zip(first,y)])
    return [v+2*d for v,d in zip(y,second)]


def harmonic_bounds(c):
    M=arb(0);D=arb(0)
    for l in range(int(len(c)**.5)):
        b=sum(x*x for row in c[l*l:(l+1)**2] for x in row).sqrt()
        M+=b*arb(2*l+1).sqrt()
        D+=b*(arb((2*l+1)*l*(l+1))/2).sqrt()
    return M,D


@njit
def physical_jet_bounds(grid,der,n):
    lo=1e10;grad=0.;tensor=0.;h=np.pi/n
    for i in range(n):
        for j in range(2*n):
            _,x,_,_=mass.cell(grid,i,j,der,h,False)
            lo=min(lo,x[0,0]);v=np.maximum(np.abs(x[:,0]),np.abs(x[:,1]))
            grad=max(grad,np.hypot(v[1],v[2]));tensor=max(tensor,max(v[3],v[5])+v[4])
    return lo-1e-7,grad+1e-7,tensor+1e-7


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    ctx.prec=192
    get=lambda name:np.load(next(root.rglob(name)))
    st=get('all-time-parametrizations-and-new-physical-mark-witnesses.npz')
    use_post=bool(cfg.get('actual_normalized_postmap'))
    if use_post:
        import r940_certify_the_material_postmap_and_test_the_actual_quartic_hersch_sphere_for_a_true_interior_focal_obstruction as added
        base=st
        st=np.load(next((root/'accepted-postmap').rglob('new-quartic-world-and-positive-postmap-on-the-joined-hersch-sphere.npz')))
        for key in ('axes','raw','boost','quaternions'):assert np.array_equal(st[key],base[key])
        assert 'layer_kinds' not in st or st['layer_kinds'].tolist()==[0]
        detpost,invpost=added.post_bounds(st['material'])
        post=added.post_row(st['material'][0])
        print('DIRECTED ALL-TIME NORMALIZED POSTMAP DETERMINANT AND INVERSE LIPSCHITZ',str(detpost),str(invpost),flush=True)
    else:invpost=arb(1)
    raw=st['raw'];boost=st['boost'];quats=st['quaternions']
    charts=json.loads(next(root.rglob('the-four-directed-time-and-space-material-intervals.json')).read_text())
    assert len(charts)==4 and all(q[-1][2]>0 for q in charts)
    P=st['physical'];axes=st['axes'];weights=st['weights'];use=np.flatnonzero(weights.max(axis=0)>0)
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    F=mass.build_samples(axes,np.vstack((P,old['coeff'][[0]])));Fa,Fb,Fm=[F[:,:,i] for i in range(3)];F0=F[:,:,-1]
    (A0,M0),_,_=initial.price.true_moments(F0);E0=M0*M0-4*arb.pi()*A0;off=dy(float(bal['offset']))
    scales=[];diams=[];volumes=[]
    for U in (Fa,Fb):
        (A,M),_,_=initial.price.true_moments(U);sc=(E0/(M*M-4*arb.pi()*A)).sqrt();d=off+(M0-sc*M)/(4*arb.pi())
        lower=min(0.,float((d/sc).lower()))-1e-7;upper=max(0.,float((d/sc).upper()))+1e-7
        rec,unresolved,_=tube.bridge.certify_region([U],lower,upper,cfg['spatial'],30000,{})
        assert not len(unresolved),('endpoint parallel transfer',rec[-1])
        size,_=initial.price.raw_diam(U,cfg['diameter_grid']);diams.append(sc*size+2*d);scales.append([sc,d]);volumes.append(parent.volume(U,sc,d,A,M))
    radius=diams[0].upper()/10+arb('1e-7')
    c0,c1=[[[dy(x) for x in row] for row in raw[j]] for j in (0,4)]
    a0,a1=[[dy(x) for x in boost[j]] for j in (0,4)];q0,q1=[unit([dy(x) for x in quats[j]]) for j in (0,4)]
    M,D=harmonic_bounds(c1);a=dot(a1,a1).sqrt()
    inverse=invpost*M*M*D*(1+a)/(1-a)/dy(charts[-1][-1][2]);assert inverse.is_finite()
    n=96;rule=mass.WorldGrid.axes(None,2*n,False,False);G=mass.grid(Fb,rule)
    low,gd,A=physical_jet_bounds(G,mass.bounds(G,n),n);assert low>0
    sc,d=scales[1];world=abs(sc)*(1/dy(low)+dy(gd)/dy(low)**2)+abs(d)*dy(A)/dy(low)
    bank=angular.polynomials(int(len(c1)**.5)-1);axis=[[dy(x) for x in v] for v in axes]
    ph0,ph1=[[dy(v) for v in row] for row in P[:2]];xx=[];yy=[];err=arb(0)
    for i in use:
        n0=unit([dy(x) for x in st['rays'][i]]);n1=unit([dy(x) for x in st['terminal'][i]])
        v=evaluated(n0,c0,a0,q0,bank);w=evaluated(n1,c1,a1,q1,bank)
        if use_post:w=added.post_value(w,post)
        chord=sum((v-w)**2 for v,w in zip(v,w)).sqrt()
        err=max(err,chord.upper())
        xx.append(angular.exact_position(n0,ph0,axis,*scales[0]))
        yy.append(angular.exact_position(n1,ph1,axis,*scales[1]))
    assert err<.01
    cost=2*(err/2).asin()*inverse*world
    values=[initial.price.signed(xx,yy,w[use],k)-cost for k,w in zip((1,-1),weights)]
    passes=[bool(x>.3*diams[0].upper()+arb('1e-14')) for x in values]
    print('DIRECTED TRUE INVERSE WITNESSES',len(use),str(err),str(inverse),str(world),str(cost),[str(x) for x in values],flush=True)
    print('DIRECTED PHYSICAL DIAMETERS VOLUMES AND COMPLETE CHARTS',[str(x) for x in diams],[str(x) for x in volumes],str(radius),passes,flush=True)
    ep=dict(diameter=[str(x) for x in diams],volumes=[str(x) for x in volumes],signed=[str(x) for x in values],radius=str(radius),chart=charts,
            inverse_error=str(err),visible_error=str(cost),world_lipschitz=str(world),inverse_lipschitz=str(inverse))
    if use_post:ep.update(post_jacobian=str(detpost),post_inverse=str(invpost))
    (out/'directed-two-ends-and-the-positive-polynomial-material-map.json').write_text(json.dumps(ep))
    np.savez_compressed(out/'frozen-full-tensor-parallel-physical-and-material-movie.npz',physical=P,axes=axes,offset=0.)
    controls=None
    if use_post:
        fields=np.moveaxis(F[:,:,:len(P)],2,0)
        assert len(P)==5
        if added.focal_witnesses(fields,P,axes,E0,M0,off,diams[0],cfg,out):return
        controls=parent.quartic_controls(*fields)
    tube.physical_cells(Fa,Fb,Fm,controls,E0,off,M0,radius,cfg,out,passes)
if __name__=='__main__':main()
