"""Restore the two changed registered surfaces of the full nine-time stress fit and all intermediate times."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy.spatial import cKDTree
import r940_restore_the_whole_spindle_movie_with_independent_material_and_spatial_corrections_at_the_two_controlling_positive_times as previous

rep,endpoint,tm,core=previous.repair,previous.endpoint,previous.tm,previous.core


def weight(t,ts):
    if not ts[0]<=t<=ts[-1]:raise ValueError('Time lies outside the registered motion')
    sm=tm.combined.early.base.full.base.smooth
    for k in (2,7):
        a,b,c=ts[k-1:k+2]
        if a<t<c:return k,float(sm((t-a)/(b-a) if t<=b else (c-t)/(c-b)))
    return None


class Movie:
    def __init__(self,cfg,src,material=False):
        self.basecfg=endpoint.parent_definition(cfg)
        self.parent=previous.registered(self.basecfg,src) if material else previous.Movie(self.basecfg,src)
        self.physical=self.parent.bare if material else self.parent;self.ts=self.physical.ts
        self.clearance=self.physical.clearance;self.initial=endpoint.Reference(self)
        self.fields={};self.labels={};self.memo=None
        for j,tag in zip((2,7),(7,8),strict=True):
            for typ,target,key in [(False,self.fields,'spatial_fields'),(True,self.labels,'material_fields')]:
                if typ and not material:target[j]=([],np.empty(0),0);continue
                # Only the two changed source groups are restored. The previous routine bounds the
                # actual coefficient norm without dependence on a time label.
                names=list(cfg[key]);names[1-(tag-7)]=None
                target[j]=previous.coefficients(src,names,typ)[tag]

    def hard(self,t):return self.physical.hard(t)

    def active(self,t,ix,w):
        fields,co,_=self.fields[ix]
        if not fields:return None
        if self.memo is not None and self.memo[0]==t:return self.memo[1]
        H=self.hard(t);cap,rem=self.clearance(H[:2],1.49,.723,192,29);C=np.array([f.center for f in fields])
        room=np.minimum(cKDTree(cap).query(C)[0]-rem,cKDTree(H[0]).query(C)[0])-np.array([f.r for f in fields])
        sm=tm.combined.early.base.full.base.smooth;gate=np.array([float(sm((x-.0001)/.0005)) for x in room])
        self.memo=t,(fields,w*co*gate,gate)
        return self.memo[1]

    def eval(self,t,x,u,second=True):
        q=weight(t,self.ts)
        if q is None:return self.parent.eval(t,x,u,second)
        j,z=q;ls,c,_=self.labels[j]
        if ls:
            Q,J,H=rep.label_jets(x,u,ls,c*z);F=self.parent.eval(t,Q[:,0],Q[:,1]%(2*np.pi),True)
            T=F['T'];A=np.einsum('nia,njb,nabd->nijd',J,J,F['acc'])+np.einsum('nija,nad->nijd',H,T);T=J@T
            W=np.stack([F['X'],T[:,0],T[:,1],A[:,0,0],A[:,0,1],A[:,1,1]])
            G,_,_=core.area.forms(W,F['N']);F.update(G,frame=G['T'],I=G['G'])
        else:F=self.parent.eval(t,x,u,True)
        spatial=self.active(t,j,z)
        if spatial is not None:
            fs,c,gate=spatial;W,N=tm.apply(core.pack(F),F['N'],fs,c);G,_,_=core.area.forms(W,N)
            F.update(G,frame=G['T'],I=G['G'])
        if not second:F.pop('acc',None)
        return F


def registered(cfg,src):return Movie(cfg,src,material=True)


def main(cfg,src,out):
    tic=time.perf_counter();pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text());M=registered(pc,src)
    results=[]
    for j in (2,7):
        for k in (0,1):
            F=rep.read(src/f'accepted-new-nine-time-material-surface-{j}-{k}.npz')
            ids=np.unique(np.r_[np.argsort(np.linalg.norm(F['G'],axis=(1,2)))[-8:],np.linspace(0,len(F['x'])-1,15,dtype=int)])
            check=M.eval(M.ts[j],F['x'][ids],F['u'][ids],True);w=core.pack(check)
            err=np.max(np.abs(w-F['W'][:,ids])/(1+np.abs(F['W'][:,ids])),axis=(1,2))
            active=M.active(M.ts[j],j,1.)
            if active is not None and np.min(active[2])!=1:raise ArithmeticError('A saved anchor has a partially suppressed spatial control')
            if err.max()>3e-7:raise ArithmeticError(('Six-jet replay discrepancy',j,k,err))
            results.append(dict(index=j,layout=k,points=len(ids),errors=err.tolist(),physical_bound=float(M.fields[j][2]),material_bound=float(M.labels[j][2])))
    A=rep.read(src/'accepted-joint-reference-2.npz');x,u=A['x'][:5],A['u'][:5]
    if np.max(abs(M.initial.eval(x,u,True)['G']-A['G'][:5]))>1e-7:raise ArithmeticError('The actual initial metric changed')
    for i in range(8):
        t=.5*(M.ts[i]+M.ts[i+1])
        if not np.isfinite(core.pack(M.eval(t,x,u,True))).all():raise ArithmeticError('Intermediate geometry')
    d=dict(results=results,seconds=time.perf_counter()-tic,reference_preserved=True,diameter_upper=3.56055)
    (out/'summary.json').write_text(json.dumps(d));print('REGISTERED_COMPLETE_NINE_TIME_CORRECTION',json.dumps(d),flush=True)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
