"""Fit the complete normal support after using the actual separate radii of both projective tangent balls."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
import attained_quadratic_normal_world as prev
import projective_cell_radii as local
from actual_quadratic_normal_result import RUN,HASH

pp=prev.pp
OUT='projective_cellwise_rolling_radii_and_the_changed_quadratic_support_in_the_same_full_torus_metric.json'
PAR='true_quadratic_normal_controls_with_an_asymmetric_contact_gauge_on_the_projective_torus.npz'


class Parent:
    def __init__(self,p):
        self.a=pp.World(p);d=json.loads((p/prev.OUT).read_text())
        if not d['finished'] or d['source']!=prev.RUN or d['source_zip']!=prev.HASH:raise ValueError('unverified quadratic parent')
        self.pick=d['selected']
        if self.pick is None:self.pick=int(d['ends'][1]['valid'] and d['peaks'][1]<d['peaks'][0])
        self.parallel=int(d['physical_parallel_choice']);self.meta=d
        with np.load(p/pp.PAR,allow_pickle=False) as z:
            self.first=z['exact_uv'][self.parallel].copy();self.ft=z['nodes'].copy()
            if int(z['denominator'])!=self.a.unit:raise ValueError('parallel reference mismatch')
        with np.load(p/prev.PAR,allow_pickle=False) as z:
            self.middle=z['quadratic_support'][self.pick].copy();self.mt=z['nodes'].copy();self.mu=int(z['denominator'])
            if int(z['source'])!=prev.RUN or int(z['parallel_choice'])!=self.parallel:raise ValueError('wrong starting quadratic support')
        if self.mu!=int(self.first[-1,0]) or not d['ends'][self.pick]['valid']:raise ValueError('different endpoint')
        self.unit=int(self.middle[-1,0]);self.r=float(self.a.radius)
    def frame(self,q,t):
        _,T,n,dn=self.a.jet(t,q);i,w=pp.parent.at(t,self.ft);u,v=((1-w)*self.first[i]+w*self.first[i+1])/self.a.unit
        j,w=pp.parent.at(t,self.mt);p=((1-w)*self.middle[j]+w*self.middle[j+1])/self.mu
        modes=self.r*prev.directions(n,dn)
        return p[0]*(u*T+v*self.r*dn)+np.tensordot(p[1:],modes,axes=1),modes
    def cover(self,t):
        return local.inherited(self.a,t,self.first,self.ft,self.middle,self.mt,self.mu,prev.BASIS)
    def endpoint(self,row):
        u=int(row[0]);old=pp.projective.endpoints(self.a.K,self.a.den,self.a.A[-1],self.a.pole[-1],u,
                                                 self.a.clock,self.a.guards,self.a.ep)
        A=np.tensordot(row[1:],prev.BASIS.astype(np.int64),axes=1).astype(object)
        A0=np.tensordot(self.middle[-1,1:],prev.BASIS.astype(np.int64),axes=1).astype(object)
        combined=self.mu*A+u*A0
        if max(abs(int(x)) for x in combined.ravel())>=2**59:raise OverflowError('quadratic terminal certificate range')
        shift=2*F(u,self.mu)*F(int(self.first[-1,1]),self.a.unit)
        disp=self.a.radius*prev.value_bound(combined.astype(np.int64),self.unit*self.mu,shift)
        signs=[]
        for sg,n,d in old['signed']:
            z=F(n,d)-disp/self.a.cap;signs.append([sg,z.numerator,z.denominator])
        image=F(*old['image'])-disp
        return dict(valid=all(10*n>3*d for _,n,d in signs) and image>0,signed=signs,image=[image.numerator,image.denominator],
                    terminal_displacement=[disp.numerator,disp.denominator])


def realize(u,x,t,box,unit):
    if t==0 or t==1:return prev.realize(u,x,unit)[0]
    return np.r_[max(1,int(round(unit*u))),np.rint(unit*x).astype(np.int64)]


def actual(row,unit,box,t):
    x=row.astype(float)/unit;A=np.tensordot(x[1:],prev.BASIS,axes=1)
    x[0]=max(x[0],local.master_floor(box,A,t))
    return x


def search(Z,cols,box,t,unit,trust):
    zero=np.r_[1.,np.zeros(6)];x=zero.copy();rows=[];rhs=[];seen=set();trials=[zero]
    for w in np.eye(3):
        prev.cut_extreme(w,0,rows,rhs);prev.cut_extreme(w,1,rows,rhs)
    for _ in range(5):
        prev.active(Z,cols,x,rows,rhs,seen)
        A=np.tensordot(x[1:],prev.BASIS,axes=1);local.add_local(A,box,13,rows,rhs,prev.BASIS)
        sol=linprog(np.r_[np.zeros(9),1.],A_ub=rows,b_ub=rhs,bounds=[(max(.01,1-2*trust),1+2*trust)]+
                    [(-trust,trust)]*6+[(-2*trust,2*trust)]*2+[(0,3)],method='highs')
        if not sol.success:break
        y=sol.x[:7];B=np.tensordot(y[1:],prev.BASIS,axes=1);_,V=np.linalg.eigh(B)
        prev.cut_extreme(V[:,0],0,rows,rhs);prev.cut_extreme(V[:,-1],1,rows,rhs)
        trials.extend((y,.5*(x+y)));x=y
    best=None
    for v in trials:
        row=realize(v[0],v[1:],t,box,unit);x=actual(row,unit,box,t)
        E,_=prev.eig(x[0]*Z+np.tensordot(x[1:],cols,axes=1));score=float(np.max(abs(E-1.)))
        if best is None or score<best[0]:best=score,row
    return best[1]


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);w=Parent(p);a=w.a;unit=w.unit
    qfn=pp.parent.core.parent.points;q=np.unique(np.vstack([qfn((43,47),.353),qfn((41,43),.837),*(np.asarray(g['q']) for g in a.guards)]),axis=0)
    knots=np.unique(np.r_[a.knots,w.ft[::5],w.mt[::5],np.linspace(0,1,43),1.]);W=a.white(q);rows=[];surplus=[]
    for t in knots:
        T,C=w.frame(q,t);Z=W@T;cols=W@C;box=w.cover(t);surplus.append([float(t),*(float(v) for a0 in box[2:] for v in [a0.min(),np.median(a0),a0.max()])])
        spec,_=prev.eig(Z);s=np.sqrt(2./(spec.min()+spec.max()));zero=np.r_[unit,np.zeros(6,dtype=np.int64)]
        rows.append([zero,realize(s if t else 1.,np.zeros(6),t,box,unit),*(search(Z,cols,box,t,unit,tr) if t else zero for tr in (.025,.08,.18))])
    laws=np.array(rows,dtype=np.int64).swapaxes(0,1)
    for j in (2,3,4):
        for donor in (0,1):
            x=(laws[j]+laws[donor])//2
            x[-1]=prev.realize(x[-1,0]/unit,x[-1,1:]/unit,unit)[0]
            laws=np.concatenate((laws,x[None]))
    ends=[w.endpoint(law[-1]) for law in laws]
    if any(np.any(law[0,1:]) or law[0,0]!=unit for law in laws):raise ArithmeticError('initial section changed')
    np.savez_compressed(o/PAR,parent=RUN,sha256=HASH,quadratic_parent=w.pick,parallel_parent=w.parallel,denominator=unit,
                        raw_knots=knots,scale_and_normal_support=laws)
    D=dict(finished=False,parent=RUN,parent_zip=HASH,quadratic_choice=w.pick,parallel_choice=w.parallel,
           true_radius=w.meta['true_radius'],initial_D=w.meta['true_D0'],reference=w.meta['reference'],signed_ends=ends,
           two_sided_rolling_radii_over_uniform_r_at_actual_control_times=surplus)
    def save():(o/OUT).write_text(json.dumps(D))
    save()
    qf=np.unique(np.vstack([q,qfn((67,71),.183),qfn((61,67),.629),qfn((47,53),.815)]),axis=0);W=a.white(qf)
    ts=np.unique(np.r_[knots,w.mt,w.ft,a.tk,(a.tk[:-1]+a.tk[1:])/2,(np.arange(169)+.647)/169,(np.arange(137)+.239)/137])
    low=np.full(len(laws),np.inf);high=-low.copy();where=np.zeros((len(laws),2,3));prices=[[] for _ in laws]
    shape=(37,41);qh=qfn(shape,.491);check=set(np.r_[knots[::5],1.]);floors=np.zeros((len(laws),3))
    for h,t in enumerate(ts):
        T,C=w.frame(qf,t);Z=W@T;cols=W@C;box=w.cover(t);i,b=pp.parent.at(t,knots)
        if t in check:hT,hC=w.frame(qh,t)
        for j,law in enumerate(laws):
            row=(1-b)*law[i]+b*law[i+1];x=actual(row,unit,box,t)
            if j==0:
                if x[0]>1+1.e-12:raise ArithmeticError('older exact all-foot radius lost')
                x[0]=1.
            A=np.tensordot(x[1:],prev.BASIS,axes=1);l,L=np.linalg.eigvalsh(A)[[0,-1]]
            floors[j]=np.maximum(floors[j],[1+max(L-.5*l,.5*L-l)-x[0],x[0]-row[0]/unit,max(abs(l),abs(L))])
            V=x[0]*Z+np.tensordot(x[1:],cols,axes=1);g=V@V.swapaxes(1,2)
            center=(g[:,0,0]+g[:,1,1])*.5;rad=np.hypot((g[:,0,0]-g[:,1,1])*.5,g[:,1,0]);m=center-rad;M=center+rad
            ii=int(np.argmin(m));jj=int(np.argmax(M))
            if m[ii]<low[j]:low[j]=m[ii];where[j,0]=[t,*qf[ii]]
            if M[jj]>high[j]:high[j]=M[jj];where[j,1]=[t,*qf[jj]]
            if t in check:
                form=pp.parent.PeriodicForms((x[0]*hT+np.tensordot(x[1:],hC,axes=1)).reshape(*shape,2,3))
                prices[j].append([float(t),float(form.area),*form.H.ravel().tolist()])
        if (h+1)%140==0:D.update(priced=h+1,lower=low.tolist(),upper=high.tolist());save()
    peaks=np.maximum(1-low,high-1);ok=[j for j in range(2,len(laws)) if ends[j]['valid'] and np.any(laws[j,:,1:]) and peaks[j]<min(peaks[:2])-1.e-8]
    chosen=min(ok,key=lambda j:peaks[j],default=None)
    D.update(finished=True,selected=chosen,grid=[len(ts),len(qf)],lower=low.tolist(),upper=high.tolist(),peaks=peaks.tolist(),
             positions=where.tolist(),periods_and_area=prices,comparison_with_uniform_curvature_budgets=floors.tolist());save()
    print('physical shape from the actual two-sided projective contact reserve',w.pick,chosen,D['grid'],low,high,floors,flush=True)
    for i in ([0,1,chosen] if chosen is not None else [0,1]):print('independent fixed-tensor price',i,peaks[i],where[i],ends[i],flush=True)


if __name__=='__main__':main()
