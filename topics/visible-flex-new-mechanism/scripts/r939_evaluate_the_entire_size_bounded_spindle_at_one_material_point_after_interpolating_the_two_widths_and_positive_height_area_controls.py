"""Evaluate the continuous spindle family after compact physical area corrections."""
import json
import sys
import time
from fractions import Fraction
from pathlib import Path
import numpy as np
import r939_protect_the_current_complete_spindle_cap_before_each_spatial_substep_after_any_preceding_horizontal_pose_change as parent
import r939_correct_the_measured_closed_spindle_area_with_two_independent_spatial_widths_and_a_positive_vertical_coordinate_inside_both_hard_collars as shape


def smooth(x):
    x=np.clip(x,0,1)
    return x*x*x*(10+x*(-15+6*x))


def positive_speed(grid,vector):
    """Bound the cardinal spline and its first derivative with exact dyadic coefficients."""
    Q=Fraction
    knots=[Q(float(z)) for z in [grid[0]]*5+list(grid)+[grid[-1]]*5]
    x,y,z=([Q(0)]*3+[Q(float(v)) for v in part]+[Q(0)]*3 for part in np.split(vector,3))
    dx=min(1+v for v in x);dy=min(1+v for v in y)
    dz=min(1+5*(z[i+1]-z[i])/(knots[i+6]-knots[i+1]) for i in range(len(z)-1))
    if min(dx,dy,dz)<=0:raise ValueError('The physical coordinate map lost its certified positive directional speed')
    return [str(v) for v in (dx,dy,dz)]


def pack(F):
    H=F['acc'];return np.stack((F['X'],F['T'][:,0],F['T'][:,1],H[:,0,0],H[:,0,1],H[:,1,1]))


class Movie:
    def __init__(self,cfg,folder):
        self.parent=parent.Movie(cfg,folder);self.initial=self.parent.initial
        self.ts=np.asarray(cfg['shared_read']['times'])
        self.groups=[];self.bounds=[];self.grid=list(cfg['compact_area_family']['grid'])
        n=len(self.grid)-2
        self.pad=cfg['compact_area_family']['pad']
        self.cover=1.49*.723/58+1.49*np.sin(.723)*np.pi/192
        for group in cfg['compact_area_family']['groups']:
            C=np.zeros((len(self.ts),3*n));report=[]
            for row in group:
                with np.load(Path(folder)/row['file']) as d:
                    idx=int(d['index']);v=d['coeff']
                    if idx==0 or float(d['time'])!=self.ts[idx] or list(d['grid'])!=self.grid or float(d['cap_pad'])!=self.pad:
                        raise ValueError('Saved physical layer and movie coordinate systems disagree')
                    if row['isotropic']:v=np.r_[v,v,0*v]
                    C[idx]=v;report.append((idx,positive_speed(self.grid,v)))
            self.groups.append(C);self.bounds.append(report)
        self._last=None

    def hard(self,t):
        return self.parent.hard(t)

    def controls(self,t):
        if self._last is not None and self._last[0]==t:return self._last[1]
        if not self.ts[0]<=t<=self.ts[-1]:raise ValueError('Time outside the original movie interval')
        j=min(max(np.searchsorted(self.ts,t,side='right')-1,0),len(self.ts)-2)
        s=smooth((t-self.ts[j])/(self.ts[j+1]-self.ts[j]))
        cs=[(1-s)*C[j]+s*C[j+1] for C in self.groups]
        if any(np.any(c) for c in cs):
            # The cap lies above this entire height band whenever the multiplier is nonzero.
            z=self.hard(t)[0][192*29:,2]
            alpha=smooth((np.min(z)-self.cover-self.grid[-1])/self.pad)
            cs=[alpha*c for c in cs]
        self._last=t,cs
        return cs

    def eval(self,t,x,u,second=True):
        F=self.parent.eval(t,x,u,True)
        for coeff in self.controls(t):
            if not np.any(coeff):continue
            W=pack(F);b=shape.basis(W[0,:,2],self.grid);n=shape.normals(W[0],F['N'],b,coeff)
            W=shape.increment(W,b,coeff);fields,_,_=shape.first.forms(W,n)
            F.update(fields);F['frame']=F['T'];F['I']=F['G']
        if not second:F.pop('acc',None)
        return F


def main(cfg,src,out):
    clock=time.perf_counter();M=Movie(cfg,src);rows=[]
    for row in cfg['compact_area_family']['audit']:
        with np.load(src/row['file']) as z:
            ids=np.unique(np.linspace(0,len(z['x'])-1,11).astype(int));x,u=z['x'][ids],z['u'][ids]
            target=z['W'][:,ids];N=z['N'][ids];Ks=z['K'][ids]
        t=M.ts[row['index']];F=M.eval(t,x,u);W=pack(F)
        err=np.max(abs(W-target),axis=(1,2))
        normal=np.max(abs(F['N']-N)); bend=np.max(abs(F['K']-Ks))
        if err.max()>3e-7 or normal>1e-8 or bend>3e-6:raise ArithmeticError((t,err,normal,bend))
        rows.append(dict(t=float(t),points=len(ids),jet_error=err.tolist(),normal=normal,curvature=bend))
    result=dict(seconds=time.perf_counter()-clock,positive_speeds=M.bounds,audits=rows)
    (out/'summary.json').write_text(json.dumps(result,allow_nan=False))
    print('REGISTERED_AREA_FAMILY',json.dumps(result),flush=True)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
