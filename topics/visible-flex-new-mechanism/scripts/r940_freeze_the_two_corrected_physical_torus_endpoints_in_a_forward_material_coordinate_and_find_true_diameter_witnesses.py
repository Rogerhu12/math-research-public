"""Export the two actual corrected endpoints in a forward raw material coordinate, independent of harmonic inverse iteration."""
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull,distance
import geometry as E
from coupled_physical_world import CoupledPhysicalWorld
from canonical_joint_normal import B,material,report
from affine_prior import D
from normal_density import NK


def mob(X,b):
    q=np.sum(X*X,axis=1,keepdims=True)
    return (X-q*b)/(1.-2*X@b[:,None]+q*(b@b))


def spline(x,c):
    return E.Basis(x,*c.shape[:2],0).jets(c)[:,0]


def forward(x,rec):
    q=x+spline(x,rec['chart'])+rec['shift']
    y=(mob(spline(x,rec['c']),rec['b'])+spline(x,rec['normal_field']))@rec['linear']
    y+=spline(q,rec['outer'])
    un=mob(y,-B)@rec['post_linear'].T
    return np.exp(rec['return_coeff'][5])*mob(un,B),q


def record_endpoint(family,t,sites,export):
    phase=family.model.world.get(t);c,sc,res=family.frame(t)
    R=np.eye(3)+np.einsum('i,ijk->jk',sc[:5],D)
    rec=dict(c=phase.c.reshape(81,89,3),chart=phase.chart.reshape(*phase.sh,2),shift=phase.shift,
             b=phase.b,normal_field=(phase.h[:,None]*phase.n).reshape(*NK,3),linear=phase.matrix,
             outer=c.reshape(41,47,3),post_linear=R,return_coeff=sc,ret_basis=D,ret_b=B,
             unmultiplied_normal=phase.n,normal_weights=phase.h)
    X,q=forward(sites,rec);Y=family.jets(t,q[::31])[:,0]
    discrepancy=float(np.max(abs(X[::31]-Y)))
    if discrepancy>3e-8:raise ArithmeticError(('wrong forward physical torus endpoint',discrepancy))
    hull=ConvexHull(X);v=hull.vertices
    best=0.;ends=None
    for i in range(0,len(v),64):
        r=v[i:i+64];d=distance.cdist(X[r],X[v]);a,b=np.unravel_index(np.argmax(d),d.shape)
        if d[a,b]>best:best=d[a,b];ends=[r[a],v[b]]
    rec['witness_raw_points']=sites[ends];rec['witness_normal_coordinates']=q[ends]
    rec['witness_physical_points']=X[ends]
    np.savez_compressed(export,**rec)
    def dnorm(c):return np.array([c.shape[i]*np.linalg.norm(c-np.roll(c,1,axis=i),axis=2).max() for i in (0,1)])
    def matnorm(M):return min(float(np.sqrt(np.linalg.norm(M,1)*np.linalg.norm(M,np.inf))),float(np.linalg.norm(M,2))*(1+1e-12))
    def mob_cost(radius,du,b):
        sep=1-np.linalg.norm(b)*radius
        if sep<=0:raise ArithmeticError(('coarse radial map support',radius,sep))
        return radius/sep,du/sep**2
    z=rec['c'];r=np.linalg.norm(z,axis=2).max();der=dnorm(z)
    r,der=mob_cost(r,der,rec['b']);z=rec['normal_field'];lin=matnorm(rec['linear'])
    r=(r+np.linalg.norm(z,axis=2).max())*lin;der=(der+dnorm(z))*lin
    z=rec['outer'];g=rec['chart'];chart=np.eye(2)
    for k in range(2):chart[:,k]+=dnorm(g[:,:,k:k+1])
    r+=np.linalg.norm(z,axis=2).max();der+=chart@dnorm(z)
    r,der=mob_cost(r,der,-B);lin=matnorm(R);r,der=mob_cost(r*lin,der*lin,B)
    der*=np.exp(sc[5])
    return dict(time=t,sampled_diameter=best,raw_endpoint_witness=sites[ends],forward_reproduction=discrepancy,
                work_nonlinear_return=res,forward_coordinate_lipschitz_estimate=der,post_return_coeff=sc,
                source_grid=list(rec['c'].shape),forward_periodic_chart_grid=list(g.shape))


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    f=CoupledPhysicalWorld(p,'verified_endpoint_compensation');sites=material((113,127),.1875)
    rows=[record_endpoint(f,t,sites,out/f'forward-coordinates-and-all-composed-physical-endpoint-fields-{i}.npz') for i,t in enumerate((0.,1.))]
    report(out,'exact-forward-formulas-and-sampled-endpoint-diameters-of-the-physical-torus.json',rows)
    print('entire actual endpoint fields in a forward chart; derivative bounds and witnessed diameters',rows,flush=True)


if __name__=='__main__':main()
