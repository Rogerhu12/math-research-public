"""Restore the measured tilted two-dimensional physical graphs and their separate axial corrections."""
from pathlib import Path
from fractions import Fraction as Q
import json
import sys
import time
import numpy as np
import r940_restore_eight_measured_two_dimensional_physical_graphs_and_their_separate_height_corrections_on_the_entire_spindle_movie as parent_movie
import r940_tilt_a_physical_spindle_graph_by_the_measured_metric_ray_and_retain_the_exact_differential_of_both_reflected_chord_ends as graph

full=parent_movie.full


class Movie:
    def __init__(self,cfg,src,parent=None):
        self.parent=parent_movie.Movie(cfg,src) if parent is None else parent
        self.ts=self.parent.ts
        self.initial=self.parent.initial
        self.clearance=self.parent.clearance
        self.groups=[]
        for name in cfg['accepted_tilted_physical_graphs']:
            with np.load(Path(src)/name) as d:
                j=int(d['index'])
                if j<=0 or float(d['time'])!=self.ts[j]:raise ValueError("Incorrect time on the physical graph")
                F=graph.TiltedGraph(d['center'],d['axis'],d['slope'],float(d['width']),float(d['height']),float(d['depth']),*map(int,d['dimensions']))
                co=d['coefficient'].copy()
                half=(F.depth,F.width,F.height)
                extent=sum(Q(float(h))*abs(Q(float(a))) for h,a in zip(half,F.rotation[:,2]))
                if min(half)<=0 or Q(float(F.center[2]))-extent-Q(1,10**10)<=Q(52,1000) or len(co)!=F.size:
                    raise ValueError('The tilted graph reaches the protected waist or has invalid controls')
                speed=1-Q(15)*max(abs(Q(float(c))) for c in co)/(4*Q(F.depth))
                if speed<=0:raise ArithmeticError('The global line speed of the tilted graph lost positivity')
                square=sum(Q(float(value))**2 for value in half)
                R=float(np.nextafter(float(parent_movie.parent_movie.local.sqrt_up(square)),np.inf))
                b=float(d['extra_height'])
                if abs(b)>=.02:raise ValueError("The fitted vertical speed exceeds the inherited budget")
                self.groups.append((j,F,co,R,b,speed))
        self.cache=None

    def layers(self,t):
        if self.cache is not None and self.cache[0]==t:return self.cache[1]
        if not self.ts[0]<=t<=self.ts[-1]:raise ValueError("Time outside the spindle movie")
        ix=int(np.clip(np.searchsorted(self.ts,t,side='right')-1,0,len(self.ts)-2))
        v=full.base.smooth((t-self.ts[ix])/(self.ts[ix+1]-self.ts[ix]))
        weights={ix:1.-v,ix+1:v}
        H=self.parent.hard(t)
        ops=[]
        for j,F,co,R,b,_ in self.groups:
            a=weights.get(j,0.)
            if not a:continue
            cover=full.base.Cover(H[:2])
            gate=full.base.smooth((cover.lower(F.center,R+.004)-R-.00030)/.00070)
            cap,rad=self.clearance(H[:2],1.49,.723,192,29)
            bz=a*b*full.base.smooth((float(np.min(cap[:,2]))-rad-.67)/.0005)
            ops.append((F,a*gate*co,bz))
            if bz:
                X,N,*etc=H
                w,w1,f=full.base.old.initial.axial.profile(X[:,2],.25,.67)
                if np.any(w) or np.any(w1):raise ArithmeticError("A physical height transition meets a marked hard point")
                X=X.copy();X[:,2]+=bz*f
                H=(X,N,*etc)
        self.cache=t,(ops,H)
        return self.cache[1]

    def hard(self,t):
        return self.layers(t)[1]

    def eval(self,t,x,u,second=True):
        F=self.parent.eval(t,x,u,True)
        ops,_=self.layers(t)
        if ops:
            W=full.base.core.pack(F)
            for field,co,b in ops:
                if np.any(co):W=field.apply(W,co)
                W=full.height(W,b)
            result,_,_=full.base.core.area.forms(W,F['N'])
            F.update(result,frame=result['T'],I=result['G'])
        if not second:F.pop('acc',None)
        return F


def main(cfg,src,out):
    tic=time.perf_counter()
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=Movie(pc,src)
    rows=[]
    for j in (3,8):
        with np.load(src/f'actual-tilted-graph-patch-{j}.npz') as a:
            uv,K,W=a['coordinate'],a['K'],a['W']
            ids=np.unique(np.r_[np.argmax(abs(K).max(axis=1)),np.linspace(0,len(K)-1,53,dtype=int)])
            f=M.eval(M.ts[j],uv[ids,0],uv[ids,1],True)
            we=float(abs(full.base.core.pack(f)-W[:,ids]).max());ke=float(abs(f['K']-K[ids]).max())
            if max(we,ke)>4e-8:raise ArithmeticError(("Changed graph six-jet",j,we,ke))
            for a0 in (.27,.79):
                t=M.ts[j-1]+a0*(M.ts[j]-M.ts[j-1])
                F=M.eval(t,uv[ids[:7],0],uv[ids[:7],1],True)
                if not np.isfinite(full.base.core.pack(F)).all():raise ArithmeticError("Intermediate graph failed")
            with np.load(src/f'actual-tilted-graph-independent-{j}.npz') as raw:
                uv2,W2,K2=raw['coordinate'],raw['W'],raw['K']
                ii=np.unique(np.r_[np.argmax(abs(K2).max(axis=1)),np.linspace(0,len(uv2)-1,17,dtype=int)])
                g=M.eval(M.ts[j],uv2[ii,0],uv2[ii,1],True)
                w2=float(abs(full.base.core.pack(g)-W2[:,ii]).max())
                k2=float(abs(g['K']-K2[ii]).max())
                if max(w2,k2)>4e-8:raise ArithmeticError(('Independent bare points changed',j,w2,k2))
            rows.append(dict(index=j,points=len(ids),independent_points=len(ii),intermediate_points=14,maximum_six_jet_error=we,maximum_K_error=ke,independent_six_jet_error=w2,independent_curvature_error=k2))
    report=dict(seconds=time.perf_counter()-tic,anchors=rows,minimum_global_line_speed=float(min(row[-1] for row in M.groups)),groups=len(M.groups))
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False))
    print('REGISTERED_WHOLE_TILTED_PHYSICAL_GRAPH_REPLAY',json.dumps(report),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
