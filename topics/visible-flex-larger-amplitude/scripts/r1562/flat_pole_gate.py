"""Exactly co-resonant mode-two disks with an infinitely flat exterior.
Only the nonzero physical pressure and outer limiting height are varied.
Incoming ridge, projected regularity and both true shape operators are tested
before spending a finite-path budget. All search stages keep their inputs.
"""
import hashlib,json,math,os
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial as Poly
from scipy.integrate import cumulative_simpson,quad
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
from scipy.stats import qmc
from pole_bernstein_signs import Input

class Flat(Input):
    def __init__(self,n,nr,nq,degree,cosgrid=True):
        super().__init__(n,nr,nq);self.degree=degree
        if cosgrid:self.x=(1-np.cos(np.pi*self.x))/2
        self.r=np.sqrt(self.x);self.r2=self.r[:,None]
        self.dense=(1-np.cos(np.pi*np.linspace(0,1,769)))/2
    def profile(self,z):
        n=self.n;d=self.degree;H=Poly([0.])
        bc=np.r_[1.,1+d/n,np.exp(z[:n-1])]
        for b,f in zip(bc,self.b):H=H+b*f
        x=Poly([0.,1.]);v=1-x;Q=v**d*H
        coeff=Q.coef.copy()
        for k in range(len(coeff)):coeff[k]=0. if k==1 else -coeff[k]/(k-1)
        B=np.exp(z[-2]);coeff[1]=-B-sum(coeff)
        P=Poly(coeff)
        DD=2*P+10*x*P.deriv()+4*x*x*P.deriv(2)
        K,rem=divmod(DD-2*Q,4*x)
        if abs(rem.coef).max()>5e-6:raise ValueError('center cancellation')
        # Taylor series of K/H in y=1-x. Its negative constant creates
        # exp(-constant/y**(d-1)), and is fixed by the prescribed true rim P(1).
        ht=np.array([(-1.)**i*H.deriv(i)(1.)/math.factorial(i) for i in range(d)])
        kt=np.array([(-1.)**i*K.deriv(i)(1.)/math.factorial(i) for i in range(d)])
        cc=np.zeros(d);cc[0]=-3*B/bc[-1]
        for k in range(1,d):
            cc[k]=(kt[k]-sum(ht[j]*cc[k-j] for j in range(1,k+1)))/bc[-1]
        mult=sum((float(c)*v**j for j,c in enumerate(cc)),Poly([0.]))
        V,rem=divmod(K-H*mult,v**d)
        if abs(rem.coef).max()>2e-5:raise ValueError('rim cancellation')
        dense=self.dense
        regular=cumulative_simpson(V(dense)/H(dense),x=dense,initial=0.)
        interpolator=CubicSpline(dense,regular)
        def values(xx):
            val=np.full_like(xx,-np.inf);mask=xx<1;rr=xx[mask];y=1-rr
            vv=interpolator(rr)-cc[-1]*np.log(y)
            for j in range(d-1):
                power=d-1-j
                vv+=cc[j]*np.expm1(-power*np.log(y))/power
            val[mask]=vv
            return val
        logs=values(dense);top=float(np.max(logs))
        if top>500 or not np.isfinite(top):raise ValueError('unresolved exponential peak')
        raw=np.exp(logs-top);norm=float(cumulative_simpson(raw,x=dense,initial=0.)[-1]/2)
        if not np.isfinite(norm) or norm<5e-6:raise ValueError('unresolved normalization')
        xx=self.x;mask=xx<1;T=np.exp(values(xx)-top)/norm
        tx=np.zeros_like(xx)
        rr=xx[mask]
        tx[mask]=T[mask]*(K(rr)/H(rr)/(1-rr)**d)
        return P,Q,DD,T,tx,bc,cc,norm
def score(g):
    # Corner and localized positive patches enter independently of the L2 bulk.
    return (max(0.,g['C']-3.8)/4)**2+1.8*g['opposite_K']+2*max(0,.22-g['raw_rank_min'])**2+1.5*max(0,g['rim_height']-.12)**2+max(0,g['max_abs_f']-.45)**2

