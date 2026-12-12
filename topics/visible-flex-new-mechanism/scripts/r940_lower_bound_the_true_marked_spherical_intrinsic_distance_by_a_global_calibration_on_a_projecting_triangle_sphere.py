"""Price a complete surface lower distance by a piecewise-linear potential on a nearest-point atlas."""
import json
import sys
from pathlib import Path

import clarabel
import numpy as np
from scipy.sparse import coo_matrix,csc_matrix
from scipy.spatial import ConvexHull
from flint import arb,ctx

import r940_enclose_both_changed_spherical_triangles_their_true_initial_diameter_and_a_normal_tube_between_the_physical_endpoints as cert

fit=cert.fit
tube=cert.tube
dy=cert.dy
dot=cert.dot
plus=cert.plus
length=cert.length
cross=cert.cross
unit=cert.unit


def lower(a):
    return np.nextafter(float(a.lower()),-np.inf)


def upper(a):
    return np.nextafter(float(a.upper()),np.inf)


def enclose_geometry(raw,base,steps):
    n=unit(cert.vdy(raw))
    v,grad=cert.certified.parent.initial.e.sphere_field(n,base['axes'],base['field'])
    N=unit(plus(cert.scaled(n,v),grad));s,q=base['normalization']
    x=plus(cert.scaled(n,s/v),N,q)
    for field,s,q in steps:
        x,N=field.apply(x,N)
        x=cert.scaled(plus(x,N,q),s)
    return x,N


def faces_at(raw):
    tri=ConvexHull(raw).simplices.copy()
    a,b,c=raw[tri].transpose(1,0,2)
    flip=np.einsum('ij,ij->i',np.cross(b-a,c-a),a)<0
    tri[flip]=tri[flip][:,[0,2,1]]
    return tri


def verify_oriented_sphere(tri,rays):
    from collections import defaultdict
    edges=defaultdict(list);neighbors=defaultdict(set);links=defaultdict(dict)
    for i,(a,b,c) in enumerate(tri):
        for v,w in ((a,b),(b,c),(c,a)):
            edges[tuple(sorted((int(v),int(w))))].append((i,1 if v<w else -1))
        for v,w,z in ((a,b,c),(b,c,a),(c,a,b)):
            if w in links[v]:raise ArithmeticError('repeated directed link')
            links[v][w]=z
        if not dot(cross(rays[a],rays[b]),rays[c])>0:raise ArithmeticError('source face orientation')
    for e,records in edges.items():
        if len(records)!=2 or records[0][1]+records[1][1]!=0:raise ArithmeticError('nonclosed oriented triangulation')
        f,g=records[0][0],records[1][0];neighbors[f].add(g);neighbors[g].add(f)
    for link in links.values():
        first=next(iter(link));v=first;ring=set()
        while v in link and v not in ring:ring.add(v);v=link[v]
        if v!=first or len(ring)!=len(link):raise ArithmeticError('nonmanifold vertex link')
    seen=set();stack=[0]
    while stack:
        j=stack.pop()
        if j not in seen:seen.add(j);stack.extend(neighbors[j]-seen)
    if len(seen)!=len(tri) or len(rays)-len(edges)+len(tri)!=2:raise ArithmeticError('combinatorial sphere failure')
    for test in [[37,23,41],[53,-17,29],[-19,31,71]]:
        degree=0;ok=True
        for a,b,c in tri:
            vals=[dot(cross(rays[i],rays[j]),test) for i,j in [(a,b),(b,c),(c,a)]]
            if any(v<0 for v in vals):continue
            if all(v>0 for v in vals):degree+=1
            else:ok=False;break
        if ok and degree==1:return
    raise ArithmeticError('directed source ray winding unresolved')


def face_bound(x,n,ray,r):
    a=plus(x[1],x[0],-1);b=plus(x[2],x[0],-1)
    edge2=max(dot(z,z).upper() for z in [a,b,plus(a,b,-1)])
    if not edge2<r*r:raise ArithmeticError('face requires geometric subdivision')
    var=edge2/3
    delta=var/(r+(r*r-var).sqrt())
    edge=var.sqrt()
    F=cross(a,b);area=length(F);normal=cert.scaled(F,1/area)
    cos0=min(dot(normal,N).lower() for N in n)
    if not cos0>0:raise ArithmeticError('physical face orientation is not positive')
    k=(edge+delta)/r
    err=(2*(1-min(cos0,arb(1)))).abs_upper().sqrt()+k
    co=1-err*err/2
    if not co>0:raise ArithmeticError('undirected projection')
    g=(dot(a,a),dot(a,b),dot(b,b))
    # The original unit-direction mesh has degree one. Chartwise straight homotopy
    # to the physical vertices, then to their nearest projection, must miss the origin.
    direction=unit([sum(v[j] for v in ray) for j in range(3)])
    margin=min(dot(direction,v).lower() for v in x)-delta
    if not margin>0 or not all(dot(direction,v)>0 for v in ray):raise ArithmeticError('origin winding test')
    return co/(1+delta/r),g,delta,margin


