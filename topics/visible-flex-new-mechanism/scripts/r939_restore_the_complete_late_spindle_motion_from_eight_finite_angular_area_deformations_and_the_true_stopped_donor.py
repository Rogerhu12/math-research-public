"""Compose recovered single-direction physical area coefficients on the entire size-bounded spindle movie."""
import json,sys,time
from pathlib import Path
import numpy as np
import r939_evaluate_the_entire_size_bounded_spindle_at_one_material_point_after_interpolating_the_two_widths_and_positive_height_area_controls as parent
import r939_enclose_the_full_area_of_a_single_direction_spindle_deformation_from_its_cartesian_angular_and_height_derivatives as geo
import r939_move_all_free_horizontal_spindle_sections_to_a_measured_whole_area_level_at_fixed_true_polar_geometry_and_control_all_four_bending_and_spectral_layouts as first


class Movie:
    def __init__(self,cfg,src):
        self.parent=parent.Movie(cfg,src);self.initial=self.parent.initial;self.ts=self.parent.ts;self.records=[];self._last=None
        for row in cfg['single_axis_family']['groups']:
            with np.load(Path(src)/row['file']) as f:
                j=int(f['index']);e=f['axis'];C=f['coeff'];grid=f['grid']
                U=geo.PhysicalBasis(grid,bool(e[2]))
                if 'frequencies' in f:
                    extra=6 if e[2] else 5
                    expected=(*U.freq,extra,-extra)
                    if tuple(f['frequencies'])!=expected:raise ValueError('Angular basis changed')
                    U.freq=expected;U.n=U.radial*len(expected)
                if not 0<j<len(self.ts) or self.ts[j]!=float(f['time']) or U.exact_speed(C,e)<=0:raise ValueError('Invalid single-axis movie member')
                self.records.append((j,U,C,e))
    def hard(self,t):
        return self.parent.hard(t)
    def weights(self,t):
        if self._last is not None and self._last[0]==t:return self._last[1]
        if not self.ts[0]<=t<=self.ts[-1]:raise ValueError('Time outside the retained family')
        i=np.clip(np.searchsorted(self.ts,t,side='right')-1,0,len(self.ts)-2)
        w=parent.smooth((t-self.ts[i])/(self.ts[i+1]-self.ts[i]))
        hats=np.zeros(len(self.ts));hats[i]=1-w;hats[i+1]=w
        support=[hats[j] for j,_,_,_ in self.records]
        if any(support):
            cap=self.hard(t)[0][192*29:,2];cover=self.parent.cover
            # If the shortest material cap-to-cut clearance is small, the ambient map must be the identity.
            support=[v*float(parent.smooth((np.min(cap)-cover-U.grid[-1])/.012)) if v else 0. for v,(_,U,_,_) in zip(support,self.records)]
        self._last=t,support
        return support
    def eval(self,t,x,u,second=True):
        F=self.parent.eval(t,x,u,True)
        for scale,(_,U,c,e) in zip(self.weights(t),self.records):
            if not scale:continue
            W=parent.pack(F);cc=scale*c
            _,N=geo.scalar_normal(U,W[0],F['N'],e,cc)
            W=W+np.stack([v@cc for v in U.jets(W)])[:,:,None]*e
            data,_,_=first.forms(W,N);F.update(data);F['frame']=F['T'];F['I']=F['G']
        if not second:F.pop('acc',None)
        return F


def main(cfg,src,out):
    start=time.perf_counter();M=Movie(cfg,src);audit=[]
    for q in cfg['single_axis_family']['audit']:
        j=q['index'];f=np.load(src/q['file'])
        ids=np.unique(np.linspace(0,len(f['x'])-1,13).astype(int));Y=M.eval(M.ts[j],f['x'][ids],f['u'][ids])
        d=float(abs(parent.pack(Y)-f['W'][:,ids]).max());n=float(abs(Y['N']-f['N'][ids]).max());k=float(abs(Y['K']-f['K'][ids]).max())
        if d>3e-7 or n>1e-8 or k>3e-6:raise ArithmeticError((j,d,n,k))
        audit.append(dict(index=j,points=len(ids),actual_weight=M.weights(M.ts[j]),jets=d,normal=n,curvature=k))
    report=dict(seconds=time.perf_counter()-start,records=[(j,str(U.exact_speed(c,e))) for j,U,c,e in M.records],audits=audit)
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False));print('REGISTERED_SINGLE_AREA_FAMILY',json.dumps(report),flush=True)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
