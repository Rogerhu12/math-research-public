"""Restore oriented even and odd depth controls and each following axial correction."""
from pathlib import Path
from fractions import Fraction as Q
import json
import sys
import time
import numpy as np
import r940_restore_every_ordered_tilted_physical_graph_on_the_whole_moving_spindle_and_check_independent_bare_material_points as parent_movie
import r940_release_the_depth_derivative_of_a_marked_spindle_metric_ray_and_bound_its_complete_oriented_support_against_the_true_polar_disk as graph

full=parent_movie.full


class Movie:
    def __init__(self,cfg,src,parent=None):
        self.parent=parent_movie.Movie(cfg,src) if parent is None else parent
        self.ts=self.parent.ts
        self.initial=self.parent.initial
        self.clearance=self.parent.clearance
        self.groups=[]
        for name in cfg['accepted_oriented_spindle_depth_strains']:
            with np.load(Path(src)/name) as d:
                j=int(d['index'])
                if j<=0 or float(d['time'])!=self.ts[j]:raise ValueError("Incorrect time on the physical graph")
                F=graph.Strain(d['center'],d['axis'],d['slope'],float(d['width']),float(d['height']),float(d['depth']),*map(int,d['dimensions']),odd=bool(d['odd']))
                co=d['coefficient'].copy()
                half=(F.depth,F.width,F.height)
                extent=sum(Q(float(h))*abs(Q(float(a))) for h,a in zip(half,F.rotation[:,2]))
                if min(half)<=0 or Q(float(F.center[2]))-extent-Q(1,10**10)<=Q(52,1000) or len(co)!=F.size:
                    raise ValueError('The tilted graph reaches the protected waist or has invalid controls')
                rate=Q(5,2) if F.odd else Q(15,4)/Q(F.depth)
                speed=1-rate*max(abs(Q(float(c))) for c in co)
                if speed<=0:raise ArithmeticError('The global line speed of the tilted graph lost positivity')
                b=float(d['extra_height'])
                if abs(b)>=.02:raise ValueError("The fitted vertical speed exceeds the inherited budget")
                self.groups.append((j,F,co,b,speed))
        self.cache=None

    def layers(self,t):
        if self.cache is not None and self.cache[0]==t:return self.cache[1]
        if not self.ts[0]<=t<=self.ts[-1]:raise ValueError("Time outside the spindle movie")
        ix=int(np.clip(np.searchsorted(self.ts,t,side='right')-1,0,len(self.ts)-2))
        v=full.base.smooth((t-self.ts[ix])/(self.ts[ix+1]-self.ts[ix]))
        weights={ix:1.-v,ix+1:v}
        H=self.parent.hard(t)
        ops=[]
        for j,F,co,b,_ in self.groups:
            a=weights.get(j,0.)
            if not a:continue
            cover=full.base.Cover(H[:2])
            gate=full.base.smooth((graph.clearance(F,cover)-.00030)/.00070)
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
        with np.load(src/f'actual-depth-strain-patch-{j}.npz') as a:
            uv,K,W=a['coordinate'],a['K'],a['W']
            ids=np.unique(np.r_[np.argmax(abs(K).max(axis=1)),np.linspace(0,len(K)-1,53,dtype=int)])
            f=M.eval(M.ts[j],uv[ids,0],uv[ids,1],True)
            we=float(abs(full.base.core.pack(f)-W[:,ids]).max());ke=float(abs(f['K']-K[ids]).max())
            if max(we,ke)>4e-8:raise ArithmeticError(("Changed graph six-jet",j,we,ke))
            for a0 in (.27,.79):
                t=M.ts[j-1]+a0*(M.ts[j]-M.ts[j-1])
                F=M.eval(t,uv[ids[:7],0],uv[ids[:7],1],True)
                if not np.isfinite(full.base.core.pack(F)).all():raise ArithmeticError("Intermediate graph failed")
            with np.load(src/f'actual-depth-strain-independent-{j}.npz') as raw:
                uv2,W2,K2=raw['coordinate'],raw['W'],raw['K']
                ii=np.unique(np.r_[np.argmax(abs(K2).max(axis=1)),np.linspace(0,len(uv2)-1,17,dtype=int)])
                g=M.eval(M.ts[j],uv2[ii,0],uv2[ii,1],True)
                w2=float(abs(full.base.core.pack(g)-W2[:,ii]).max())
                k2=float(abs(g['K']-K2[ii]).max())
                if max(w2,k2)>4e-8:raise ArithmeticError(('Independent bare points changed',j,w2,k2))
            rows.append(dict(index=j,points=len(ids),independent_points=len(ii),intermediate_points=14,maximum_six_jet_error=we,maximum_K_error=ke,independent_six_jet_error=w2,independent_curvature_error=k2))
    report=dict(seconds=time.perf_counter()-tic,anchors=rows,minimum_global_line_speed=float(min(row[-1] for row in M.groups)),groups=len(M.groups))
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False))
    print('REGISTERED_WHOLE_ORIENTED_DEPTH_STRAIN_MOVIE',json.dumps(report),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
