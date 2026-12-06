"""Restore the two finite source smoothings with full-time upper-cap clearance and the actual completed material two-jet."""
from pathlib import Path
import json,sys,time
import numpy as np
import r940_spread_a_compact_spindle_focal_field_along_a_true_line_segment_without_losing_positive_speed_and_recover_its_two_jet as spread

full=spread.full


def cap_gate(movie,t,clearance):
    hard=movie.hard(t);cap,rad=clearance(hard[:2],1.49,.723,192,29)
    return float(full.base.smooth((float(np.min(cap[:,2]))-rad-.65)/.02))


def fixture():
    f=spread.fields.chord.PairQuadratic(np.zeros(3),np.array([0.,0.,1.]),np.array([1.,0.,0.]),2.,np.zeros(3))
    A=np.array([.42,.07,.06]);m=spread.LineAverage(f,A)
    X=np.array([[.19,.08,-.02],[.59,-.02,.04]])
    value,grad,H=m.read(X);q=X[:,0];v=f.v;a=A@v
    errs=[abs(value-.5*(q*q-q*a+a*a/3)).max(),abs(grad-(q-a/2)[:,None]*v).max(),abs(H-np.outer(v,v)).max()]
    for F in (f,spread.fields.Carrier(np.zeros(3),f.e,f.v,2.,'focal',.88)):
        field=spread.LineAverage(F,A);P=np.array([[1.29,.21,.04],[1.79,.03,.38],[2.18,.10,.05],[.8,.17,.898],[.12,.06,1.255]])
        h=field.read(P)[2];left=F.read(P,1)[1];right=F.read(P-A,1)[1]
        errs.append(abs(h@A-left+right).max())
    if max(errs)>9.e-12:raise ArithmeticError(("Line-average polynomial and crossing identities failed",errs))
    return list(map(float,errs))


class Movie:
    def __init__(self,cfg,src,parent=None):
        self.parent=full.Movie(cfg,src) if parent is None else parent
        self.ts=self.parent.ts;self.initial=self.parent.initial;self.axial={}
        law=self.parent.parent.parent
        self.clearance=law.measure.old.field.lower_cap_clearance
        for name in cfg.get('positive_source_line_averages',[]):
            with np.load(Path(src)/name) as d:
                j=int(d['index']);t=float(d['time']);cuts=d['sections'];dis=d['displacement'].copy()
                ratio=float(d['amplitude']);b=float(d['extra_axial']);saved=d['certified_gradient_bounds']
            if j not in (3,8) or t!=self.ts[j] or j in self.axial or not 0<=ratio<=1 or abs(b)>.02:
                raise ArithmeticError("Unexpected source-smoothing anchor or amplitude")
            target=law.parent.parent if j==3 else law.parent
            original=target.weights;live=original(t)
            registered={id(fs):c for jj,fs,owner,c,groups in target.stages if jj==j}
            if len(cuts)!=len(live)+1 or cuts[0]!=0 or cuts[-1]!=len(dis):raise ArithmeticError("Wrong number of restored stages")
            changes={}
            for it,(fs,_,c) in enumerate(live):
                A=dis[cuts[it]:cuts[it+1]]
                if len(A)!=len(fs):raise ValueError("An original source group was lost")
                bound=spread.guard_bound(fs,registered[id(fs)],A)
                if str(bound)!=saved[it] or bound>=1:raise ArithmeticError("The source capsule derivative bound changed")
                for f,a in zip(fs,A):
                    if np.any(a) and (a[2]<0 or f.C[2]-getattr(f,'rz',f.r)<=.0499999 or f.C[2]+getattr(f,'rz',f.r)+np.linalg.norm(a)>=.600000001):
                        raise ArithmeticError("The translated support lost its hard-collar clearance")
                changes[id(fs)]=A
            self.axial[j]=b
            def updated(now,old=original,defs=changes,mix=ratio,surface=target):
                active=old(now);out=[]
                if not any(id(f) in defs for f,_,_ in active):return active
                alpha=mix*cap_gate(surface,now,self.clearance)
                for fs,owners,c in active:
                    if id(fs) not in defs or alpha==0:
                        out.append((fs,owners,c));continue
                    new,owner,co=spread.altered([(fs,owners,c)],[defs[id(fs)]],alpha)[0]
                    # Each smeared term has its own enclosing support. Existing terms keep
                    # their shared owner. The previous grouped evaluator queries its first support.
                    owner[len(fs):]=np.arange(len(new)-len(fs))+int(owners.max())+1
                    out.append((new,owner,co))
                return out
            target.weights=updated

    def coefficient(self,t):
        i=int(np.clip(np.searchsorted(self.ts,t,side='right')-1,0,len(self.ts)-2))
        v=full.base.smooth((t-self.ts[i])/(self.ts[i+1]-self.ts[i]))
        b=(1-v)*self.axial.get(i,0.)+v*self.axial.get(i+1,0.)
        return b*cap_gate(self.parent,t,self.clearance) if b else 0.

    def hard(self,t):
        X,N,*rest=self.parent.hard(t);b=self.coefficient(t)
        if b:
            X=X.copy();v,k,d=full.base.old.initial.axial.profile(X[:,2],.25,.67)
            if max(abs(v).max(),abs(k).max())>1e-13:raise ArithmeticError("A hard cap enters the axial transition")
            X[:,2]+=b*d
        return X,N,*rest

    def eval(self,t,x,u,second=True):
        f=self.parent.eval(t,x,u,True);W=full.height(full.base.core.pack(f),self.coefficient(t))
        z,_,_=full.base.core.area.forms(W,f['N']);f.update(z,frame=z['T'],I=z['G'])
        if not second:f.pop('acc',None)
        return f


def main(cfg,src,out):
    start=time.perf_counter();errs=fixture()
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=Movie(pc,src);rows=[]
    for j in (3,8):
        with np.load(src/f'line-averaged-dense-patch-{j}.npz') as d:
            uv=d['coordinate'];W=d['W'];K=d['K']
            ids=np.unique(np.r_[np.argmax(abs(K).max(axis=1)),np.linspace(0,len(uv)-1,47,dtype=int)])
            z=M.eval(M.ts[j],uv[ids,0],uv[ids,1],True)
            error=float(abs(full.base.core.pack(z)-W[:,ids]).max());dk=float(abs(z['K']-K[ids]).max())
            if max(error,dk)>4e-8:raise ArithmeticError(("Complete source-line-averaged movie replay failed",j,error,dk))
            rows.append(dict(anchor=j,points=len(ids),error=error,curvature_error=dk))
    val=dict(seconds=time.perf_counter()-start,quadrature_and_hessian_errors=errs,anchors=rows)
    (out/'summary.json').write_text(json.dumps(val));print('REGISTERED_COMPLETE_LINE_AVERAGED_MOVIE',json.dumps(val),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
