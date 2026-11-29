"""R805. Independent Cartesian positions on the two genuine angular halves."""
import numpy as np

import r775_periodic_material_controls as scalar
import r796_complete_sparse_position_operator as original
import r802_registered_position_and_all_six as old
import r802_whole_ring_physical_seeds as seeds


def sizes(degree, half):
    ntags = len(scalar.scalar_tags(degree, half))
    return old.parent.count(degree, half) + old.EXTRA, ntags


def count(degree, half):
    nold, ntags = sizes(degree, half)
    return nold + 2 + 3*ntags


def split(q, degree, half):
    nold, ntags = sizes(degree, half)
    q = np.asarray(q)
    if q.ndim != 1 or len(q) != nold + 2 + 3*ntags:
        raise ValueError('Incomplete R805 original or angular material coordinates.')
    return q[:nold], q[nold:nold+2], q[nold+2:].reshape(ntags,3)


def extend(q, degree, half):
    target = count(degree, half)
    q = np.asarray(q)
    if len(q) == target:
        return q
    if degree == 5 and len(q) == count(3, half):
        b, a, c = split(q, 3, half)
        ntags = sizes(5, half)[1]
        return np.r_[old.extend(b,5,half),a,np.pad(c,((0,ntags-len(c)),(0,0))).ravel()]
    raise ValueError('Unrecognized or nonnested R805 state.')


def from_previous(q, degree, half):
    if len(q) != sizes(degree,half)[0]:
        raise ValueError('Wrong R802 coordinate vector.')
    return np.r_[q,np.zeros(count(degree,half)-len(q))]


def odd_angular(s, half, tag):
    kind, n, mode = tag
    if kind == 'fourier':
        freq = 2*n+1 if mode=='cos' else 2*n-1
        rate = np.pi*freq/half
        z = rate*s
        if mode=='cos':
            value, first = np.cos(z), -rate*np.sin(z)
        else:
            value, first = np.sin(z), rate*np.cos(z)
        return value, first, -rate**2*value
    # Exactly one copy of each local arc, with reversed sign on the next half.
    copy = np.floor((s-n)/half+.5).astype(np.int64)
    sign = 1.-2.*(copy%2)
    return tuple(sign*v for v in scalar.angular(s,half,tag))


def compensating_columns(build, phase, sample, centre):
    """The two new literal axial positions -d'/x' (Y0-O0), differentiated twice."""
    g = sample['source']
    ell = g['ell']
    live = (ell>seeds.BUMP_START-seeds.KERNEL_RADIUS) & (
        ell<seeds.BUMP_START+seeds.BUMP_LENGTH+seeds.KERNEL_RADIUS)
    result = np.zeros((6,len(ell),len(g['sigma']),2))
    if not np.any(live) or phase==0.:
        return result
    e = ell[live]
    th,k,ks = build.profile.s.angle_jet(e-.050)
    x1,x2,x3 = np.cos(th), -np.sin(th)*k, -np.cos(th)*k*k-np.sin(th)*ks
    if np.min(x1)<.98:
        raise ValueError('The source S has a different radial chart.')
    d1 = centre[1,live,0,1,3]
    d2 = centre[3,live,0,1,3]
    d3 = np.zeros_like(e)
    rad = seeds.KERNEL_RADIUS
    for at, amplitude in zip(seeds.BUMP_START+seeds.BUMP_LENGTH*np.array([0.,.25,.75,1.]),
                             (1.,-2.,2.,-1.),strict=True):
        t = (e-at)/rad
        d3 += amplitude*np.where(abs(t)<1.,(1.-t*t)**2,0.)
    d3 *= 15.*seeds.ACCELERATION*np.sqrt(phase)/(16.*rad)
    w=d1/x1
    w1=(d2-w*x2)/x1
    w2=(d3-w*x3-2*w1*x2)/x1
    w,w1,w2=(z[:,None,None] for z in (w,w1,w2))
    src=g['source'][:,live,:,:,]
    y=src[0,...,1:]-build.ring.origin
    yr,ys,yrr,yrs,yss=src[1:,...,1:]
    result[:,live]=np.stack((-w*y,-w1*y-w*yr,-w*ys,-w2*y-2*w1*yr-w*yrr,
                             -w1*ys-w*yrs,-w*yss))
    return result


def cut(sample, rows, cols):
    from r802_native_grid_transfer import sub
    out=sub(sample,rows,cols)
    out['source']['compensating_axial']=sample['source']['compensating_axial'][:,rows[:,None],cols[None,:]]
    return out


