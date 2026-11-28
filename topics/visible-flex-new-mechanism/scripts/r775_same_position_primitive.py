"""A single C2 position representative. Every physical jet differentiates the same radial polynomial and angular primitive."""
import numpy as np
from scipy.interpolate import CubicSpline

import r775_periodic_material_controls as controls
import r775_true_annulus_data as material


def angular_matrices(nodes, labels):
    half = nodes[-1]
    if nodes[0] != 0. or np.any(np.diff(nodes) <= 0.):
        raise ValueError('invalid physical half-period partition')
    u = nodes[:-1]
    eye = np.eye(len(u))
    # Real anti-periodicity, including the slope and the curvature at the two seams.
    spl = CubicSpline(np.r_[u, half+u, 2*half], np.r_[eye, -eye, eye[:1]], bc_type='periodic', axis=0)
    primitive = spl.antiderivative()
    s = np.mod(labels, 2*half)
    mean = .5*(primitive(half)-primitive(0.))
    return np.array([primitive(s)-primitive(0.)-mean, spl(s), spl(s, 1)])


def radial_matrices(nodes, labels):
    use = nodes[(nodes >= material.HC) & (nodes <= material.FREE)]
    if use[0] != material.HC or use[-1] != material.FREE or len(use) < 4:
        raise ValueError('missing exact endpoints of the free position correction')
    h = material.HC
    z = np.log1p(use/h)
    eye = np.eye(len(use))
    eye[[0,-1]] = 0.
    first = np.gradient(eye, z, axis=0, edge_order=2)
    second = np.gradient(first, z, axis=0, edge_order=2)
    first[[0,-1]] = 0.
    second[[0,-1]] = 0.
    left, right = z[:-1], z[1:]
    dist = (right-left)[:,None]
    # Local quintic Hermite polynomial, coefficients in the unit cell variable.
    y, v, a = eye[:-1], dist*first[:-1], dist**2*second[:-1]/2.
    rem = eye[1:]-y-v-a
    dr = dist*first[1:]-v-2*a
    dd = dist**2*second[1:]-2*a
    coeff = np.stack((y,v,a,10*rem-4*dr+dd/2.,-15*rem+7*dr-dd,6*rem-3*dr+dd/2.))
    out = np.zeros((3,len(labels),len(use)))
    ix = np.flatnonzero((labels>material.HC)&(labels<material.FREE))
    if len(ix):
        x = labels[ix]
        zh = np.log1p(x/h)
        i = np.searchsorted(z,zh,side='right')-1
        d = z[i+1]-z[i]
        t = (zh-z[i])/d
        sign = 1./(h+x)
        for order in range(3):
            value = np.zeros((len(ix),len(use)))
            for k in reversed(range(order,6)):
                factor = 1 if order==0 else k if order==1 else k*(k-1)
                value = t[:,None]*value+factor*coeff[k,i]
            if order==0:
                out[0,ix] = value
            elif order==1:
                out[1,ix] = value*(sign/d)[:,None]
            else:
                out[2,ix] = value*(sign/d)[:,None]**2-out[1,ix]*sign[:,None]
    return use,out


def sample_pair(build, phase, degree, level, purpose, refinement=1):
    r0,s0=controls.meshes(build,degree,level*refinement,'representative')
    r,s=controls.meshes(build,degree,level,purpose)
    rr,R=radial_matrices(r0,r)
    A=angular_matrices(s0,s)
    return (dict(ell=rr,sigma=s0[:-1],source=material.native(build,phase,rr,s0[:-1])),
            dict(ell=r,sigma=s,source=material.native(build,phase,r,s),R=R,A=A,
                 identity=[degree,level,purpose,refinement]))


def split(q):
    return q[::2],q[1::2]


