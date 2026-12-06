"""Replay the accepted terminal coefficient contractions on their original physical parent."""
from pathlib import Path
import json
import sys
import time
import numpy as np
import r940_identify_and_contract_the_original_spindle_primitives_that_move_a_certified_set_of_rolling_witness_points as repair

base=repair.movie
core=repair.core


class Movie:
    def __init__(self,cfg,src,parent=None):
        self.parent=base.Movie(cfg,src) if parent is None else parent
        self.ts=self.parent.ts;self.initial=self.parent.initial;self.clearance=self.parent.clearance
        with np.load(Path(src)/cfg['earlier_terminal_primitive_correction']) as a:
            j=int(a['index'])
            if j!=len(self.ts)-1 or float(a['time'])!=self.ts[j]:
                raise ValueError('The original terminal anchor changed')
            keys=[tuple(map(int,p)) for p in a['fields']]
            factors=np.asarray(a['attenuation'],float)
            self.height=float(a['extra_height'])
        if len(set(keys))!=len(keys) or len(keys)!=len(factors) or not np.all((0<=factors)&(factors<=1)) or abs(self.height)>.0025:
            raise ArithmeticError('Invalid coefficient contractions or unsupported final height')
        early,chain,level=repair.map_nodes(self.parent,j);node=chain[level];old_weights=node.weights
        all_ids={}
        for k,stage in enumerate(s for s in node.stages if s[0]==j):
            for i,f in enumerate(stage[1]):all_ids[id(f)]=(k,i)
        if not set(keys).issubset(all_ids.values()):raise ArithmeticError('An original terminal primitive is absent')
        changed=dict(zip(keys,factors,strict=True))
        def weights(t):
            result=[]
            for ff,owner,c in old_weights(t):
                scale=np.ones(len(c))
                for i,f in enumerate(ff):
                    while id(f) not in all_ids and hasattr(f,'original'):f=f.original
                    key=all_ids.get(id(f))
                    if key in changed:scale[i]=changed[key]
                result.append((ff,owner,c*scale))
            return result
        node.weights=weights
        self.ids=keys;self.factors=factors;self._cache=None

    def guarded_height(self,t):
        if not self.ts[0]<=t<=self.ts[-1]:raise ValueError('Outside the closed time interval')
        if self._cache is not None and t==self._cache[0]:return self._cache[1]
        H=self.parent.hard(t);weight=0.;gate=1.
        if t>self.ts[-2]:
            weight=base.full.base.smooth((t-self.ts[-2])/(self.ts[-1]-self.ts[-2]))
            P,rem=self.clearance(H[:2],1.49,.723,192,29)
            gate=float(base.full.base.smooth((float(P[:,2].min())-rem-.67)/.0005))
        dz=weight*gate*self.height
        if dz:
            X,N,*aux=H
            b,db,F=base.full.base.old.initial.axial.profile(X[:,2],.25,.67)
            if np.any(b) or np.any(db):raise ArithmeticError('A complete marked source left the rigid part of its height adjustment')
            X=X.copy();X[:,2]+=dz*F;H=(X,N,*aux)
        self._cache=t,(dz,H,gate)
        return self._cache[1]

    def hard(self,t):
        return self.guarded_height(t)[1]

    def eval(self,t,x,u,second=True):
        F=self.parent.eval(t,x,u,True);dz,_,_=self.guarded_height(t)
        if dz:
            W=base.full.height(core.pack(F),dz)
            G,_,_=core.area.forms(W,F['N'])
            F.update(G,frame=G['T'],I=G['G'])
        if not second:F.pop('acc',None)
        return F


def main(cfg,src,out):
    tic=time.perf_counter()
    physical=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=Movie(physical,src);j=len(M.ts)-1
    with np.load(src/f'measured-new-original-primitives-on-complete-bare-area-grid-{j}.npz') as a:
        q=a['coordinate'];W=a['W'];N=a['N'];K=a['K']
    with np.load(src/f'actual-upstream-source-charts-and-physical-jets-of-excluded-point-sets-{j}.npz') as a:
        known=a['material']
    lookup={tuple(s):i for i,s in enumerate(q)}
    ids=np.unique(np.r_[np.linspace(0,len(q)-1,35,dtype=int),np.argsort(abs(K).max(axis=1))[-8:],
                        [lookup[tuple(s)] for s in known]])
    t=M.ts[-1];f=M.eval(t,q[ids,0],q[ids,1],True)
    err=np.max(abs(core.pack(f)-W[:,ids])/(1+abs(W[:,ids])),axis=(1,2))
    nk=float(np.max(abs(np.sort(f['K'],axis=1)-np.sort(K[ids],axis=1))))
    dz,_,g=M.guarded_height(t)
    if dz!=M.height or np.max(err)>3e-8 or nk>3e-8:raise ArithmeticError(('Final physical replay changed',err,nk,dz,g))
    times=[];midq=q[ids[::6]]
    for x in [M.ts[3],M.ts[-2],M.ts[-2]+.31*(t-M.ts[-2]),M.ts[-2]+.78*(t-M.ts[-2])]:
        d=M.eval(x,midq[:,0],midq[:,1],True);b,_,c=M.guarded_height(x)
        if not np.isfinite(core.pack(d)).all() or (x<=M.ts[-2] and b!=0):raise ArithmeticError('Incorrect time support')
        times.append(dict(t=float(x),points=len(midq),extra_height=float(b),hard_gate=float(c)))
    row=dict(full_time_model=True,source_depth=6,controls=len(M.ids),actually_reduced=int(np.count_nonzero(M.factors<1)),
             minimum_factor=float(M.factors.min()),height=dz,guard=g,endpoint_points=len(ids),
             six_trace_error=err.tolist(),curvature_error=nk,other_times=times,elapsed=time.perf_counter()-tic)
    (out/'summary.json').write_text(json.dumps(row,allow_nan=False));print('REGISTERED_EARLIER_COMPLETE_MOVIE',json.dumps(row),flush=True)
if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
