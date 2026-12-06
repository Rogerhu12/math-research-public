"""Replay accepted compact physical focal corrections with full material jets at every time of the spindle movie."""
import json,sys,time
from pathlib import Path
import numpy as np
import r939_recover_the_entire_spindle_movie_after_the_physically_accepted_separated_focal_corrections_and_check_its_registered_six_jets as base
import r939_repair_overlapping_clusters_of_both_signed_normal_curvatures_on_the_actual_middle_spindles_and_their_eight_registered_layouts as focal


class Movie:
    def __init__(self,cfg,src):
        self.parent=base.Movie(cfg,src);self.initial=self.parent.initial;self.ts=self.parent.ts
        self.records=[];self._cache=None
        for row in cfg['overlap_movie']['state_files']:
            with np.load(Path(src)/row) as f:
                cols=[focal.Quadratic(int(mode),C,e,t,rad)
                        for mode,C,e,t,rad in zip(f['mode'],f['center'],f['direction'],f['tangent'],f['radius'])]
                owner=f['owner'];co=f['coeff'];j=int(f['index']);t=float(f['time'])
                groups=[]
                for k in np.unique(owner):
                    ids=np.flatnonzero(owner==k);first=cols[ids[0]]
                    if k!=len(groups) or any(not np.array_equal(cols[i].e,first.e) or not np.array_equal(cols[i].C,first.C) or cols[i].r!=first.r for i in ids):
                        raise ValueError('A retained focal support group has incompatible axes')
                    groups.append((first.C,first.r,first.e,first.v))
                if focal.cert(groups,cols,owner,co)<=0 or self.ts[j]!=t:
                    raise ValueError('A full-space derivative or time anchor changed')
                self.records.append((j,cols,owner,co,groups))

    def hard(self,t):
        return self.parent.hard(t)

    def weights(self,t):
        if self._cache is not None and t==self._cache[0]:return self._cache[1]
        if not self.ts[0]<=t<=self.ts[-1]:raise ValueError('Time outside the family')
        i=np.clip(np.searchsorted(self.ts,t,side='right')-1,0,len(self.ts)-2)
        z=base.base.parent.smooth((t-self.ts[i])/(self.ts[i+1]-self.ts[i]))
        weight=np.zeros(len(self.ts));weight[i]=1-z;weight[i+1]=z
        cap=None;cover=None;out=[]
        for j,fields,owners,c,groups in self.records:
            if weight[j]==0:
                out.append(0*c);continue
            if cap is None:cap,cover=focal.old.field.lower_cap_clearance(self.hard(t),1.49,.723,192,29)
            guards=[]
            for C,r,e,v in groups:
                distance=np.min(np.linalg.norm(cap-C,axis=1))-cover-r
                guards.append(base.base.parent.smooth((distance-.01)/.016))
            out.append(weight[j]*np.asarray(guards)[owners]*c)
        self._cache=t,out;return out

    def eval(self,t,x,u,second=True):
        F=self.parent.eval(t,x,u,True)
        for co,(_,fields,owner,c,groups) in zip(self.weights(t),self.records):
            if not co.any():continue
            W,N=focal.apply(focal.pack(F),F['N'],fields,owner,co)
            f,_,_=focal.area.forms(W,N);F.update(f);F['frame']=F['T'];F['I']=F['G']
        if not second:F.pop('acc',None)
        return F


def main(cfg,src,out):
    start=time.perf_counter();M=Movie(cfg,src);rec=[]
    for j,name in cfg['overlap_movie']['audit']:
        f=focal.area.read(src,name);ii=np.unique(np.linspace(0,len(f['x'])-1,15).astype(int))
        F=M.eval(M.ts[j],f['x'][ii],f['u'][ii],True);wd=float(abs(focal.pack(F)-f['W'][:,ii]).max())
        nd=float(abs(F['N']-f['N'][ii]).max());kd=float(abs(F['K']-f['K'][ii]).max())
        if max(wd,nd)>2e-7 or kd>2e-6:raise ArithmeticError((j,wd,nd,kd))
        rec.append(dict(time_index=j,point_count=len(ii),cartesian_jet=wd,oriented_normal=nd,principal=kd))
    report=dict(seconds=time.perf_counter()-start,physical_layers=len(M.records),records=rec)
    (out/'summary.json').write_text(json.dumps(report));print('REGISTERED_OVERLAP_WHOLE_MOVIE',json.dumps(report),flush=True)

if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
