"""Macroscopic mode-three disk with a flat material pole and an infinite-flat rigid rim.
The true q=0 upward-curvature condition is a quadratic inequality in the
entire scalar graph amplitude. Screen that interval first, then evaluate
the two actual shape operators at every represented angle.
"""
import hashlib,json,math,os
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial as Poly
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
from scipy.stats import qmc
from pole_bernstein_signs import basis

class Disk:
    def __init__(self,n,d,nr,nq,radial='cosine'):
        self.n=n;self.d=d;self.b=basis(n)
        x=np.linspace(0,1,nr)
        self.x=(1-np.cos(np.pi*x))/2 if radial=='cosine' else x
        self.q=np.linspace(0,np.pi/3,nq)
        self.co=np.cos(3*self.q)[None,:];self.si=np.sin(3*self.q)[None,:]
        self.dense=(1-np.cos(np.pi*np.linspace(0,1,769)))/2
    def profile(self,z):
        n=self.n;d=self.d;b1=1+z[0]/n
        b2=2*b1-1+(2*d*z[0]-d*(d-1))/(n*(n-1))
        if b2<=.02 or b1<=.02:raise ValueError('pressure sign')
        bc=np.r_[1.,b1,b2,np.exp(z[1:-1])]
        if len(bc)!=n+1:raise ArithmeticError('parameter size')
        H=sum((h*w for h,w in zip(bc,self.b)),Poly([0.]))
        X=Poly([0.,1.]);v=1-X;Q=v**d*H
        if abs(Q.coef[2])>1e-7:raise ArithmeticError('indicial logarithm')
        cc=Q.coef.copy()
        for k in range(len(cc)):cc[k]=0. if k==2 else -2*cc[k]/(k-2)
        B=math.exp(z[-1]);cc[2]=-B-sum(cc)
        P=Poly(cc)
        DD=20*P+22*X*P.deriv()+4*X*X*P.deriv(2)
        K,rem=divmod(DD-20*Q,8*X)
        if abs(rem.coef).max()>5e-6:raise ValueError('origin cancellation')
        ht=np.array([(-1.)**i*H.deriv(i)(1.)/math.factorial(i) for i in range(d)])
        kt=np.array([(-1.)**i*K.deriv(i)(1.)/math.factorial(i) for i in range(d)])
        cc=np.zeros(d);cc[0]=-9*B/bc[-1]
        for m in range(1,d):cc[m]=(kt[m]-sum(ht[j]*cc[m-j] for j in range(1,m+1)))/bc[-1]
        multi=sum((c*v**j for j,c in enumerate(cc)),Poly([0.]))
        V,rem=divmod(K-H*multi,v**d)
        if abs(rem.coef).max()>3e-4:raise ValueError('analytic residue cancellation')
        dense=self.dense;xx=self.x
        integral=CubicSpline(dense,cumulative_simpson(V(dense)/H(dense),x=dense,initial=0.))
        def logshape(x):
            out=np.full_like(x,-np.inf);mask=x<1;rr=x[mask];y=1-rr
            val=integral(rr)-cc[-1]*np.log(y)
            for j in range(d-1):
                power=d-1-j;val+=cc[j]*np.expm1(-power*np.log(y))/power
            out[mask]=val
            return out
        logs=logshape(dense);maxlog=float(np.max(logs))
        if maxlog>400 or not np.isfinite(maxlog):raise ValueError('radial exponential')
        norm=float(cumulative_simpson(dense**2*np.exp(logs-maxlog),x=dense,initial=0.)[-1]/2)
        if norm<1e-6 or not np.isfinite(norm):raise ValueError('radial concentration')
        T=np.exp(logshape(xx)-maxlog)/norm
        Ld=np.zeros_like(xx);y=xx[:-1]
        Ld[:-1]=K(y)/H(y)/(1-y)**d
        r=np.sqrt(xx);p=P(xx);dp=P.deriv()(xx)
        ap=r**5*T;app=xx**2*T*(5+2*xx*Ld);aq=xx**2*T
        fp=xx**2*(5*p+2*xx*dp);j=-4*xx**2*Q(xx)
        return dict(bernstein=bc.tolist(),B=B,ap=ap,app=app,aq=aq,fp=fp,P=r**5*p,
               j=j,fq=-3*xx**2*p,l=r**3*DD(xx),m=-3*r**3*(4*p+2*xx*dp),
               n=-4*r**3*Q(xx),pole_coeff=float(T[0]),flat_coefficient=float(cc[0]))
    def interval(self,w,e):
        # At positive a'', material q=0: A sigma^2-B sigma+D <= 0.
        mask=(w['app']>0)&(w['ap']>1e-14)&(abs(w['j'])>1e-18)
        if not np.any(mask):raise ValueError('unresolved rise')
        ap=w['ap'][mask];fp=w['fp'][mask];j=w['j'][mask]
        A=e*ap*fp**2;B=abs(j)*(1+e**2*ap**2);D=e*ap
        q=2*np.sqrt(A*D)/B
        # Negative discriminants remain explicit; the clamped surrogate only
        # ranks the failed pressure word for the subsequent physical search.
        root=B*np.sqrt(np.maximum(1-q*q,0.))
        lo=float(np.max(2*D/(B+root)))
        hi=float(np.min(np.divide(B+root,2*A,out=np.full_like(A,np.inf),where=A>1e-30)))
        bad=float(max(0,np.max(q)-1))
        gap=max(0.,math.log(max(lo,1e-20)/max(hi,1e-20)))
        return lo,hi,bad,gap
    def geo(self,w,e,sig):
        a=w['ap'][:,None];aa=w['app'][:,None];at=w['aq'][:,None]
        fx=sig*w['fp'][:,None]*self.co;fy=sig*w['fq'][:,None]*self.si
        l=sig*w['l'][:,None]*self.co;m=sig*w['m'][:,None]*self.si;n=sig*w['n'][:,None]*self.co
        G=1+fx*fx+fy*fy;wz=a*sig*w['fp'][:,None]*self.si/3
        W=a*a+wz*wz;wn=wz+a*fy;L2=(1+e*e*W)/(1+e*e*wn*wn/G)
        c=np.sqrt(L2/G);ce=e/c
        wx=wz*fx;wy=-a+wz*fy
        gr=(1+e*e*W)*(1+fx*fx)-e*e*wx*wx
        gq=(1+e*e*W)*(1+fy*fy)-e*e*wy*wy
        gm=(1+e*e*W)*fx*fy-e*e*wx*wy;dg=gr*gq-gm*gm
        K=(c*c*(l*n-m*m)+ce*ce*aa*at)/dg
        cur=np.zeros_like(K)
        for sign in [1,-1]:
            tr=(c*(l*gq+n*gr-2*m*gm)+sign*ce*(aa*gq+at*gr))/dg
            cur=np.maximum(cur,.5*(abs(tr)+np.sqrt(np.maximum(0.,tr*tr-4*K))))
        det=1+e*e*wz*wn-abs(e*a*fx)
        bad=np.maximum(0.,np.where(aa>0,K,0.))
        if not np.isfinite(cur).all() or not np.isfinite(bad).all():raise ValueError('metric')
        ic=np.unravel_index(np.argmax(cur),cur.shape);ik=np.unravel_index(np.argmax(bad),bad.shape)
        return dict(C=float(cur[ic]),opposite=float(bad[ik]),jac=float(det.min()),
             curvature_at=[float(np.sqrt(self.x[ic[0]])),float(self.q[ic[1]])],
             sign_at=[float(np.sqrt(self.x[ik[0]])),float(self.q[ik[1]])],poleC=float(cur[0].max()),
             fheight=float(np.max(abs(sig*w['P']))),rimheight=float(sig*w['B']))