def best_potential(x,tri,bounds,cfg,anchor=0,terminal=1):
    A=x[tri[:,1]]-x[tri[:,0]];B=x[tri[:,2]]-x[tri[:,0]]
    G=np.stack([np.sum(A*A,axis=1),np.sum(A*B,axis=1),np.sum(A*B,axis=1),np.sum(B*B,axis=1)],axis=-1).reshape(-1,2,2)
    w=np.linalg.inv(np.linalg.cholesky(G))
    # Use h[0]=0.  Every 3-row SOC block stores (slope allowance, grad_1, grad_2).
    vals=np.concatenate([-w.sum(axis=2)[:,:,None],w],axis=2)
    f=len(tri)
    ii=np.broadcast_to((3*np.arange(f)[:,None,None]+np.arange(1,3)[None,:,None]),vals.shape)
    jj=np.broadcast_to(tri[:,None,:],vals.shape);keep=jj!=anchor
    mat=coo_matrix((-vals[keep],(ii[keep],jj[keep]-(jj[keep]>anchor))),shape=(3*f,len(x)-1)).tocsc()
    q=np.zeros(len(x)-1);q[terminal-int(terminal>anchor)]=-1
    cone=clarabel.SecondOrderConeT(3)
    rhs=np.zeros(3*f);rhs[::3]=bounds*.99998
    settings=clarabel.DefaultSettings();settings.verbose=False
    settings.max_iter=cfg['soc_iterations'];settings.tol_feas=2e-7;settings.tol_gap_rel=1e-7
    answer=clarabel.DefaultSolver(csc_matrix((len(q),len(q))),q,mat,rhs,[cone]*f,settings).solve()
    if answer.x is None:raise ArithmeticError('no finite potential')
    h=np.insert(np.asarray(answer.x),anchor,0.)
    return h,str(answer.status)


