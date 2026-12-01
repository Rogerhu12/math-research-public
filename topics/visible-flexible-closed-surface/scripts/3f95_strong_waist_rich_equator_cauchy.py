"""Build a physical Cauchy band at a fitted waist's outer equator.

The active radial metric is the exact angular mean of the separately frozen
Cartesian reference. The numerical angular mean uses more points than twice
the literal maximum Fourier degree. All defect observations use the position
and the analytic derivatives of the saved quintic/Fourier interpolant.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly, CubicSpline


def load_module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name+'.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


W = load_module('3f95_short_waist_complete_metric_jets')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dot(a, b):
    return np.einsum('...i,...i->...', a, b)


def norm(a):
    return np.linalg.norm(a, axis=-1)


class FittedMetric:
    def __init__(self, waist, chart):
        self.waist = waist
        self.chart = chart
        self.sign = 1 if chart == 0 else -1
        count = 2*max(4,len(waist.reference[0].ks))+5
        self.u = 2*np.pi*np.arange(count)/count

    def x(self, t):
        return t if self.chart == 0 else 1-t

    def length(self, t):
        t = np.atleast_1d(t)
        # The mathematical parameter is the integral of sqrt(E). These nodes
        # and quadrature only evaluate that integral for the numerical archive.
        mesh = np.unique(np.r_[0.,t,np.linspace(0.,max(t),max(2,int(4096*max(t))+1))])
        l,r = mesh[:-1],mesh[1:]
        a,w = np.polynomial.legendre.leggauss(6)
        nodes = ((l+r)[:,None]+(r-l)[:,None]*a)/2
        if not len(l): return np.zeros_like(t)
        speed = np.concatenate([np.sqrt(self.jets(x)[:,0]) for x in np.array_split(nodes.ravel(),max(1,len(l)//12))])
        sums = np.r_[0.,np.cumsum((r-l)/2*(speed.reshape(nodes.shape)@w))]
        return sums[np.searchsorted(mesh,t)]

    def jets(self, t):
        t = np.atleast_1d(t)
        y = self.waist._jets(self.chart,self.x(t),self.u,0.,self.waist.reference,False)
        _,v,u,a,b,d = np.moveaxis(y,-2,0)
        mean = lambda z: z.mean(axis=1)
        E,G = mean(dot(v,v)),mean(dot(u,u))
        Et = self.sign*2*mean(dot(v,a))
        Gt = self.sign*2*mean(dot(u,b))
        Gtt = 2*mean(dot(b,b)-dot(a,d))
        f = np.sqrt(G)
        fs = Gt/(2*f*np.sqrt(E))
        K = (Et*Gt/E+Gt**2/G-2*Gtt)/(4*E*G)
        return np.stack((E,Et,f,fs,K),axis=-1)


def uniform_equator(waist, u, f):
    dense = max(2048,16*len(waist.field[0].ks),8*len(u))
    t = np.linspace(0.,2*np.pi,dense+1)
    orig = waist.jets(0,[0.],t,0.)[0]
    speed = norm(orig[:,2])
    speed[-1] = speed[0]
    spline = CubicSpline(t,speed,bc_type='periodic')
    arc = spline.antiderivative()
    origin = arc(0.)
    lengths = arc(t)-origin
    targets = u*lengths[-1]/(2*np.pi)
    a = np.interp(targets,lengths,t)
    for _ in range(4):
        a -= (arc(a)-origin-targets)/spline(a)
    xyz = waist.jets(0,[0.],a,0.)[0]
    center = orig[:-1,0].mean(axis=0)
    scale = 2*np.pi*f/lengths[-1]
    return center+scale*(xyz[:,0]-center),xyz[:,1],scale


class Front:
    def __init__(self, metric, curve, transverse, count, modes, end):
        self.count,self.modes = count,modes
        self.k = np.fft.fftfreq(count)*count
        self.mask = abs(self.k)<=modes
        self.u = 2*np.pi*np.arange(count)/count
        self.metric = metric
        # The dense table is a propagation approximation. Independent observation
        # recomputes the original mean directly from the fixed reference jets.
        t = np.linspace(0.,end,max(513,int(end*4096)+1))
        data = np.concatenate([metric.jets(v) for v in np.array_split(t,16)])
        self.approx = CubicSpline(t,data,axis=0)
        E,Et,f,fs,K = data[0]
        X = self.proj(curve)
        U = self.proj(X,1)
        T = U/norm(U)[:,None]
        Tu = self.proj(T,1)
        Tu -= dot(Tu,T)[:,None]*T
        k2 = dot(Tu,Tu)
        if np.min(k2-fs*fs)<=0:
            raise ValueError('initial curve has insufficient spherical tangent speed')
        binormal = np.cross(T,Tu)/np.sqrt(k2)[:,None]
        orient = np.sign(dot(transverse,binormal).mean())
        if orient == 0:
            raise ValueError('missing transverse orientation at equator')
        e = -fs*Tu/k2[:,None]+orient*np.sqrt(1-fs**2/k2)[:,None]*binormal
        n = np.cross(e,T)
        b = dot(self.proj(e,1),n)/f
        c = dot(Tu,n)/f
        if np.min(abs(c))<.015 or np.min(c)*np.max(c)<=0:
            raise ValueError('characteristic starting equator')
        self.sign = np.sign(c.mean())
        self.initial = self.pack(b,c,X,e,T,n)
        self.equal_speed_error = float(np.max(abs(norm(U)/f-1)))

    def proj(self,x,d=0):
        shape = (self.count,)+(1,)*(x.ndim-1)
        mult = ((1j*self.k)**d*self.mask).reshape(shape)
        return np.fft.ifft(np.fft.fft(x,axis=0)*mult,axis=0).real

    @staticmethod
    def pack(b,c,X,e,T,n):
        return np.column_stack((b,c,X,e,T,n)).ravel()

    def rhs(self,t,Y,position_jets=False):
        b,c,X,e,T,n = np.split(Y.reshape(self.count,14),[1,2,5,8,11],axis=1)
        if np.min(self.sign*c)<.003:
            raise ArithmeticError(('characteristic bound',float(t),float(np.min(self.sign*c))))
        E,Et,f,fs,K = self.approx(t)
        a = (K+b*b)/c
        g = np.sqrt(E)
        if position_jets:
            return np.stack([self.proj(X),g*self.proj(e),
                             Et/(2*g)*self.proj(e)+E*self.proj(a*n)])
        db = (self.proj(a,1)-2*fs*b)/f
        dc = (self.proj(b,1)+fs*(a-c))/f
        dy = self.pack(db,dc,e,a*n,b*n,-a*e-b*T)
        return (g*self.proj(dy.reshape(self.count,14))).ravel()

    def solve(self,times,step):
        ode = solve_ivp(self.rhs,(times[0],times[-1]),self.initial,
                        method='DOP853',rtol=7e-11,atol=2e-12,max_step=step,t_eval=times)
        if not ode.success:
            raise ArithmeticError(ode.message)
        pos = np.stack([self.rhs(t,y,True) for t,y in zip(ode.t,ode.y.T)])
        return np.fft.rfft(pos,axis=2)[:,:,:self.modes+1]/self.count


class Band:
    def __init__(self, times, coefficients, metric=None):
        self.metric = metric
        self.p = BPoly.from_derivatives(times, coefficients)
        self.degree = coefficients.shape[2]-1

    def jets(self,t,u):
        k = np.arange(self.degree+1)
        expo = np.exp(1j*np.outer(u,k))
        expo[:,1:] *= 2
        t = np.atleast_1d(t)
        locations = self.metric.length(t) if self.metric is not None else t
        out = []
        for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            out.append(np.einsum('tkc,uk->tuc',self.p(locations,nu=i),expo*((1j*k)**j),
                                 optimize=True).real)
        if self.metric is not None:
            E,Et = self.metric.jets(t)[:,:2].T
            vr = out[1]
            out[1] = np.sqrt(E)[:,None,None]*vr
            out[3] = E[:,None,None]*out[3]+(Et/(2*np.sqrt(E)))[:,None,None]*vr
            out[4] = np.sqrt(E)[:,None,None]*out[4]
        return np.stack(out,axis=-2)


def observe(band,metric,t,u):
    peak = curvature = 0.
    where = []
    for sub in np.array_split(t,max(1,len(t)//16)):
        p,v,w,a,b,d = np.moveaxis(band.jets(sub,u),-2,0)
        E,_,f,_,_ = metric.jets(sub).T
        A,B,C = dot(v,v),dot(v,w),dot(w,w)
        re,rf,rg = A/E[:,None]-1,B/np.sqrt(E)[:,None]/f[:,None],C/f[:,None]**2-1
        res = (abs(re+rg)+np.hypot(re-rg,2*rf))/2
        ij = np.unravel_index(np.argmax(res),res.shape)
        if res[ij]>peak:
            peak = float(res[ij])
            where = [float(sub[ij[0]]),float(u[ij[1]])]
        n = np.cross(v,w)
        n /= norm(n)[...,None]
        l,m,h = dot(n,a),dot(n,b),dot(n,d)
        det = A*C-B*B
        tr = (C*l-2*B*m+A*h)/det
        cur = .5*(abs(tr)+np.sqrt(np.maximum(tr*tr-4*(l*h-m*m)/det,0.)))
        curvature = max(curvature,float(cur.max()))
    return dict(sample_spectral_peak=peak,sample_curvature=curvature,where=where)


def fixture():
    class Cylinder:
        def jets(self,t):
            x = np.atleast_1d(t)
            return np.broadcast_to([1.,0.,1.,0.,0.],(len(x),5))
    u = 2*np.pi*np.arange(72)/72
    z = np.zeros_like(u)
    curve = np.column_stack((np.cos(u),np.sin(u),z))
    direction = np.column_stack((z,z,z+1.))
    t = np.linspace(0,.125,9)
    model = Front(Cylinder(),curve,direction,len(u),12,t[-1])
    band = Band(t,model.solve(t,.005))
    obs = observe(band,Cylinder(),np.linspace(0,.125,31),u+.0124)
    P = band.jets(t,u)[:,:,0]
    err = np.max(abs(P-(curve[None,:,:]+t[:,None,None]*direction[None,:,:])))
    if err>1e-11 or obs['sample_spectral_peak']>3e-11 or abs(obs['sample_curvature']-1)>2e-9:
        raise ValueError((err,obs))
    print(json.dumps(dict(stage='cylinder-equator-two-jet-fixture',position_error=err,**obs)),flush=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('parent',nargs='?',type=Path)
    p.add_argument('reference',nargs='?',type=Path)
    p.add_argument('--out',type=Path)
    p.add_argument('--fixture',action='store_true')
    p.add_argument('--modes',type=int,default=72)
    p.add_argument('--angles',type=int,default=320)
    p.add_argument('--end',type=float,default=.09)
    p.add_argument('--cells',type=int,default=72)
    p.add_argument('--step',type=float,default=.001)
    o = p.parse_args()
    if o.fixture:
        return fixture()
    if not o.parent or not o.reference or not o.out or o.angles<3*o.modes+5 or not 0<o.end<1:
        p.error('supply an actual field and reference, output, and a dealiased grid')
    o.out.mkdir(parents=True,exist_ok=True)
    family = W.Waist(o.parent,o.reference)
    u = 2*np.pi*np.arange(o.angles)/o.angles
    common = FittedMetric(family,0)
    X,V,ratio = uniform_equator(family,u,common.jets([0.])[0,2])
    output = []
    common_initial = None
    for chart in (0,5):
        metric = FittedMetric(family,chart)
        front = Front(metric,X,V if chart==0 else -V,o.angles,o.modes,o.end)
        times = np.linspace(0,o.end,o.cells+1)
        coeff = front.solve(times,o.step)
        E,Et = metric.jets(times)[:,:2].T
        coeff[:,2] = coeff[:,2]/E[:,None,None]-coeff[:,1]*(Et/(2*E**2))[:,None,None]
        coeff[:,1] /= np.sqrt(E)[:,None,None]
        orientation = np.array([1.,-1.,1.])[:,None,None]
        if common_initial is None:
            common_initial = coeff[0].copy()
        else:
            coeff[0] = common_initial*orientation
        arclength = metric.length(times)
        path = o.out/f'chart-{chart}.npz'
        np.savez(path,t=times,arclength=arclength,coefficient=coeff,chart=chart,parent=family.field_id,
                 reference=family.metric_id,parent_archive=sha(o.parent),
                 reference_archive=sha(o.reference),scale=ratio,
                 angular_registration='same rescaled equator arclength, origin u=0')
        band = Band(arclength,coeff,metric)
        obs = observe(band,metric,np.unique(np.r_[times,(times[:-1]*.63+times[1:]*.37)]),
                      2*np.pi*(np.arange(2*o.angles+7)+.287)/(2*o.angles+7))
        output.append((chart,band))
        print(json.dumps(dict(stage='actual-rich-equatorial-Cauchy-band',chart=chart,
              parent=family.field_id,reference=family.metric_id,archive=sha(path),
              scaled_equator=ratio,initial_speed_error=front.equal_speed_error,**obs)),flush=True)
    top,lower = [np.load(o.out/f'chart-{j}.npz')['coefficient'][0] for j in (0,5)]
    exact = np.array_equal(top,lower*np.array([1,-1,1])[:,None,None])
    if not exact:
        raise ArithmeticError('the signed arclength knot jets differ')
    a,b = [Band(band.p.x, np.load(o.out/f'chart-{chart}.npz')['coefficient']).jets([0.],u)[0] for chart,band in output]
    signs = np.array([1,-1,1,1,-1,1])
    print(json.dumps(dict(stage='actual-rich-equator-common-signed-arclength-seam',identical_signed_knot_coefficients=exact, floating_jet_maxima=np.max(abs(a-signs[None,:,None]*b),
                      axis=(0,2)).tolist())),flush=True)


if __name__=='__main__':
    main()

