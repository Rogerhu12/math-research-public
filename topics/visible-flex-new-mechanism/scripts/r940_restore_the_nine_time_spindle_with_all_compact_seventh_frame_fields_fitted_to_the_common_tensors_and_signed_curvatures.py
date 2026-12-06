"""Reconstruct all compact seventh-time physical groups after the true two-time spindle registration."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy.spatial import cKDTree
import r940_restore_the_two_active_nine_time_spindle_frames_with_their_actual_spatial_and_material_source_changes_at_every_time as base

endpoint,tm,core=base.endpoint,base.tm,base.core


class Movie:
    def __init__(self,cfg,src,material=False):
        parent=endpoint.parent_definition(cfg)
        self.parent=base.registered(parent,src) if material else base.Movie(parent,src)
        self.ts=self.parent.ts;self.initial=endpoint.Reference(self);self.clearance=self.parent.clearance
        self.groups=[base.previous.coefficients(src,[None,name],False)[8] for name in cfg['seventh_spatial_groups']]
        self.cache=None
        if not all(float(w)<.5 for _,_,w in self.groups):raise ArithmeticError('Unbounded spatial differential')

    def hard(self,t):return self.parent.hard(t)

    def active(self,t):
        if self.cache is not None and self.cache[0]==t:return self.cache[1]
        window=base.weight(t,self.ts);out=[]
        if window is not None and window[0]==7:
            H=self.hard(t);cap,rem=self.clearance(H[:2],1.49,.723,192,29);tree=cKDTree(cap);waist=cKDTree(H[0])
            sm=tm.combined.early.base.full.base.smooth
            for f,c,_ in self.groups:
                if not f:continue
                C=np.stack([q.center for q in f]);room=np.minimum(tree.query(C)[0]-rem,waist.query(C)[0])-np.array([q.r for q in f])
                g=np.array([float(sm((r-.0001)/.0005)) for r in room])
                if np.any(g):out.append((f,c*(g*window[1]),g))
        self.cache=t,out;return out

    def eval(self,t,x,u,second=True):
        groups=self.active(t)
        if not groups:return self.parent.eval(t,x,u,second)
        F=self.parent.eval(t,x,u,True);W=core.pack(F);N=F['N']
        for f,c,g in groups:W,N=tm.apply(W,N,f,c)
        vals,_,_=core.area.forms(W,N);F.update(vals,frame=vals['T'],I=vals['G'])
        if not second:F.pop('acc',None)
        return F


def registered(cfg,src):return Movie(cfg,src,material=True)


def main(cfg,src,out):
    tic=time.perf_counter();pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=registered(pc,src);t=M.ts[7];records=[]
    for k,name in enumerate(cfg['checks']):
        with np.load(src/name) as d:
            ids=np.unique(np.r_[np.linspace(0,len(d['x'])-1,21,dtype=int),np.argsort(abs(d['K']).max(axis=1))[-11:]])
            x,u,W=d['x'][ids],d['u'][ids],d['W'][:,ids]
        got=core.pack(M.eval(t,x,u,True));err=np.abs(got-W)/(1+abs(W));records.append(dict(points=len(ids),max_error=float(err.max())))
        if err.max()>2.e-7:raise ArithmeticError('The complete registered jets disagree with the selected physical fields')
    if any(np.min(g)!=1 for _,_,g in M.active(t)):raise ArithmeticError('The true hard support suppresses an accepted coefficient')
    for j in (0,1,2,3,4,5,6,8):
        if M.active(M.ts[j]):raise ArithmeticError('An unrelated time was spatially altered')
    for j in (6,7):
        m=(M.ts[j]+M.ts[j+1])/2
        if not np.isfinite(core.pack(M.eval(m,x[:8],u[:8],True))).all():raise ArithmeticError('Nonfinite time interpolation')
    row=dict(records=records,seconds=time.perf_counter()-tic,bounds=[float(t[2]) for t in M.groups],unchanged_anchors=[0,1,2,3,4,5,6,8])
    (out/'summary.json').write_text(json.dumps(row));print('REGISTERED_WHOLE_SEVENTH_PHYSICAL_GROUPS',json.dumps(row),flush=True)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
