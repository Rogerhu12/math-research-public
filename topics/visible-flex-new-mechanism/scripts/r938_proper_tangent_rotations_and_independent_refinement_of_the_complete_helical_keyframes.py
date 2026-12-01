"""Full-edge proper rotations, labelled Gram supports, and independent spatial keyframes on the actual helical path."""
from fractions import Fraction as Q
from math import isqrt
from itertools import permutations
import numpy as np
from scipy.spatial.transform import Rotation
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import parameter,interval_time,bracket,pair_field
from r938_all_fraction_metric_minors_and_ordered_short_chords_of_the_moving_keyframes import physical_jets

def proper(C):
    u,values,vt=np.linalg.svd(C);sign=1. if np.linalg.det(u@vt)>=0 else -1.
    return (u*np.array((1.,1.,sign)))@vt

def det(a):
    n=len(a)
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))*
               np.prod([a[i][p[i]] for i in range(n)],dtype=object) for p in permutations(range(n)))

def inner(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def exact_u(z):return [Q.from_float(float(v)) for v in z]
def projected(v,j):return [inner(v,exact_u(j[:,i])) for i in range(3)]
def sqrt_upper(q):
    if q<0:raise ValueError('negative endpoint stretch margin')
    den=1<<70
    n=isqrt((q.numerator*den**2)//q.denominator)
    return Q(n if n*n*q.denominator==q.numerator*den**2 else n+1,den)

def quaternion_matrix(a,b):
    # q=(w,x,y,z), Fb is acted on by a proper rotation. The two sign conventions
    # for the off-diagonal spin give the same spectral support after conjugation.
    c=inner(a,b);cross=[b[(j+1)%3]*a[(j+2)%3]-b[(j+2)%3]*a[(j+1)%3] for j in range(3)]
    return [[c,*cross],*[[cross[i],*[a[i]*b[j]+a[j]*b[i]-(c if i==j else 0) for j in range(3)]] for i in range(3)]]

def strict_rotation_test(rows,low):
    K=[[Q(0)]*4 for _ in range(4)];t=Q(0);supports=[];short=[]
    for i,(label,dr,left,right,reference) in enumerate(rows):
        v=exact_u(dr);a=projected(v,left);b=projected(v,right);x=projected(v,reference)
        L=low*inner(x,x);A=inner(a,a)-L;B=inner(b,b)-L
        if A<0 or B<0:
            short.append(dict(label=label,material_direction=list(map(str,v)),node_squared_gaps=[str(A),str(B)]))
            continue
        rhs=L-sqrt_upper(A*B);matrix=quaternion_matrix(a,b)
        t+=rhs;K=[[K[i][j]+matrix[i][j] for j in range(4)] for i in range(4)]
        supports.append(dict(label=label,material_direction=list(map(str,v)),threshold_lower=str(rhs)))
    M=[[(t if i==j else 0)-K[i][j] for j in range(4)] for i in range(4)]
    minors=[det([r[:i] for r in M[:i]]) for i in range(1,5)]
    return dict(relative_lower=str(low),endpoint_shortfalls=short,equal_weight_support=supports,
        upper_test_strict_leading_minors=list(map(str,minors)),excludes_every_proper_rotation_at_binary_data=bool(supports and all(z>0 for z in minors)),
        scope='The saved raw binary tangent data and displayed material directions define these exact rational comparisons. '
        'Transfer to the smooth whole surface requires a spatial and arithmetic error bound.')

def tangent_rows(mesh,left,right):
    # The moving material tangents are in raw chart coordinates. A direction
    # chosen here becomes a literal dyadic chart vector in the final exact test.
    theta=np.arange(8)*np.pi/8
    v=np.stack((np.cos(theta),np.sin(theta)),axis=1)@mesh.W
    ref=v@mesh.f[:,1:3];a=v@left[:,1:3];b=v@right[:,1:3]
    g=np.sum(ref*ref,axis=2)
    if np.any(g<=0):raise ArithmeticError('zero reference tangent')
    return v,a,b,g

def solve_relative(mesh,left,right,record_binary=False):
    v,a,b,g=tangent_rows(mesh,left,right)
    x=np.sum(a*a,axis=2);y=np.sum(b*b,axis=2)
    lower=.999998*g
    possible=(x>=lower)&(y>=lower)
    rhs=lower-np.sqrt(np.maximum(x-lower,0)*np.maximum(y-lower,0))
    w=np.broadcast_to(1./g,g.shape).copy();original=np.eye(3);best=None
    for k in range(7):
        C=np.einsum('np,npa,npb->ab',w,b,a,optimize=True)
        rot=original if k==0 else proper(C)
        gap=(rhs-np.einsum('npa,npa->np',b@rot,a))/g
        overlap=(x+y-2*np.einsum('npa,npa->np',b@rot,a))/g
        vals=gap[possible]
        score=(float(np.quantile(vals,.99)) if len(vals) else 0.)+.20*(float(vals.max()) if len(vals) else 0.)+.15*float(overlap.mean())
        if best is None or score<best[0]:best=(score,rot.copy(),gap.copy())
        if k==0:continue
        amax=np.quantile(vals,.97) if len(vals) else np.inf
        w=(1.+8.*possible*(gap>=amax)+3.*(overlap>np.quantile(overlap,.985)))/g
    score,rot,gap=best
    indices=np.flatnonzero(possible);chosen=[]
    if len(indices):
        order=indices[np.argsort(-gap.ravel()[indices])]
        sites=set()
        for h in order:
            i,j=np.unravel_index(h,g.shape)
            if i in sites:continue
            sites.add(i);chosen.append((mesh.label(i),v[i,j],left[i,1:3],right[i,1:3],mesh.f[i,1:3]))
            if len(chosen)>=10:break
    report=dict(mean_normalized_derivative_step_squared=float(np.mean((x+y-2*np.einsum('npa,npa->np',b@rot,a))/g)),
        eligible_rows=int(possible.sum()),all_labelled_directions=int(g.size),best_weighted_score=score,
        maximum_full_edge_signed_shortfall_at_endpoint_eligible_rows=float(gap[possible].max()) if np.any(possible) else None,
        rotation=rot.tolist(),maximum_orthogonality_residual=float(np.max(abs(rot.T@rot-np.eye(3)))))
    if record_binary:
        report['retained_binary_rotation_cells']=[strict_rotation_test(chosen[:n],Q(499999,500000)) for n in (2,5,10) if chosen]
    return rot,report

def install_pose_fields(mesh):
    one=np.zeros_like(mesh.f[:,:,:1]);one[:,0]=1.
    p=np.concatenate((one,mesh.f,mesh.rotated-mesh.f),axis=2)
    mesh.b=np.concatenate((mesh.b[:,:,:-6],p,mesh.b[:,:,-6:]),axis=2)
    for table in mesh.short.tables:
        # All three reduced rows contain differentiated positions. Translation contributes exactly zero.
        z=np.zeros_like(table.start[:,:,:1])
        table.B=np.concatenate((table.B,z,table.start,table.end-table.start),axis=2)
    mesh.parent_n+=7;mesh.nvar+=7;mesh.phase=None;mesh.actual_key=None;mesh.derivative_key=None
    mesh.cache=None;mesh.frenet_key=None;mesh.registration_key=None

def new_pose(q,nodes,relative,centers,fraction):
    n=q.shape[1]-6;out=np.zeros((len(q),q.shape[1]+7,3))
    rotations=[np.eye(3)]
    for r in relative:
        h=Rotation.from_rotvec(fraction*Rotation.from_matrix(r).as_rotvec()).as_matrix()
        rotations.append(h@rotations[-1])
    for i,(x,t,r) in enumerate(zip(q,nodes,rotations,strict=True)):
        s=parameter(t);out[i,:n]=x[:n]@r
        out[i,n]=centers[0]-centers[i]@r
        out[i,n+1:n+4]=r-np.eye(3);out[i,n+4:n+7]=s*(r-np.eye(3))
    if np.any(q[0]) or np.any(out[0]):raise ValueError('the reference node moved')
    return out

def expand(q):
    return np.concatenate((q[:,:-6],np.zeros((len(q),7,3)),q[:,-6:]),axis=1)

def align(mesh,q,nodes):
    jets=[physical_jets(mesh,t,c) for t,c in zip(nodes,q,strict=True)]
    centers=[np.mean(y[:,0],axis=0) for y in jets];relative=[];records=[]
    for i in range(len(q)-1):
        r,rep=solve_relative(mesh,jets[i],jets[i+1],i%4==0)
        relative.append(r);records.append(dict(edge=i,left=float(nodes[i]),right=float(nodes[i+1]),**rep))
    return relative,centers,records

def refine_to(nodes,q,count):
    old=np.array(nodes,copy=True)
    if count<=len(old):return old,q,dict(number_before=len(old),number_after=len(old),inserted=[])
    h=np.diff([parameter(z) for z in old]);allocation=np.ones(len(h),dtype=int)
    for _ in range(count-len(old)):
        i=int(np.argmax(h/allocation));allocation[i]+=1
    result=[old[0]];fields=[q[0]];inserted=[]
    for i,n in enumerate(allocation):
        for j in range(1,n):
            s=j/n;t=interval_time(old[i],old[i+1],s)
            if not result[-1]<t<old[i+1]:raise ArithmeticError('time subdivision collapsed')
            result.append(t);fields.append(pair_field(old,q,t));inserted.append(t)
        result.append(old[i+1]);fields.append(q[i+1])
    return np.array(result),np.array(fields),dict(number_before=len(old),number_after=len(result),
        inserted=list(map(float,inserted)),affine_subintervals=allocation.tolist(),
        scope='At insertion the geometric path agrees up to numerical evaluation. Every resulting spatial node is then free except for the original physical reference.')

def spread(delta,nodes,center,sweep):
    # New fine frames remain independent. This extra search direction moves
    # several complete spatial frames together and has actual zero at the fixed wide end.
    if center<=0 or np.any(delta[0]):return delta,dict(spread=False)
    x=np.array([parameter(t) for t in nodes]);v=delta[center].copy()
    if not np.any(v):return delta,dict(spread=False)
    width=(.028,.06,.12)[sweep%3]
    z=np.clip(1.-abs(x-x[center])/width,0.,1.)
    weights=z**3*(10.+z*(-15.+6*z))
    if center!=len(nodes)-1:weights[-1]=0.
    weights[0]=0.
    out=delta.copy()
    for i,w in enumerate(weights):
        if w and not np.any(delta[i]):out[i]=w*v
    indices=np.flatnonzero(np.any(out!=0.,axis=(1,2)))
    return out,dict(spread=True,nodes=indices.tolist(),radius_in_geometric_affine_parameter=width,
        largest_actual_control_increment=float(np.linalg.norm(out,axis=2).max()))
