"""Free discovery of a radial metric on one unchanged physical 456-coefficient field."""
import argparse
import hashlib
import json
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from two_cuff_source_basis import SourceField,SourceKernel
from two_cuff_moments import quadrature
from two_cuff_joint import radial

def probe(layout,x,geom,kernel,y,u):
    rows=[]
    for v in np.array_split(y,(len(y)+8)//9):
        model=SourceField(*layout,v,u,*geom)
        _,a,b,aa,ab,bb=model.fields(x)
        n=np.cross(a,b);det=(n*n).sum(2);n/=np.sqrt(det)[:,:,None]
        dot=lambda p,q:np.sum(p*q,axis=2)
        ei,fi,gi=dot(a,a),dot(a,b),dot(b,b)
        A,B,C=dot(n,aa),dot(n,ab),dot(n,bb)
        k=(A*C-B*B)/det
        hist=(A*gi-2*B*fi+C*ei)/(2*det)
        d=np.sqrt(np.maximum(0,hist*hist-k));k1=hist-d;k2=hist+d
        sig=np.where(v<.2,1.,-1.)[:,None]
        worst=np.min(np.minimum(sig*k1,sig*k2),axis=1)
        e,g,ep,gp,gpp=radial(model,x,kernel.H,False)[0]
        kg=-gpp/(2*e*g)+gp*gp/(4*e*g*g)+ep*gp/(4*e*e*g)
        rows.append(dict(y=v,e=e[:,0],g=g[:,0],drift=(gp/g-ep/(2*e))[:,0],kg=kg[:,0],kl=k.min(1),kh=k.max(1),
            worst=worst,E=ei,F=fi,G=gi))
    return {k:np.concatenate([row[k] for row in rows]) for k in rows[0]}

def basis(y,segments):
    degree=7
    k=np.r_[np.zeros(degree+1),np.arange(1,segments)/segments,np.ones(degree+1)]
    n=len(k)-degree-1
    spline=BSpline(k,np.eye(n),degree)
    return [spline.derivative(d)(y)[:,6:-6] for d in range(3)]

def observe(r,coef,segments):
    b,b1,b2=basis(r['y'],segments);v=b@coef
    kg=r['kg']-(b2@coef+r['drift']*(b1@coef))/(r['e']*(1+v))
    gramE=r['E']/r['e'][:,None]-1;Gnew=r['g']*(1+v)**2
    gramF=r['F']/np.sqrt(r['e']*Gnew)[:,None];gramG=r['G']/Gnew[:,None]-1
    gram=(abs(gramE+gramG)/2+np.hypot((gramE-gramG)/2,gramF)).max()
    bad=r['worst'] < -1e-5
    return dict(gauss=float(np.max(np.maximum(r['kh']-kg,kg-r['kl']))),theta_halfspan=float(((r['kh']-r['kl'])/2).max()),
       gram=float(gram),signed_debt=float(np.maximum(0,np.minimum(kg,-r['worst'])).max()),direction_bad_rings=int(((kg>1e-5)&bad).sum()),
       positive_rings=int((kg>1e-5).sum()),max_relative_radius_change=float(abs(v).max()))

def solve(r,segments,delta,eta,buffer=0):
    b,b1,b2=basis(r['y'],segments);op=b2+r['drift'][:,None]*b1
    wrong=r['worst'] < -1e-5
    if buffer:
        wrong=np.convolve(wrong.astype(int),np.ones(2*buffer+1,dtype=int),mode='same')>0
    def feasible(t):
        lower=r['kh']-t;upper=r['kl']+t
        upper[wrong]=np.minimum(upper[wrong],-eta*np.sin(np.pi*r['y'][wrong])**2)
        if np.any(lower>upper):return None
        lo=r['e']*(r['kg']-upper);hi=r['e']*(r['kg']-lower)
        M=np.r_[-op+lo[:,None]*b,op-hi[:,None]*b]
        n=b.shape[1]
        MM=np.r_[np.c_[M,np.zeros(len(M))],np.c_[np.eye(n),-np.ones(n)],np.c_[-np.eye(n),-np.ones(n)]]
        rs=np.r_[-lo,hi,np.zeros(2*n)]
        ans=linprog(np.r_[np.zeros(n),1.],A_ub=MM,b_ub=rs,bounds=[(-delta,delta)]*n+[(0,delta)],method='highs')
        return ans.x[:-1] if ans.success else None
    lower=float(np.max((r['kh']-r['kl'])/2));upper=max(1,3*lower)
    result=feasible(upper)
    while result is None and upper<100:
        upper*=2;result=feasible(upper)
    if result is None:return None,None
    for i in range(28):
        mid=(lower+upper)/2;trial=feasible(mid)
        if trial is None:lower=mid
        else:upper=mid;result=trial
    return result,upper

def run(a):
    src=np.load(a.parent);keys=src['keys'];x=src['coeff'];j,m=keys[:,:2].max(0);layout=(j+1,m)
    geom=tuple(float(src[k]) for k in ('length','width','b'));kernel=SourceKernel(layout,*geom,32)
    def angles(n,h,k):
        u=np.unique(np.r_[(np.arange(n)+h)*np.pi/n,quadrature(k)[0]])
        return np.unique(np.r_[u,np.mod(-u,np.pi)])
    yy=np.linspace(0,1,a.ny)
    if a.include_prior:yy=np.unique(np.r_[yy,(np.arange(457)+.39)/457])
    train=probe(layout,x,geom,kernel,yy,angles(133,.19,13))
    check=probe(layout,x,geom,kernel,(np.arange(a.check_y)+.39)/a.check_y,angles(157,.39,17))
    n=basis(train['y'],a.segments)[0].shape[1]
    print('unchanged_xyz',hashlib.sha256(x.astype('<f8').tobytes()).hexdigest(),'train',observe(train,np.zeros(n),a.segments),'heldout',observe(check,np.zeros(n),a.segments),flush=True)
    for delta in a.delta:
        coeff,t=solve(train,a.segments,delta,a.eta,a.buffer)
        if coeff is None:print('infeasible',delta,flush=True);continue
        output=dict(delta=delta,segments=a.segments,lp=t,coef_max=float(abs(coeff).max()),train=observe(train,coeff,a.segments),heldout=observe(check,coeff,a.segments),
               target_coefficient_sha=hashlib.sha256(coeff.astype('<f8').tobytes()).hexdigest())
        print(json.dumps(output),flush=True)
        if a.output:np.savez(a.output,metric_coeff=coeff,segments=a.segments,source_xyz_hash=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('parent');p.add_argument('--output')
    p.add_argument('--segments',type=int,default=36);p.add_argument('--ny',type=int,default=301);p.add_argument('--check-y',type=int,default=457)
    p.add_argument('--buffer',type=int,default=0);p.add_argument('--include-prior',action='store_true')
    p.add_argument('--eta',type=float,default=.0005);p.add_argument('--delta',action='append',type=float)
    a=p.parse_args();a.delta=a.delta or [.0001,.0005,.001,.003];run(a)
