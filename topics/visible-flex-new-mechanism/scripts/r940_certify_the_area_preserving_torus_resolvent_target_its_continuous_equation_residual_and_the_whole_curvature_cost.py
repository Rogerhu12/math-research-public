"""Whole-cell curvature, exact-area normalization, and residual of the chosen implicit step."""
from pathlib import Path
from fractions import Fraction as F
import json
import math
import time
import numpy as np
from flint import arb
import r940_enclose_the_curvature_and_positive_gaussian_area_of_the_complete_fourier_and_quintic_torus_metric as core
Ball=core.Ball;up,dn,widen=core.up,core.dn,core.widen


def elevation(a,axis):
    m=np.moveaxis(a,axis,0);out=np.full((2*len(m),*m.shape[1:]),F(0),dtype=object)
    ids=2*np.arange(len(m))
    for k in range(7):out[(ids-3+k)%len(out)]+=m*F(math.comb(6,k),32)
    return np.moveaxis(out,0,axis)


def original_error(u,u0):
    if u.shape==u0.shape:
        if not np.array_equal(u,u0):raise ArithmeticError('altered unrefined original')
        return 0.
    if tuple(np.array(u0.shape)*2)!=u.shape:raise ValueError('unexpected old grid')
    a=np.frompyfunc(lambda x:F.from_float(float(x)),1,1)(u0)
    e=elevation(elevation(a,0),1)
    gap=max(abs(q-F.from_float(float(x))) for q,x in zip(e.flat,u.flat))
    return up(float(gap))


def area_quad(C,B):
    def jet(src,degree):
        a={};pts=[(i,j) for k in range(degree+1) for i in range(k+1) for j in [k-i]]
        z={(i,j):(src[i,j][0]+src[i,j][2]+2*src[i,j][3])/(math.factorial(i)*math.factorial(j)) for i,j in pts}
        a[0,0]=z[0,0].exp()
        for i,j in pts[1:]:
            v=Ball(0.)
            if i:
                for k in range(1,i+1):
                    for l in range(j+1):v+=k*z[k,l]*a[i-k,j-l]
                a[i,j]=v/i
            else:
                for l in range(1,j+1):v+=l*z[0,l]*a[0,j-l]
                a[0,j]=v/j
        return a
    c=jet(C,2);box=jet(B,4);v=c[0,0]+(c[2,0]+c[0,2])/3
    # These are coefficients divided by i!j! in the two [-1,1] cell variables.
    rem=widen(sum(box[i,4-i].mag()/((i+1)*(5-i)) for i in range(5)))
    return dn(v.m-v.r-rem),up(v.m+v.r+rem),box[0,0]


def radius_price(ev,eo,xx,yy,d2,control_gap):
    C,B=ev.values(xx,yy);C0,B0=eo.values(xx,yy)
    J,unused=core.tensor(C,False,ev.nx,ev.ny);K,unused=core.tensor(B,True,ev.nx,ev.ny)
    v=J.d[0];rem=widen(v.r+J.d[1].mag()+J.d[2].mag()+.5*(K.d[3].mag()+2*K.d[4].mag()+K.d[5].mag()))
    lo=np.maximum(dn(K.d[0].m-K.d[0].r),dn(v.m-rem));hi=np.minimum(up(K.d[0].m+K.d[0].r),up(v.m+rem))
    fat=widen((hi-lo)*.5+2e-14*(abs(lo)+abs(hi))+1e-280);kc=Ball(.5*(hi+lo),fat)
    vals=[C[k][3]-C0[k][3] for k in ((0,0),(1,0),(0,1))]
    e=Ball(vals[0].m,widen(vals[0].r+vals[1].mag()+vals[2].mag()+d2+control_gap))
    al,ah,ap=area_quad(C,B);bl,bh,unused=area_quad(C0,B0)
    return lo,hi,kc,e,al,ah,bl,bh,ap,float(np.max(abs(v.m)-v.r))


