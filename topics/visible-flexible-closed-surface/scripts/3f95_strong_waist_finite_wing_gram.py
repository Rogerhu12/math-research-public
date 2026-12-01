"""All-angle, all-time Gram enclosure of a finite polynomial inner-wing position."""
import argparse
import hashlib
import json
import mmap
import shutil
import tempfile
import zipfile
from math import comb
from pathlib import Path

import mpmath as mp
import numpy as np

iv = mp.iv
iv.dps = 60
TARGET = 'b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db'


def fraction(a,b=1):
    return iv.mpf(int(a))/int(b)


def scalar(t):
    x = float(t.mid)
    for candidate in (x, np.nextafter(x,np.inf), np.nextafter(x,-np.inf)):
        if np.isfinite(candidate) and abs(t-iv.mpf(float(candidate))).b < iv.mpf('2e-16') * max(1,abs(candidate)):
            return float(candidate)
    raise ArithmeticError('basis scalar conversion')


def archived(path):
    digest=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):
            digest.update(b)
    return digest.hexdigest()


def radial_target(x,lower):
    root=iv.sqrt(2-x*x)
    y=-x*root
    r=1+fraction(3,4)*y+fraction(1,5)*y**6
    rp=-2*(1-x*x)/root*(fraction(3,4)+fraction(6,5)*y**5)
    if lower:
        z=200*x/9
        fp=fraction(9,100)*(fraction(5,2)*z**4-3*z**5+z**6)
    else:
        fp=2*x-fraction(9,200)
    return rp**2+(fraction(5,4)*fp)**2,r**2


