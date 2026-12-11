"""Directed temporal Chebyshev integration on a new quadratic reciprocal-radius movie and its actual spherical marks."""
import sys,json
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.spatial.transform import Rotation

import r940_enclose_the_changed_spherical_endpoint_and_interpolate_its_two_steiner_moments_on_a_new_physical_bridge as bridge
import r940_certify_the_changed_material_map_of_the_full_gram_spherical_endpoint_and_its_two_signed_physical_displacements as angular
import r940_change_both_physical_spheres_and_the_interior_of_their_direct_two_integral_movie_against_one_fixed_reference as movie

initial=bridge.initial;mass=bridge.mass;dy=mass.dy;core=movie.core


def time_moments(a,b,cm):
    return polynomial_moments([a,cm,b],[(b-a)/2,(b+a-2*cm)/8])


def quartic_controls(a,b,middle,odd,even):
    return [a,.75*a+.25*b+middle-odd,(a+b)/2+4*middle/3+8*even/3,
            .25*a+.75*b+middle+odd,b]


def restrict_bezier(controls,l,h):
    def split(points,t):
        left=[points[0]];right=[points[-1]];level=points
        while len(level)>1:
            level=[(1-t)*x+t*y for x,y in zip(level,level[1:])]
            left.append(level[0]);right.append(level[-1])
        return left,list(reversed(right))
    left=split(controls,h)[0] if h!=1 else controls
    return split(left,l/h)[1] if l else left


def quartic_moments(controls):
    from math import comb
    # Bernstein coefficients -> powers of t -> powers of x=2t-1 -> Chebyshev.
    delta=list(controls);power=[]
    for j in range(5):
        power.append(comb(4,j)*delta[0])
        delta=[v-u for u,v in zip(delta,delta[1:])]
    centered=[sum(comb(j,k)*power[j]/2**j for j in range(k,5)) for k in range(5)]
    u,v,w,x=centered[1:]
    return polynomial_moments(controls,[u+.75*w,(v+x)/2,w/4,x/8])


def polynomial_moments(controls,nonconstant):
    far=[initial.price.m.limits(y,96) for y in controls]
    lo=min(row[0] for row in far);W=max(row[1] for row in far);H=max(row[2] for row in far)
    bounds=[initial.price.m.limits(y,96)[1:] for y in nonconstant]
    choices=[]
    for h in np.arange(.25,4,.125):
        eta=dy(h)
        real=sum(dy(row[0])*((k*eta).cosh()-1) for k,row in enumerate(bounds,1))
        im=sum(dy(row[0])*(k*eta).sinh() for k,row in enumerate(bounds,1))
        low=dy(lo)-real;den=low*low-im*im
        if not low>0 or not den>0:continue
        amp=dy(W)+real+im
        second=dy(H)+sum(dy(row[1])*((k*eta).exp()-1) for k,row in enumerate(bounds,1))
        bound=4*arb.pi()*max(amp/low**3,second*(2+amp*amp/den)/(2*low**2))
        bound=max(bound,bound*bound+4*arb.pi()*bound)
        N=max(7,int(np.ceil(np.log(4*float(bound.upper())/(1-np.exp(-h))/2e-7)/h)))
        choices.append((N,float(bound.upper()),h))
    assert choices
    N,B,h=min(choices)
    assert N<=72
    eta=dy(h);B=dy(B)*(1+arb('1e-12'))+arb('1e-10')
    tail=4*B*(-N*eta).exp()/(1-(-eta).exp())
    vals=[];nodes=[];err=arb('2e-7')+B*arb('2e-14')/(eta.cosh()-1)
    for i in range(N):
        phase=arb.pi()*(2*i+1)/(2*N);x=(1+phase.cos())/2;t=float(x.mid())
        if len(controls)==3:
            a,cm,b=controls
            X=(1-t)**2*a+2*t*(1-t)*cm+t*t*b
        else:
            X=restrict_bezier(controls,0.,t)[-1]
        v,_,_=initial.price.true_moments(X)
        A,M=v
        vals.append([M+arb(0,1)*err,M*M-4*arb.pi()*A+arb(0,1)*err]);nodes.append(phase)
    co=[[sum(vals[i][j]*(k*nodes[i]).cos() for i in range(N))*((1 if k==0 else 2)/arb(N)) for k in range(N)] for j in range(2)]
    # Coefficient errors multiply Chebyshev polynomials bounded by one.
    # Passing interval coefficients through Clenshaw spreads the same errors through
    # both branches of its recurrence near either endpoint.
    center=[[x.mid() for x in row] for row in co]
    errors=[sum(x.rad() for x in row)+tail for row in co]
    def eval_window(l,h):
        mid=dy(l+h-1);rad=dy(h-l);angle=mid.acos()
        T=[(i*angle).cos() for i in range(N)]
        # Derivatives of the polynomial at its center are evaluated with signs. The
        # Chebyshev second derivative is everywhere bounded by k²(k²−1)/3.
        U=[arb(0),arb(1)]
        for i in range(2,N):U.append(2*mid*U[-1]-U[-2])
        window=[]
        for row,err0 in zip(center,errors):
            value=sum(c*t for c,t in zip(row,T))
            slope=sum(i*row[i]*U[i] for i in range(1,N))
            second=sum(i*i*(i*i-1)*abs(row[i])/3 for i in range(2,N))
            window.append(value+arb(0,1)*(err0+rad*abs(slope)+rad*rad*second/2))
        return window
    # First-kind interpolation aliases T_k to zero or +/-T_i with i<N.
    # In x=2t-1, both of their second derivatives are bounded by k^4/3.
    from math import comb
    q=(-eta).exp()
    sums=[1/(1-q),q/(1-q)**2,q*(1+q)/(1-q)**3,
          q*(1+4*q+q*q)/(1-q)**4,q*(1+11*q+11*q*q+q**3)/(1-q)**5]
    tail4=q**N*sum(comb(4,j)*N**(4-j)*sums[j] for j in range(5))
    eval_window.second_bounds=[
        4*sum(abs(row[k])*k*k*(k*k-1)/3 for k in range(2,N))+16*B*tail4/3 for row in co]
    return eval_window,[N,h,str(tail)]


