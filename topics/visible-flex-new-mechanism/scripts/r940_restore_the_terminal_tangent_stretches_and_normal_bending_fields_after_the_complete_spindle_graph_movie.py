"""Restore the measured terminal ambient deformation as a continuous family in spatial C2."""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json
import sys
import time

import numpy as np
from scipy.spatial import cKDTree
import r940_measure_finite_ambient_stretch_and_curvature_on_the_complete_latest_spindle_from_the_two_actual_material_metrics as terminal

core=terminal.core
combined=terminal.combined
read=combined.read_np
Q=Fraction


def norm_upper(v):
    a=sum(Q(float(x))**2 for x in v)
    scale=1<<92
    return Q(isqrt((a.numerator*scale*scale)//a.denominator)+1,scale)


class Movie:
    def __init__(self,cfg,src,parent=None):
        self.parent=combined.Movie(cfg,src) if parent is None else parent
        self.ts=self.parent.ts
        self.initial=self.parent.initial
        self.clearance=self.parent.clearance
        self._cache=None
        record=read(Path(src)/cfg['terminal_stretch_fields'])
        if float(record['time'])!=self.ts[-1]:
            raise ValueError('Wrong terminal physical pose')
        self.fields=[]
        coefficients=[]
        bound=Q(0)
        for C,e,v,r,d,a in zip(*(record[k] for k in ('center','axis','direction','radius','degree','co')),strict=True):
            if not np.isfinite(a):raise ValueError('Invalid coefficient')
            if a==0:continue
            f=terminal.Field(C,e,v,r,d)
            if Q(float(C[2]))-Q(float(r))<=Q(52,1000):
                raise ArithmeticError('The support reaches the protected waist')
            self.fields.append(f)
            coefficients.append(a)
            bound+=abs(Q(float(a)))*norm_upper(e)*norm_upper(v)**int(d)*(1 if d==1 else Q(3,16))
        self.coefficients=np.array(coefficients)
        self.bound=bound
        if not 0<bound<Q(24,100):raise ArithmeticError('The joint deformation exceeds its derivative budget')
        self.centers=np.array([f.center for f in self.fields])
        self.radii=np.array([f.r for f in self.fields])

    def hard(self,t):
        return self.parent.hard(t)

    def weights(self,t):
        if not self.ts[0]<=t<=self.ts[-1]:raise ValueError('Time outside the physical movie')
        if self._cache is not None and self._cache[0]==t:return self._cache[1]
        smooth=combined.early.base.full.base.smooth
        if t<=self.ts[-2]:
            a=np.zeros(len(self.fields))
        else:
            hard=self.parent.hard(t)
            points,rem=self.clearance(hard[:2],1.49,.723,192,29)
            cover=cKDTree(points).query(self.centers)[0]-rem
            donor=cKDTree(hard[0]).query(self.centers)[0]
            margin=np.minimum(cover,donor)-self.radii
            # Apply smooth to scalars because the parent's scalar cutoff also serves whole poses.
            protection=np.array([float(smooth((d-.0003)/.0004)) for d in margin])
            a=protection*float(smooth((t-self.ts[-2])/(self.ts[-1]-self.ts[-2])))
        self._cache=(t,a)
        return a

    def eval(self,t,x,u,second=True):
        F=self.parent.eval(t,x,u,True)
        a=self.weights(t)*self.coefficients
        if np.any(a):
            W,N=terminal.apply(core.pack(F),F['N'],self.fields,a)
            form,_,_=core.area.forms(W,N)
            F.update(form,frame=form['T'],I=form['G'])
        if not second:F.pop('acc',None)
        return F


def main(cfg,src,out):
    started=time.perf_counter()
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=Movie(pc,src)
    ref=read(src/'accepted-spatial-metric-and-curvature-bare-shell-8.npz')
    coords=ref['coordinate']
    near=cKDTree(ref['W'][0]).query(M.centers)[1]
    ids=np.unique(np.r_[near,np.argsort(abs(ref['K']).max(axis=1))[-7:],np.linspace(0,len(coords)-1,13,dtype=int)])
    compare=M.eval(M.ts[-1],coords[ids,0],coords[ids,1],True)
    w=core.pack(compare)
    error=np.max(abs(w-ref['W'][:,ids])/(1+abs(ref['W'][:,ids])),axis=(1,2))
    kerr=float(np.max(abs(compare['K']-ref['K'][ids])))
    if not np.all(M.weights(M.ts[-1])==1) or max(max(error),kerr)>2.e-7:
        raise ArithmeticError(('The accepted transformation changed',error.tolist(),kerr,M.weights(M.ts[-1]).tolist()))
    stages=[]
    sub=coords[ids[::max(len(ids)//5,1)]]
    for t in (M.ts[0],M.ts[3],M.ts[-2],.75*M.ts[-2]+.25*M.ts[-1],.25*M.ts[-2]+.75*M.ts[-1]):
        a=M.weights(t);q=M.eval(t,sub[:,0],sub[:,1],True)
        if not np.isfinite(core.pack(q)).all() or (t<=M.ts[-2] and np.any(a)):
            raise ArithmeticError('The terminal layer failed its time support')
        stages.append(dict(t=float(t),range=[float(a.min()),float(a.max())]))
    summary=dict(complete=True,linear=sum(f.degree==1 for f in M.fields),quadratic=sum(f.degree==2 for f in M.fields),
                 derivative_upper_fraction=str(M.bound),derivative_upper=float(M.bound),endpoint_points=len(ids),
                 maximum_scaled_error_by_jet=error.tolist(),maximum_curvature_error=kerr,time_checks=stages,
                 elapsed_seconds=time.perf_counter()-started)
    (out/'summary.json').write_text(json.dumps(summary,allow_nan=False))
    print('REGISTERED_COMPLETE_TERMINAL_STRETCH',json.dumps(summary),flush=True)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