class Grid:
    def __init__(self,radial,angular,temporal,td,modes):
        if angular<8 or angular&(angular-1) or angular>32768 or td>32 or modes>=angular//2:
            raise ValueError('unsupported FFT/order')
        self.nr,self.na,self.nt=radial,angular,temporal
        self.z=[(1-iv.cos(iv.pi*j/radial))/2 for j in range(radial+1)]
        self.bs=[np.array([[scalar(comb(d,k)*(1-z)**(d-k)*z**k)
                           for k in range(d+1)] for z in self.z]) for d in (4,5)]
        self.clock=np.array([[scalar(iv.cos(iv.pi*(l*j)/temporal)) for l in range(td+1)]
                             for j in range(temporal+1)])
        self.tw={}
        for ell in range(1,angular.bit_length()):
            n=1<<ell
            self.tw[n]=np.array([complex(scalar(iv.cos(2*iv.pi*j/n)),scalar(iv.sin(2*iv.pi*j/n)))
                                for j in range(n//2)])
        self.rev=np.array([int(format(j,'0'+str(angular.bit_length()-1)+'b')[::-1],2) for j in range(angular)])
        rad=1-(12*iv.pi/(2*radial))**2/2
        az=1-(2*modes*iv.pi/angular)**2/2
        tim=1-(2*td*iv.pi/(2*temporal))**2/2
        if min(float(t.a) for t in (rad,az,tim))<=0:
            raise ValueError('increase the norming grid')
        self.factor=float((1/(rad*az*tim)).b)*(1+2e-15)

    def synthesis(self,coef):
        # Positive-sign, unnormalized radix-two DFT of explicitly Hermitian coefficients.
        n=self.na;m=coef.shape[-2]-1
        shape=coef.shape[:-2]+(n,3)
        f=np.zeros(shape,complex)
        f[...,0,:]=coef[...,0,:].real
        f[...,1:m+1,:]=coef[...,1:,:]
        f[...,-m:,:]=coef[...,m:0:-1,:].conj()
        f=f[...,self.rev,:].copy()
        for n2,w in self.tw.items():
            b=f.reshape(f.shape[:-2]+(-1,n2,3))
            even=b[...,:n2//2,:].copy()
            odd=b[...,n2//2:,:]*w[:,None]
            b[...,:n2//2,:]=even+odd
            b[...,n2//2:,:]=even-odd
        return f.real


def controls(c,i,scale):
    # c=l,radial trace,3 radial derivatives,Fourier frequency,Cartesian axis.
    p,v,a=np.moveaxis(c[:,i],1,0)
    q,w,b=np.moveaxis(c[:,i+1],1,0)
    h=1./scale
    px=np.stack((p,p+h*v/5,p+2*h*v/5+h*h*a/20,q-2*h*w/5+h*h*b/20,q-h*w/5,q),axis=1)
    delta=q-p
    vx=np.stack((v,v+h*a/4,5*scale*delta-2*(v+w)+h*(b-a)/4,w-h*b/4,w),axis=1)
    freq=np.arange(p.shape[-2])
    ux=px*(1j*freq[:,None])
    # Absolute summation majorants include all derivative-control cancellation operands,
    # all Chebyshev coefficients, and both sides of the Hermitian Fourier expansion.
    z=lambda x: abs(x.real)+abs(x.imag)
    vp=5*scale*z(delta)+3*(z(v)+z(w))+h*(z(a)+z(b))
    up=freq[:,None]*(z(p)+z(q)+h*(z(v)+z(w))+h*h*(z(a)+z(b)))
    V=max(1.,2*np.max(np.sum(vp,axis=(0,1))))
    U=max(1.,2*np.max(np.sum(up,axis=(0,1))))
    return vx,ux,V,U


def certify(path,args):
    scratch=tempfile.TemporaryDirectory(dir=path.parent)
    mapped=Path(scratch.name)/'c.npy'
    with zipfile.ZipFile(path) as archive, archive.open('c.npy') as src, mapped.open('wb') as dest:
        shutil.copyfileobj(src,dest,1<<20)
    c=np.load(mapped,mmap_mode='r',allow_pickle=False)
    with np.load(path,allow_pickle=False) as f:
        scale=int(f['radial_divisor']);last=int(f['last']);td=int(f['time_degree']);modes=int(f['modes'])
        if (str(f['g'])!=TARGET or c.dtype!=np.complex128 or c.shape!=(td+1,last+1,3,modes+1,3)
            or modes<1 or scale<200 or scale>10000 or scale%200 or last/scale>.85):
            raise ValueError('field identity or range')
    g=Grid(*args.grid,td,modes)
    end=last if args.end is None else min(args.end,last)
    start=args.start
    maxima=0.;sample_peak=0.;point_lower=0.;point_site=None;worst=None;worst_cell=None
    # For |w-center|<=1/5 we have |w|<=1.05, |sqrt(2-w²)|>=sqrt(.8975).
    # Hence |r|<11 and |r'|<128 by the displayed radial formulas.
    # The piecewise polynomial z'² has degree at most 12 and is kept entire.
    ratio=5*fraction(1,2*scale)
    taylor=float((16384*ratio**9/(1-ratio)).b)*(1+2e-15)
    for i in range(start,end):
        if not np.isfinite(c[:,i:i+2]).all():
            raise ValueError('nonfinite cell')
        vx,ux,V,U=controls(c,i,scale)
        if i%8==0 and hasattr(c._mmap,'madvise'):
            c._mmap.madvise(mmap.MADV_DONTNEED)
        lower=(200*(i+1)<=9*scale)
        if 200*i<9*scale<200*(i+1):
            raise ValueError('a material breakpoint crosses a radial cell')
        cell=iv.mpf([fraction(i,scale).a,fraction(i+1,scale).b])
        E,G=radial_target(cell,lower)
        e0=np.nextafter(float(E.a),-np.inf);g0=np.nextafter(float(G.a),-np.inf)
        if min(e0,g0)<=0:
            raise ArithmeticError('nonpositive diagonal lower bound')
        base=np.array([[scalar(v) for v in radial_target((i+z)/scale,lower)] for z in g.z])
        local=0.;loc=None
        for begin in range(0,g.nt+1,args.time_batch):
            clock=g.clock[begin:begin+args.time_batch]
            def synth(ctrl,bb):
                # Every sum in clock and in bb has at most 33 and 6 terms respectively.
                timed=(clock@ctrl.reshape(td+1,-1)).reshape((len(clock),)+ctrl.shape[1:])
                projected=(bb@timed.reshape(len(clock),len(ctrl[0]),-1)).reshape(len(clock),g.nr+1,modes+1,3)
                return g.synthesis(projected)
            dv=synth(vx,g.bs[0]);du=synth(ux,g.bs[1])
            ee=(np.sum(dv*dv,axis=-1)-base[None,:,0,None])/e0
            ff=np.sum(dv*du,axis=-1)/np.sqrt(e0*g0)
            gg=(np.sum(du*du,axis=-1)-base[None,:,1,None])/g0
            val=(abs(ee+gg)+np.sqrt((ee-gg)**2+4*ff**2))/2
            where=np.unravel_index(val.argmax(),val.shape)
            if val[where]>local:
                local=float(val[where]);loc=[i,int(where[1]),int(where[2]),int(where[0])+begin]
        # Each individual Cartesian partial is bounded by V or U. The fixed
        # rounded basis entries have error <=2e-16, all products and sums are
        # binary64, with <=33(time),6(radial),15(radix) successive operations.
        # Each complex butterfly has <=10 real units of roundoff plus the
        # certified twiddle error. The two separate Hermite formulae above give
        # component error <=1e-12 times their absolute majorant, including
        # relative error in the positive majorant sums (at most 524k entries).
        # Below, norm <=sqrt(3) times the component cap, hence each dot-product
        # error <=7e-12 times the product. Doubling to 2e-11 covers conversion
        # of g and final real arithmetic. The matrix of absolute component
        # errors is majorized entrywise by a positive rank-one matrix whose
        # spectral norm equals the sum of its two diagonal entries.
        arithmetic=2e-11*(V*V/e0+U*U/g0+2/min(e0,g0))
        inflation=max(float(E.b)/e0,float(G.b)/g0)*(1+3e-15)
        witness=max(0.,(local-arithmetic)/inflation)*(1-3e-15)
        if witness>point_lower: point_lower,point_site=witness,loc
        rem=taylor/min(e0,g0)
        bound=(g.factor*(local+arithmetic+rem)+rem)*(1+3e-15)
        if local>sample_peak: sample_peak,worst=local,loc
        if bound>maxima: maxima,worst_cell=bound,i
        if i==start or (i+1)%args.print_every==0:
            print(json.dumps(dict(stage='finite-wing-cell-cover',cell=i,from_cell=start,through_cell=i,
                maximum=maxima,sampled=sample_peak,arithmetic=arithmetic,scales=[V,U],
                norming=g.factor)),flush=True)
    if start<0 or end<=start: raise ValueError('empty or negative cover')
    print(json.dumps(dict(stage='finite-wing-domain-cover',archive=archived(path),source=archived(Path(__file__)),
        g=TARGET,from_cell=start,to_cell=end,scale=scale,complete=(start==0 and end==last),
        domain=[start/scale,end/scale],grid=args.grid,upper=maxima,worst_cell=worst_cell,
        sample_unrounded=sample_peak,where=worst,point_lower=point_lower,point_site=point_site,norming=g.factor)),flush=True)
    del c
    scratch.cleanup()


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path',type=Path)
    p.add_argument('--grid',nargs=3,type=int,default=(40,2048,61))
    p.add_argument('--start',type=int,default=0);p.add_argument('--end',type=int)
    p.add_argument('--time-batch',type=int,default=2);p.add_argument('--print-every',type=int,default=8)
    o=p.parse_args();certify(o.path,o)
