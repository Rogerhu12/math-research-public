"""Continue the exact moving normal-marked collar into one fixed complete R395-based metric."""
import argparse
from functools import lru_cache
import hashlib
import importlib.util
import json
from math import comb
from pathlib import Path
from types import SimpleNamespace
import numpy as np


def load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


W = load('3f95_strong_waist_moving_marked_collar_jets')
F = load('3f95_r262_waist_rolled_field')
C = load('3f95_r262_waist_rolled_compensated')
R = load('3f95_r262_waist_rolled_continuation')
H = load('3f95_strong_waist_rich_long_rolled_cauchy_family')
R0 = 1.02
END_TIME = .005


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def seam(collar, angles):
    u = np.asarray(angles)
    xi, _, _, _, data = collar.coords(np.full_like(u,R0),u)
    coeff = collar.physical_latitude(xi,4)
    J = F.Jet
    x = J(xi,1.,0.)
    ell = J(coeff[0],coeff[1],2*coeff[2])
    d = J(coeff[1],2*coeff[2],6*coeff[3])
    dd = J(2*coeff[2],6*coeff[3],24*coeff[4])
    h,c = ell.sin(),ell.cos()
    w = (c*c+d*d).sqrt()
    T = [-c*x.sin(),c*x.cos(),h]
    N = [(-c*x.cos()+d*h*x.sin())/w,(-c*x.sin()-d*h*x.cos())/w,d*c/w]
    k,lam = collar.roll.k,collar.roll.lam
    e = [(-a+lam*b)/k for a,b in zip(N,F.cross(T,N))]
    normal = F.cross(e,T)
    beta = -k*((c*c+2*d*d)*h+c*dd)/(lam*w*w*w)
    A = [lam/R0*beta*beta*v for v in normal]
    rate = k/w.x
    def rows(vec,order):
        if order == 0:
            out = [p.x for p in vec]
        elif order == 1:
            out = [p.d*rate for p in vec]
        else:
            out = [(p.dd-p.d*w.d/w.x)*rate**2 for p in vec]
        return np.stack(out,axis=-1)
    gamma = data[1:].T-collar.roll.center
    names = ([gamma,R0*rows(T,0),R0*rows(T,1)],
             [rows(e,j) for j in range(3)],[rows(A,j) for j in range(3)])
    shape = (lam/R0)*np.stack((beta.x**2,beta.x,np.ones_like(u)),axis=-1)
    return names,(gamma,rows(e,0),rows(T,0),rows(normal,0),shape)


def produce(directory, mode, angles, cells, end, time_intervals):
    tensors = []
    steps = []
    for j in range(time_intervals+1):
        parameter = END_TIME*j/time_intervals
        collar = W.MovingCollar(parameter)
        u = 2*np.pi*np.arange(angles)/angles
        _, table = seam(collar,u)
        class FixedSeam:
            k,lam = collar.roll.k,collar.roll.lam
            @staticmethod
            def seam(a):
                ix = int(round(a*angles/(2*np.pi)))%angles
                if abs(a-u[ix])>2e-13:
                    raise ValueError('cached seam queried outside the physical ODE grid')
                return tuple(v[ix] for v in table)
        prior = C.module
        C.module = lambda name: SimpleNamespace(Rolled=FixedSeam) if name=='3f95_r262_waist_rolled_seam_jets' else prior(name)
        out = directory/('time-%02d'%j)
        try:
            receipt = C.run(mode,angles,.00025,end,cells,out)
        finally:
            C.module = prior
        path = out/f'compensated-m{mode}.npz'
        with np.load(path,allow_pickle=False) as f:
            rs = f['radii']
            if tensors and not np.array_equal(radii,rs):
                raise ValueError('radial partitions differ across time')
            radii = rs
            tensors.append(f['coeff'])
        steps.append(receipt['field'])
        print(json.dumps(dict(stage='moving-shoulder-node',parameter=parameter,archive=steps[-1],rhs=receipt['evaluations'])),flush=True)
    merged = directory/'physical.npz'
    np.savez_compressed(merged,coeff=np.stack(tensors),radii=radii,duration=END_TIME,
                        source=sha(__file__),collar=sha(W.__file__),ode=sha(C.__file__),
                        raw_nodes=np.asarray(steps),metric='original-R395-outside-four-initial-normal-marks')
    return merged


class PhaseShoulder(F.Shoulder):
    def __init__(self,collar,radii,co):
        self.collar,self.radii,self.co = collar,radii,co
    def angles(self,u):
        u = np.atleast_1d(np.asarray(u,float))
        freq = np.arange(self.co.shape[2])
        E = np.exp(1j*u[:,None]*freq);E[:,1:] *= 2
        data,_ = seam(self.collar,u)
        return data,[E*(1j*freq)**j for j in range(3)]


