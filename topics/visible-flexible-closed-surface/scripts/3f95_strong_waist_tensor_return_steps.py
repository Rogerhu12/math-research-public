"""Factor all collocation maps into their literal meridian and angular bases.

Every station, current six-jet, nonlinear contact and trial of the original
return-wall solver remains available. Save the accepted coefficients of each
physical phase after each step, and check the complete subproblem identity on
resume.
"""
import argparse
from functools import cached_property
from importlib import import_module
import json
from pathlib import Path
import numpy as np

B=import_module('3f95_strong_waist_exact_foot_closed_return')
D=import_module('3f95_strong_waist_constrained_return_direct')


class Tensor:
    def __init__(self,r,u,transpose=False):
        self.r,self.u = r,u
        self.transpose=transpose

    @cached_property
    def T(self):
        return Tensor(self.r,self.u,not self.transpose)

    def __rmul__(self, multiplier):
        return Tensor(multiplier*self.r, self.u, self.transpose)

    def __getitem__(self,indices):
        if self.transpose:
            raise ValueError('use the primal matrix to price observation rows')
        isel,jsel=np.divmod(indices,len(self.u))
        return (self.r[isel,:,None]*self.u[jsel,None,:]).reshape(len(isel),-1)

    def __matmul__(self, x):
        ni,nj=self.r.shape[1],self.u.shape[1]
        nr,nu=len(self.r),len(self.u)
        if self.transpose:
            a=x.reshape(nr,nu,-1)
            b=(self.r.T@a.reshape(nr,-1)).reshape(ni,nu,-1)
            return (self.u.T@b).reshape(ni*nj,-1)
        a=x.reshape(ni,nj,-1)
        b=(self.r@a.reshape(ni,-1)).reshape(nr,nj,-1)
        return (self.u@b).reshape(nr*nu,-1)