def main():
    name=os.environ['SCIENCE_INPUT']
    n,d,seed={'flat-d2-p5':(5,2,2205),'flat-d2-p8':(8,2,2208),'flat-d3-p6':(6,3,2306)}[name]
    e=.54
    coarse=Flat(n,49,13,d);train=Flat(n,81,19,d)
    held=Flat(n,321,65,d);other=Flat(n,257,53,d,False)
    # Independent special-profile identity from degree-two explicit disk.
    if d==2:
        z=np.r_[np.log(1+2*np.arange(2,n+1)/n),0.,math.log(.02)]
        raw=lambda x: (1-x)**(-4/3)*(1+2*x)**(-37/6)*np.exp(-x/(1-x)) if x<1 else 0.
        C=2/quad(raw,0,1,epsabs=2e-13,epsrel=1e-12)[0]
        tc=held.profile(z)[3]
        err=float(np.max(abs(tc-C*np.array([raw(x) for x in held.x]))))
        print('EXPLICIT_CHECK',C,err,flush=True)
        if err>1e-4:raise ValueError('literal full flat-profile calibration failed')
    else:C=err=None
    lower=np.r_[np.full(n-1,-5.5),-4.5,-3.2]
    upper=np.r_[np.full(n-1,4.5),1.5,1.5]
    words=qmc.Sobol(n+1,scramble=True,seed=seed).random_base2(9)
    seedwords=lower+(upper-lower)*words
    # Include central-saddle pressure and literal h=1+d*x with independent B.
    adjacent=np.log(1+d*np.arange(2,n+1)/n)
    seedwords=np.vstack((seedwords,[np.r_[adjacent,b,math.log(.5)] for b in (-3.,-1.,0.)]))
    branches=[];bad=0
    with np.errstate(over='ignore',invalid='ignore',divide='ignore',under='ignore'):
        for index,z in enumerate(seedwords):
            try:
                g=coarse.geometry(z,e,True);v=score(g)
                if not np.isfinite(v):raise ValueError('nonfinite')
            except (ValueError,ArithmeticError,OverflowError):
                bad+=1;continue
            branches.append((v,index,z,g))
        branches.sort(key=lambda v:v[0])
        selected=[]
        for row in branches:
            if all(np.linalg.norm(row[2]-otherrow[2])>.6 for otherrow in selected):selected.append(row)
            if len(selected)==4:break
        reports=[]
        for initial,index,start,initial_geo in selected:
            def residual(z):
                try:
                    bulk=train.geometry(z,e);g=train.geometry(z,e,True)
                    # Match worst values rather than allowing a few material
                    # points to consume the entire geometric margin.
                    peak=np.r_[max(g['C']-3.78,0.)/3,np.sqrt(1e-10+g['opposite_K'])-1e-5,
                               2*max(.2-g['raw_rank_min'],0.),max(g['rim_height']-.12,0.)*2,
                               max(g['max_abs_f']-.45,0.),max(g['pole_slope']-3.45,0.)*.35]
                    val=np.r_[bulk/np.sqrt(len(bulk)),peak]
                    if not np.isfinite(val).all():raise ValueError('nonfinite')
                    return val
                except (ValueError,ArithmeticError,OverflowError):
                    return np.full(3*len(train.r)*len(train.q)+len(train.r)+7,1000.+np.linalg.norm(z))
            fit=least_squares(residual,start,bounds=(lower,upper),max_nfev=125,ftol=2e-8,xtol=2e-8,gtol=2e-8)
            row=dict(index=index,seed=start.tolist(),initial=initial_geo,nfev=int(fit.nfev),status=int(fit.status),
                     params=fit.x.tolist(),rim_P=-float(np.exp(fit.x[-2])),cost=float(fit.cost))
            try:
                row['held_cos']=held.geometry(fit.x,e,True)
                row['held_uniform']=other.geometry(fit.x,e,True)
            except (ValueError,ArithmeticError,OverflowError) as exc:
                row['domain_failure']=str(exc)
            reports.append(row)
            print('FLAT_WORD',name,index,fit.nfev,'maxC/oppK/jac/pole',
                  [[row.get(k,{}).get(t) for t in ('C','opposite_K','raw_rank_min','pole_slope')] for k in ('held_cos','held_uniform')],flush=True)
    value=dict(source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),eps=e,n=n,d=d,seed=seed,
               Sobol_exponent=9,manual=3,projection_grid=[49,13],train_grid=[81,19],
               independent_grids=[[321,65],[257,53]],valid=len(branches),invalid=bad,explicit_C=C,
               calibration_error=err,best=reports,initials=[dict(index=i,merit=v,controls=z.tolist()) for v,i,z,g in branches])
    small={k:v for k,v in value.items() if k!='initials'}
    Path('selected-return.json').write_text(json.dumps(small,separators=(',',':'),allow_nan=False)+'\n')
    Path('full-return.json').write_text(json.dumps(value,separators=(',',':'),allow_nan=False)+'\n')
if __name__=='__main__':main()
