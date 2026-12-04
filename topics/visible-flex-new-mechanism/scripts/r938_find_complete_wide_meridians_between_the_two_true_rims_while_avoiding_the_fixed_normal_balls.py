"""Construct full chord paths in the world meridian plane with true fixed-source ball costs."""
import numpy as np
from scipy.sparse import csr_matrix
from scipy.spatial import cKDTree
import r938_control_the_covariant_acceleration_of_the_wide_annulus_while_moving_both_ends_of_its_normal_ball_pairs as trust

image=trust.image


def fixed_balls(work):
    return [(sign,cKDTree(work.static+sign*work.norm/work.B)) for sign in (-1,1)]


def cross(a,b):return a[...,0]*b[...,1]-a[...,1]*b[...,0]


def turn(a,b):
    return np.arctan2(abs(cross(a,b)),np.einsum('...i,...i->...',a,b))


def radial_nodes(base,ceiling,count,spread,center,refined):
    # Each state is inside the true sphere along this ray. The original path is always included.
    y=np.linspace(-1,1,count);z=np.empty((len(base),count+2))
    for i,(r,cap,ref) in enumerate(zip(base,ceiling,center,strict=True)):
        room=cap-ref
        left=min(.94*ref,spread[i]);right=min(.996*room,spread[i])
        if refined:y1=y
        else:y1=np.sign(y)*abs(y)**1.25
        z[i,:count]=ref+np.where(y1<0,left*y1,right*y1)
        z[i,count:]=[ref,r]
    z.sort(axis=1);return z


def solve_line(x,phi,V,Y,radii,work,hard,recipe):
    # index and backpointer state represents both previous radii, so the transition
    # sees the actual spatial turning angle rather than only a difference in radius.
    B=work.B;radii=radii.copy();r0=V['radius'][0];E=V['eta'][0]
    radii[0]=r0[0];radii[-1]=r0[-1];radial=np.array([np.cos(phi),np.sin(phi),0.])
    z=E[:,None]*radii**work.s.lam
    P=np.stack((radii,z),axis=-1);Q=P[...,0,None]*radial+P[...,1,None]*np.array([0.,0.,1.])
    gap=np.stack([tree.query(Q.reshape(-1,3),k=1)[0].reshape(z.shape)-1/B for _,tree in hard])
    bcost=np.sum(np.maximum(0.,-gap*B)**2*np.array(recipe['ball_weights'])[:,None,None],axis=0)
    tangents=np.stack((Y[1]@radial,Y[1,:,2]),axis=-1)
    tangents=tangents/np.linalg.norm(tangents,axis=-1)[:,None]
    if min(np.diff(E))<=0:raise ValueError('Original orbit height reverses on a complete world meridian')
    lengths=np.linalg.norm(np.diff(P[np.arange(len(x)),np.argmin(abs(radii-r0[:,None]),axis=1)],axis=0),axis=-1)
    h=np.r_[lengths[0],(lengths[:-1]+lengths[1:])/2,lengths[-1]]
    position=h[:,None]*(bcost+recipe['position_weight']*(radii-r0[:,None])**2)
    def bending(angle,length):
        k=angle/np.maximum(length,1e-12)
        return length*(recipe['bend_weight']*(k/B)**2+recipe['excess_weight']*np.maximum(0.,k/B-1)**2)
    def edge_charge(i):
        a=Q[i][:,None,:];b=Q[i+1][None,:,:]
        chord=np.linalg.norm(b-a,axis=-1);cost=np.zeros_like(chord)
        for fraction in (.25,.5,.75):
            u=(1-fraction)*a+fraction*b
            for w,(_,tree) in zip(recipe['ball_weights'],hard,strict=True):
                dst=tree.query(u.reshape(-1,3),k=1)[0].reshape(chord.shape)
                cost+=w*np.maximum(0.,1-B*dst)**2
        return cost*chord/3
    left=P[1][None,:,:]-P[0][:,None,:];sl=np.linalg.norm(left,axis=-1)
    cur=position[0,:,None]+position[1,None,:]+bending(turn(left,tangents[0]),.5*sl)+edge_charge(0)
    refs=[]
    for i in range(1,len(x)-1):
        right=P[i+1][None,:,:]-P[i][:,None,:];sr=np.linalg.norm(right,axis=-1)
        angle=turn(left[:,:,None,:],right[None,:,:,:])
        ds=(sl[:,:,None]+sr[None,:,:])/2
        score=cur[:,:,None]+bending(angle,ds)
        # Excessive excursions increase the integrated arc length as well.
        score+=(recipe['length_weight']*sr+edge_charge(i))[None,:,:]
        idx=score.argmin(axis=0);cur=np.take_along_axis(score,idx[None],axis=0)[0]+position[i+1][None,:]
        refs.append(idx);left=right;sl=sr
    cur+=bending(turn(left,tangents[-1]),.5*sl)
    ix=np.zeros(len(x),dtype=int);ix[-2:]=np.unravel_index(np.argmin(cur),cur.shape)
    for i in range(len(x)-3,-1,-1):ix[i]=refs[i][ix[i+1],ix[i+2]]
    k=np.arange(len(x));v=P[k,ix];d=np.diff(v,axis=0);arc=np.linalg.norm(d,axis=-1)
    if arc.min()<=1e-10:raise ArithmeticError('Discrete horizontal meridian has a repeated world point')
    kappa=np.r_[2*turn(d[0],tangents[0])/arc[0],2*turn(d[:-1],d[1:])/(arc[:-1]+arc[1:]),2*turn(d[-1],tangents[-1])/arc[-1]]
    gaps=gap[:,k,ix];return radii[k,ix],dict(energy=float(cur.min()),discrete_peak=float(kappa.max()),length=float(arc.sum()),
        worst_hard_penetrations=np.maximum(0.,-gaps.min(axis=1)).tolist(),maximum_radial_change=float(np.max(abs(radii[k,ix]-r0))))


