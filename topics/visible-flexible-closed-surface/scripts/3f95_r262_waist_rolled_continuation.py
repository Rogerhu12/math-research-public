"""Filtered physical continuation from the true rolled material cuff, for diagnosis."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import solve_ivp


def load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class WaistMetric:
    """Polynomials in t=(r-r0)/L. All derivatives below are physical r derivatives."""
    def __init__(self):
        self.r0 = 1.02
        self.length = .1
        R = 1.12
        eps2 = 1 / (2 * 400 ** 2)
        p = R ** 4
        v, d, dd = p*R/3, p*3*self.length, p*(96/5)/R*self.length**2
        c = Polynomial([0, 0, 0, 10*v-4*d+dd/2, -15*v+7*d-dd, 6*v-3*d+dd/2])
        r = Polynomial([self.r0,self.length])
        self.E = 1 + eps2 * (c.deriv()/self.length)**2
        self.G = r*r + 9*eps2*c*c
        E, G = self.E, self.G
        ep, gp, gpp = E.deriv()/self.length, G.deriv()/self.length, G.deriv(2)/self.length**2
        self.N = G*ep*gp + E*(gp*gp - 2*G*gpp)
        self.Gp = gp

    def parts(self, r):
        t = (r-self.r0)/self.length
        e, g = self.E(t), self.G(t)
        return np.sqrt(e), np.sqrt(g), self.Gp(t)/(2*np.sqrt(e*g)), self.N(t)/(4*e*e*g*g)


def run(mode, samples, delta, threshold, end, archive=None, radial_cells=96):
    if not 1.02 < end <= 1.12:
        raise ValueError('Target end outside the R395 upper annulus.')
    if samples < 4 * mode + 1:
        raise ValueError('Need fine angular grid for nonlinear products.')
    rolled = load('3f95_r262_waist_rolled_seam_jets').Rolled()
    metric = WaistMetric()
    u = 2*np.pi*np.arange(samples)/samples
    k = np.fft.fftfreq(samples) * samples
    filtr = (abs(k) <= mode)
    def derivative(a):
        return np.fft.ifft(np.fft.fft(a, axis=0)*(1j*k*filtr)[:,None], axis=0).real
    def project(a):
        return np.fft.ifft(np.fft.fft(a,axis=0)*filtr[:,None],axis=0).real
    seam = [rolled.seam(ang) for ang in u]
    pos,e,T,n,shape = (np.asarray(x) for x in zip(*seam))
    first = np.c_[shape[:,1:3],pos,e,T,n]
    def decompose(r, v):
        b,c=v[:,:1],v[:,1:2]
        sqrtE,f,fs,K = metric.parts(r)
        a=(K+b*b)/c
        return sqrtE,f,fs,K,a,b,c,v[:,5:8],v[:,8:11],v[:,11:14]
    def ode(r, vec):
        v=vec.reshape(samples,14)
        sqrtE,f,fs,K,a,b,c,e,T,n=decompose(r,v)
        da,db=derivative(a),derivative(b)
        return project(sqrtE*np.column_stack(((da-2*fs*b)/f,(db+fs*(a-c))/f,e,a*n,b*n,-a*e-b*T))).ravel()
    def singular(r, vec):
        return float(np.min(vec.reshape(samples,14)[:,1])-threshold)
    singular.terminal=True
    singular.direction=-1
    start=metric.r0
    asked=[1.02,1.025,1.03,1.04,1.05,1.06,1.067,1.075,1.085,1.095,1.105,1.115,1.12]
    targets=np.linspace(start,end,radial_cells+1)
    stations=sorted({r for r in asked if r<=end}|{end}|(set(targets) if archive else set()))
    sol=solve_ivp(ode,(start,end),first.ravel(),method='DOP853',rtol=5e-10,atol=2e-12,
                  max_step=delta,events=singular,t_eval=stations)
    if not sol.success: raise RuntimeError(sol.message)
    outputs=list(zip(sol.t,sol.y.T))
    if len(sol.t_events[0]):
        outputs.append((sol.t_events[0][0],sol.y_events[0][0]))
    stop=float(outputs[-1][0])
    def summarize(r, values):
        v=values.reshape(samples,14)
        sqrtE,f,fs,K,a,b,c,e,T,n=decompose(r,v)
        principal=(np.abs(a+c)+np.hypot(a-c,2*b))*.5
        vu=derivative(v[:,2:5])
        geom=np.column_stack((np.sum(e*e,1)-1,np.sum(T*T,1)-1,np.sum(n*n,1)-1,
                              np.sum(e*T,1),np.sum(e*n,1),np.sum(T*n,1)))
        return {'r':r,'target_K':float(K),'angular_II_min':float(c.min()),
                'max_principal':float(principal.max()),
                'position_u_defect':float(abs(vu-f*T).max()),
                'frame_u_defect':float(max(abs(derivative(e)-fs*T-f*b*n).max(),abs(derivative(T)+fs*e-f*c*n).max())),
                'normalized_gram_defect':float(max(abs(np.sum(vu*vu,1)/f**2-1).max(),abs(np.sum(vu*e,1)/f).max(),
                                                   abs(np.sum(e*e,1)-1).max())),
                'orthonormal_defect':float(abs(geom).max())}
    if archive is not None:
        if stop!=end:
            raise RuntimeError('Physical archive requires full requested radial interval')
        archive=Path(archive)
        archive.mkdir(parents=True,exist_ok=True)
        position_rows=[]
        aa0=shape[:,:1]*n
        lookup={float(r):v.reshape(samples,14) for r,v in outputs}
        for r in targets:
            v=lookup[r]
            sqrtE,f,fs,K,aa,bb,cc,ev,Tv,nv=decompose(r,v)
            dr=r-start
            Ep=metric.E.deriv()((r-start)/metric.length)/metric.length
            jets=(v[:,2:5]-pos-dr*e-.5*dr**2*aa0,
                  sqrtE*ev-e-dr*aa0,Ep/(2*sqrtE)*ev+sqrtE**2*aa*nv-aa0)
            co=np.fft.rfft(np.array(jets),axis=1)[:,:mode+1]/samples
            if r==start:
                if np.max(abs(co))>2e-14: raise ValueError('Incorrect two-jet seam')
                co[:]=0
            position_rows.append(co)
        np.savez_compressed(archive/f'rolled-m{mode}.npz',radii=targets,coeff=np.array(position_rows),
                            source=np.array([rolled.k,rolled.lam,metric.r0,samples,mode]))
    return dict(modes=mode,samples=samples,end=stop,stop_reason=sol.message,function_evaluations=sol.nfev,
                observations=[summarize(r, values) for r, values in outputs if r in asked or r==stop])


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--modes',type=int,nargs='+',default=[18,30,42])
    parser.add_argument('--samples',type=int,default=192)
    parser.add_argument('--max-step',type=float,default=.00025)
    parser.add_argument('--archive',type=Path)
    parser.add_argument('--radial-cells',type=int,default=96)
    parser.add_argument('--end',type=float,default=1.12)
    parser.add_argument('--minimum-c',type=float,default=.008)
    args=parser.parse_args()
    for m in args.modes:
        print(json.dumps(run(m,args.samples,args.max_step,args.minimum_c,args.end,args.archive,args.radial_cells)),flush=True)
