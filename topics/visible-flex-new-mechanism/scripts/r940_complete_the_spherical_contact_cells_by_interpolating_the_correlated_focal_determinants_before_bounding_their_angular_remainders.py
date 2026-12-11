"""Check the remaining angular cells by correlated scalar trigonometric polynomials of the actual two-jet."""
import sys,json
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r940_enclose_the_changed_spherical_endpoint_and_interpolate_its_two_steiner_moments_on_a_new_physical_bridge as bridge

initial=bridge.initial
full=bridge.full
mass=bridge.mass
dy=mass.dy


def upper(x):
    return np.nextafter(x,np.inf)


def lower(x):
    return np.nextafter(x,-np.inf)


def add(a,b):
    return lower(a[0]+b[0]),upper(a[1]+b[1])


def neg(a):
    return -a[1],-a[0]


def mul(a,b):
    v=np.stack((a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]))
    return lower(v.min(axis=0)),upper(v.max(axis=0))


def scale(a,t):
    if t<0:return neg(scale(a,-t))
    return lower(t*a[0]),upper(t*a[1])


def square(a):
    m=np.maximum(a[0],-a[1]);q=np.maximum(-a[0],a[1])
    return lower(np.maximum(0.,m)**2),upper(q*q)


def polynomials(G,t):
    # With raw principal curvatures k1,k2, the relevant factors are (1+t*k1),(1+t*k2).
    # For W=u^2+g^2+h^2 and E=t*u*B, their trace is 2+E/W^(3/2), and determinant (C+E*sqrt(W))/W^2.
    err=3e-9
    u,g,h,a,b,c=[(lower(v-err),upper(v+err)) for v in G]
    g2,h2,u2=square(g),square(h),square(u)
    W=add(u2,add(g2,h2))
    B=add(mul(u2,add(a,c)),add(mul(a,h2),add(mul(c,g2),scale(mul(b,mul(g,h)),-2))))
    E=scale(mul(u,B),t)
    D=add(mul(a,c),neg(square(b)))
    C=add(square(W),scale(scale(mul(square(u2),D),t),t))
    Gdet=add(square(C),neg(mul(square(E),W)))
    T=add(scale(mul(W,square(W)),4),neg(square(E)))
    support=add((np.ones_like(W[0]),np.ones_like(W[1])),neg(scale(scale(W,t),t)))
    return [C,E,Gdet,T,support]


def derivative_bounds(X,t):
    # Matrix transforms with midpoint Arb twiddles. Frequencies through 72 are unaliased on the 192-period torus.
    N=192;axes=mass.WorldGrid.axes(None,N,False,False);G=mass.grid(X,axes)
    tables=polynomials(G,t)
    sn=np.array([mass.sm((2*arb.pi()*j/N).sin()) for j in range(N)])
    cs=np.array([mass.sm((2*arb.pi()*j/N).cos()) for j in range(N)])
    res=[]
    for (lo,hi),degree in zip(tables,(36,24,72,48,12)):
        f=(lo+hi)/2;delta=np.max(np.maximum(hi-f,f-lo));freq=np.arange(-degree,degree+1)
        idx=(-freq[:,None]*np.arange(N))%N;D=(cs[idx]+1j*sn[idx])/N
        coeff=(D@f)@D.T
        # Two length-192 complex dot products, twice-rounded normalized twiddles, and midpoint conversion.
        er=upper(delta+2e-11*(1+np.max(abs(f))))
        w=(freq[:,None]**2+freq[None,:]**2)
        res.append(float(np.sum((abs(coeff)+er)*w)*(1+3e-10)+3e-9))
    return np.array(res)