def field_at_nodes(node, degree, q):
    native=node['source'];qx,qb=split(q)
    x=controls.scalar_bundle(native,degree,qx,False)
    beta=controls.scalar_bundle(native,degree,qb,False)[0]
    v=native['ref'][2,...,1:]
    vsq=material.dot(v,v)
    xs=native['ref'][2,...,0]+x[2]
    gap=native['angular_gap']-xs**2
    ratio=gap/vsq
    square=np.where(np.real(ratio)<-.75,(native['h']-xs)*(native['h']+xs)/vsq,1.+ratio)
    if not np.isfinite(square).all() or np.min(np.real(square)) <= 0.:
        raise ValueError('R775 real projected angular chart margin failed')
    c=np.sqrt(square)
    d=ratio/(1.+c)
    cb,sb=np.cos(beta),np.sin(beta)
    # Both terms are small at the genuine negative collar; no unit-norm subtraction.
    diff=(d*cb-2.*np.sin(.5*beta)**2)[...,None]*v+(c*sb)[...,None]*material.turn90(v)
    unit=cb[...,None]*v+sb[...,None]*material.turn90(v)
    return diff, dict(xs=xs,length_ratio=c,vsq=vsq,rotated=unit,angular=c[...,None]*unit,
                      minimum_relative_squared_speed=float(np.min(np.real(square))))


def varied_nodes(node, degree, cols, state):
    qx,qb=split(cols)
    data=node['source']
    ds=controls.scalar_bundle(data,degree,qx,False)[2]
    ba=controls.scalar_bundle(data,degree,qb,False)[0]
    ax=-state['xs']/(state['vsq']*state['length_ratio'])
    # Shape: native radial node, native angular node, YZ component, control column.
    return ((ax[...,None]*ds)[...,None,:]*state['rotated'][...,None]
            +ba[...,None,:]*material.turn90(state['angular'])[...,None])


def pull(R,A,values):
    # The two short matrix products have the same coefficients for every physical component or column.
    n,k=values.shape[:2];tail=values.shape[2:]
    r=(R@values.reshape(n,-1)).reshape(len(R),k,-1)
    y=np.einsum('jk,ikc->ijc',A,r,optimize=True)
    return y.reshape((len(R),len(A))+tail)


def evaluate(node, sample, degree, q, want_second=True, state=None, variations=None):
    if variations is None:
        delta, base=field_at_nodes(node,degree,q)
    else:
        if state is None:
            raise ValueError('complete variational columns require the same original nodal field')
        base=state
        delta=varied_nodes(node,degree,variations,state)
    ref=sample['source']['ref']
    variational=variations is not None
    xq=split(variations if variational else q)[0]
    x=controls.scalar_bundle(sample['source'],degree,xq,want_second)
    derivatives=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
    out=[]
    for i,(rd,sd) in enumerate(derivatives[:6 if want_second else 3]):
        yz=pull(sample['R'][rd],sample['A'][sd],delta)
        if variational:
            v=np.concatenate((x[i][:,:,None,:],yz),axis=2)
        else:
            v=np.concatenate((x[i][...,None],yz),axis=2)+ref[i]
        out.append(v)
    return out,base


def forced_mask(sample):
    n=sample['source']
    return (n['ell'][:,None]<=controls.FORCED) & (n['sleeve_weight'][None,:]==0.)


def gram(sample, jets):
    n=sample['source']
    T=jets[2]/n['h'][...,None]
    W=(jets[1]-n['a'][...,None]*T)/n['b'][...,None]
    fixed=forced_mask(sample)
    pos=(jets[0]-n['ref'][0])[fixed]
    G=np.stack((material.dot(W,W)-1.,material.dot(W,T),material.dot(T,T)-1.),axis=-1)
    # All three finite Gram entries and all three forced-position coordinates enter the fit.
    values=np.r_[G.ravel(),(pos/.05).ravel()]
    eig=np.linalg.eigvalsh(np.stack((G[...,0],G[...,1],G[...,1],G[...,2]),axis=-1).reshape(G.shape[:2]+(2,2)))
    return values,dict(T=T,W=W,fixed=fixed,full_Gram_max=float(np.max(abs(eig))),
                       Gram_component_maxima=np.max(abs(G),axis=(0,1)),position_max=float(abs(pos).max(initial=0.)),
                       rms=float(np.sqrt(np.mean(values*values))))


def gram_columns(sample, variation, state):
    n=sample['source']
    dT=variation[2]/n['h'][...,None,None]
    dW=(variation[1]-n['a'][...,None,None]*dT)/n['b'][...,None,None]
    def inner(a,b):
        return np.einsum('ijk,ijkc->ijc',a,b)
    W,T=state['W'],state['T']
    g=np.stack((2*inner(W,dW),inner(T,dW)+inner(W,dT),2*inner(T,dT)),axis=2)
    count=variation[0].shape[-1]
    return np.vstack((g.reshape(-1,count),variation[0][state['fixed']].reshape(-1,count)/.05))
