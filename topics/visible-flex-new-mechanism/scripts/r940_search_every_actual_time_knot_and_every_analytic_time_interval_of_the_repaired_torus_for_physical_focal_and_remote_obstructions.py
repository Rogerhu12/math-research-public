"""An independent high-resolution search on the actual physical B1 movie, including every nonsmooth time knot."""
import os
import json
import time
import math
from fractions import Fraction as F
from pathlib import Path
from collections import OrderedDict
import numpy as np
from scipy.spatial import cKDTree
from scipy.linalg import expm
import r940_repair_the_true_focal_ray_of_the_registered_four_step_torus_with_world_fields_of_prescribed_second_order_and_free_initial_diameter as prior
phys=prior.phys


def coeff(C,h):return np.array([np.interp(h,np.linspace(0,1,len(C)),i) for i in C.T])


def linear(w,centers,bs,mats,inv,A):
    out=w@A.T
    f=prior.dot
    for c,b,M in zip(centers,bs,mats):
        y=w[:,0]-c;g=np.exp(-inv*f(y,y)/2);v=b+y@M.T;t=w[:,1:3]@M.T
        dg=-inv*np.einsum('pd,pid->pi',y,w[:,1:3],optimize=True)
        out[:,0]+=g[:,None]*v
        out[:,1:3]+=g[:,None,None]*(t+dg[:,:,None]*v[:,None,:])
        for k,(i,j) in enumerate(((0,0),(0,1),(1,1)),3):
            val=dg[:,i]*dg[:,j]-inv*(f(w[:,1+i],w[:,1+j])+f(y,w[:,k]))
            out[:,k]+=g[:,None]*(w[:,k]@M.T+dg[:,i,None]*t[:,j]+dg[:,j,None]*t[:,i]+val[:,None]*v)
    return out


class Fast:
    def __init__(self,m,C,l,h):
        film=m.m.film;self.h=h;body=film.body;P,c,n,A=body.phase(h);self.P=P
        coc=coeff(film.old,h);self.M1=np.eye(3)[None]*coc[1:64:2,None,None];self.c1=c;self.b1=coc[:64:2,None]*n
        self.mat=np.eye(3)+coc[-1]*A;self.i1=1/1.65**2;self.i2=1/1.42**2
        a=phys.grid(8,2).reshape(-1,2)+[.021,.117];v=self.first(a);e=phys.unit(v[:,1]);norm=phys.spin(v);f=np.cross(norm,e)
        a=e[:,:,None]*e[:,None,:]-f[:,:,None]*f[:,None,:];b=e[:,:,None]*f[:,None,:]+f[:,:,None]*e[:,None,:]
        self.c2=v[:,0];w=coeff(m.initial,h)[:32];self.M2=w[::2,None,None]*a+w[1::2,None,None]*b;self.zero=np.zeros_like(self.c2)
        g=self.second(phys.grid(79,43).reshape(-1,2));self.scale=np.sqrt(phys.TARGET_AREA/np.linalg.norm(np.cross(g[:,1],g[:,2]),axis=1).mean())
        v=self.scale*self.second(l);self.centers=np.repeat(v[:,0],2,axis=0);self.normals=np.repeat(phys.spin(v),2,axis=0)
        self.rep=prior.Repair.__new__(prior.Repair);self.rep.width=np.tile([.31,.72],len(l))
        self.rep.aff=np.array([np.eye(3),np.diag([1.,-1.,0]),np.diag([.5,.5,-1.]),[[0,1,0],[1,0,0],[0,0,0]],
                    [[0,0,1],[0,0,0],[1,0,0]],[[0,0,0],[0,0,1],[0,1,0]]])
        self.rep.nd=len(self.rep.width)+6;self.rep.center=lambda t:(self.centers,self.normals)
        self.C=C
    def first(self,p):
        return linear(phys.evaluate(self.P,p),self.c1,self.b1,self.M1,self.i1,self.mat)
    def second(self,p):return linear(self.first(p),self.c2,self.zero,self.M2,self.i2,np.eye(3))
    def raw(self,p):return self.rep.deform(self.scale*self.second(p),self.h,self.C)
    def refine(self,p,step,rounds=6):
        g=np.array(np.meshgrid(np.arange(-2,3),np.arange(-2,3))).reshape(2,-1).T;best=np.asarray(p).reshape(-1,2)
        for k in range(rounds):
            q=(best[:,None]+g[None]*step*.37**k)%1
            val=prior.curv(self.raw(q.reshape(-1,2))).reshape(q.shape[:2]);ix=val.argmin(axis=1)
            best=q[np.arange(len(ix)),ix];r=val[np.arange(len(ix)),ix]
        i=r.argmin();return float(r[i]),best[i].tolist()
    def remote(self,p):
        w=self.raw(p);v,ii,ij=phys.geometry(w);return min(v['ordinary'],v['opposite'])


