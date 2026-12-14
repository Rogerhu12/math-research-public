"""Exact modal matching by continuation through a node and inverse design beyond it."""
from pathlib import Path as _material_path_v2
import importlib.util as _material_loader_v2
_material_spec_v2 = _material_loader_v2.spec_from_file_location("_r1678_material_formulas", _material_path_v2(__file__).with_name("shared_material_formulas.py"))
_material_formulas_v2 = _material_loader_v2.module_from_spec(_material_spec_v2)
_material_spec_v2.loader.exec_module(_material_formulas_v2)
import json
import os
from math import comb
from pathlib import Path

import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import solve_ivp
from scipy.special import expit

v = Polynomial([0,1])
bernstein = (1.4375,.546,.502,.565,1.)
poly = .5704*sum(a*comb(4,j)*v**(2*j+3)*(1-v*v)**(4-j)
                  for j,a in enumerate(bernstein))
dq = poly.deriv()*(1-v*v)
ode = dict(method="DOP853",rtol=6e-12,atol=4e-14,dense_output=True)

def step(t):
    return _material_formulas_v2.step(expit, np, t)

def guard(iv):
    if not iv.success:
        raise ValueError(iv.message)
    return iv.sol

class Physical:
    def __init__(self,c,width,factor,ratio,length):
        self.c=c
        self.start=c+width
        self.p0=p0=factor*poly(np.tanh(self.start))
        def base(x):
            t=np.tanh(x)
            p,p1=poly(t),dq(t)
            s,sp=step((x-c)/width)
            return (1-s)*p+s*p0,(1-s)*p1+(p0-p)*sp/width
        self.base=base
        def core(x,Y):
            u,logr,z,logh,W,D=Y
            p,px=base(x)
            return [p*p-px/2-u*u,-u,np.exp(2*logr),-2*p,D,12*p*D-12*px*W]
        self.first=guard(solve_ivp(core,(0,self.start),[0,0,0,0,1,0],**ode))
        state=self.first(self.start)
        W,D=state[-2:]
        if min(W,-D,p0)<=1e-8:
            raise ValueError("initial node orientation")
        self.const=W-D/(12*p0)
        travel=np.log(-ratio*self.const*12*p0/D)/(12*p0)
        if travel<=0:
            raise ValueError("node did not follow initial segment")
        self.node=self.start+travel
        self.w2=(1-ratio)*self.const
        self.v2=-ratio*self.const*12*p0
        self.length=length/(12*p0)
        self.end=self.node+self.length
        def vel(x):
            t=x-self.node
            s,sp=step(t/self.length)
            value=self.v2*np.exp(12*p0*t)
            return value*(1-s),value*(12*p0*(1-s)-sp/self.length)
        self.vel=vel
        def middle(x,Y):
            u,logr,z,logh,P,W=Y
            D,Dp=vel(x)
            px=(P*D-Dp/12)/W
            return [P*P-px/2-u*u,-u,np.exp(2*logr),-2*P,px,D]
        u,lr,z,lh=self.constant(travel,state[:4],p0)
        self.mid=guard(solve_ivp(middle,(self.node,self.end),
                                 [u,lr,z,lh,p0,self.w2],**ode))
        self.final=self.mid(self.end)
        u,lr,z,lh,self.pe,self.we=self.final
        if not (.025<self.pe<6 and u+self.pe>1e-7):
            raise ValueError("outgoing polar coefficient or reciprocal radius guard")
        self.zpole=z+np.exp(2*lr)/(self.pe+u)
        self.hp_ratio=np.exp(lh-2*lr)*((1+u/self.pe)/2)**2
    @staticmethod
    def constant(t,state,p):
        u,lr,z,lh=state
        a=np.tanh(p*t)
        den=1+a*u/p
        if np.min(den)<=0:
            raise ValueError("constant-segment radius")
        return (p*(a+u/p)/den,lr-np.log(np.cosh(p*t)*den),
                z+np.exp(2*lr)*a/(p*den),lh-2*p*t)
    def data(self,n):
        # Both interface neighborhoods and the entire true constant polar tail.
        x=np.unique(np.r_[np.linspace(0,self.c,n),np.linspace(self.c,self.start,n),
                np.linspace(self.start,self.node,n),np.linspace(self.node,self.end,2*n),
                self.end+np.linspace(0,7.5,n*2)/self.pe])
        vals=np.zeros((8,len(x)))
        masks=(x<=self.start,(x>self.start)&(x<=self.node),
               (x>self.node)&(x<self.end),x>=self.end)
        for i,m in enumerate(masks):
            if not np.any(m):
                continue
            t=x[m]
            if i==0:
                u,lr,z,lh,W,D=self.first(t);p,dp=self.base(t)
            elif i==1:
                st=self.first(self.start)
                u,lr,z,lh=self.constant(t-self.start,st[:4],self.p0)
                d=st[-1]*np.exp(12*self.p0*(t-self.start))
                W=self.const+d/(12*self.p0);D=d
                p=np.full_like(t,self.p0);dp=0*t
            elif i==2:
                u,lr,z,lh,p,W=self.mid(t);D,Dp=self.vel(t);dp=(p*D-Dp/12)/W
            else:
                u,lr,z,lh=self.constant(t-self.end,self.final[:4],self.pe)
                p=np.full_like(t,self.pe);dp=0*t;W=np.full_like(t,self.we);D=0*t
            vals[:,m]=np.array([u,lr,z,lh,W,D,p,dp])
        u,lr,z,lh,W,D,p,dp=vals
        h=np.exp(lh)
        return x,u,np.exp(lr),z,p,dp,h,-2*p*h,h**3*W,h**3*(D-6*p*W)

