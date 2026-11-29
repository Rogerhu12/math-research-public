"""A C2 periodic tensor quintic defined by the measured full R811 ring displacements.

The tabulated nodal slopes are a linear definition of this finite object.
All six output jets and every control column differentiate that same object.
"""
import numpy as np
from scipy.sparse import csr_matrix

import r775_true_annulus_data as native
import r802_whole_ring_physical_seeds as seed
import r811_eight_marked_length_roots as roots


DER=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
HERMITE=((1.,0.,0.,-10.,15.,-6.),(0.,1.,0.,-6.,8.,-3.),(0.,0.,.5,-1.5,1.5,-.5))


def merge_labels(required,ordinary):
    """Keep every required physical boundary and remove round-off duplicates only."""
    req=np.unique(np.asarray(required,float));keep=[]
    for v in np.sort(np.unique(ordinary)):
        j=np.searchsorted(req,v);tol=32*np.finfo(float).eps*max(1.,abs(v))
        if any(abs(req[k]-v)<=tol for k in (j-1,j) if 0<=k<len(req)):continue
        if keep and v-keep[-1]<=tol:continue
        keep.append(v)
    return np.sort(np.r_[req,keep])


def meshes(build,level,ref):
    if ref not in (1,2) or level<1:raise ValueError('Invalid physical interpolation density.')
    scale=level*ref
    half=build.ring.length/2.
    e0,s0=seed.controls.actual_cuts(build,5)
    e=seed.controls.split_grid(e0,.020/scale,None)
    s=seed.controls.split_grid(s0,.021/scale,None)
    # A one-picometre inward buffer of each free angular component ensures the
    # literal supported polynomial never crosses a physically fixed cutoff lip.
    left_guard=[l+.0000004+1.e-12 for l,_,_,_,_ in roots.intervals(build)]
    right_guard=[h-.0000004-1.e-12 for _,_,_,h,_ in roots.intervals(build)]
    native_marks=roots.new_angles(build)
    guard=np.r_[left_guard,right_guard]
    # The two true transition boundaries remain represented in the observation
    # grid; the spline can use just the slightly interior zero boundary.
    exact=np.r_[0.,half,2*half,guard]
    ordinary=np.r_[s,s+half,native_marks]
    near=np.array([min(abs(x-guard))<2.e-12 for x in ordinary])
    S=merge_labels(exact,ordinary[~near])
    E=merge_labels([0.,native.HC,roots.FOOT,roots.END,native.FREE,native.ANCHOR],
                   np.r_[e,seed.radial_mesh(build,5,scale),np.linspace(roots.FOOT,roots.END,3+2*scale)])
    E=E[(E>=0.)&(E<=native.ANCHOR)]
    if S[0]!=0. or S[-1]!=2*half or E[0]!=0. or E[-1]!=native.ANCHOR:raise ValueError('Real R811 boundary lost.')
    free=np.zeros(len(S),bool)
    for l,r in zip(left_guard,right_guard,strict=True):free|=(S>l)&(S<r)
    fixed=((E<=native.HC)|(E>=native.FREE))[:,None] | ((E<=roots.FOOT)[:,None]&~free[None,:])
    return dict(ell=E,sigma=S,hard_vertices=fixed,half=half,level=level,refinement=ref)


def derivative_triplet(values,nodes,periodic):
    """Nodal value and both derivatives of the local nonuniform quadratic."""
    f=np.asarray(values)
    if len(nodes)!=len(f) or len(nodes)<4 or np.any(np.diff(nodes)<=0.):
        raise ValueError('Malformed actual derivative stencil.')
    if periodic:
        period=nodes[-1]-nodes[0]
        if np.max(abs(f[-1]-f[0]))>1.e-10:raise ValueError('Different periodic displacement values.')
        arr=np.concatenate((f[-2:-1],f[:-1],f[:1]),axis=0)
        x=np.r_[nodes[-2]-period,nodes[:-1],nodes[-1]]
    else:
        # One-sided endpoints are given the exact zero hard jets below.
        arr=np.concatenate((f[:1],f,f[-1:]),axis=0)
        x=np.r_[2*nodes[0]-nodes[1],nodes,2*nodes[-1]-nodes[-2]]
    width=np.diff(x).reshape((-1,)+(1,)*(f.ndim-1))
    slopes=np.diff(arr,axis=0)/width
    denom=width[:-1]+width[1:]
    v=(width[1:]*slopes[:-1]+width[:-1]*slopes[1:])/denom
    w=2*(slopes[1:]-slopes[:-1])/denom
    if periodic:v=np.concatenate((v,v[:1]));w=np.concatenate((w,w[:1]))
    return np.stack((f,v,w))