def evaluate(instance,z,e,sig=None):
    w=instance.profile(z)
    lo,hi,bad,gap=instance.interval(w,e)
    lo0=max(.015,min(lo,7.5));hi0=max(.015,min(hi,7.5))
    if sig is None:
        # Keep the full q=0 interval in the return even when only a bounded
        # diagnostic range of shape amplitudes is sampled for curvature.
        low=max(.015,min(lo0,hi0)*.75);high=min(8.,max(lo0,hi0)*1.35)
        trials=np.geomspace(low,max(low,high),9)
    else:trials=[sig]
    best=None
    for trial in trials:
        g=instance.geo(w,e,trial)
        merit=max(g['C']-3.8,0.)**2/10+2*g['opposite']+3*max(0.,.2-g['jac'])**2+2*max(0.,g['fheight']-.45)**2+max(0.,g['rimheight']-.16)**2
        if best is None or merit<best[0]:best=(merit,trial,g)
    v,sig,g=best
    return dict(total=float(v+12*bad**2+3*gap**2),amp=float(sig),lo=lo,hi=hi,disc_bad=bad,interval_gap=gap,
                pole_coefficient=w['pole_coeff'],flat=w['flat_coefficient'],bernstein=w['bernstein'],B=w['B'],**g)
def main():
    name=os.environ['SCIENCE_INPUT'];n,d,seed={'pole3-d2-p5':(5,2,3502),'pole3-d2-p8':(8,2,3802),'pole3-d3-p6':(6,3,3603)}[name]
    e=.54;coarse=Disk(n,d,49,17);train=Disk(n,d,97,23)
    check=[Disk(n,d,385,73),Disk(n,d,321,61,'uniform')]
    lower=np.r_[-.5,np.full(n-2,-5.),-5.];upper=np.r_[3.,np.full(n-2,4.),1.5]
    cloud=lower+(upper-lower)*qmc.Sobol(n,scramble=True,seed=seed).random_base2(10)
    # For d=2, h=1+x/2 is the exact elementary core-pressure calibration.
    for B in (.05,.25,1.,3.):cloud=np.vstack((cloud,np.r_[.5,np.log(1+.5*np.arange(3,n+1)/n),math.log(B)]))
    ranked=[];skipped=0;eligible=0;sampled_compatible=0
    with np.errstate(all='ignore'):
        for i,z in enumerate(cloud):
            try:
                a=evaluate(coarse,z,e)
                if not np.isfinite(a['total']):raise ValueError('score')
            except (ValueError,ArithmeticError,OverflowError):skipped+=1;continue
            if a['disc_bad']==0 and a['interval_gap']==0:eligible+=1
            if a['opposite']==0:sampled_compatible+=1
            ranked.append((a['total'],i,z,a))
        ranked.sort(key=lambda x:x[0])
        starting=[]
        for row in ranked:
            if all(np.linalg.norm(row[2]-v[2])>.6 for v in starting):starting.append(row)
            if len(starting)==4:break
        results=[]
        for score,id,z,entry in starting:
            first=np.r_[z,math.log(entry['amp'])]
            def loss(par):
                try:
                    a=evaluate(train,par[:-1],e,float(np.exp(par[-1])))
                    vals=np.array([max(a['C']-3.78,0.)/3.,np.sqrt(a['opposite']+1e-8)-1e-4,
                           max(.20-a['jac'],0.)*2,max(a['fheight']-.45,0.),max(a['rimheight']-.16,0.),
                           3*a['disc_bad'],2*a['interval_gap'],.20*max(0.,a['lo']-a['amp']),.20*max(0.,a['amp']-a['hi'])])
                    if np.isfinite(vals).all():return vals
                except (ValueError,ArithmeticError,OverflowError):pass
                return np.full(9,1000.+np.linalg.norm(par))
            fit=least_squares(loss,first,bounds=(np.r_[lower,-5.],np.r_[upper,2.2]),max_nfev=145,
                                 ftol=2e-9,gtol=2e-9,xtol=2e-9)
            row=dict(id=id,start=first.tolist(),initial=entry,fit=fit.x.tolist(),nfev=int(fit.nfev),status=int(fit.status))
            try:row['held']=[evaluate(test,fit.x[:-1],e,float(np.exp(fit.x[-1]))) for test in check]
            except (ValueError,ArithmeticError,OverflowError) as exc:row['invalid']=str(exc)
            results.append(row)
            print('NEWPOLE',name,id,fit.nfev,[[o['C'],o['opposite'],o['jac'],o['lo'],o['hi'],o['disc_bad']] for o in row.get('held',[])],flush=True)
    out=dict(m=3,radial_order=5,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             e=e,n=n,d=d,sobol_seed=seed,total=len(cloud),invalid=skipped,q0_eligible=eligible,
             all_angle_sampled_compatible=sampled_compatible,selected=results)
    Path('selected-return.json').write_text(json.dumps(out,separators=(',',':'),allow_nan=False)+'\n')
    out['coarse']=[dict(id=i,score=v,amplitude=a['amp'],controls=z.tolist()) for v,i,z,a in ranked]
    Path('full-return.json').write_text(json.dumps(out,separators=(',',':'),allow_nan=False)+'\n')
    print('GATE_COUNTS',name,len(cloud),skipped,eligible,sampled_compatible,flush=True)
if __name__=='__main__':main()
