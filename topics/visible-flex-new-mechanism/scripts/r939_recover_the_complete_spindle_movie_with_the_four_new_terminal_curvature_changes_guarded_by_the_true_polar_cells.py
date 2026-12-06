"""Restore the terminal spindle corrections protected by the complete physical polar quadrilaterals."""
import json,sys,time
from pathlib import Path
import numpy as np
import r939_recover_the_moving_spindle_after_six_finite_prescriptions_of_tangent_metric_and_normal_acceleration_on_its_real_middle_frames as previous
import r939_bound_the_distance_to_an_entire_true_moving_spindle_cap_by_its_material_quadrilaterals_and_normal_curvature as hard_cover

focal=previous.focal
smooth=previous.smooth


class Movie:
    def __init__(self,cfg,src):
        self.parent=previous.Movie(cfg,src);self.ts=self.parent.ts;self.initial=self.parent.initial;self._cache=None
        self.stages=[]
        for name in cfg['covered_terminal_movie']['files']:
            with np.load(Path(src)/name) as a:
                j=int(a['index'])
                if self.ts[j]!=float(a['time']) or str(a['hard_cover'])!='quadrilateral':raise ValueError('Cap guard or registered time changed')
                owners=a['owner'];co=a['coeff'];fields=[focal.Quadratic(int(m),p,e,v,r) for m,p,e,v,r in zip(a['mode'],a['center'],a['direction'],a['tangent'],a['radius'])]
                groups=[]
                for k in np.unique(owners):
                    ids=np.flatnonzero(owners==k);q=fields[ids[0]]
                    if k!=len(groups) or any(f.r!=q.r or not np.array_equal(f.C,q.C) or not np.array_equal(f.e,q.e) for f in (fields[i] for i in ids)):
                        raise ValueError('Incompatible physical support group')
                    groups.append((q.C,q.r,q.e,q.v))
                lower=focal.cert(groups,fields,owners,co)
                if lower<=0 or str(lower)!=str(a['lower_speed']):raise ValueError('The saved ambient diffeomorphism certificate changed')
                self.stages.append((j,fields,owners,co,groups))

    def hard(self,t):
        return self.parent.hard(t)

    def weights(self,t):
        if self._cache is not None and t==self._cache[0]:return self._cache[1]
        if not self.ts[0]<=t<=self.ts[-1]:raise ValueError('Time outside the registered interval')
        i=np.clip(np.searchsorted(self.ts,t,side='right')-1,0,len(self.ts)-2);v=smooth((t-self.ts[i])/(self.ts[i+1]-self.ts[i]))
        weights=np.zeros(len(self.ts));weights[i]=1-v;weights[i+1]=v
        cover=None;stages=[]
        for j,fields,owners,co,g in self.stages:
            if weights[j]==0:continue
            if cover is None:cover=hard_cover.Cover(self.hard(t))
            guards=np.array([smooth((cover.lower(C,r+.003)-r-.0003)/.0007) for C,r,e,tangent in g])
            c=weights[j]*guards[owners]*co
            if np.any(c):stages.append((fields,owners,c))
        self._cache=t,stages;return stages

    def eval(self,t,x,u,second=True):
        ans=self.parent.eval(t,x,u,True);stages=self.weights(t)
        if stages:
            W=focal.pack(ans);n=ans['N']
            for fields,owners,c in stages:W,n=focal.apply(W,n,fields,owners,c)
            f,_,_=focal.area.forms(W,n);ans.update(f);ans['frame']=ans['T'];ans['I']=ans['G']
        if not second:ans.pop('acc',None)
        return ans


def main(cfg,src,out):
    st=time.perf_counter();M=Movie(cfg,src);audit=[]
    for name in cfg['covered_terminal_movie']['native_audit']:
        d=focal.area.read(src,name);pts=np.unique(np.linspace(0,len(d['x'])-1,22).astype(int))
        F=M.eval(M.ts[8],d['x'][pts],d['u'][pts],True);W=focal.pack(F)
        diff=float(abs(W-d['W'][:,pts]).max());normal=float(abs(F['N']-d['N'][pts]).max());curvature=float(abs(F['K']-d['K'][pts]).max())
        if max(diff,normal)>2e-7 or curvature>2e-6:raise ArithmeticError((name,diff,normal,curvature))
        audit.append(dict(name=name,count=len(pts),six_jet=diff,normal=normal,principal=curvature))
    for j,fields,owners,c,g in M.stages:
        if j!=8:raise ValueError('Unexpected time owner of terminal field')
    gates=M.weights(M.ts[8]);minimum=1.
    for (_,_,co),(_,_,_,original,_) in zip(gates,M.stages):
        ids=np.flatnonzero(original)
        minimum=min(minimum,float(np.min(co[ids]/original[ids])))
    if len(gates)!=len(M.stages) or minimum<1-1e-12:raise ValueError('An active endpoint control did not retain its full registered amplitude')
    r=dict(seconds=time.perf_counter()-st,groups=len(M.stages),minimum_terminal_weight=minimum,audit=audit)
    (out/'summary.json').write_text(json.dumps(r));print('REGISTERED_COVERED_TERMINAL_MOVIE',json.dumps(r),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
