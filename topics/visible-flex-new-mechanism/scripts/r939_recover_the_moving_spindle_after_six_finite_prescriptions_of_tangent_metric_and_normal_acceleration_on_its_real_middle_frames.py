"""Restore each accepted tangential stretch and its three-dimensional normal compensation on the moving spindle."""
import json,sys,time
from pathlib import Path
import numpy as np
import r939_recover_the_complete_closed_spindle_with_seven_additional_overlapping_area_and_focal_fields_in_the_middle_and_at_the_upper_polar_disk as previous
import r939_prescribe_a_tangent_metric_and_two_signed_principal_curvatures_at_separated_physical_centers_by_finite_ambient_two_jets as jets

focal=previous.focal
smooth=previous.base.base.parent.smooth


class Movie:
    def __init__(self,cfg,src):
        self.parent=previous.Movie(cfg,src);self.initial=self.parent.initial;self.ts=self.parent.ts;self.records=[]
        self._cache=None
        for name in cfg['compensated_jet_movie']['files']:
            path=Path(src)/name;layers=jets.read_steps(path)
            with np.load(path) as d:j=int(d['index']);t=float(d['time']);expected=list(d['lower_speed'])
            if t!=self.ts[j] or [str(jets.speed(stage)) for stage in layers]!=expected:raise ValueError('The physical coefficients or time anchor changed')
            self.records.append((j,layers))

    def hard(self,t):
        return self.parent.hard(t)

    def weights(self,t):
        if self._cache is not None and self._cache[0]==t:return self._cache[1]
        if not self.ts[0]<=t<=self.ts[-1]:raise ValueError('Time outside the registered family')
        i=np.clip(np.searchsorted(self.ts,t,side='right')-1,0,len(self.ts)-2)
        q=smooth((t-self.ts[i])/(self.ts[i+1]-self.ts[i]))
        weights=np.zeros(len(self.ts));weights[i]=1-q;weights[i+1]=q
        cap=None;cover=None;weighted=[]
        for j,stages in self.records:
            if weights[j]==0:continue
            if cap is None:cap,cover=focal.old.field.lower_cap_clearance(self.hard(t),1.49,.723,192,29)
            for row in stages:
                fields=[]
                for c,r,n,L,B in row:
                    distance=np.min(np.linalg.norm(cap-c,axis=1))-cover-r
                    a=weights[j]*smooth((distance-.006)/.014)
                    if a:fields.append((c,r,n,a*L,a*B))
                if fields:weighted.append(fields)
        self._cache=t,weighted;return weighted

    def eval(self,t,x,u,second=True):
        F=self.parent.eval(t,x,u,True);stages=self.weights(t)
        if stages:
            W=focal.pack(F);N=F['N']
            for row in stages:W,N=jets.apply(W,N,row)
            state,_,_=focal.area.forms(W,N);F.update(state);F['frame']=F['T'];F['I']=F['G']
        if not second:F.pop('acc',None)
        return F


def main(cfg,src,out):
    start=time.perf_counter();M=Movie(cfg,src);records=[]
    for j,name in cfg['compensated_jet_movie']['audit']:
        f=focal.area.read(src,name);ids=np.unique(np.linspace(0,len(f['x'])-1,18).astype(int))
        F=M.eval(M.ts[j],f['x'][ids],f['u'][ids],True);dw=float(abs(focal.pack(F)-f['W'][:,ids]).max())
        dn=float(abs(F['N']-f['N'][ids]).max());dk=float(abs(F['K']-f['K'][ids]).max())
        if max(dw,dn)>2e-7 or dk>2e-6:raise ArithmeticError((j,dw,dn,dk))
        records.append(dict(index=j,points=len(ids),six_jet=dw,normal=dn,principal_curvature=dk))
    report=dict(seconds=time.perf_counter()-start,fields=len(M.records),records=records)
    (out/'summary.json').write_text(json.dumps(report));print('REGISTERED_FINITE_JET_MOVIE',json.dumps(report),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
