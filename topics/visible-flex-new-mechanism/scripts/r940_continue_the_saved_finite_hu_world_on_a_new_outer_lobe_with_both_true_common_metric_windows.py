"""Restore an attained upper world on the changed outer lobe; release its true common radial tensor."""
import functools
import json
import math
import sys
from pathlib import Path

import numpy as np


def module(name,path):
    import importlib.util
    s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


def reference(F,P,C,B,data):
    old=C.consistent_radial(F,P)
    rr,vv,x,outer=B.changed_geometry(old,P)
    record=json.loads(next(data.rglob('new-high-lobe-complete-mode-matches.json')).read_text())
    class Radial:
        weak_slope=F.Radial.weak_slope
        _weak_cell=type(old)._weak_cell
        _weak_integral=type(old)._weak_integral
        def __init__(self):
            self.P=P;self.stepmass=old.stepmass
            self.weak=old.weak.copy();self.weak[1]=record['profiles']
            self.a=old.a;self.b=float(outer[0][0]);self.l=old.l;self.g=[old.g[0],outer]
            self._weaknode={0:old._weaknode[0]}
            cut=P.RIGHT;l=math.log(self.b/cut)/8;de=-2**-42
            nodes=[P.R,cut,self.b]+old._weaknode[1]
            for j in range(1,8):nodes.extend((cut*math.exp(j*l),cut*math.exp(j*l-de)))
            self._weaknode[1]=sorted(set(nodes))
            self.breaks=sorted(set([self.a,self.b,self.l,rr,*old.g[0][0],*outer[0]]))
            self.hbase={self.b:-self._weak_integral(self.b,P.R,1)}
            for a,b in reversed(list(zip(self.breaks[:-1],self.breaks[1:]))):
                self.hbase[a]=self.hbase[b]-self.integral(a,b)
            self.h0=self.hbase[self.a]
        def slope(self,r):
            if r<=rr:return old.slope(r)
            st,sz,n=outer;i=np.clip(np.searchsorted(-st,-r,side='right')-1,0,len(st)-1)
            t=min(1.,max(0.,(r-st[i])/sz[i]));q,dq=n(i,t)
            return q/math.sqrt(1-q*q),dq/(1-q*q)**1.5
        def integral(self,a,b):
            if b<=rr:return old.integral(a,b)
            from scipy.integrate import quad
            return quad(lambda t:self.slope(t)[0],a,b,epsabs=3e-16,epsrel=2e-14)[0]
        @functools.lru_cache(maxsize=16384)
        def wh(self,r):
            if r<self.a:
                w,wp=self.weak_slope(r,0);return w,wp,self.h0-self._weak_integral(r,self.a,0)
            if r>=self.b:
                w,wp=self.weak_slope(r,1);return w,wp,-self._weak_integral(r,P.R,1)
            j=np.searchsorted(self.breaks,r,side='right');b=self.breaks[j];w,wp=self.slope(r)
            return w,wp,self.hbase[b]-self.integral(r,b)
    return Radial()


def main(finite,p,primitive,lobe,hard,kernel,art,olddata,out):
    F=module('finite',finite);P=module('radial',p);C=module('primitive',primitive)
    B=module('new_outer',lobe);H=module('hard_contact',hard);G=module('true_shared_mean',kernel)
    rad=reference(F,P,C,B,art)
    cfg=next(olddata.rglob('hard-feasible-physical-hu-worlds.json'),None)
    parents=[]
    if cfg is not None:
        rows=json.loads(cfg.read_text())
        parents.extend(np.load(cfg.parent/rows[i]['archive'])['coefficient'] for i in
                       sorted(set([0,len(rows)//2,len(rows)-1])))
    soft=next(olddata.rglob('finite-physical-hu-disks.json'),None)
    if soft is not None:
        parents.extend(np.asarray(r['coefficient']) for r in json.loads(soft.read_text())[:3])
    if not any(np.linalg.norm(v)>1e-9 for v in parents):
        raise ValueError('A real nonrotational attained world is required to seed this new reference')
    rings=np.unique(np.r_[.002,.012,.026,.039,rad.breaks,np.linspace(rad.a,rad.b,54),
            rad.g[0][0]+.00015,rad.g[0][0]+.00063,rad.g[1][0]-.00021,rad.g[1][0]-.00071])
    work=F.Fit(rad,rings,72,15,6,10)
    work.fixed[work.fixed[:,2]<-.5,2]=-(.72+.58)
    def valid(v,eps):
        return v['orbit']<=eps and v['focal']<.998 and v['projection']>.035 and v['depth']>-.705 and v['height']<.02 and v['envelope']<=1.060000001
    out.mkdir(exist_ok=True,parents=True);rec=[]
    def record(c,kind,**extra):
        q=H.prices(work,c);fn='attained-double-lobe-%03d.npz'%len(rec)
        np.savez_compressed(out/fn,coefficient=c)
        rec.append(dict(kind=kind,file=fn,values=q,**extra))
        (out/'attained-shared-mean-hu-worlds.json').write_text(json.dumps(rec,indent=2))
        print('ATTAINED TWO-LOBE COMMON MEAN',len(rec)-1,kind,json.dumps(q),flush=True)
        return q
    c=0*parents[0];best=record(c,'new-reference')
    if not valid(best,2e-6):raise RuntimeError('New reference failed its initial physical checks')
    chosen=None
    for j,old in enumerate(parents):
        for a in (1,.7,.4,.2,.1,.04,.015):
            V=a*old;q=H.prices(work,V)
            if valid(q,.06) and q['marked']>best['marked']+1e-9:
                c=V;best=q;chosen=(j,a)
    if chosen:best=record(c,'new-field-from-old-physical-coefficients',parent=chosen[0],gain=chosen[1])
    bank=H.Bank()
    def update(v):
        tmp=H.Bank();tmp.update(work,v,12)
        for k,u in tmp.data.items():
            if u[2]!='gram':bank.data[k]=u
        G.angular_contacts(H,work,v,bank,12)
    for stage,eps in enumerate((.06,.11,.17)):
        for it in range(9):
            update(c);_,grad=work.marked(c,True);ok=False
            if np.linalg.norm(grad)<1e-11:
                # The squared marked objective has zero derivative on the rotational reference.
                # A saved genuine nonzero trial supplies the initial finite direction.
                grad=parents[-1]/max(1e-15,np.linalg.norm(parents[-1]))
            for trust in (.02,.006):
                step,status=G.physical_step(H,work,c,bank,eps,trust,grad)
                if step is None:continue
                for gain in (1,.5,.25,.125,.0625,.03125,.015625):
                    cc=c+gain*step;q=H.prices(work,cc)
                    if valid(q,eps) and q['marked']>best['marked']+1e-9:
                        c=cc;best=record(c,'complete-finite-step',stage=stage,gain=gain);ok=True;break
                    update(cc)
                if ok:break
            if not ok:break
    fine=F.Fit(rad,np.unique(np.r_[.002,.012,.026,.04,rad.breaks,np.linspace(rad.a,rad.b,83),
                        rad.g[0][0]+.00036,rad.g[1][0]-.00046]),100,15,6,10)
    fine.fixed[fine.fixed[:,2]<-.5,2]=-1.30
    check=H.prices(fine,c)
    (out/'independent-two-lobe-common-mean.json').write_text(json.dumps(check,indent=2))
    print('INDEPENDENT TWO-LOBE TRUE ANGULAR MEAN',json.dumps(check),flush=True)


if __name__=='__main__':
    a=list(map(Path,sys.argv[1:]));main(*a)
