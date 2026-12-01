"""Whole-image circumradii with a closed integer normal chain and outward physical positions."""
from itertools import combinations
from collections import Counter
from fractions import Fraction
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import ConvexHull,QhullError
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,up,down,total


def outer_vertices(normals,upper,proposal):
    N=np.asarray(normals,dtype=np.int64)
    if N.ndim!=2 or N.shape[1]!=3 or len(N)<4 or np.max(abs(N))>32768:
        raise ValueError('integer outer normal array outside exact int64 triple-product range')
    faces=np.asarray(proposal,dtype=np.int64).copy()
    if not len(faces) or faces.ndim!=2 or faces.shape[1]!=3 or faces.min()<0 or faces.max()>=len(N):
        raise ValueError('invalid proposed spherical triangles')
    a,b,c=(N[faces[:,k]] for k in range(3))
    det=(a*np.cross(b,c)).sum(axis=1)
    if np.any(det==0):raise ValueError('degenerate spherical triangle')
    flip=det<0
    faces[flip]=faces[flip][:,[0,2,1]]
    chains=Counter((int(i),int(j)) for face in faces for i,j in zip(face,np.roll(face,-1),strict=True))
    if any(count!=chains[j,i] for (i,j),count in chains.items()):
        raise ValueError('oriented boundary of the proposed normal chain is nonzero')
    a,b,c=(N[faces[:,k]] for k in range(3))
    products=[np.cross(b,c),np.cross(c,a),np.cross(a,b)]
    det=(a*products[0]).sum(axis=1)
    if np.any(det<=0):raise ArithmeticError('orientation check failed')
    H=Box(np.asarray(upper,dtype=float))
    V=sum(H[faces[:,k],None]*products[k] for k in range(3))/det[:,None]
    return faces,V


def center_fit(points):
    """Numerical minimax center proposal; the final upper radius is evaluated outward."""
    X=np.asarray(points,dtype=float);z=X.mean(axis=0)
    for j in range(1,65):
        i=int(np.argmax(((X-z)**2).sum(axis=1)));z+=(X[i]-z)/(j+2.)
    r2=np.max(((X-z)**2).sum(axis=1))
    def fun(x):return x[3]-((X-x[:3])**2).sum(axis=1)
    def jac(x):return np.column_stack((2*(X-x[:3]),np.ones(len(X))))
    opt=minimize(lambda x:x[3],np.r_[z,r2],jac=lambda x:np.array([0.,0.,0.,1.]),
        method='SLSQP',constraints=[dict(type='ineq',fun=fun,jac=jac)],
        options=dict(maxiter=42,ftol=2.e-12))
    if opt.success and np.all(np.isfinite(opt.x)):z=opt.x[:3]
    return z


def bounded_image(normals,upper,anchor):
    N=np.asarray(normals,dtype=np.int64);h=np.asarray(upper,dtype=float)
    if h.shape!=(len(N),) or not np.all(np.isfinite(h)):raise ValueError('finite complete supports required')
    scales=h-N@np.asarray(anchor,dtype=float)
    trials=[]
    if np.min(scales)>0:trials.append(N/scales[:,None])
    trials.append(N/np.linalg.norm(N,axis=1)[:,None])
    best=None;fail=[]
    for cloud in trials:
        try:
            faces,V=outer_vertices(N,h,ConvexHull(cloud).simplices)
        except (ValueError,QhullError,ArithmeticError) as exc:
            fail.append(str(exc));continue
        z=center_fit(.5*(V.lo+V.hi))
        rad2=total((V-z).sq(),axis=1)
        radius=float(up(np.sqrt(rad2.hi.max())))
        if best is None or radius<best[0]:best=(radius,z,faces,V)
    if best is None:raise ValueError('no complete oriented normal chain: '+str(fail))
    radius,z,faces,V=best
    return V,dict(upper_radius=str(Fraction(radius)),center=z.tolist(),faces=faces.tolist(),
                  vertices=len(faces),failed_proposals=fail)


