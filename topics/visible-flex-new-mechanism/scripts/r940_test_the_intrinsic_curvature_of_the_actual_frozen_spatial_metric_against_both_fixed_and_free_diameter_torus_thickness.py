"""Use only the true frozen metric to test the curvature required by a complete thick torus."""
import json
import math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from flint import arb,ctx

ctx.prec=125


def number(a):
    p,q=float(a).as_integer_ratio()
    return arb(p)/q


def krange(d,ex):
    x,b,z=d[0];xu,bu,zu=d[1];xv,bv,zv=d[2];xuu,buu,zuu=d[3];xuv,buv,zuv=d[4];xvv,bvv,zvv=d[5]
    a=ex(x);c=ex(z)
    w=(a*xv-bu)/c
    v=(b*w-c*zu)/a
    wu=(a*(xuv+xu*xv)-buu)/c-w*zu
    wv=(a*(xvv+xv*xv)-buv)/c-w*zv
    vu=(bu*w+b*wu-c*(zuu+zu*zu))/a-v*xu
    return (vu-wv)/(a*c)


def freqs(n):return np.rint(np.fft.fftfreq(n)*n).astype(int)


def atlas(c,p=None):
    n,m=c.shape[:2];a,b=freqs(n),freqs(m)
    mult=[np.ones((n,m)),(2j*np.pi*a)[:,None],(2j*np.pi*b)[None,:],
          (-(2*np.pi*a)**2)[:,None],-(2*np.pi)**2*a[:,None]*b[None,:],(-(2*np.pi*b)**2)[None,:]]
    if p is not None:
        f=np.exp(2j*np.pi*(a[:,None]*p[0]+b[None,:]*p[1]))
        return [np.einsum('ij,ijk->k',f*v,c,optimize=True).real for v in mult]
    nn,mm=max(270,n*3),max(170,m*3);out=[]
    for v in mult:
        work=np.zeros((nn,mm,3),dtype=complex)
        work[np.ix_(a%nn,b%mm)]=c*v[:,:,None]
        f=np.fft.ifft2(work,axes=(0,1),norm='forward').real
        out.append(f.transpose(2,0,1))
    return out


def enclosure(c,xy):
    n,m=c.shape[:2];a,b=freqs(n),freqs(m);pi2=2*arb.pi()
    t0=arb(xy[0])/2**30;t1=arb(xy[1])/2**30
    sn={};cs={};d=[[arb(0) for _ in range(3)] for _ in range(6)]
    for i,k0 in enumerate(a):
        for j,k1 in enumerate(b):
            k=int(k0);l=int(k1);u,v=pi2*k,pi2*l
            arg=pi2*(k*t0+l*t1);co=arg.cos();si=arg.sin()
            for h,z in enumerate(c[i,j]):
                x=number(z.real);y=number(z.imag);val=x*co-y*si;imag=x*si+y*co
                z6=[val,-u*imag,-v*imag,-u*u*val,-u*v*val,-v*v*val]
                for q in range(6):d[q][h]+=z6[q]
    return krange(d,lambda s:s.exp())


def area_lower(c):
    n,m=c.shape[:2];a,b=freqs(n),freqs(m);tab={}
    for i,k in enumerate(a):
        for j,l in enumerate(b):
            z=c[i,j];re=(number(z[0].real)+number(z[2].real))/2
            im=(number(z[0].imag)+number(z[2].imag))/2
            for key,y in [((int(k),int(l)),im),((-int(k),-int(l)),-im)]:
                old=tab.get(key,(arb(0),arb(0)));tab[key]=(old[0]+re,old[1]+y)
    h=tab.pop((0,0))[0]
    spread=arb(0);variance=arb(0)
    for x,y in tab.values():
        v=x*x+y*y
        spread+=abs(x)+abs(y)
        variance+=v
    return h.exp()*(1+(-spread).exp()*variance/2)


def float_bound(a,up):
    k=float(a.upper() if up else a.lower())
    while not ((number(k)>=a) if up else (number(k)<=a)):
        k=float(np.nextafter(k,np.inf if up else -np.inf))
    return k


def main():
    # Each file defines its own metric by its stored binary Fourier coefficients.
    candidates=list(Path('saved-frozen').rglob('complete-torus-world-affinities-and-one-free-analytic-two-dimensional-metric.npz'))
    candidates+=list(Path('saved-frozen').rglob('complete-torus-directional-contraction-with-both-initial-and-terminal-shapes-free.npz'))
    if not candidates:raise RuntimeError('no fixed analytic common metric supplied')
    out=[]
    for path in candidates:
        z=np.load(path);c=z['common_log_cholesky'];values=atlas(c);K=krange(values,np.exp)
        aa=area_lower(c);area=float_bound(aa,False);signed=[]
        for sign in (1,-1):
            flat=np.argsort((sign*K).ravel())[:5]
            best=None
            for ind in flat:
                guess=np.array(np.unravel_index(ind,K.shape))/K.shape
                s=minimize(lambda p:float(sign*krange(atlas(c,p),np.exp)),guess,method='Nelder-Mead',
                    options=dict(xatol=1e-11,fatol=1e-11,maxiter=140))
                k=tuple(int(v) for v in np.rint((s.x%1)*2**30))
                if best is None or s.fun<best[0]:best=(s.fun,k)
            k=best[1];v=enclosure(c,k)
            signed.append(dict(numerators=k,den=2**30,low=float_bound(v,False),high=float_bound(v,True),interval=str(v)))
        hi=max(abs(signed[0]['high']) if signed[0]['high']<0 else 0.,max(0.,signed[1]['low']))
        Klo=number(hi);ta=aa*Klo;rad=arb(948)/1000
        out.append(dict(name=path.name,shape=list(c.shape),area_lower=area,area_numerical=float(np.exp(values[0][0]+values[0][2]).mean()),
            directed_extreme_sites=signed,max_abs_curvature_lower=hi,work_radius=.948,
            selected_working_radius_impossible=bool(rad*rad*Klo>1),
            whole_torus_area_times_maxk_lower=float_bound(ta,False),
            every_initial_diameter_impossible=bool(ta>144*arb.pi())))
        Path('true-frozen-torus-metric-curvature-and-scale-free-thickness-screen.json').write_text(json.dumps(out))
        print('EXACT POINT AND AREA '+json.dumps(out[-1],separators=(',',':')),flush=True)
        if (out[-1]['selected_working_radius_impossible'] or out[-1]['every_initial_diameter_impossible']):
            import r940_compare_real_metric_disc_areas_to_both_curvature_bounds_in_a_complete_normal_tube as boxes
            area_test=boxes.inspect(c,signed,area)
            out[-1]['disc_area_best']=area_test['best']
            Path(path.stem+'-directed-all-frozen-metric-disc-boxes.json').write_text(json.dumps(area_test))
    Path('true-frozen-torus-metric-curvature-and-scale-free-thickness-screen.json').write_text(json.dumps(out))
    print('RESULT '+json.dumps(dict(targets=out),separators=(',',':')),flush=True)
if __name__=='__main__':main()
