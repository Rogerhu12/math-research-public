"""Compute exact residues of three enclosed moments and a similarity invariant of the physical spline."""
import numpy as np
import exact_quintic_volume as quadrature


def moments(net,den,prime=65521):
    """Return oriented volume, three first moments, and the trace of the raw second moment."""
    if prime>=65536 or den%prime==0:raise ValueError('unsupported moment modulus or coordinate denominator')
    a=np.asarray(net)
    if a.ndim!=3 or a.shape[-1]!=3 or a.dtype.kind not in 'iu':raise ValueError('expected a physical integer torus net')
    if a.shape[0]*a.shape[1]*3*prime**2>=2**63:raise OverflowError('physical moment accumulator')
    old=(quadrature.PRIME,quadrature.DEGREE)
    quadrature.PRIME=prime;quadrature.DEGREE=24
    try:
        weights=quadrature.quadrature()
        b0=[quadrature.basis(i,0) for i in range(25)]
        b1=[quadrature.basis(i,1) for i in range(25)]
        a=(a%prime).astype(np.int64)
        total=[0]*5
        for i,wi in enumerate(weights):
            base=quadrature.combine(a,b0[i],0);dx=quadrature.combine(a,b1[i],0)
            for j,wj in enumerate(weights):
                x=quadrature.combine(base,b0[j],1)
                du=quadrature.combine(dx,b0[j],1);dv=quadrature.combine(base,b1[j],1)
                cross=np.cross(du,dv)%prime
                det=(x*cross).sum(axis=2)%prime
                v0=int(det.sum(dtype=np.int64))
                m=(x*det[:,:,None]).sum(axis=(0,1),dtype=np.int64)
                squared=(x*x).sum(axis=2)%prime
                trace=int((squared*det).sum(dtype=np.int64))
                values=[v0,*map(int,m),trace]
                for k,v in enumerate(values):
                    total[k]=(total[k]+wi*wj*v)%prime
        degrees=(3,4,4,4,5)
        return [v*pow(k*(den%prime)**k,-1,prime)%prime for v,k in zip(total,degrees)]
    finally:
        quadrature.PRIME,quadrature.DEGREE=old


def compare(first,second,den1,den2,prime=65521):
    m0,m1=moments(first,den1,prime),moments(second,den2,prime)
    def centered(m):return (m[0]*m[-1]-sum(x*x for x in m[1:4]))%prime
    w0,w1=centered(m0),centered(m1)
    cross=(pow(w1,3,prime)*pow(m0[0],8,prime)-pow(w0,3,prime)*pow(m1[0],8,prime))%prime
    return dict(prime=prime,first=m0,second=m1,centered=[w0,w1],invariant_cross_residue=cross,
                excludes_every_similarity=bool(cross))

def validate():
    a=np.array([2,1,-1,-2,-1,1],dtype=np.int64)
    b=np.array([0,2,2,0,-2,-2],dtype=np.int64)
    radial=9+np.array([3,1,-2,-3,-1,2],dtype=np.int64)
    x=np.stack([a[:,None]*radial,b[:,None]*radial,np.broadcast_to(b,(6,6))],axis=2)
    diagonal=np.array([-1,1,1],dtype=np.int64);shift=np.array([5,-3,2],dtype=np.int64)
    p=65521
    before=moments(x,1,p);after=moments(2*x*diagonal+shift,1,p)
    v=before[0];original=[int(d)*m for d,m in zip(diagonal,before[1:4])]
    first=[-8*(2*m+int(c)*v)%p for m,c in zip(original,shift)]
    trace=-8*(4*before[-1]+4*sum(int(c)*m for c,m in zip(shift,original))+int(shift@shift)*v)%p
    if v!=14947 or after!=[-8*v%p,*first,trace]:raise ArithmeticError('physical moment similarity calibration failed')