def table(grid,values):
    f=np.asarray(values)
    if tuple(f.shape[:2])!=(len(grid['ell']),len(grid['sigma'])):
        raise ValueError('Missing genuine material spline vertex.')
    f=f.copy();f[grid['hard_vertices']]=0.;f[:,-1]=f[:,0]
    logr=np.log1p(grid['ell']/native.HC)
    radial=derivative_triplet(f,logr,False)
    alljets=[]
    for v in radial:
        z=derivative_triplet(np.swapaxes(v,0,1),grid['sigma'],True)
        alljets.append(np.swapaxes(z,1,2))
    result=np.stack(alljets)
    # Each fixed material rectangle has four vertices carrying nine literal
    # zero jets, including the mixed corner data used by its tensor patch.
    result[:,:,grid['hard_vertices']]=0.
    return result


def polynomial(coeff,t,order):
    out=np.zeros_like(t)
    for i in range(len(coeff)-1,order-1,-1):
        k=1 if order==0 else i if order==1 else i*(i-1)
        out=out*t+k*coeff[i]
    return out


def weights(nodes,labels,periodic):
    if periodic:
        u=np.mod(labels-nodes[0],nodes[-1]-nodes[0])+nodes[0]
    else:
        u=np.asarray(labels,float)
        if u.min()<nodes[0] or u.max()>nodes[-1]:raise ValueError('Outside the true radial material domain.')
    ix=np.clip(np.searchsorted(nodes,u,side='right')-1,0,len(nodes)-2)
    width=nodes[ix+1]-nodes[ix];t=(u-nodes[ix])/width
    rows=np.repeat(np.arange(len(u)),2);cols=np.column_stack((ix,ix+1)).ravel()
    out=[]
    for d in range(3):
        mats=[]
        for k,c in enumerate(HERMITE):
            left=polynomial(c,t,d)
            right=(-1.)**(k+d)*polynomial(c,1.-t,d)
            data=(np.column_stack((left,right))*width[:,None]**(k-d)).ravel()
            mats.append(csr_matrix((data,(rows,cols)),shape=(len(u),len(nodes))))
        out.append(mats)
    return out


def read(grid,C,ell,sigma,second=True):
    e=np.asarray(ell,float);s=np.asarray(sigma,float)
    R=weights(np.log1p(grid['ell']/native.HC),np.log1p(e/native.HC),False)
    S=weights(grid['sigma'],s,True)
    shape=C.shape[4:];nr,ns=len(grid['ell']),len(grid['sigma'])
    fields=[]
    for rd,sd in DER[:6 if second else 3]:
        total=np.zeros((len(e),len(s),*shape),dtype=C.dtype)
        for a in range(3):
            for b in range(3):
                block=R[rd][a]@C[a,b].reshape(nr,-1)
                intermediate=block.reshape(len(e),ns,-1).transpose(1,0,2).reshape(ns,-1)
                out=(S[sd][b]@intermediate).reshape(len(s),len(e),*shape)
                total+=out.swapaxes(0,1)
        fields.append(total)
    inv=(1./(native.HC+e)).reshape((-1,)+(1,)*(fields[0].ndim-1))
    if second:
        fields[3]=(fields[3]-fields[1])*inv**2
        fields[4]*=inv
    fields[1]*=inv
    return np.stack(fields)
