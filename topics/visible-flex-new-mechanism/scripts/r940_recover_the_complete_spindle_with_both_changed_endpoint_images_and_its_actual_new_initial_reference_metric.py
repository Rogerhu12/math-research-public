"""One physical spindle family with the initial and terminal deformations and the new induced metric."""
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import sys
import time
import numpy as np
from scipy.spatial import cKDTree

import r940_restore_both_the_forty_middle_spindle_source_controls_and_the_terminal_spatial_metric_change_as_one_moving_surface as middle
import r940_join_the_actual_initial_spindle_and_all_eight_registered_immersions_on_common_material_quadratures_before_varying_the_reference as paired

prior=middle.endpoint
tm=prior.terminal
core=middle.core


def parent_definition(cfg):
    raw=(Path(__file__).resolve().parents[1]/cfg['parent_config']).read_bytes()
    header=b'blob '+str(len(raw)).encode()+b'\0'
    if hashlib.sha1(header+raw).hexdigest()!=cfg['parent_blob']:
        raise ArithmeticError('The parent configuration changed')
    return json.loads(raw)


class Reference:
    def __init__(self,movie):
        self.movie=movie

    def eval(self,x,u,second=True):
        return self.movie.eval(0.,x,u,second)

    @property
    def hard(self):
        return self.movie.hard(0.)[:2]


class Movie:
    def __init__(self,cfg,src):
        self.parent=middle.Movie(parent_definition(cfg),src)
        self.ts=self.parent.ts;self.clearance=self.parent.clearance;self.initial=Reference(self)
        self.ends=[]
        for j,name in enumerate(cfg['endpoint_members']):
            rec=middle.read(Path(src)/name);fs=[];co=[];bound=Fraction(0)
            for C,e,v,r,d,a in zip(*(rec[k] for k in ('center','axis','direction','radius','degree','co')),strict=True):
                if a==0:continue
                f=tm.Field(C,e,v,r,d)
                if Fraction(float(C[2]))-Fraction(float(r))<=Fraction(52,1000):raise ArithmeticError('Support meets waist')
                if j==0 and prior.norm_upper(C)+Fraction(float(r))>=Fraction(1780275,1000000):
                    raise ArithmeticError('An active initial ball is not strictly inside the diameter sphere')
                unit=prior.norm_upper(e)*prior.norm_upper(v)**int(d)
                bound+=abs(Fraction(float(a)))*unit*(1 if d==1 else Fraction(3,16))
                fs.append(f);co.append(a)
            if not 0<bound<Fraction(1,4):raise ArithmeticError('The spatial pair exceeded the derivative budget')
            self.ends.append((fs,np.asarray(co),bound))
        self._cache=None

    def hard(self,t):
        return self.parent.hard(t)

    def weights(self,t):
        if not self.ts[0]<=t<=self.ts[-1]:raise ValueError('Outside the physical movie')
        if self._cache is not None and t==self._cache[0]:return self._cache[1]
        if t>=self.ts[1] and t<=self.ts[-2]:return None
        first=t<self.ts[1]
        index=0 if first else 1
        fields,co,_=self.ends[index];sm=tm.combined.early.base.full.base.smooth
        phase=(self.ts[1]-t)/(self.ts[1]-self.ts[0]) if first else (t-self.ts[-2])/(self.ts[-1]-self.ts[-2])
        H=self.hard(t);cap,rem=self.clearance(H[:2],1.49,.723,192,29)
        C=np.array([f.center for f in fields]);r=np.array([f.r for f in fields])
        room=np.minimum(cKDTree(cap).query(C)[0]-rem,cKDTree(H[0]).query(C)[0])-r
        w=np.array([float(sm((v-.0003)/.0004)) for v in room])*float(sm(phase))
        self._cache=(t,(fields,co*w,w))
        return self._cache[1]

    def eval(self,t,x,u,second=True):
        F=self.parent.eval(t,x,u,True)
        q=self.weights(t)
        if q is not None:
            fields,co,_=q
            W,N=tm.apply(core.pack(F),F['N'],fields,co);form,_,_=core.area.forms(W,N)
            F.update(form,frame=form['T'],I=form['G'])
        if not second:F.pop('acc',None)
        return F


def registered(cfg,src):
    bare=Movie(cfg,src)
    return paired.material.MaterialMovie(paired.material.MaterialMovie(bare,Path(src)/cfg['four_stage_material']),
                                        Path(src)/cfg['independent_fifth_material'])


def main(cfg,src,out):
    tic=time.perf_counter()
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=Movie(pc,src);tagged=paired.material.MaterialMovie(paired.material.MaterialMovie(M,src/pc['four_stage_material']),
                                                       src/pc['independent_fifth_material'])
    diagnostics=[]
    for endpoint,(new_name,old_name) in enumerate(cfg['audit_pairs']):
        j=0 if endpoint==0 else 8
        A=middle.read(src/new_name);B=middle.read(src/old_name)
        diff=np.max(abs(A['W']-B['W'])/(1+abs(B['W'])),axis=(0,2))
        ids=np.unique(np.r_[np.argsort(diff)[-17:],np.linspace(0,len(diff)-1,13,dtype=int)])
        q=A['x'][ids];u=A['u'][ids]
        at=tagged.eval(M.ts[j],q,u,True)
        W=core.pack(at);delta=np.max(abs(W-A['W'][:,ids])/(1+abs(A['W'][:,ids])),axis=(1,2))
        if max(delta)>2.e-7 or not np.all(M.weights(M.ts[j])[2]==1):raise ArithmeticError(('Changed endpoint',j,delta.tolist()))
        if j==0:
            I=M.initial.eval(q,u,True)['G']
            if np.max(abs(I-A['G'][ids])/(1+abs(A['G'][ids])))>2.e-8:raise ArithmeticError('The published reference is not the new initial metric')
        diagnostics.append(dict(index=j,points=len(ids),delta=delta.tolist(),largest_new_jet_change=float(diff.max())))
    for t in (M.ts[1]/2,M.ts[1],M.ts[3],M.ts[-2],(M.ts[-1]+M.ts[-2])/2):
        F=tagged.eval(t,q[:3],u[:3],True)
        if not np.isfinite(core.pack(F)).all():raise ArithmeticError('Non-finite intermediate true second jet')
    summary=dict(anchors=diagnostics,initial_and_terminal_DV=[float(q[2]) for q in M.ends],
                 exact_rational_DV=[str(q[2]) for q in M.ends],active_fields=[len(q[0]) for q in M.ends],
                 diameter_upper='3.56055',measured_seconds=time.perf_counter()-tic)
    print('REGISTERED_CHANGING_REFERENCE_MOVIE',json.dumps(summary),flush=True)
    (out/'summary.json').write_text(json.dumps(summary,allow_nan=False))


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
