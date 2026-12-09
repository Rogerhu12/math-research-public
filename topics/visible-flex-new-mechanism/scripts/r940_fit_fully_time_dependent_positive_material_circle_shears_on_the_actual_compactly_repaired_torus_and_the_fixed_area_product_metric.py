"""Fit a common-area product target in material coordinates by genuinely
time-dependent anchored circle shears on the compactly repaired torus.
The physical area quadrature is fixed independently of trial relabelings."""
from pathlib import Path
import gc,json
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack,block_diag
from constant_area_parallel_repair import Shape,scalar_jets,material,report
from compact_world_parallel_repair import covariant,bump
from positive_product_common_tensor import Goal,unpack,mat,gd
from anchored_positive_physical_pairs import Anchors,SH
from geometry import Basis
TAU=np.linspace(0.,1.,5)
def hat(t):
 x=min(3,int(t*4));h=(t-TAU[x])*4;h=h*h*(3-2*h);g=np.zeros(5);g[x]=1-h;g[x+1]=h;return g
class Surface:
 def __init__(self,p):
    k=np.load(p/'time_localized_ambient_second_jet_controls_on_the_actual_area_normalized_parallel_torus.npz')
    c=np.load(p/'globally_positive_area_normalized_product_metric_on_the_actual_compact_world_torus.npz')
    self.c=c['controls'];self.dc=k['density'];self.f=Shape(p);self.f.setup({'control':k['reference']});self.f.measure(0.)
    self.spec=unpack(k['spec']);self.world=k['control'];self.off=PchipInterpolator(k['time'],k['offset'])
    self.quad=material((63,73),.208);self.norm={};self.ts=k['held'][:,1,0];self.extra=np.unique(k['witness'].reshape(-1,2),axis=0)
    v=Goal(self.f,material((83,97),.442),self.dc);self.sc=self.f.area0/v.integral(self.c)[0]
 def raw(self,t,p):
    W=covariant(self.f,t,p,float(self.off(t)));T=W[:,1:3].copy()
    for a,(ct,h,c,v,d,kind,r) in zip(self.world,self.spec):
        b=a*bump(t,ct,h)
        if b==0:continue
        ii=np.flatnonzero(((W[:,0]-c)**2).sum(axis=1)<r*r)
        if len(ii):T[ii]+=b*scalar_jets(W[ii],kind,c,v,r)[:,1:3,None]*d
    return T@T.transpose(0,2,1),W[:,1:3]
 def metric(self,t,p):
    if t not in self.norm:
        g,T=self.raw(t,self.quad);A=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1).mean()
        self.norm[t]=A/np.sqrt(np.linalg.det(g)).mean()
    return self.norm[t]*self.raw(t,p)[0]
def mapped(t,p,layers):
 y=p.copy();J=np.broadcast_to(np.eye(2),(len(p),2,2)).copy();g=hat(t)
 for axis,s in layers:
    coef=np.tensordot(g,s,axes=1);b=Basis(y,*SH,1).jets(coef)[:,:,0];P=np.broadcast_to(np.eye(2),J.shape).copy()
    P[:,axis]+=b[:,1:];J=P@J;y[:,axis]+=b[:,0];y%=1.
 return y,J
class Grid:
 def __init__(self,s,ts,nm,off,extra):
    self.s=s;self.ts=np.unique(ts);self.q=np.vstack((material(nm,off),extra))
    tg=Goal(s.f,self.q,s.dc);H,_=tg.at(s.c,s.sc);self.Q=np.linalg.inv(np.linalg.cholesky(mat(H)))
 def prices(self,layers,axis=-1):
    values=[];feet=[];rows=[];bounds=[];Q=self.Q
    for t in self.ts:
        z,J=mapped(t,self.q,layers);g=self.s.metric(t,z);TQ=Q@J.transpose(0,2,1)
        ev,V=np.linalg.eigh(TQ@g@TQ.transpose(0,2,1));V=TQ.transpose(0,2,1)@V
        values.append([t,ev[:,0].min(),ev[:,1].max()]);feet.append([t,*self.q[ev[:,0].argmin()],*self.q[ev[:,1].argmax()]])
        if axis<0:continue
        for h,sg in [(0,-1),(1,1)]:
            penalty=sg*(ev[:,h]-1);tag=np.floor(self.q*[17,19]).astype(int)@np.array([19,1]);ids=[];seen=set()
            for i in np.argsort(-penalty):
                if tag[i] in seen:continue
                seen.add(tag[i]);ids.append(i)
                if len(ids)==16:break
            ids=np.array(ids);p=z[ids];delta=np.zeros(2);delta[axis]=2**-17
            dg=(self.s.metric(t,(p+delta)%1)-self.s.metric(t,(p-delta)%1))/(2*delta[axis]);w=V[ids,:,h]
            aval=np.einsum('ni,nij,nj->n',w,dg,w);bval=2*np.einsum('ni,ni->n',g[ids,axis],w)
            bb=Basis(p,*SH,1).b
            row=bb[0].multiply(aval[:,None])+bb[1].multiply((bval*w[:,0])[:,None])+bb[2].multiply((bval*w[:,1])[:,None])
            rows.append(hstack([sg*u*row for u in hat(t)],format='csr'));bounds.extend(-penalty[ids])
    return np.asarray(values),np.asarray(feet),vstack(rows,format='csr') if rows else None,np.array(bounds)