def main():
    start=time.monotonic();m=prior.previous.World()
    z=np.load(next(Path('genuine-repair').rglob('actual-focal-repair-field-on-the-whole-registered-torus.npz')));C=z['controls'];labels=z['labels']
    q=phys.grid(133,73).reshape(-1,2)+[.173/133,.437/73];far=phys.grid(61,33).reshape(-1,2)+[.163/61,.377/33]
    ids=np.arange(13)*89;qtest=q[ids];ref=prior.Repair(m,labels);check=[];rows=[]
    phase=sorted(set([F(i,47) for i in range(48)]+[F(i,8) for i in range(9)]+[F(i,len(m.m.film.body.parent)-1) for i in range(len(m.m.film.body.parent))]))
    part=int(os.getenv('TRUE_PART','0'));sel=np.array_split(np.arange(len(phase)-1),4)[part].tolist();cache=OrderedDict()
    def get(t):
        if t not in cache:
            cache[t]=Fast(m,C,labels,float(t))
            if len(cache)>5:cache.popitem(last=False)
        return cache[t]
    for h in (F(0),F(23,47),F(1)):
        a=get(h).raw(qtest);b=ref.raw(float(h),qtest,C);check.append(abs(a-b).max(axis=(0,2)).tolist())
    if np.max(check)>2e-8:raise ArithmeticError(('actual independent world derivative replay',check))
    visited={}
    def test(t):
        if t in visited:return visited[t]
        st=get(t);v=prior.curv(st.raw(q));sel=[]
        for i in np.argsort(v):
            if all(np.linalg.norm(((q[i]-q[j]+.5)%1-.5)*[80,44])>1.8 for j in sel):sel.append(i)
            if len(sel)>=10:break
        r,p=st.refine(q[sel],np.array([1/210,1/115]))
        rr=st.remote(far);vis=dict(time=str(t),focal=r,label=p,sampled_remote=rr)
        visited[t]=vis;return vis
    for i in sel:
        left,right=phase[i:i+2];ts=[left+(right-left)*F(j,4) for j in range(5)];rs=[test(t) for t in ts]
        rows.append([str(left),str(right),min(x['focal'] for x in rs),min(x['sampled_remote'] for x in rs)])
    for left,right,value,remote in sorted(rows,key=lambda x:x[2])[:3]:
        a,b=F(left),F(right)
        for it in range(4):
            ts=[a+(b-a)*F(j,4) for j in range(5)];v=[test(t)['focal'] for t in ts];k=int(np.argmin(v));a,b=ts[max(0,k-1)],ts[min(4,k+1)]
    best=min(visited.values(),key=lambda x:x['focal']);rm=min(visited.values(),key=lambda x:x['sampled_remote'])
    out=dict(part=part,knot_count=len(phase),time_interval_count=len(rows),true_time_evaluations=len(visited),
        minimum_focal=best,minimum_searched_remote=rm,initial_diameter_lower=9.4790584,required_lower=.94790584,
        work_radius=.94835,replay=check,seconds=time.monotonic()-start)
    Path('complete-time-knot-and-interior-physical-obstruction-search.json').write_text(json.dumps(dict(summary=out,intervals=rows,raw=list(visited.values()))))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