class PhaseFamily:
    def __init__(self,path):
        with np.load(path,allow_pickle=False) as f:
            if (str(f['source'])!=sha(__file__) or str(f['collar'])!=sha(W.__file__) or str(f['ode'])!=sha(C.__file__)
                    or float(f['duration'])!=END_TIME or str(f['metric'])!='original-R395-outside-four-initial-normal-marks'):
                raise ValueError('source or motion law differs')
            self.radii,self.coeff = f['radii'],f['coeff']
        if (len(self.coeff)<2 or self.coeff.shape[1]!=len(self.radii) or self.coeff.shape[2]!=3
                or self.coeff.shape[-1]!=3 or np.any(self.coeff[:,0]) or np.any(np.diff(self.radii)<=0)
                or self.radii[0]!=R0 or not R0<self.radii[-1]<1.12):
            raise ValueError('incomplete clamped shoulder state')
        self.background = H.Whole(H.S.Basic(),'fixed-normal-marks')
        self.original = self.background.original
        self.m = self.background.m
        self.flat,self.rf,self.bs,self.width = self.m.flat,self.m.rf,self.m.bs,self.m.width
        self.rb = self.radii[-1]
        self.identity = dict(parent=self.background.physical,metric=self.original.metric_id,
                             evaluator=sha(__file__),physical_archive=sha(path),collar=sha(W.__file__),continuation=sha(H.__file__),
                             position_basis='exact moving collar plus radial H5, full Cartesian Fourier, all-node temporal polynomial')
        self.physical = H.S.identity(self.identity)
    @lru_cache(maxsize=16)
    def state(self,h):
        v = float(h/(np.pi/3))
        if not -1e-13<=v<=1+1e-13: raise ValueError('phase outside the complete motion')
        v = np.clip(v,0.,1.)
        n = len(self.coeff)-1
        nodes = np.arange(n+1,dtype=float)/n
        exact = np.where(nodes==v)[0]
        if len(exact):
            c = self.coeff[exact[0]]
        else:
            weights = np.asarray([(-1)**j*comb(n,j) for j in range(n+1)])/(v-nodes)
            c = np.tensordot(weights/weights.sum(),self.coeff,axes=1)
        f = H.Whole.__new__(H.Whole)
        f.__dict__ = self.background.__dict__.copy()
        f.collar = W.MovingCollar(END_TIME*v)
        part = PhaseShoulder(f.collar,self.radii,c)
        f.rb = self.rb;f.sleeves = [part,part]
        return f
    def six(self,j,x,u,h=0.):
        return self.state(float(h)).six(j,x,u,h)


def load_family(archive):
    return PhaseFamily(archive)


def observe(f,nr,nu,nt):
    ang = 2*np.pi*(np.arange(nu)+.337)/nu
    rads = f.radii
    rr = np.unique(np.r_[rads,rads[:-1]+.2113248654*np.diff(rads),rads[:-1]+.7886751346*np.diff(rads)])
    metric = R.WaistMetric()
    truth = np.asarray([metric.parts(r) for r in rr])
    for hi in range(nt):
        h = np.pi/3*hi/(nt-1)
        state = f.state(float(h));part=state.sleeves[0]
        angular = part.angles(ang)
        direct = np.stack(state.collar.bare(np.array([R0]),ang)[0])[:,0]
        cuff = float(abs(part.jets(R0,angular)-direct).max())
        if cuff>4e-11:raise ArithmeticError(('actual moving six-jet joint',h,cuff))
        peak = cur = 0.;lo = np.inf;at = None
        for r,(er,gu,_,K) in zip(rr,truth):
            _,V,U,A,B,D = part.jets(r,angular)
            J = np.stack((V,U),axis=-2)
            I = J@J.swapaxes(-1,-2)
            Vn=V/er;Un=U/gu
            E=np.sum(Vn*Vn,axis=-1)-1;Ff=np.sum(Vn*Un,axis=-1);G=np.sum(Un*Un,axis=-1)-1
            value=(abs(E+G)+np.hypot(E-G,2*Ff))/2
            idx=np.argmax(value)
            if value[idx]>peak:peak=float(value[idx]);at=(float(r),float(ang[idx]))
            N = np.cross(V,U);N/=np.linalg.norm(N,axis=-1)[:,None]
            l,m,q=[np.sum(N*z,axis=-1) for z in (A,B,D)]
            ii=np.stack((l,m,m,q),axis=-1).reshape(I.shape)
            inv=np.linalg.inv(np.linalg.cholesky(I))
            eig=np.linalg.eigvalsh(inv@ii@inv.swapaxes(-1,-2))
            cur=max(cur,float(abs(eig).max()))
            if K>1e-10:lo=min(lo,float(eig[:,0].min()))
        print(json.dumps(dict(stage='entire-shoulder-observation',phase=h,points=[len(rr),nu],gram=peak,location=at,
                              curvature=cur,positive_K_minimum_oriented_eigenvalue=lo,seam=cuff)),flush=True)


def complete(f,nr,nu,nt):
    # Full nonlinear observations and a direct check of all six native chart seams.
    whole=H.phase_score(f,nr,nu,nt)
    seam_check=H.H.checks(f)
    if max(seam_check['adjacent_position'],seam_check['arclength_first_and_all_seconds'])>2e-9 or seam_check['analytic_six_fd']>3e-5:
        raise ArithmeticError(('complete physical seams or derivatives',seam_check))
    print(json.dumps(dict(stage='complete-moving-six-chart',physical=f.physical,identity=f.identity,
                          observed=whole,joins=seam_check)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('directory',type=Path)
    p.add_argument('--mode',type=int,default=36);p.add_argument('--angles',type=int,default=160)
    p.add_argument('--cells',type=int,default=80);p.add_argument('--end',type=float,default=1.04)
    p.add_argument('--time-intervals',type=int,default=4);p.add_argument('--observe',type=int,default=0)
    p.add_argument('--whole',action='store_true')
    a=p.parse_args()
    if not 1<=a.time_intervals<=12:raise ValueError('temporal interpolation interval count')
    path=a.directory/'physical.npz' if a.observe else produce(a.directory,a.mode,a.angles,a.cells,a.end,a.time_intervals)
    f=load_family(path);observe(f,3*a.cells+1,a.observe or 263,2*a.time_intervals+1)
    if a.whole:complete(f,29,79,9)