def world(data,L,A,q,ratio):
    return _material_formulas_v2.world(np, data, L, A, q, ratio)

def dot(a,b):
    return np.einsum('...i,...i->...',a,b)
def score(body,data,L,A,nq,ratio):
    return _material_formulas_v2.score(dot, np, world, body, data, L, A, nq, ratio)

def main():
    # Every accepted profile has an analytically decaying pure sixth mode.
    word=os.environ["FAMILY_WORD"]
    inputs={"core":[(.55,.22,1),(.68,.30,1),(.82,.34,1),(.96,.36,1),
                    (1.08,.40,1),(1.25,.40,1)],
            "shoulder":[(.68,.50,.92),(.8,.6,1.10),(.94,.72,.95),
                        (1.13,.64,1.12),(1.3,.56,.9),(1.5,.45,1.05)]}[word]
    records=[];vectors={};raw=[]
    for idx,(c,width,k) in enumerate(inputs):
        for j in (1.75,2.8,5.5):
            for ell in (.45,1.10,2.10):
                pars=[c,width,k,j,ell]
                try:
                    body=Physical(*pars);coarse=body.data(16);fine=body.data(52)
                    tested=[score(body,coarse,L,A,32,-1/72) for L in
                            (.165,.205,.2415,.275,.315,.365) for A in (.315,.336,.355)]
                    def merit(value):
                        return min(value["mark"]/.2,value["focal_ratio"]/.1,value["support_ratio"]/.1)
                    top=sorted(tested,key=merit,reverse=True)[:2]
                    audited=[score(body,fine,z["L"],z["A"],97,-1/72) for z in top]
                    for z in audited:
                        z["merit"]=merit(z)
                    row=dict(params=pars,positive_tail=body.pe,waist_to_node=body.node,
                             end=body.end,coarse=tested,fine=audited)
                    out=max(audited,key=merit)
                    raw.append((out['merit'],len(records)))
                    print('EXACT_DUAL_PROFILE',json.dumps(dict(params=pars,tail=body.pe,best=out),
                          allow_nan=False),flush=True)
                    vectors['meridian_'+str(len(records))]=np.asarray(fine)
                except (ValueError,RuntimeError,OverflowError) as error:
                    row=dict(params=pars,guard=str(error))
                records.append(row)
        Path('dual_profile.json').write_text(json.dumps(records,allow_nan=False)+'\n')
        np.savez_compressed('dual_meridians.npz',**vectors)
    print('DUAL_CENSUS',word,len(records),len(raw),sorted(raw,reverse=True)[:4],flush=True)
if __name__=="__main__":
    main()
