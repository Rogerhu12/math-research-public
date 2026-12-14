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

class InverseShoulder:
    """The polynomial in the inverse square root matches both endpoint jets."""
    def __init__(self,a,d,bend,skew,B,original):
        self.a=a;self.d=d;self.pe=B;self.base=original
        u,lr,z,lh,W,V=original(a);self.wa=W
        p=poly(np.tanh(a));dp=dq(np.tanh(a))
        if abs(W)<1e-7:
            raise ValueError("attachment at the modal node")
        k=-V/(2*W)
        k2=3*(V/W)**2/4-6*(p*V/W-dp)
        self.press=p-k/6
        t=Polynomial([0,1]);s=t**3*(10-15*t+6*t*t)
        h1=t-6*t**3+8*t**4-3*t**5
        h2=(t*t-3*t**3+3*t**4-t**5)/2
        bubble=64*t**3*(1-t)**3
        raw=1-s+d*k*h1+d*d*k2*h2+bubble*(bend+skew*(2*t-1))
        self.t,self.w=np.polynomial.legendre.leggauss(16)
        self.t=(self.t+1)/2;self.w=self.w/2
        df,ds=raw.deriv()(self.t),s.deriv()(self.t)
        co=[B+2*np.dot(self.w,ds*ds)/(3*d),
            4*np.dot(self.w,df*ds)/(3*d),
            2*np.dot(self.w,df*df)/(3*d)-self.press]
        roots=np.roots(co)
        candidates=[]
        for root in roots:
            if abs(root.imag)>1e-12 or root.real<.08:
                continue
            U=raw+root.real*s
            critical=[0.,1.]+[x.real for x in U.deriv().roots()
                              if abs(x.imag)<1e-10 and 0<x.real<1]
            if min(U(np.array(critical)))>.055:
                candidates.append((abs(np.log(root.real)),root.real,U))
        if not candidates:
            raise ValueError("quadratic end-slope/positive shoulder")
        self.roots=sorted(candidates,key=lambda z:z[0])

    def activate(self,idx):
        _,self.uend,self.U=self.roots[idx]
        self.J=self.U.deriv();self.K=self.J.deriv()
        def rhs(x,V):
            u,lr,z,lh=V
            p,dp,_,_=self.model((x-self.a)/self.d)
            return [p*p-dp/2-u*u,-u,np.exp(2*lr),-2*p]
        self.sol=guard(solve_ivp(rhs,(self.a,self.a+self.d),self.base(self.a)[:4],**ode))
        self.end=self.a+self.d
        self.final=self.sol(self.end)
        u,lr,z,lh=self.final;B=self.pe
        if u+B<=1e-6:
            raise ValueError("outer radius growth")
        self.zpole=z+np.exp(2*lr)/(B+u)
        self.hp_ratio=np.exp(lh-2*lr)*((1+u/B)/2)**2
        pend=self.model(1.)[0]
        if abs(pend-B)>2e-8:
            raise ValueError("quadratic polar-slope audit")
    def model(self,t):
        t=np.asarray(t);U,J,K=self.U(t),self.J(t),self.K(t)
        integral=t*np.sum(self.w*self.J(t[...,None]*self.t)**2,axis=-1)
        p=(self.press-2*integral/(3*self.d)+U*J/(6*self.d))/U**2
        dp=(U*K/6-J*J/2)/(self.d*U)**2-2*p*J/(self.d*U)
        W=self.wa/U**2
        return p,dp,W,-2*W*J/(self.d*U)
    def data(self,n):
        a,d=self.a,self.d
        x=np.unique(np.r_[np.linspace(0,a,2*n),a+d*np.linspace(0,1,3*n),
                               a+d+np.linspace(0,8,2*n)/self.pe])
        vals=np.zeros((8,len(x)))
        masks=(x<=a,(x>a)&(x<a+d),x>=a+d)
        for i,m in enumerate(masks):
            t=x[m]
            if i==0:
                u,lr,z,lh,W,D=self.base(t)
                p=poly(np.tanh(t));dp=dq(np.tanh(t))
            elif i==1:
                u,lr,z,lh=self.sol(t)
                p,dp,W,D=self.model((t-a)/d)
            else:
                u0,r0,z0,h0=self.final
                tt=self.pe*(t-a-d);v=np.tanh(tt);den=1+u0*v/self.pe
                u=self.pe*(v+u0/self.pe)/den;lr=r0-np.log(np.cosh(tt)*den)
                z=z0+np.exp(2*r0)*v/(self.pe*den);lh=h0-2*tt
                W=np.full_like(t,self.wa/self.uend**2)
                D=0*t;p=np.full_like(t,self.pe);dp=0*t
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
    def rhs(x,Y):
        u,lr,z,lh,W,D=Y;t=np.tanh(x);p=poly(t);dp=dq(t)
        return [p*p-dp/2-u*u,-u,np.exp(2*lr),-2*p,D,12*p*D-12*dp*W]
    base=guard(solve_ivp(rhs,(0.,3.5),[0.,0.,0.,0.,1.,0.],**ode))
    word=os.environ['FAMILY_WORD']
    if word=='inner':
        cuts=[.75,.86,.97,1.08,1.19,1.32,1.47]
        widths=[.42,.70,1.05,1.50,2.]
    else:
        cuts=[1.60,1.76,1.92,2.12,2.36,2.60,2.9]
        widths=[.40,.65,1.,1.4,1.85]
    def merit(row):
        return min(row['mark']/.2,row['focal_ratio']/.1,row['support_ratio']/.1)
    results=[];saved={};ranking=[];guards=0;trials=0
    for a in cuts:
        for d in widths:
            for b,s,B in [(0,0,.5704),(.10,0,.5704),(-.10,0,.5704),
                                (0,.08,.5704),(0,-.08,.5704),(0,0,.43),(0,0,.71)]:
                params=[a,d,b,s,B];trials+=1
                try:
                    body=InverseShoulder(*params,base)
                except (ValueError,RuntimeError) as error:
                    results.append(dict(params=params,guard=str(error)));guards+=1;continue
                for ix in range(len(body.roots)):
                    try:
                        body.activate(ix)
                        data=body.data(13)
                        rows=[score(body,data,L,A,22,f) for L in
                            (.205,.2415,.275,.315,.37) for A in (.32,.338,.356) for f in (-1/72,-.0035)]
                        top=sorted(rows,key=merit,reverse=True)[:2]
                        fine=body.data(49)
                        audit=[score(body,fine,r['L'],r['A'],83,r['c6_over_A']) for r in top]
                        val=max(audit,key=merit);val['merit']=merit(val)
                        ranking.append((val['merit'],len(results)))
                        results.append(dict(params=params,root=ix,U_end=body.uend,base_W=body.wa,
                                     pressure=body.press,trials=rows,fine=audit))
                        print('NATURAL_DUAL_SHOULDER',json.dumps(dict(params=params,root=ix,U=body.uend,
                                 best=val),allow_nan=False),flush=True)
                        if not saved or val['merit']>=max(z[0] for z in ranking):
                            saved['best_meridian']=np.asarray(fine);saved['best_params']=np.array(params)
                    except (ValueError,RuntimeError,OverflowError) as err:
                        results.append(dict(params=params,root=ix,guard=str(err)));guards+=1
        Path('natural_dual.json').write_text(json.dumps(results,allow_nan=False)+'\n')
        np.savez_compressed('natural_dual.npz',**saved)
    print('NATURAL_CENSUS',word,trials,guards,len(ranking),sorted(ranking,reverse=True)[:4],flush=True)
if __name__=='__main__':
    main()
