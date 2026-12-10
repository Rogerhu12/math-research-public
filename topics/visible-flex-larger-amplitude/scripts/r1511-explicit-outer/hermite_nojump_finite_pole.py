"""Change the actual radial-core IVP to match a broad, no-jump positive cap.

Widths and plateau values are independent physical inputs. No mode amplitude
is refitted. The same cap and entire core use the recovered radial slope.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson, solve_ivp
from scipy.optimize import least_squares
from hermite25_right_bridge import AA, A, ORDER, M, price, radius_ode
from alternating_physical_tail import step

OUT=Path("nojump_hermite_native")
OUT.mkdir(exist_ok=True)
XB=-.8
RT=.75
gauge=np.array([AA-2*XB,AA-5*XB+1/XB])
s=gauge[1]/gauge[0]
rho_guess=10*(s-1)/(8*s-5)
q_guess=gauge[0]*(2-rho_guess)/2
fcut=np.array([np.exp(AA*XB-XB*XB),XB*np.exp(AA*XB-2.5*XB*XB)])


def integrate(fun,ab,z,**kw):
    sol=solve_ivp(fun,ab,z,method="DOP853",rtol=9e-12,atol=3e-14,**kw)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol


def shoot(rho,q,d,slope,n=0):
    # Within the last 2d we always evaluate the true extended Hermite germ.
    def core_y(y,z):
        x,rate=z
        return np.array([1.,2*AA*rate+x*x-A-rate*rate])/rate
    core=integrate(core_y,(0,-2*d-.002),[XB,q],dense_output=True)
    y1=np.log(rho)-d/2
    y2=y1+d
    y3=-2*d
    y4=-d
    if y2>=y3:
        raise ValueError("overlapping prescribed cap collars")
    def kappa(y):
        a=step(np.clip((y-y1)/d,0,1))[0]
        first=1+(slope-1)*a
        e=step(np.clip((y-y3)/d,0,1))[0]
        X,Q=core.sol(np.clip(y,y3,0.))
        return (1-e)*first+e*(X*X-A)/(Q*Q)
    def dynamics(y,z):
        k=z[:2]
        c=kappa(y)
        return np.r_[k-k*k+c*(M-k),k,c]
    cuts=[y1,y2,y3,y4,0.]
    z=np.r_[ORDER,0.,0.,0.]
    sols=[]
    for l,r in zip(cuts[:-1],cuts[1:]):
        so=integrate(dynamics,(l,r),z,dense_output=True,
                     max_step=(r-l)/(12 if n else 6))
        sols.append(so.sol)
        z=so.y[:,-1]
    if not n:
        return z[:2]-gauge/q
    yy=np.concatenate([np.linspace(l,r,n,endpoint=False) for l,r in zip(cuts[:-1],cuts[1:])]+[np.array([0.])])
    data=np.concatenate([sol(yy[(yy>=l)&(yy<r)]) for sol,l,r in zip(sols,cuts[:-1],cuts[1:])]+[z[:,None]],axis=1)
    k=data[:2];fi=fcut[:,None]*np.exp(data[2:4]-z[2:4,None])
    return yy,np.exp(data[4]-z[-1]),kappa(yy),fi,k,y1


def whole(rho,q,d,slope,height):
    core=integrate(radius_ode,(XB,RT),[1.,q],dense_output=True)
    xs=np.linspace(XB,RT,801)
    rc,vc=core.sol(xs)
    assert min(rc)>0 and min(vc)>0
    b=1/rc[-1]
    wb=b*rho*height
    ys,vn,kap,fi,kp,ymin=shoot(rho,q,d,slope,161)
    r=b*np.exp(ys);w=wb*vn;fp=kp*fi/r
    pole_c=w[0]/r[0]
    amp=fi[:,0]/r[0]**ORDER
    rr=r[0]*np.linspace(.0001,1.,65)[:-1]
    ff=amp[:,None]*rr**ORDER[:,None]
    cc=np.exp(AA*xs-xs*xs)
    ee=np.exp(AA*xs-2.5*xs*xs)
    fc=np.array([cc,xs*ee])
    fpc=np.array([cc*(AA-2*xs),ee*(1+xs*(AA-5*xs))])/(b*vc)
    wc=wb*np.exp(-2*AA*(xs-XB))*vc/q
    kc=(xs*xs-A)*rc/(b*vc*vc)
    cap=(np.r_[rr,r],np.r_[pole_c*rr,w],np.r_[1/rr,kap/r],
         np.c_[ff,fi],np.c_[ff*ORDER[:,None]/rr,fp])
    whole=tuple(np.concatenate([a,c[...,1:]],axis=-1) for a,c in zip(cap,(b*rc,wc,kc,fc,fpc)))
    r,w,k,f,fp=whole
    cref=np.maximum(abs(w*k)/(1+w*w)**1.5,w/(r*np.hypot(1,w)))
    ccap=np.max(cref[:len(cap[0])])
    H=cumulative_simpson(w,x=r,initial=0.)+pole_c*r[0]**2/2
    ret=dict(q=q,rho=rho,rb=b,wb=wb,poleC=pole_c,seam=(kp[:,-1]-gauge/q).tolist(),
             true_physical_slope_seam=(cap[4][:,-1]-fpc[:,0]).tolist(),
             capC=float(max(pole_c,ccap)),wholeReferenceC=float(max(pole_c,cref.max())),
             coreEndHeight=float(H[-1]),heightRange=(float(H.min()),float(H.max())),
             angularHeightCoefficientsAtPole=amp.tolist(),
             maxFpp=np.max(abs(k*(M[:,None]*f/r-fp)),axis=1).tolist(),
             minCoreRadiusSpeed=float((b*vc).min()))
    ft=[]
    for epsilon,ww in [(0.,(1,1)),(.000025,(1,1)),(.003,(1,0)),(.003,(0,1)),
                       (.003,(1,1)),(-.003,(1,1)),(.01,(1,1)),(.025,(1,1))]:
        v=price(whole,epsilon,ww,96)
        cp=pole_c+2*abs(epsilon*ww[0]*amp[0])
        v.update(poleC=float(cp),C=float(max(cp,v['C'])),poleGram=[0.,0.,0.])
        ft.append(v)
    ret["finiteFirst"]=ft
    return ret,whole


def main():
    result=[]
    for d in (.006,.025,.06,.10):
        for slope in (.015,.075,.20):
            lb=[.30,1.15];ub=[np.exp(-2.51*d),2.1]
            sol=least_squares(lambda v:shoot(*v,d,slope),[rho_guess,q_guess],
                              bounds=(lb,ub),max_nfev=36,ftol=2e-13,xtol=2e-13,gtol=2e-13)
            row=dict(width=d,plateau=slope,steps=sol.nfev,fitStatus=sol.status,
                     fitted=[float(a) for a in sol.x],rough=sol.fun.tolist(),surfaces=[])
            for height in (.65,1.20):
                record,data=whole(*sol.x,d,slope,height)
                row["surfaces"].append(record)
                np.savez_compressed(OUT/f'actual_{d}_{slope}_{height}.npz',
                                    params=sol.x,r=data[0],w=data[1],k=data[2],f=data[3],fp=data[4])
            result.append(row)
            (OUT/'all.json').write_text(json.dumps(result,allow_nan=False))
            print('NOJUMP_ACTUAL '+json.dumps(dict(width=d,plateau=slope,steps=int(sol.nfev),
                fitted=row['fitted'],received=[{k:v[k] for k in ('true_physical_slope_seam','rb',
                'poleC','capC','wholeReferenceC','maxFpp')} for v in row['surfaces']],
                at003=[v['finiteFirst'][4] for v in row['surfaces']]),allow_nan=False),flush=True)
    print('ALL_NOJUMP_WORDS '+str(len(result)),flush=True)


if __name__=='__main__':
    main()