def volume(X,s,d,A,M):
    lo,W,_=initial.price.m.limits(X,96);n=1024;eta=arb('.028')
    ul=dy(lo)-dy(W)*((6*eta).cosh()-1);assert ul>0
    limit=4*arb.pi()*8/(3*ul**3)*(-n*eta).exp()/(1-(-eta).exp())
    G=initial.price.m.fields(X,n);wt=initial.price.m.fejer(n)
    raw=4*np.pi/3*(wt@np.mean(1/G[0]**3,axis=1))
    er=limit+4*arb.pi()*(arb('3e-12')/dy(lo)**4+arb('3e-10')/dy(lo)**3)+arb('1e-8')
    V=dy(raw)+arb(0,1)*er
    return s**3*V+d*s*s*A+d*d*s*M+4*arb.pi()*d**3/3


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=192
    get=lambda k:np.load(next(root.rglob(k)))
    st=get('both-physical-ends-interior-and-the-complete-material-path.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    axes=st['axes'];ca,cb,cc=[st[k] for k in ('initial','terminal','middle')]
    samples=mass.build_samples(axes,np.stack((ca,cb,cc,old['coeff'][0])))
    Fa,Fb,Fc,Fref=[samples[:,:,i] for i in range(4)]
    (a0,m0),_,_=initial.price.true_moments(Fref);eref=m0*m0-4*arb.pi()*a0;off=dy(float(bal['offset']))
    def pars(A,M):
        s=(eref/(M*M-4*arb.pi()*A)).sqrt()
        return s,off+(m0-s*M)/(4*arb.pi())
    def field(t):return (1-t)*Fa+t*Fb+4*t*(1-t)*Fc
    # Both literal endpoints, their directional witnesses, and the marked isotopy were
    # previously certified. Require that exact saved endpoint and coefficient arrays.
    prior=np.load(next(root.rglob('literal-physical-movie-and-its-registered-ends.npz')))
    assert all(np.array_equal(x,prior[k]) for x,k in [(ca,'initial'),(cb,'terminal'),(cc,'middle'),(axes,'axes')])
    endpoint=json.loads(next(root.rglob('physical-endpoints-marks-and-volumes.json')).read_text())
    radius=arb('0.75221437');assert float(arb(endpoint['radius']).mid())<float(radius.mid())
    rules={};leaves=[];hist=[];N=cfg['pieces'];K=cfg['boxes']
    def certify(tag,l,h,M,E):
        assert E.is_finite() and E>0 and M.is_finite() and eref>0
        sc=(eref/E).sqrt();low=(off+(m0/(4*arb.pi()))-radius)/sc-M/(4*arb.pi())
        high=(off+(m0/(4*arb.pi()))+radius)/sc-M/(4*arb.pi())
        L=float(low.lower())-2e-8;H=float(high.upper())+2e-8
        assert np.isfinite([L,H]).all() and L<=H
        v0=field(l);v1=field(h);middle=(v0+v1)/2+2*(h-l)**2*Fc
        rec,cells,n=bridge.certify_region([v0,middle,v1],L,H,cfg['levels'],cfg['cap'],rules)
        assert all(np.isfinite(row).all() for row in rec)
        hist.append([tag,l,h,L,H,n,len(cells),*rec[-1][3:]])
        if len(cells):
            cells=np.sort(cells);start=np.r_[0,np.flatnonzero(np.diff(cells)!=1)+1];end=np.r_[start[1:],len(cells)]
            leaves.extend([tag,n,int(cells[i]),int(k-i)] for i,k in zip(start,end))
        print('CONTINUOUS TRUE QUADRATIC PHYSICAL MOVIE CELL',hist[-1],flush=True)
        np.savez_compressed(out/'every-time-and-angle-focal-cell-of-the-direct-spherical-movie.npz',history=hist,remaining=leaves)
    for j in range(N):
        lo=j/N;hi=(j+1)/N;v0=field(lo);v1=field(hi);v2=(v0+v1)/2+2*(hi-lo)**2*Fc
        fn,meta=time_moments(v0,v1,v2);print('COMPLETE QUADRATIC TIME MOMENTS',j,meta,flush=True)
        for k in range(K):
            M,E=fn(k/K,(k+1)/K);certify(j*K+k,(j+k/K)/N,(j+(k+1)/K)/N,M,E)
    assert len(hist)==N*K and all(np.isfinite(hist).ravel())
    print('DIRECT QUADRATIC PHYSICAL MOVIE FINITE BOX TOTALS',len(hist),sum(bool(h[6]) for h in hist),sum(h[6] for h in hist),flush=True)
if __name__=='__main__':main()
