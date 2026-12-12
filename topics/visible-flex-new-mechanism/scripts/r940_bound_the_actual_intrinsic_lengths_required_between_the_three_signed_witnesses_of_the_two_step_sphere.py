"""Price all three genuine mark pairs and certify only the chosen physical shortcut paths."""
from pathlib import Path
from itertools import combinations
from math import pi
import json,sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
from flint import arb,ctx
import r940_certify_the_marked_endpoints_and_actual_normal_tube_after_two_global_normal_circulation_steps as ends
import r940_construct_an_arclength_registered_material_circle_through_all_actual_marks_of_the_certified_two_step_sphere as old

tube,parent,dy=ends.tube,ends.parent,ends.dy


def length(v):return sum(a*a for a in v).sqrt()
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def diff(x,y):return [a-b for a,b in zip(x,y)]
def lower(x):return float(x.lower())-3e-12
def upper(x):return float(x.upper())+3e-12
def unit(v):return [a/length(v) for a in v]


def cover_graph(X,R):
    pairs=cKDTree(X).query_pairs(float(R)*1.9,output_type='ndarray')
    edge=np.linalg.norm(X[pairs[:,0]]-X[pairs[:,1]],axis=1)
    weights=2*float(R)*np.arcsin(edge/(2*float(R)))
    n=len(X);return coo_matrix((np.r_[weights,weights],(np.r_[pairs[:,0],pairs[:,1]],np.r_[pairs[:,1],pairs[:,0]])),shape=(n,n)).tocsr()


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=192
    def get(pattern):return np.load(next(root.rglob(pattern)))
    original=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    updated=get('actual-physical-sphere-after-material-loop-circulation-and-initial-tensor-steps.npz')
    frozen=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    original_integrals=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    ep=json.loads((root/'original-six-step-geometry'/'directed-two-ends-and-the-positive-polynomial-material-map.json').read_text())
    P=updated['physical'];axes=original['axes']
    assert np.array_equal(frozen['physical'],updated['original']) and np.array_equal(frozen['axes'],axes)
    assert np.array_equal(P[0],frozen['physical'][0]) and np.any(P[1:]!=frozen['physical'][1:])
    assert len(P)==5 and len(updated['directions'])==2
    S=tube.mass.build_samples(axes,np.vstack((P,original_integrals['coeff'][[0]])))
    F=np.moveaxis(S[:,:,:len(P)],2,0);(a0,m0),_,_=tube.initial.price.true_moments(S[:,:,-1])
    ref=m0*m0-4*arb.pi()*a0;off=dy(float(bal['offset']))+dy(float(frozen['offset']))
    ends=[]
    for i in (0,1):
        (a,m),_,_=tube.initial.price.true_moments(F[i])
        scale=(ref/(m*m-4*arb.pi()*a)).sqrt();d=off+(m0-scale*m)/(4*arb.pi());ends.append((scale,d))
    previous=json.loads(next(root.rglob('changed-normal-world-signed-endpoints.json')).read_text())
    assert all(previous['passes']) and previous['diameter_upper'][0] < 7.09976557
    D0=dy(float(previous['diameter_upper'][0]))
    # Identical stored material field, including its literal rounded terminal polynomial.
    cc=frozen['field'][1];bank=parent.angular.polynomials(int(np.sqrt(len(cc)))-1);coef=[[dy(v) for v in row] for row in cc]
    rays=[parent.initial.e.unit([dy(y) for y in x]) for x in frozen['marked']];ax=[[dy(v) for v in x] for x in axes]
    c0,c1=[[dy(y) for y in z] for z in P[:2]]
    sparse=get('sparse-directed-two-step-marked-physical-witnesses.npz')
    inds=sparse['indices'];assert len(inds)==3
    rr=[[rays[j] for j in inds],[parent.angular.mapped(rays[j],coef,bank) for j in inds]]
    R=arb(cfg['radius'])
    assert R<dy(float(previous['radius_lower']))
    model=old.Actual(root,dict(cfg,order=72))
    grid=old.lat.loop.joint.sphere(cfg['level'])[0]
    results=[];paths=[]
    for st,nodes in enumerate(rr):
        c=(c0,c1)[st];s,d=ends[st]
        points=[parent.angular.exact_position(v,c,ax,s,d) for v in nodes]
        normals=[parent.angular.exact_position(v,c,ax,arb(0),arb(1)) for v in nodes]
        assert all(abs(dot(n,n)-1)<arb('0.00001') for n in normals)
        obj,ray,j=model.model.site(float(st),grid);cc,sec=model.get(float(st))
        from types import SimpleNamespace
        XX,_,_,_,_=old.lat.prior.base.surface(SimpleNamespace(B=(obj.B@cc)[:,:,None]),ray,sec)
        guess=np.array([[float(a.mid()) for a in row] for row in points])
        graph=cover_graph(np.vstack([guess,XX]),R)
        ds,pre=dijkstra(graph,directed=False,indices=np.arange(3),return_predecessors=True)
        pol=parent.angular.polynomials(int(np.sqrt(len(frozen['field'][st])))-1)
        co=[[dy(y) for y in row] for row in frozen['field'][st]]
        def at(j):
            if j<3:return points[j]
            n=parent.initial.e.unit([dy(float(x)) for x in grid[j-3]])
            if st:n=parent.angular.mapped(n,co,pol)
            return parent.angular.exact_position(n,c,ax,s,d)
        row=[]
        for i,j in combinations(range(3),2):
            chain=[j]
            while chain[-1]!=i:
                v=int(pre[i,chain[-1]]);assert v>=0
                chain.append(v)
            centres=[at(z) for z in chain]; el=[length(diff(x,y)) for x,y in zip(centres[:-1],centres[1:])]
            assert all(q<2*R for q in el)
            along=sum(2*R*(q/(2*R)).asin() for q in el)
            v=diff(points[j],points[i]);chord=length(v)
            directions=[unit(v)]
            F=old.lat.loop.joint.sphere(2)[0]
            directions.extend(unit([dy(float(x)) for x in e]) for e in F)
            tan=chord.lower()
            for e in directions:
                support=dot(v,e)
                if support<=0:continue
                angles=[]
                for n in [normals[i],normals[j]]:
                    coss=abs(dot(n,e))
                    if not coss<1:break
                    angles.append(coss.asin())
                if len(angles)==2 and support>R*sum(angles):
                    test=support +R*sum(a-a.sin() for a in angles)
                    if test.lower()>tan:tan=test.lower()
            universal=upper(2*R*(chord/(2*R)).asin()) if chord<2*R else None
            row.append(dict(pair=[int(inds[i]),int(inds[j])],chord=[lower(chord),upper(chord)],
                intrinsic_upper_from_any_completion=universal,intrinsic_upper_on_this_shape=upper(along),
                intrinsic_lower_with_endpoint_normals=lower(tan),count_edges=len(el),largest_edge=max(upper(x) for x in el)))
            paths.append(dict(time=st,pair=[i,j],vertices=chain))
        print('TRUE SPARSE MARKED MATERIAL ROUTES',st,row,flush=True);results.append(row)
    for j in range(3):
        lo=max(q[j]['intrinsic_lower_with_endpoint_normals'] for q in results)
        hi=min(q[j]['intrinsic_upper_on_this_shape'] for q in results)
        print('REMAINING TRUE INTRINSIC LENGTH WINDOW',results[0][j]['pair'],lo,hi,flush=True)
    (out/'intrinsic-price-of-the-three-certified-material-edge-lengths-and-two-endpoint-normals.json').write_text(json.dumps(dict(ends=results,paths=paths)))
    np.savez_compressed(out/'actual-three-complete-initial-and-terminal-triangle-material-shortcuts.npz',grid=grid,marks=inds)


if __name__=='__main__':main()
