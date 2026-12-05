"""Continuous Taylor reconstructions of the physical negative annulus in raw angle.

The floating audit checks its displayed nodes. A separate outward checker is
needed for a continuous residual certificate. The Fourier modes of a field have
physical angular frequency 2*k because the fixed raw angle has period pi.
"""
import argparse
import math
import json
import numpy as np
from scipy.fft import rfft, irfft, next_fast_len
from scipy.special import beta

ANGLE = np.array([.025787485927693726, -.01396476898176856, -.009436620122505223,
                  -.004508596104744795, -.0004251855697270804,
                  .002526516656604447, .0006175430231490779])
CDEFAULT = 2 / 3 - .0000993993685275221
HEIGHT = .32


def waist(modes):
    # Scale the periodized compact-support kernel on a much finer angular grid.
    count = max(1 << 17, 16 * modes)
    phi = np.pi * np.fft.fftfreq(count)
    mask = np.abs(phi) < .022
    samples = np.zeros(count)
    samples[mask] = np.exp(-1 / (1 - (phi[mask] / .022) ** 2))
    multiplier = rfft(samples).real
    multiplier /= multiplier[0]
    norm = beta(1 / 3, 1 / 3) / 3
    unit = 1.
    f = np.zeros(modes + 1)
    for j, k in enumerate(range(1, modes + 1, 3)):
        f[k] = (-1)**j * unit * multiplier[k] / (norm * (3*j+1))
        unit *= (j+2/3)/(j+1)
    frequencies = np.arange(1, 8)
    mean = 2 * np.sum(f[frequencies] * frequencies * ANGLE)
    rho = .15 * f / (1-mean)
    rho[0] = 1 - .15*mean/(1-mean)
    width = np.zeros(8)
    width[0] = 1
    width[1:] = frequencies*ANGLE
    # Fourier multiplication by the exact seven-term clock derivative.
    fgrid = 4 * (modes+8)
    full_clock = rfft(irfft(rho, fgrid, norm='forward') *
                      irfft(width, fgrid, norm='forward'), norm='forward')
    return rho, full_clock[:modes+8]


def meridian(t, c):
    xroot = c**(1/3)
    x = xroot*np.sin(t)**2
    zco = [1.]
    for j in range(28):
        zco.append(2.25*(-c*zco[j]+(zco[j-1] if j else 0)) /
                   ((3*j+3)*(3*j+2)))
    z = np.polynomial.polynomial.polyval(x**3,zco)
    dx = 3*x*x*np.polynomial.polynomial.polyval(x**3,np.arange(1,len(zco))*zco[1:])
    V = -2*dx/3
    G = HEIGHT**2+V**2
    K = -HEIGHT**2*x*(c-x**3)*z**4/G**2
    clock = 3*xroot*np.sin(t)*np.cos(t)*np.sqrt(G)/z**2
    A = clock*z
    B = A*V/np.sqrt(G)
    return np.array([A,A*K,B,B*K])


def gaussian_jets(t, h, c, degree):
    # Cauchy coefficients on a circle about the left endpoint. At the small
    # step sizes used here the circle is far inside the analytic radial disk.
    radius = .03
    xis = np.exp(2j*np.pi*np.arange(64)/64)
    out = np.fft.fft(meridian(t+radius*xis,c),axis=1).real/64
    return out[:,:degree+1]*(h/radius)**np.arange(degree+1)


def radial_convolution(s,r,k):
    return sum(s[k-j]*r[j] for j in range(max(0,k+1-len(s)),min(k+1,len(r))))


def series_entry(a,b,k):
    return sum(a[j]*b[k-j] for j in range(max(0,k+1-len(b)),min(k+1,len(a))))


def construct(state, fclock, t, h, degree, c, limit):
    """Compute a spatially projected Taylor polynomial; limit is an FFT cutoff."""
    nodes = fclock.size
    freq = 2*np.arange(limit+1)
    radial = gaussian_jets(t,h,c,degree)
    spectra=[state]
    U,V,Ur,Vr=[],[],[],[]
    U2,V2,UrU,VrV,UVr,UrV=[],[],[],[],[],[]
    U3,UV2,VU2,V3=[],[],[],[]
    for k in range(degree):
        a,b = spectra[k]
        four = np.stack([a,b,1j*freq*a,1j*freq*b])
        u,v,ur,vr=irfft(four,nodes,norm='forward')
        U.append(u); V.append(v); Ur.append(ur); Vr.append(vr)
        for target,a1,a2 in [(U2,U,U),(V2,V,V),(UrU,Ur,U),(VrV,Vr,V),
                             (UVr,U,Vr),(UrV,Ur,V)]:
            target.append(series_entry(a1,a2,k))
        for target,a1,a2 in [(U3,U,U2),(UV2,U,V2),(VU2,V,U2),(V3,V,V2)]:
            target.append(series_entry(a1,a2,k))
        u_rhs=(radial_convolution(UrU,radial[0],k)+
               radial_convolution(VrV,radial[1],k))/fclock
        v_rhs=(radial_convolution(UVr,radial[0],k)-
               radial_convolution(UrV,radial[0],k))/fclock
        u_rhs -= radial_convolution(U,radial[2],k)+radial_convolution(U3,radial[2],k)+radial_convolution(UV2,radial[3],k)
        v_rhs += radial_convolution(V,radial[2],k)-radial_convolution(VU2,radial[2],k)-radial_convolution(V3,radial[3],k)
        nxt=rfft(np.stack([u_rhs,v_rhs]),norm='forward')[:,:limit+1]*h/(k+1)
        # Reflection at the two axes is exact in the represented polynomial.
        nxt[0]=1j*nxt[0].imag; nxt[1]=nxt[1].real
        spectra.append(nxt)
    return np.stack(spectra)