def main():
    tic=time.monotonic();a=np.load(next(Path('resolvent').rglob('new-area-preserving-implicit-torus-target-and-original-input.npz')))
    info=json.loads(next(Path('resolvent').rglob('area-preserving-curvature-resolution-and-actual-five-step-world-spectrum.json')).read_text())
    src=np.load(next(Path('fixed-target').rglob('full-free-conformal-target-for-all-actual-six-exchange-worlds.npz')))
    c,v,u=a['base'],a['controls'],a['original'];tau=F.from_float(float(a['tau']))
    old_err=original_error(u,src['controls']);ef=v-u
    if not np.array_equal(c,src['base']):raise ValueError('changed Fourier base')
    tau_ball=Ball(float(tau));nr,nc=v.shape;ix,iy=np.meshgrid(np.arange(nr),np.arange(nc),indexing='ij');ix=ix.ravel();iy=iy.ravel()
    area=[0.,0.,0.,0.];kmax=0.;kpoint=0.;resmax=0.;epsmax=0.;positive=0.;coverage=F();count=0;hist=[]
    estimate=info['best'];guessR=max(q['resolvent_sup'] for q in estimate['held'])
    err=2e-12*(float(np.max(abs(v)))+float(np.max(abs(u)))+1e-100)
    for lev in range(7):
        sub=2**lev;ev=core.Coeff(c,v,sub);eo=core.Coeff(c,u,sub);nx=[];ny=[];accepted=0
        def diff(i,j):
            w=ef
            for k in range(i):w=w-np.roll(w,1,axis=0)
            for k in range(j):w=w-np.roll(w,1,axis=1)
            return up((abs(w).max()+err*2**(i+j))*(.5/sub)**(i+j))
        d2=widen(.5*(diff(2,0)+2*diff(1,1)+diff(0,2)))
        for k in range(0,len(ix),2048):
            x,y=ix[k:k+2048],iy[k:k+2048]
            try:
                lo,hi,kc,e,al,ah,bl,bh,ap,pt=radius_price(ev,eo,x,y,d2,old_err)
                rr=e+tau_ball*(2*e).exp()*kc;em=e.mag()
                if np.any(lo>hi):raise ArithmeticError('incompatible curvature bounds')
                if np.min(al)<=0 or np.min(bl)<=0:raise ArithmeticError('coarse area expression')
            except ArithmeticError:
                if lev==6:raise
                nx.append(x);ny.append(y);continue
            maxk=np.maximum(abs(lo),abs(hi));res=rr.mag()
            # Polynomial quadrature error drives the area scale independently of K.
            aq=(ah-al)/al<5.e-6;aq&=(bh-bl)/bl<5.e-6
            good=aq&(maxk<1.085)&(res<1.4*guessR+float(tau)*.022)&(lev>=2)
            if lev>=4:
                good|=aq&((hi-lo)<.025)&((2*rr.r)<max(2e-5,float(tau)*.018))
            if lev==6:good=np.ones(len(x),bool)
            n=int(good.sum());kpoint=max(kpoint,pt)
            if n:
                count+=n;accepted+=n;den=int(ev.nx*ev.ny);coverage+=F(n,den)
                for j,num in enumerate((al,ah,bl,bh)):
                    lower=j%2==0;rat=(1-1e-11) if lower else (1+1e-11)
                    cand=area[j]+(num[good].sum()*rat/den)
                    area[j]=dn(cand) if lower else up(cand)
                kmax=max(kmax,float(maxk[good].max()));resmax=max(resmax,float(res[good].max()));epsmax=max(epsmax,float(em[good].max()))
                lowar=dn(ap.m-ap.r)
                positive=dn(positive+dn((np.maximum(lo[good],0)*np.maximum(lowar[good],0)).sum()*(1-1e-11)/den))
            nx.append(x[~good]);ny.append(y[~good])
        X=np.concatenate(nx);Y=np.concatenate(ny);hist.append([lev,len(ix),accepted,len(X),kmax,resmax,positive])
        print('WHOLE RESOLVENT',hist[-1],flush=True)
        if not len(X):break
        ix=np.repeat(2*X,4)+np.tile([0,0,1,1],len(X));iy=np.repeat(2*Y,4)+np.tile([0,1,0,1],len(Y))
    if coverage!=1:raise ArithmeticError('uncovered '+str(coverage))
    # The reference A(h) is the exact unrefined source integral, even if the resolvent grid was doubled.
    # exp(2*old_err) <= 1+3*old_err when old_err<=.01.
    if old_err>.01:raise ArithmeticError('lost original metric')
    area[2]=dn(area[2]/up(1+3*old_err));area[3]=up(area[3]*up(1+3*old_err))
    scale_lo=F.from_float(area[2])/F.from_float(area[1]);scale_hi=F.from_float(area[3])/F.from_float(area[0])
    bound=F.from_float(up(kmax))/scale_lo
    scale2=F(2373,10)/F.from_float(area[1]);bound2=F.from_float(up(kmax))/scale2
    logerr=max(abs(math.log(float(scale_lo)/estimate['scale_preserving_old_area'])),abs(math.log(float(scale_hi)/estimate['scale_preserving_old_area'])))+2e-12
    # Maximum principle in the original h metric yields ||e - e_exact|| <= resmax.
    out=dict(tau=str(tau),leaf_count=count,coverage=str(coverage),unresolved=0,history=hist,
        supplied_elevation_error=old_err,original_true_area=area[2:],unscaled_new_area=area[:2],true_scale=[str(scale_lo),str(scale_hi)],
        unscaled_abs_K_upper=kmax,unscaled_point_lower=kpoint,area_preserving_abs_K_upper=str(bound),
        alternative_2373_over_10_abs_K_upper=str(bound2),r94925_test=bound*F(94925,100000)**2<1,
        alternative_r94925_test=bound2*F(94925,100000)**2<1,both_sign_masses_lower=positive,positive_budget=bool(positive>12.566371),
        correction_sup=epsmax,continuous_strong_resolvent_residual_upper=resmax,exact_solution_value_deviation_upper=resmax,
        independent_numerical_sampled_log_plus_scale_allowance=info['independent']['log']+logerr,target_log_scale_uncertainty=logerr,
        diagnostic_start_five_world_diameter=9.49010370966,seconds=time.monotonic()-tic)
    Path('complete-area-and-curvature-certificate-for-the-new-resolvent-torus-target.json').write_text(json.dumps(out,default=lambda z:z.item()))
    print('RESULT '+json.dumps(out,separators=(',',':'),default=lambda z:z.item()),flush=True)
if __name__=='__main__':main()