def enclose(X,indices,n,t,M):
    lo=np.empty((len(indices),5));hi=np.empty_like(lo)
    rule=mass.WorldGrid.axes(None,2*n,False,False)
    step=25000;h=upper(float(arb.pi().upper())/n)
    for start in range(0,len(indices),step):
        ids=indices[start:start+step];a=ids//(2*n);b=ids%(2*n)
        vic=np.stack([(a+i)*2*n+(b+j)%(2*n) for i in (0,1) for j in (0,1)],axis=1)
        vs,inv=np.unique(vic.ravel(),return_inverse=True);G=full.cert.sample.sparse_grid(rule,vs,X,n).T
        for j,(l,r) in enumerate(polynomials(G,t)):
            md=upper(upper(M[j]*h*h)/8+1e-15)
            lo[start:start+len(ids),j]=lower(l[inv].reshape(-1,4).min(axis=1)-md)
            hi[start:start+len(ids),j]=upper(r[inv].reshape(-1,4).max(axis=1)+md)
    c,e,z,tr,support=lo.T
    # Unsquared signs are handled explicitly when the two terms have opposite sign.
    gooddet=((c>0)&((e>=0)|(z>0)))|((e>0)&(hi[:,2]<0))
    goodtrace=(e>=0)|(tr>0)
    return gooddet&goodtrace&((t>=0)|(support>0))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);ctx.prec=192
    get=lambda name:np.load(next(root.rglob(name)))
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bridge_object=get('new-physical-bridge-and-all-unresolved-cells.npz')
    axes=bridge_object['axes'];raw=bridge_object['end'];q=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    st=get('recentered-stokes-mass-levels-and-independent-orientation-crosschecks.npz')['stations'];r=arb('0.80762')
    basis=mass.build_samples(axes,np.vstack((old['coeff'],old['donor'])))
    _,oldref,_,_,_,_,_=initial.e.endpoint(basis,0,st[0,3:5],1536,32)
    (a0,m0),_,_=initial.price.true_moments(basis[:,:,0]);reference=[m0,m0*m0-4*arb.pi()*a0]
    X=mass.build_samples(axes,raw[None])[:,:,0];(A,M),_,_=initial.price.true_moments(X);denom=M*M-4*arb.pi()*A
    # The previously interpolated reference at beta=0 and the direct integral are the same physical section.
    # If the new bound is not nested, intersect to retain both valid enclosures.
    def meet(a,b):
        lo=max(a.lower(),b.lower());hi=min(a.upper(),b.upper());assert lo<=hi
        return lo.union(hi)
    reference=[meet(a,b) for a,b in zip(reference,oldref)]
    def offsets(anchor):
        sc=(anchor[1]/denom).sqrt();d=dy(float(q['offset']))+(anchor[0]-sc*M)/(4*arb.pi())
        # Keep scale and offset correlated: (d+-r)/s=(offset+M_ref/(4*pi)+-r)/s-M/(4*pi).
        delta=dy(float(q['offset']))+anchor[0]/(4*arb.pi())
        return sc,d,(delta-r)/sc-M/(4*arb.pi()),(delta+r)/sc-M/(4*arb.pi())
    so,do,_,_=offsets(oldref);s,d,lo,hi=offsets(reference)
    L=float(lo.lower())-3e-11;H=float(hi.upper())+3e-11
    assert L>=float(((do-r)/so).lower())-1e-9 and H<=float(((do+r)/so).upper())+1e-9
    bounds=[derivative_bounds(X,t) for t in (L,H)]
    leaves=bridge_object['leaves'];holes=leaves[leaves[:,0]==-1];assert len(holes) and len(set(holes[:,1]))==1
    n=int(holes[0,1]);indices=np.concatenate([np.arange(a,a+k,dtype=np.int64) for _,_,a,k in holes])
    print('SAME ENDPOINT AND TRUE CORRELATED PENCIL RANGE',str(s),str(d),L,H,bounds,flush=True)
    hist=[]
    for it in range(cfg['levels']):
        if it:
            a=2*(indices//(2*n));b=2*(indices%(2*n));n*=2
            indices=np.stack([(a+i)*2*n+b+j for i in (0,1) for j in (0,1)],axis=1).ravel()
        g0=enclose(X,indices,n,L,bounds[0]);g1=enclose(X,indices,n,H,bounds[1]);ok=g0&g1
        hist.append([n,len(indices),int((~g0).sum()),int((~g1).sum()),int((~ok).sum())])
        print('CORRELATED DETERMINANT REMAINING REAL ANGLES',hist[-1],flush=True)
        indices=indices[~ok]
        np.savez_compressed(out/'complete-correlated-spherical-focal-polynomial-proof.npz',history=hist,remaining=indices,grid=n,ranges=[L,H],bounds=bounds,axes=axes,raw=raw)
        if not len(indices) or len(indices)>cfg['cap']:break
if __name__=='__main__':main()