def measure(spec, clock, c, t, h, at, nodes):
    """Evaluate pointwise physical Ru,Rv and their first two material derivatives."""
    degree,_,cols=spec.shape
    freq=2j*np.arange(cols)
    val=np.tensordot(at**np.arange(degree),spec,axes=1)
    vel=np.tensordot(np.arange(1,degree)*at**np.arange(degree-1)/h,spec[1:],axes=1)
    phi=np.stack([freq**j*val for j in range(4)])
    phi_t=np.stack([freq**j*vel for j in range(3)])
    p=irfft(phi,nodes,norm='forward'); pt=irfft(phi_t,nodes,norm='forward')
    f,fr,frr=clock
    def jet(value,index):
        p0,p1,p2=value[index:index+3]
        return np.stack([p0,p1/f,p2/(f*f)-p1*fr/f**3])
    def product(x,y):
        a,b,c=x; d,e,f=y
        return np.stack([a*d,b*d+a*e,c*d+2*b*e+a*f])
    u,v=jet(p[:,0],0),jet(p[:,1],0)
    ur,vr=jet(p[:,0],1),jet(p[:,1],1)
    invc=np.stack([1/f,-fr/f**3,3*fr**2/f**5-frr/f**4])
    ut,vt=jet(pt[:,0],0),jet(pt[:,1],0)
    a,ak,b,bk=meridian(t+at*h,c)
    u2=product(u,u);v2=product(v,v)
    ru=ut-product(invc,a*product(u,ur)+ak*product(v,vr))+b*u+product(u,b*u2+bk*v2)
    rv=vt-product(invc,a*product(u,vr)-a*product(v,ur))-b*v+product(v,b*u2+bk*v2)
    return np.max(np.abs(np.stack([ru,rv])),axis=-1)


def execute(args):
    limit=args.modes; steps=args.steps; degree=args.degree; c=CDEFAULT+args.dc
    rho,F=waist(limit)
    work=next_fast_len(4*(limit+8),real=True); obs=next_fast_len(8*(limit+8),real=True)
    workclock=irfft(F,work,norm='forward')
    cang=2j*np.arange(len(F)); obsclock=irfft(np.stack([F*cang**j for j in range(3)]),obs,norm='forward')
    state=np.stack([np.zeros_like(rho),-rho]).astype(complex)
    h=np.pi/(2*steps); maximum=np.zeros((2,3)); total=np.zeros((2,3))
    for i in range(steps):
        t=i*h; poly=construct(state,workclock,t,h,degree,c,limit)
        if i % args.every == 0 or i==steps-1:
            local=np.maximum.reduce([measure(poly,obsclock,c,t,h,z,obs) for z in [0,.25,.5,.75,1]])
            maximum=np.maximum(maximum,local); total+=h*(min(args.every,steps-i) if i%args.every==0 else 0)*local
        state=poly.sum(axis=0)
    p=irfft(state,obs,norm='forward'); pr=irfft(state*(2j*np.arange(limit+1)),obs,norm='forward')
    u,v=p; ur,vr=pr; B=u/v; Bt=(ur/v-u*vr/v**2)/obsclock[0]
    a=1.149811934815 if args.dc==0 else float('nan')
    print(json.dumps(dict(modes=limit,steps=steps,degree=degree,obs_stride=args.every,
        sampled_residual_max=maximum.tolist(),sparse_strided_residual_quadrature=total.tolist(),
        qprime=a*a*max(abs(B)),qsecond_min=-a*a*max(Bt),qsecond_max=-a*a*min(Bt),
        physical_rim_mixed_derivative=max(abs(Bt)),max_clock_error=abs(F[0]-1)),default=lambda o:float(np.real(o))))


if __name__=='__main__':
    p=argparse.ArgumentParser(__doc__)
    p.add_argument('--modes',type=int,default=256)
    p.add_argument('--steps',type=int,default=350)
    p.add_argument('--degree',type=int,default=6)
    p.add_argument('--every',type=int,default=1)
    p.add_argument('--dc',type=float,default=0)
    execute(p.parse_args())