def make_seed(surface,work,z0,op,recipe):
    x=np.asarray(recipe['nodes']);u=np.unique(np.r_[np.linspace(0,np.pi/2,recipe['angles']),op['ray_angles']])
    if x[0]!=0 or x[-1]!=1 or np.any(np.diff(x)<=0):raise ValueError('Incomplete world meridian')
    Y,V=surface.parent.fields(x,u,surface.parent_z,True);r0=V['radius'][0];E=V['eta'][0]
    ceiling=np.exp(image.cyl.ceiling(E,surface.radius,surface.lam)[0])
    hard=fixed_balls(work);target=r0.copy();stats=[]
    for j,phi in enumerate(u):
        values={k:V[k][:,:,j] for k in ('radius','eta')}
        old=r0[:,j];C=ceiling[:,j];forward=Y[:,:,j];report=[]
        centers=old.copy()
        for depth,spread in enumerate(recipe['search_widths']):
            S=np.full(len(x),spread)
            nodes=radial_nodes(old,C,recipe['radius_values'],S,centers,depth>0)
            centers,measure=solve_line(x,phi,values,forward,nodes,work,hard,recipe);report.append(measure)
        target[:,j]=centers;stats.append(dict(phi=float(phi),passes=report))
    # The discrete paths are guides. This single bounded tensor-product surface
    # supplies both actual end jets, angular derivatives and all independent held metrics.
    V=surface.parent.fields(x,u,surface.parent_z,True)[1];J=surface.radial_basis(V)
    beam=np.ones((len(x),len(u)));beam[(x>=.52)&(x<=.83)]*=recipe['middle_weight']
    A=csr_matrix((beam[...,None]*J[0]).reshape(-1,surface.n));rhs=(beam*(target-r0)).ravel()
    mats=[A];b=[rhs]
    for d,w in zip(trust.restrictions(surface),recipe['smoothing'],strict=True):
        mats.append(w*d/np.sqrt(d.shape[0]));b.append(np.zeros(d.shape[0]))
    co,fit=image.bounded_fit(mats,b,np.zeros(surface.n),np.full(surface.n,surface.bound),op)
    actual=surface.fields(x,u,co,True)[1]['radius'][0]
    err=np.abs(actual-target)
    return co,dict(angles=len(u),stations=len(x),pass_count=len(recipe['search_widths']),azimuths=stats,
                  projected_radius_maximum_error=float(err.max()),projected_radius_rms=float(np.sqrt(np.mean(err**2))),fit=fit,
                  radial_nodes=x,azimuths_sampled=u,requested=target,actual=actual)


def hard_contacts(layout,c):
    Y=layout.s.fields(layout.x,layout.u,c,True)[0];P=Y[0].reshape(-1,3)
    cloud=(P[None]*layout.flips[:,None,:]).reshape(-1,3);tree=cKDTree(cloud)
    result=[];m=(len(layout.static)-2)//4
    for sign in (-1,1):
        centers=layout.static+sign*layout.norm/layout.B
        distance,index=tree.query(centers,k=1);i=int(np.argmin(distance));j=int(index[i])
        flip,ij=divmod(j,layout.n);a,b=divmod(ij,len(layout.u))
        label=dict(kind='pole',index=i-4*m) if i>=4*m else dict(kind='left' if i<2*m else 'right',
            z_reflection=1 if (i//m)%2==0 else -1,raw_angular_index=(i%m)*layout.op['hard_stride'])
        result.append(dict(sign=sign,source=i,source_rim=label,center=centers[i].tolist(),source_point=layout.static[i].tolist(),
            penetration=float(1/layout.B-distance[i]),target=[float(layout.x[a]),float(layout.u[b])],reflection=layout.flips[flip].tolist()))
    return result
