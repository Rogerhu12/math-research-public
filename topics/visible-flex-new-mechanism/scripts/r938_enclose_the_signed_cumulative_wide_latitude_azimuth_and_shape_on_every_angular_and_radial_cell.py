"""Directed enclosures of the cumulative shape and both registered coordinate speeds."""
from bisect import bisect_right
from fractions import Fraction as Q
from functools import lru_cache
import numpy as np


def dyadic(value):
    return Q.from_float(float(value))


def elevated(row):
    n=len(row)
    return [row[0],*[(j*row[j-1]+(n-j)*row[j])/n for j in range(1,n)],row[-1]]


def multiply_linear(row,left,right):
    n=len(row)
    return [left*row[0],*[(j*right*row[j-1]+(n-j)*left*row[j])/n for j in range(1,n)],right*row[-1]]


@lru_cache(maxsize=12)
def angular_transform(n,cells,bits):
    """Common-degree Bernstein controls of T_k on each exact interval of y=cos(2u)."""
    if n<1 or cells<1 or bits<32:raise ValueError('Invalid angular enclosure parameters')
    scale=1<<bits
    blocks=[]
    for c in range(cells):
        left=Q(2*c,cells)-1;right=Q(2*(c+1),cells)-1
        modes=[[Q(1)]]
        if n>1:modes.append([left,right])
        while len(modes)<n:
            a=multiply_linear(modes[-1],left,right)
            b=elevated(elevated(modes[-2]))
            modes.append([2*x-y for x,y in zip(a,b,strict=True)])
        for j,row in enumerate(modes):
            while len(row)<n:row=elevated(row)
            modes[j]=[(v.numerator*scale)//v.denominator for v in row]
        blocks.append(np.array(modes,dtype=object))
    m=np.concatenate(blocks,axis=1)
    return m,np.sum(abs(m),axis=0)


def split(row,t):
    left=[row[0]];right=[row[-1]]
    while len(row)>1:
        row=(1-t)*row[:-1]+t*row[1:]
        left.append(row[0]);right.append(row[-1])
    return np.stack(left),np.stack(right[::-1])


def restricted(row,t,u):
    if not 0<=t<u<=1:raise ArithmeticError('Restriction leaves its true source span')
    if u<1:row=split(row,u)[0]
    if t:row=split(row,t/u)[1]
    return row


def segments(family,z,kind):
    """Each window is pulled back affine-linearly to the same original x coordinate."""
    fields=list(family.blocks)
    if family.previous is not None:
        fields=[(0,1,family.previous,None),*fields]
    parts=[]
    for left,right,f,indices in fields:
        a,b=dyadic(left),dyadic(right)
        q=[a+(b-a)*t for t in f.rad.q]
        coefficients=family.anchor if indices is None else z[indices]
        co=np.asarray(list(map(dyadic,coefficients)),dtype=object).reshape(f.shape)@f.ang
        rows=(f.rad.exact.reshape(-1,f.shape[0])@co).reshape(*f.rad.exact.shape[:2],-1)
        if kind==1:rows=3*np.diff(rows,axis=0)/np.diff(np.asarray(q,dtype=object))[None,:,None]
        if bool(f.odd)!=(kind==2):raise ValueError('Angular sine/cosine parity does not match the requested field')
        if kind==2:rows=rows*(2*np.arange(rows.shape[2],dtype=object))
        parts.append((q,rows))
    return parts


def signed_bounds(parts,cells,subdiv,bits):
    if subdiv<1 or not parts:raise ValueError('A field and positive radial subdivision are required')
    breaks=sorted({Q(0),Q(1)}|{v for q,_ in parts for v in q})
    n=max(rows.shape[-1] for _,rows in parts)
    order=parts[0][1].shape[0];tensors=[];origins=[]
    for a,b in zip(breaks[:-1],breaks[1:],strict=True):
        mid=(a+b)/2;row=np.full((order,n),Q(0),dtype=object)
        for q,values in parts:
            if q[0]<mid<q[-1]:
                j=bisect_right(q,mid)-1;span=q[j+1]-q[j]
                r=restricted(values[:,j,:],(a-q[j])/span,(b-q[j])/span)
                row[:,:r.shape[1]]+=r
        for k in range(subdiv):
            t,u=Q(k,subdiv),Q(k+1,subdiv)
            tensors.append(restricted(row,t,u))
            origins.append((a+(b-a)*t,a+(b-a)*u))
    # Multiplying floored dyadic endpoints A,M incurs at most |A|+|M|+1
    # units of S^-2 per product, including products of either sign.
    scale=1<<bits;raw=np.concatenate(tensors,axis=0)
    coeff=np.fromiter(((v.numerator*scale)//v.denominator for v in raw.flat),dtype=object,count=raw.size).reshape(raw.shape)
    mat,msum=angular_transform(n,cells,bits)
    nominal=coeff@mat;err=abs(coeff).sum(axis=1)[:,None]+msum[None,:]+n
    lower=nominal-err;upper=nominal+err
    def extreme(array,which):
        j,k=np.unravel_index(which(array),array.shape)
        bound=Q(int(array[j,k]),scale*scale)
        a,b=origins[j//order];cell=int(k)//n
        where=dict(x=[str(a),str(b)],y=[str(Q(2*cell,cells)-1),str(Q(2*(cell+1),cells)-1)],
                   radial_control=int(j%order),angular_control=int(k%n))
        return bound,where
    lo,lp=extreme(lower,np.argmin);hi,hp=extreme(upper,np.argmax)
    return lo,hi,dict(lower=str(lo),upper=str(hi),lower_control=lp,upper_control=hp,
                      radial_cells=len(origins),angular_cells=cells,angular_degree=n-1,radial_degree=order-1)


def certificate(surface,z,op):
    intervals=[signed_bounds(segments(f,z[part],i),op['angular_cells'],op['radial_subdivision'],op['integer_bits'])
               for i,(f,part) in enumerate(zip(surface.F,surface.parts,strict=True))]
    h=max(-intervals[0][0],intervals[0][1])
    speed=1+intervals[1][0]
    phi=dyadic(surface.parent_surface.cert['azimuth'])+intervals[2][0]
    eta=dyadic(surface.parent_surface.cert['height_speed'])*speed
    return dict(passed=bool(min(1-h,speed,phi)>0),meridian_register_derivative_lower=str(speed),
                azimuth_u_lower=str(phi),height_speed_lower=str(eta),horizontal_radius_ratio_lower=str(1-h),
                radius_exact=str(dyadic(surface.radius)),enclosures=[v[2] for v in intervals])