def tensors(grid, degree, q, second):
    """Apply all active scalar coefficients before taking the radial tensor product.

    Actual x scalars are anti-periodic, actual Y and Z scalars are periodic.
    Every support uses the original physical collar mask with both mixed jets.
    """
    labels,rad,ang,masks=scalar.separable(grid,degree)
    ell,sigma=grid['ell'],grid['sigma']
    half=grid['perimeter']/2.
    odd={a:odd_angular(sigma,half,a) for a in ang}
    nr=6 if second else 3
    raw=np.zeros((nr,len(ell),len(sigma),3),dtype=np.result_type(q,float))
    grouped={}
    for i,(r,a) in enumerate(labels):
        if np.any(q[i]):
            grouped.setdefault(r,[]).append((a,q[i]))
    for rt,items in grouped.items():
        ajet=np.zeros((3 if second else 2,len(sigma),3),dtype=raw.dtype)
        for at,c in items:
            for j in range(len(ajet)):
                ajet[j,:,0]+=c[0]*odd[at][j]
                ajet[j,:,1:]+=ang[at][j][:,None]*c[None,1:]
        for j,(ld,sd) in enumerate(old.DER[:nr]):
            raw[j]+=rad[rt][ld][:,None,None]*ajet[sd][None,:,:]
    return multiply(raw,masks,second)


def multiply(raw, m, second):
    def prod(i,j):
        return m[i][...,None]*raw[j]
    z=[prod(0,0),prod(0,1)+prod(1,0),prod(0,2)+prod(2,0)]
    if second:
        z += [prod(0,3)+2*prod(1,1)+prod(3,0),
              prod(0,4)+prod(1,2)+prod(2,1)+prod(4,0),
              prod(0,5)+2*prod(2,2)+prod(5,0)]
    return np.stack(z)


def odd_field(sample,degree,axial,controls,second):
    g=sample['source']
    total=tensors(g,degree,controls,second)
    if np.any(axial):
        total[...,0]+=np.einsum('ersj,j->ers',g['compensating_axial'][:len(total)],axial,optimize=True)
    return total


def evaluate(sample,spec,degree,q,extra,side,second=True):
    b,a,c=split(q,degree,sample['source']['perimeter']/2.)
    base=old.evaluate(sample,spec,degree,b,extra,side,second)
    if np.any(a) or np.any(c):
        base=base+side*odd_field(sample,degree,a,c,second)
    return base


def tensor_columns(grid,degree,second,first=0,stop=None):
    """Yield only columns with a nonzero jet on this true material tile."""
    labels,rad,ang,m=scalar.separable(grid,degree)
    half=grid['perimeter']/2.
    odd={a:odd_angular(grid['sigma'],half,a) for a in ang}
    stop=3*len(labels) if stop is None else stop
    for i in range(first//3,(stop+2)//3):
        rt,at=labels[i]
        for axis in range(max(0,first-3*i),min(3,stop-3*i)):
            ad=odd[at] if axis==0 else ang[at]
            raw=np.stack([rad[rt][j][:,None]*ad[k][None,:] for j,k in old.DER[:6 if second else 3]])
            if not np.any(raw):
                continue
            jets=multiply(raw[...,None],m,second)[...,0]
            if np.any(jets):
                yield 3*i+axis,axis,jets


def column_array(sample,spec,degree,extra,side,first,stop):
    """Full six-jet block requested only at small physical witness sets."""
    g=sample['source'];half=g['perimeter']/2.
    n0,_=sizes(degree,half);p=n0-old.EXTRA
    if not 0<=first<stop<=count(degree,half):
        raise ValueError('Invalid R805 position-column slice.')
    shape=(6,len(g['ell']),len(g['sigma']),3,stop-first)
    out=np.zeros(shape)
    if first<p:
        hi=min(p,stop)
        v=np.zeros((p,hi-first));v[np.arange(first,hi),np.arange(hi-first)]=1.
        out[...,:hi-first]=old.parent.evaluate(sample,spec,degree,np.zeros(p),True,v)
    for j in range(max(first,p),min(stop,n0)):
        out[...,j-first]=extra[...,j-p]*(side if j>=p+3 else 1.)
    for j in range(max(first,n0),min(stop,n0+2)):
        out[...,0,j-first]=side*g['compensating_axial'][...,j-n0]
    lo=max(first-n0-2,0);hi=stop-n0-2
    if hi>lo:
        for j,axis,v in tensor_columns(g,degree,True,lo,hi):
            out[...,axis,n0+2+j-first]=side*v
    return out
