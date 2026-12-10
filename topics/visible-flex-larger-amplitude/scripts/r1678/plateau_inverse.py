"""Exact modal matching by continuation through a node and inverse design beyond it."""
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
    t=np.asarray(t,float)
    edge=np.where((t>0)&(t<1),t,.5)
    value=expit(1/(1-edge)-1/edge)
    speed=value*(1-value)*(1/(1-edge)**2+1/edge**2)
    return np.where(t<=0,0,np.where(t>=1,1,value)),np.where((t<=0)|(t>=1),0,speed)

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
    x,u,r,z,p,dp,h2,p2,h6,p6=data
    Q=dp/2-p*p
    du=-Q-u*u
    r1=-u*r;r2=(u*u-du)*r;z1=L*r*r;z2=-2*u*z1
    def frame(a,b,c):
        return np.stack(np.broadcast_arrays(a[:,None]+0*q,b[:,None]+0*q,c[:,None]+0*q),axis=-1)
    zero=0*r
    F=frame(r,zero,L*z);X=frame(r1,zero,z1);V=frame(zero,r,zero)
    XX=frame(r2,zero,z2);XV=frame(zero,r1,zero);VV=frame(-r,zero,zero)
    for m,h,dh,weight in [(2,h2,p2,A*(1-ratio)),(6,h6,p6,A*ratio)]:
        k=m-1/m
        a=r*h;da=r*(dh-u*h);dd=r*((u*u-du-m*m*Q)*h-2*u*dh)
        b=(u*h-dh/m**2)/L
        db=(u*dh-u*u*h)/L
        ddb=(-2*u*du*h+(du-u*u)*dh-u*m*m*Q*h)/L
        cc=np.cos(m*q)*weight;ss=np.sin(m*q)*weight
        def add(v,vr,vt,vz):
            v[...,0]+=vr;v[...,1]+=vt;v[...,2]+=vz
        for target,aa,bb in [(F,a,b),(X,da,db),(XX,dd,ddb)]:
            add(target,aa[:,None]*cc,-aa[:,None]*ss/m,bb[:,None]*cc)
        for target,aa,bb in [(V,a,b),(XV,da,db)]:
            add(target,-k*aa[:,None]*ss,0,-m*bb[:,None]*ss)
        add(VV,-m*k*a[:,None]*cc,-k*a[:,None]*ss,-m*m*b[:,None]*cc)
    return F,X,V,XX,XV,VV

def dot(a,b):
    return np.einsum('...i,...i->...',a,b)
def score(body,data,L,A,nq,ratio):
    q=np.linspace(0,np.pi/2,nq)
    F,X,V,XX,XV,VV=world(data,L,A,q,ratio)
    norm=np.cross(V,X);det=dot(norm,norm)
    if det.min()<=0:
        raise ValueError("rank")
    N=norm/np.sqrt(det)[...,None]
    E,C,G=dot(X,X),dot(X,V),dot(V,V)
    i,j,k=-dot(N,XX),-dot(N,XV),-dot(N,VV)
    mean=(i*G+k*E-2*j*C)/(2*det)
    gauss=(i*k-j*j)/det
    curvature=abs(mean)+np.sqrt(np.maximum(0,mean*mean-gauss))
    index=np.unravel_index(np.argmax(curvature),curvature.shape)
    pole_k=abs(L/body.pe)+abs(3*A*(1-ratio)*body.pe*body.hp_ratio/L)
    maximum=max(float(curvature[index]),pole_k)
    radius=max(float(np.sqrt(dot(F,F).max())),L*body.zpole)
    D=2*radius
    t=np.array([.03,.06,.09,.12,.16,.21,.28,.38,.54,.75,1.0])
    supports=[]
    for vertical in t:
        extra=vertical-1
        val=(dot(F,N)+extra*F[...,2]*N[...,2])/(1+extra*N[...,2]**2)
        supports.append(min(float(val.min()),L*body.zpole))
    ib=int(np.argmax(supports))
    gminus=world(data,L,-A,q,ratio)
    E1=dot(gminus[1],gminus[1]);F1=dot(gminus[1],gminus[2]);G1=dot(gminus[2],gminus[2])
    gram=max(np.max(abs(E1/E-1)),np.max(abs(G1/G-1)),np.max(abs(F1-C)/np.sqrt(E*G)))
    return dict(L=L,A=A,c6_over_A=ratio,D=D,mark=2*A/D,curvature=maximum,
                curvature_x=float(data[0][index[0]]),curvature_q=float(q[index[1]]),
                pole_curvature=pole_k,focal_ratio=1/(maximum*D),
                support_ratio=float(supports[ib]/D),Wz=float(t[ib]),
                relative_endpoint_gram=float(gram))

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