def min_sphere_support(points,labels):
    mean=.5*(points.lo+points.hi);z=center_fit(mean);r=np.linalg.norm(mean-z,axis=1)
    base=np.argsort(-r)[:8].tolist()
    # Clustered maxima may all come from one patch. Include support near
    # independent radial directions and the farthest pair explicitly.
    for a in np.eye(3):
        base.extend((int(np.argmax(mean@a)),int(np.argmin(mean@a))))
    i=int(np.argmax(r));j=int(np.argmax(np.linalg.norm(mean-mean[i],axis=1)))
    k=int(np.argmax(np.linalg.norm(mean-mean[j],axis=1)));base.extend((i,j,k))
    base=list(dict.fromkeys(base))
    candidate=None
    for count in (2,3,4):
        for ids in combinations(base,count):
            X=mean[list(ids)];D=X[1:]-X[0];A=D@D.T
            try:w=np.linalg.solve(A,np.diag(A)/2)
            except np.linalg.LinAlgError:continue
            w=np.r_[1-w.sum(),w]
            if np.any(w<0) or not np.all(np.isfinite(w)):continue
            value=sum(w[v]*w[b]*np.sum((X[v]-X[b])**2) for v,b in combinations(range(count),2))
            if candidate is None or value>candidate[0]:candidate=(value,ids,w)
    if candidate is None:raise ValueError('no source variance witness')
    _,ids,w=candidate;den=1<<28
    weights=np.rint(w*den).astype(np.int64);imax=int(np.argmax(weights));weights[imax]+=den-int(weights.sum())
    if np.min(weights)<0 or weights.sum()!=den:raise ArithmeticError('source weight quantization')
    V=Box(0.)
    for i,j in combinations(range(len(ids)),2):
        wi=Box(int(weights[i]))/den;wj=Box(int(weights[j]))/den
        V+=wi*wj*total((points[ids[i]]-points[ids[j]]).sq(),axis=-1)
    radius=max(0.,float(down(np.sqrt(max(0.,float(V.lo))))))
    return dict(lower_radius=str(Fraction(radius)),labels=[labels[k] for k in ids],
                integer_weights=weights.tolist(),den=den,variance_lower=str(Fraction(float(V.lo))))


def support_budget(V,N,Q,source_anchor,source_diameter,initial_outer=None):
    """Absolute supports after the actual endpoint update f A+(g-f) B+translation+spatial basis.
    V encloses the previous terminal image in its convex hull; material and disk slots have absolute value <=1.
    """
    n=np.asarray(N,dtype=np.int64);q=Box(np.asarray(Q,dtype=float))
    if Q.ndim!=2 or Q.shape[0]<10 or Q.shape[1]!=3:raise ValueError('unexpected moving-end field')
    def projection(C):
        return sum(C[None,:,j]*n[:,j,None] for j in range(3))
    v=projection(q[3:6])+n;a=projection(q[:3]-q[3:6])
    support=[]
    for i in range(0,len(n),40):
        b=v[i:i+40]
        dot=total(b[:,None,:]*V[None,:,:],axis=2)
        support.extend(dot.hi.max(axis=1))
    length=up(np.sqrt(total(a.sq(),axis=1).hi))
    diameter=float(up(float(Fraction(source_diameter))))
    start=total(a*source_anchor[None,:],axis=1)+Box(length)*diameter
    if initial_outer is not None:
        sphere=[]
        for i in range(0,len(n),40):
            p=total(a[i:i+40,None,:]*initial_outer[None,:,:],axis=2)
            sphere.extend(p.hi.max(axis=1))
        start=Box(np.minimum(start.hi,np.asarray(sphere)))
    translation=projection(q[6:7])[:,0]
    residual=total(projection(q[7:]).abs(),axis=1)
    return (Box(support)+start+translation+residual).hi
