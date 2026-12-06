"""A complete physical spindle movie with compact fields localized by the actual times of its metric obstruction."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy.spatial import cKDTree
import r940_restore_the_nine_time_spindle_with_all_compact_seventh_frame_fields_fitted_to_the_common_tensors_and_signed_curvatures as original

core=original.core


class Movie(original.Movie):
    def __init__(self,cfg,src,material=False):
        pc=original.endpoint.parent_definition(cfg)
        self.parent=original.registered(pc,src) if material else original.Movie(pc,src)
        self.ts=self.parent.ts;self.initial=original.endpoint.Reference(self);self.clearance=self.parent.clearance
        self.a,self.b=map(float,self.ts[3:5]);self.middle=.5*(self.a+self.b);self.cache=None
        self.groups=[original.base.previous.coefficients(src,[None,p],False)[8] for p in cfg['interior_spatial_groups']]
        if self.middle!=cfg['interior_time']:raise ArithmeticError('Mismatched interior time')

    def active(self,t):
        if not self.a<t<self.b:return []
        if self.cache is not None and self.cache[0]==t:return self.cache[1]
        hard=self.hard(t);cap,fill=self.clearance(hard[:2],1.49,.723,192,29)
        tree=cKDTree(cap);other=cKDTree(hard[0]);sm=original.tm.combined.early.base.full.base.smooth
        w=float(sm((t-self.a)/(self.middle-self.a) if t<=self.middle else (self.b-t)/(self.b-self.middle)))
        out=[]
        for fields,c,_ in self.groups:
            C=np.stack([f.center for f in fields]);R=np.array([f.r for f in fields])
            gap=np.minimum(tree.query(C)[0]-fill,other.query(C)[0])-R
            guard=np.array([float(sm((r-.0001)/.0005)) for r in gap])
            if np.any(guard):out.append((fields,w*guard*c,guard))
        self.cache=t,out
        return out


def registered(cfg,src):return Movie(cfg,src,material=True)


def main(cfg,src,out):
    tic=time.perf_counter();pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=registered(pc,src);t=M.middle;rows=[]
    if any(M.active(t0) for t0 in M.ts):raise ArithmeticError('Original anchor changed')
    if not all(np.all(g==1) for _,_,g in M.active(t)):raise ArithmeticError('Unexpected true hard-cap cutoff at the new anchor')
    for path in cfg['checks']:
        with np.load(src/path) as a:
            ids=np.unique(np.r_[np.linspace(0,len(a['x'])-1,22,dtype=int),np.argsort(abs(a['K']).max(axis=1))[-10:]])
            x,u=a['x'][ids],a['u'][ids];raw=a['W'][:,ids]
        W=core.pack(M.eval(t,x,u,True));err=float(np.max(abs(W-raw)/(1+abs(raw))))
        if err>2e-7:raise ArithmeticError('Restored interior material jet changed')
        rows.append(dict(points=len(x),relative_error=err))
    neighbors=[]
    for newt in ((M.a+t)/2,(t+M.b)/2):
        W=core.pack(M.eval(newt,x[:12],u[:12],True))
        if not np.isfinite(W).all():raise ArithmeticError('New temporal interpolation is singular')
        neighbors.append(dict(time=newt,points=W.shape[1],max_abs=float(abs(W).max())))
    result=dict(rows=rows,neighbors=neighbors,bounds=[str(q[2]) for q in M.groups],seconds=time.perf_counter()-tic)
    (out/'summary.json').write_text(json.dumps(result))
    print('REGISTERED_SPINDLE_INTERMEDIATE_FIELD_MOVIE',json.dumps(result),flush=True)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