def potential_audit(h,tri,bounds,grams,anchor=0,terminal=1):
    # Every potential value is fixed as an exact dyadic. A single final positive
    # scaling handles any numerical conic-solver defect, even early termination.
    U=1<<32;z=np.rint(h*U).astype(np.int64)
    max_ratio=arb(1)
    for ids,b,g in zip(tri,bounds,grams):
        a,c,e=g
        h1=arb(int(z[ids[1]]-z[ids[0]]))/U
        h2=arb(int(z[ids[2]]-z[ids[0]]))/U
        numerator=e*h1*h1-2*c*h1*h2+a*h2*h2
        ratio=(numerator/(a*e-c*c)).upper()/b**2
        max_ratio=max_ratio.union(ratio).upper()
    scale=1/max_ratio.sqrt()
    return scale*(arb(int(z[terminal]-z[anchor]))/U),z,str(scale)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=144
    get=lambda f:np.load(next(root.rglob(f)))
    model=fit.bank.old.Actual(root,cfg)
    axes=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')['axes']
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    frozen=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    first=get('physical-shortcut-and-chord-correction.npz')
    last=get('physical-corrections-of-both-ends-and-recomputed-initial-diameter.npz')
    new=get('two-physically-scaled-endpoints-and-all-six-relaxed-intrinsic-paths.npz')
    P=model.P;S=tube.mass.build_samples(axes,np.vstack((P,old['coeff'][[0]])))
    (a0,m0),_,_=tube.initial.price.true_moments(S[:,:,-1]);ref=m0*m0-4*arb.pi()*a0
    of=dy(float(bal['offset']))+dy(float(frozen['offset']));ax=[cert.vdy(y) for y in axes]
    cut=int(last['split']);c=last['coeff'];spl=[slice(None,cut),slice(cut,None)]
    stages=[];bases=[];tagr=[]
    for i,k in [(0,0),(1,-1)]:
        (A,M),_,_=tube.initial.price.true_moments(S[:,:,i])
        sc=(ref/(M*M-4*arb.pi()*A)).sqrt();qs=of+(m0-sc*M)/(4*arb.pi())
        b=dict(axes=ax,field=cert.vdy(P[i]),normalization=(sc,qs));bases.append(b)
        # The second run recorded BOTH normalizations at each end, including the
        # parent recalculation at the independent quadrature used to select this object.
        row=new['profiles'][k]
        one=cert.Gaussian(first['centers'],i*first['coeff'],float(first['width']))
        two=cert.Gaussian(last['centers'][spl[i]],new['scales'][i]*c[spl[i]],float(last['width']))
        stages.append([(one,dy(row[5]),dy(row[6])),(two,dy(row[3]),dy(row[4]))])
        _,v,_=model.model.site(float(i),last['marks'].reshape(2,3,3)[i])
        tagr.append(v)
    # Two explicit true initial points guarantee the chosen lower reach gauge.
    pool=fit.bank.old.lat.loop.joint.sphere(cfg['search_level'])[0]
    z=fit.prior_points(model,first,0.,pool,[1.,0.]);Q=fit.mover.WorldFields(z[0],last['centers'][spl[0]],float(last['width']))
    y,_,N,_=Q.raw(new['scales'][0]*c[spl[0]],z[1]);row=new['profiles'][0]
    a,b=fit.farthest(row[3]*(y+row[4]*N));_,v,_=model.model.site(0.,pool[[a,b]])
    Dmin=length(plus(enclose_geometry(v[0],bases[0],stages[0])[0],enclose_geometry(v[1],bases[0],stages[0])[0],-1))
    r=arb(cfg['reach_lower'])
    if not Dmin>10*r:raise ArithmeticError(('uncertified reach gauge',str(Dmin),str(r)))
    # Select new endpoint labels by these exact positive normalizations of binary vectors.
    pp=new['path_1_0'];_,v,_=model.model.site(1.,pp)
    v[0]=tagr[1][0];v[-1]=tagr[1][1]
    points=[enclose_geometry(row,bases[1],stages[1])[0] for row in v]
    upper_d=arb(0)
    for a,b in zip(points[:-1],points[1:]):
        h=length(plus(a,b,-1))/(2*r)
        if not h<1:raise ArithmeticError('long terminal edge')
        upper_d+=2*r*h.asin()
    print('DIRECTED TERMINAL UPPER AND INITIAL DIAMETER LOWER',str(upper_d),str(Dmin),flush=True)
    reports=[]
    for level in cfg['levels']:
        grid=fit.bank.old.lat.loop.joint.sphere(level)[0];marks=tagr[0][:2]
        keep=np.min(np.linalg.norm(grid[:,None,:]-marks[None,:,:],axis=2),axis=1)>1e-6
        # Remove neighbors exceptionally close to the selected mark to avoid sliver faces.
        keep&=np.min(np.linalg.norm(grid[:,None,:]-marks[None,:,:],axis=2),axis=1)>cfg['relative_spacing']*2**(-level)
        raw=np.vstack([marks,grid[keep]]);raw/=np.linalg.norm(raw,axis=1)[:,None]
        raw[:2]=marks # prescribed binary ray arguments must be identical to the initial label data
        tri=faces_at(raw/np.linalg.norm(raw,axis=1)[:,None])
        print('CERTIFYING COMPLETE TRIANGLE MESH',level,len(tri),len(raw),flush=True)
        actual=[enclose_geometry(row,bases[0],stages[0]) for row in raw]
        xyz=[z[0] for z in actual];N=[z[1] for z in actual]
        rays=[unit(cert.vdy(row)) for row in raw];xx=np.asarray([[float(v.mid()) for v in z] for z in xyz])
        verify_oriented_sphere(tri,rays)
        values=[];metric=[];delta=0.;winding=1e10;ok=True
        for ids in tri:
            try:
                v,g,thick,margin=face_bound([xyz[j] for j in ids],[N[j] for j in ids],[rays[j] for j in ids],r)
            except ArithmeticError as exc:
                print('CERTIFIED MESH NEEDS REFINEMENT',level,ids.tolist(),str(exc),flush=True);ok=False;break
            values.append(v.lower());metric.append(g);delta=max(delta,upper(thick));winding=min(winding,lower(margin))
        if not ok:continue
        h,status=best_potential(xx,tri,np.asarray([lower(q) for q in values]),cfg)
        lo,hh,hscale=potential_audit(h,tri,values,metric)
        ratio=lo/upper_d;epsilon=(ratio**2-1)/(ratio**2+1)
        rec=dict(level=level,faces=len(tri),min_local_inverse= min(lower(v) for v in values),
                 mesh_to_surface=delta,winding_support=winding,initial_lower=str(lo),terminal_upper=str(upper_d),
                 common_metric_floor=str(epsilon),terminal_excluded_one_ppm=bool(lo>upper_d*((arb(1)+arb('1e-6'))/(arb(1)-arb('1e-6'))).sqrt()),
                 solver_status=status,dyadic_scale=hscale)
        print('DIRECTED COMPLETE PHYSICAL LOWER DISTANCE CALIBRATION',json.dumps(rec),flush=True)
        reports.append(rec)
        np.savez_compressed(out/('physical-distance-calibration-level-'+str(level)+'.npz'),raw=raw,faces=tri,heights=hh,scaled=hscale)
        (out/'complete-spherical-distance-calibrations.json').write_text(json.dumps(reports,indent=2)+'\n')
        if rec['terminal_excluded_one_ppm']:break
    if not reports:raise ArithmeticError('no covered mesh')
if __name__=='__main__':main()