def err(a):return max(1-a[:,1].min(),a[:,2].max()-1)
def main():
 p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);f=Surface(p);anc=Anchors(p)
 extra=f.extra;ts=np.unique(np.r_[f.ts[::17],f.ts[-1],np.arange(17)/16]);layers=[];history=[];store=[];lower=[]
 wide=Grid(f,np.unique(np.r_[f.ts[::5],0.,1.,(np.arange(29)+.48)/29]),(31,39),.837,extra);v,a,_,_=wide.prices([]);initial=err(v)
 source=np.load(p/'true_area_preserving_parallel_torus_schedule_and_one_positive_common_density.npz')
 for it in range(9):
    ax=it%2;act=list(np.argsort(np.maximum(1-v[:,1],v[:,2]-1))[-30:]);hot=a[act]
    q=np.unique(np.vstack((extra,hot[:,1:].reshape(-1,2))),axis=0)
    work=Grid(f,np.unique(np.r_[ts,hot[:,0]]),(23,29),.618,q)
    old,wit,M,rhs=work.prices(layers,ax);n=M.shape[1];pre=max(err(v),err(old))
    eq=block_diag([csr_matrix(anc.A)]*5,format='csr')
    A=hstack([M,-M,csr_matrix(-np.ones((M.shape[0],1)))],format='csr');E=hstack([eq,-eq,csr_matrix((eq.shape[0],1))])
    t=.006 if it<4 else .004
    lp=linprog(np.r_[np.full(2*n,.000055),1.],A_ub=A,b_ub=rhs,A_eq=E,b_eq=np.zeros(eq.shape[0]),bounds=[(0,t)]*(2*n)+[(.10,.80)],method='highs')
    if not lp.success:history.append([it,False,lp.message]);continue
    dv=(lp.x[:n]-lp.x[n:2*n]).reshape(5,-1);attempt=[];ok=False
    for h in (1.,.5,.25,.125,.0625):
        X=[anc.exact(ax,h*b) for b in dv]
        if any(b is None for b in X):continue
        c=np.asarray([b[0] for b in X]);test=layers+[(ax,c)];u,ft,_,_=wide.prices(test);w,_,_,_=work.prices(test)
        e=max(err(u),err(w));attempt.append([h,err(w),err(u),min(b[2] for b in X)])
        if e<pre-4e-6 and err(u)<=err(v)+.00008:
            layers=test;store.append(np.asarray([b[1] for b in X]));lower.append(min(b[2] for b in X));v,a=u,ft;ok=True;break
        # Retain the new material witnesses at rejected larger steps.
        bad=np.argsort(np.maximum(1-u[:,1],u[:,2]-1))[-5:];extra=np.unique(np.vstack((extra,ft[bad,1:].reshape(-1,2))),axis=0)
    history.append([it,ok,pre,attempt]);print('five-time-anchored-layer',history[-1],flush=True)
    del work;gc.collect()
 ts=np.unique(np.r_[f.ts,(np.arange(103)+.371)/103]);q=np.unique(np.vstack([extra,a[:,1:].reshape(-1,2)]),axis=0)
 held=Grid(f,ts,(55,67),.181,q);before,_,_,_=held.prices([]);after,feet,_,_=held.prices(layers)
 chart_err=max(np.max(abs((mapped(t,anc.m,layers)[0]-anc.m+.5)%1-.5)) for t in (0.,.118, .515,.751,1.))
 if chart_err>2e-12:raise ArithmeticError('material anchors')
 pars=dict(axes=np.array([v[0] for v in layers],int),decimal=np.array([v[1] for v in layers]),free_numerators=np.array(store),times=TAU,piv=anc.piv,free=anc.free,held_before=before,held_after=after,held_witness=feet)
 np.savez_compressed(out/'actual_five_time_anchored_full_material_charts_on_the_compact_world_torus_and_its_fixed_product_metric.npz',**pars)
 rr=dict(before_and_after_independent=[err(before),err(after)],lower_and_upper=[after[:,1].min(),after[:,2].max()],work_initial=initial,work_last=err(v),layers=len(layers),independent_times=len(ts),material_sites=len(held.q),
    positive_all_time_layer_bounds=lower,exact_anchor_count=len(anc.m),finite_anchor_check=chart_err,target_held_fixed=True,area_scale_of_fixed_target=f.sc,history=history)
 report(out,'fully-time-dependent-anchored-shears-on-the-complete-positive-product-target.json',rr)
 print('anchored-product-full-movie',{k:v for k,v in rr.items() if k!='history'},flush=True)
if __name__=='__main__':main()