def grid(arc,n,k,dr,du,ns,mode,shoulder_nodes=0):
    special=[arc.half.mid,arc.length-arc.half.mid] if hasattr(arc,'half') else []
    if shoulder_nodes:
        # Resolve the full flat return, including exact trace-extrapolation
        # knees and the actual narrow curvature site from the parent.
        if not hasattr(arc,'half'):
            raise ValueError('flat shoulder refinement belongs to the outer return')
        count=int(shoulder_nodes)
        rb=arc.half.rb
        rr=np.unique(np.r_[np.linspace(rb,1.12,count+1),
                           rb+(1.12-rb)*(np.arange(count)+dr)/count,
                           1.12-.12*.13160714285714287, 1.12-.12*.13425,
                           rb+np.array([.0045,.0075,.009,.0125,.015,.02,.025,.03,.035,.042,.045,.06,.063])])
        sr=arc.half.flat_s(rr[(rr>=rb)&(rr<=1.12)])
        wr=arc.half.outer_s(np.unique(np.r_[0.,.045,.06,.08425,.19642857142857142,
                            .25*(np.arange(count)+dr)/count]))
        front=np.r_[sr,wr]
        special=np.r_[special,front,arc.length-front]
    s=np.unique(np.r_[0.,arc.length/2,arc.length,special,arc.length*(np.arange(n)+dr)/n])
    u=2*np.pi*(np.arange(k)+du)/k
    g=D.Q.Grid.__new__(D.Q.Grid)
    g.nr,g.nu=len(s),len(u)
    spl=D.W.bspline(arc.length,ns)
    radial=[spl(s,j) for j in range(3)]
    freq=np.arange(1,mode+1)
    angular=[np.column_stack((np.ones(k) if j==0 else np.zeros(k),
        np.cos(u[:,None]*freq+j*np.pi/2)*freq**j,
        np.sin(u[:,None]*freq+j*np.pi/2)*freq**j)) for j in range(3)]
    g.A=[Tensor(radial[i],angular[j]) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    g.base=arc.baseline(s,u).reshape(6,len(s)*k,3)
    g.f=np.repeat(arc.fv(s),k)
    g.k=freq;g.kg=np.repeat(arc.Kg(s),k);g.sign=np.repeat(arc.orientation(s),k)
    return s,u,g


def checkpoint(path,c,identity,step,done):
    temp=path.with_suffix('.part.npz')
    np.savez(temp,c=c,identity=identity,step=step,done=done)
    temp.replace(path)


def fit(parent,out,folder,kind,ns,mode,nphase,steps,reg,shoulder_nodes=0):
    producer=D.C.sha(__file__)
    material=D.W.material(*D.W.witnesses(parent))
    sets=((51,73,.19,.43),(61,85,.66,.23),(71,97,.41,.77),(83,113,.736,.891))
    coeff=[]
    folder.mkdir(exist_ok=True)
    for ti,t in enumerate(np.linspace(0,1,nphase)):
        arc=D.W.Through(parent,t) if kind=='outer' else D.K.Arc(parent,t)
        identity=json.dumps([producer,parent.physical,parent.original.metric_id,kind,ns,mode,
                             nphase,steps,float(reg).hex(),shoulder_nodes,ti],separators=(',',':'))
        path=folder/f'phase-{ti:02d}.npz'
        c=np.zeros(((ns-1)*(2*mode+1),3));first=0
        if path.exists():
            with np.load(path,allow_pickle=False) as record:
                if str(record['identity'])!=identity or record['c'].shape!=c.shape:
                    raise ValueError('different physical checkpoint')
                c=record['c'];first=int(record['step'])
                if bool(record['done']):
                    coeff.append(c)
                    continue
        sets_here=[grid(arc,n,k,a,b,ns,mode,shoulder_nodes) for n,k,a,b in sets]
        original=D.scores(np.zeros_like(c),sets_here)
        current=D.scores(c,sets_here)
        kcap=max(2.703,original[1]+2e-6)
        cone=max(1e-8,original[2]+2e-7)
        cap=max(1e-10,(material-.1851)/2)
        eq=None
        if kind=='outer' and ti in (0,nphase-1):
            eq=np.einsum('i,uj->uij',D.W.bspline(arc.length,ns)(arc.length/2),
                         D.W.fvectors(2*np.pi*np.arange(6)/6,mode)[0]).reshape(6,-1)
        D.report('tensor-full-return-start',phase=float(t),parent=parent.physical,scope=kind,
                 conditions=[len(sets_here),sum(len(s)*len(u) for s,u,_ in sets_here)],
                 initial=original.tolist(),current=current.tolist(),resume=first)
        for step in range(first,steps):
            op,d,res=D.build_normal(arc,sets_here[:3],c,ns,mode,current[0],reg,2+step%3*2,step==0)
            rays=D.directions(op,d,sets_here,c,current,kcap,cone,eq,cap,8+2*(step%3))
            best=None
            for name,ray in rays:
                for alpha in (1.,.5,.22,.09,.03,.009,.003,.0009):
                    trial=c+alpha*ray
                    if eq is not None and np.max(np.linalg.norm(eq@trial,axis=1))>cap:
                        continue
                    score=D.scores(trial,sets_here)
                    if score[0]>=current[0]*(1-1e-7) or score[1]>kcap or score[2]>cone:
                        continue
                    if best is None or score[0]<best[0][0]:
                        best=score,trial,alpha,name
            del op
            if best is None:
                D.report('tensor-return-stopped',phase=float(t),step=step+1,normal_residual=res)
                break
            current,c,alpha,name=best
            checkpoint(path,c,identity,step+1,False)
            D.report('tensor-return-accepted',phase=float(t),step=step+1,fit=current.tolist(),
                     alpha=alpha,direction=name,normal_residual=res)
        independent=grid(arc,97,139,.327,.634,ns,mode,shoulder_nodes)
        D.report('tensor-return-phase-observer',phase=float(t),fit=current.tolist(),
                 independent=D.scores(c,[independent]).tolist())
        coeff.append(c);checkpoint(path,c,identity,steps,True)
        del sets_here,independent
    np.savez_compressed(out,c=np.stack(coeff),parent=parent.physical,g=parent.original.metric_id,
        kind=kind,source=D.C.sha(D.__file__),normal=D.C.sha(D.H.__file__),
        producer=producer,spans=ns,modes=mode,maximum_steps=steps,regularizer=reg,
        shoulder_nodes=shoulder_nodes)
    return D.Family(parent,out)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('field','exterior','out','work'):
        p.add_argument(name,type=Path)
    p.add_argument('--cache',type=Path)
    p.add_argument('--previous',type=Path,nargs='*',default=[])
    p.add_argument('--kind',choices=('outer','center'),default='outer')
    p.add_argument('--shoulder-nodes',type=int,default=0)
    p.add_argument('--fit',type=int,nargs=4,default=[14,6,5,7])
    p.add_argument('--grid',type=int,nargs=3,default=[57,109,15])
    o=p.parse_args();base=B.Family(o.field,o.exterior,cache=o.cache)
    for previous in o.previous:
        base=D.Family(base,previous)
    child=fit(base,o.out,o.work,o.kind,*o.fit,2e-7,shoulder_nodes=o.shoulder_nodes)
    D.report('tensor-return-closed-child',physical=child.physical,archive=D.C.sha(o.out),
             parent=base.physical,g=base.original.metric_id,material=D.W.material(*D.W.witnesses(child)))
    D.C.complete(child,*o.grid)

