"""Matched strong/primitive Wronskian bounds without an intermediate Sobolev conversion."""
import argparse,json
from pathlib import Path
import numpy as np
from two_sided_critical_momentum import Ball,half,hi,lo,upp,mag,maxb,exp,positive_ratio

def up(x):
    return np.nextafter(float(x)+abs(float(x))*2.e-14+1.e-40,np.inf)
def down(x):
    return np.nextafter(float(x)-abs(float(x))*2.e-14-1.e-40,-np.inf)
def rate3(d0,d1,d2,b01,b02,b12):
    d=[hi(x) for x in (d0,d1,d2)];B=[hi(x) for x in (b01,b02,b12)]
    z=np.array([[d[0],B[0],B[1]],[B[0],d[1],B[2]],[B[1],B[2],d[2]]])
    # Optimizer only; the componentwise upper comparison below is independently enclosed.
    v=np.maximum(np.abs(np.linalg.eigh(z)[1][:,-1]),1e-12)
    q=[Ball(a) for a in v]
    return maxb(Ball(d[0])+Ball(B[0])*q[1]/q[0]+Ball(B[1])*q[2]/q[0],
                Ball(d[1])+Ball(B[0])*q[0]/q[1]+Ball(B[2])*q[2]/q[1],
                Ball(d[2])+Ball(B[1])*q[0]/q[2]+Ball(B[2])*q[1]/q[2])
def geometry(cells,side,density=None):
    if density is None:
        density=([.7053,.7416][side],[2.2191,1.1147][side],[3.66,.673][side])
    rootlo,roothi,rootlog=map(Ball,density)
    hplus=Ball(0.);hminus=Ball(0.);ha=Ball(0.);drift=Ball(0.)
    for z in cells:
        dt=z['dt'];hplus+=dt*maxb(Ball(0.),z['H']);hminus+=dt*maxb(Ball(0.),-z['H'])
        drift+=dt*mag(z['c']);e=exp(hminus)
        J=roothi*exp(hplus)/Ball(lo(z['q']))
        # Correlate a/J with d=D/J before separate extrema can destroy the root identity.
        wW=z['w']*z['W']
        al=upp(wW)*e/rootlo;dl=(upp(wW)*roothi*exp(hplus)).recip()
        da=upp(wW).sqrt()*(e/rootlo)*(e/rootlo).sqrt()
        z['moment']=al;z['weakmin']=dl;z['driftTravel']=drift
        if z['local']:
            ha+=dt*z['local']['ha']*J
            g=rootlog+z['local']['lwa']*J+ha
            z['dalpha']=da;z['dalphax']=da*g
        if z['isgerm']:
            # -kappa'/kappa <= -1/(2t) inside the protected original 2e-5 germ.
            el=Ball.endpoints(-1e60,-.5/max(hi(z['t']),1e-20))
        else:el=z['slope']/z['kbase']
        z['dpos']=Ball(max(0.,lo(el)));z['nneg']=Ball(min(0.,hi(el)))
        z['iw']=(2*(dt/Ball(lo(z['mu']))).sqrt() if z['isgerm'] else dt/z['km'].sqrt())
        z['vv']=2*(z['W']*z['W'].sqrt()).recip()
        z['vf']=3*z['j']*mag(z['F'])*(z['W']*z['W']*z['W'].sqrt()).recip()
def one_weight(cells,side,kind,weight,log_budget=None):
    w=Ball(weight);rtw=w.sqrt();inc=[];rt0=Ball(0.)
    for z in cells:
        k=z['k'].sqrt();ap=z['a'];vv=z['vv'];vf=z['vf'];dp=z['dpos'];ng=z['nneg']
        if kind==1:
            # Only the (p,y) corner couples. Retain the signed spatial correlation.
            d0=z['gd']-dp;d1=-z['ga']+ng;d2=z['ga']-dp
            off=k*(w+ap*vv)/rtw
            u,vv2,co=hi(d1),hi(d2),hi(off)
            # Positive update to max(u,v) prevents cancellation at the simple root.
            den=np.hypot(u-vv2,2*co)+abs(u-vv2)
            eig=maxb(d0,Ball(up(max(u,vv2)+(2*co*co/den if den else 0.))))
            extra=upp(ap*vf)/rtw
        else:
            invd=(3*Ball(lo(z['d'])).sqrt()).recip()
            hp=k*upp(ap.sqrt()*(1+w*vv))/rtw
            hf=k*upp(vv*ap.sqrt())*invd
            pf=upp(z['c'])/(w*Ball(lo(z['d']))).sqrt()
            eig=rate3(z['ga']-dp,-z['gd']+ng,ng,hf,hp,pf)
            extra=upp(vf*ap.sqrt())*(rtw+invd)
        b=(z['logInt']+z['dt']*maxb(Ball(0.),eig)+z['iw']*extra)/2
        inc.append(hi(b))
    # Complete positive log-variation change from the compact perturbation, for any suffix.
    tail=Ball((.035347 if side else 0.) if log_budget is None else log_budget)/2;suffix=[]
    for value in reversed(inc):
        # Conservatism here also covers starting midway through the impulse cell.
        tail+=Ball(max(0.,value));suffix.append(hi(exp(tail)))
    suffix=suffix[::-1];base=suffix[0]
    # The root cut is chosen separately for each input band and each of the two energies.
    bands=[(0,0)]+[(3*2**p,3*(2**(p+1)-1)) for p in range(29)]
    out=[]
    for n,top in bands:
        total=0.;best=float('inf');idx=-1
        for i,z in enumerate(cells):
            if kind==1 and 'dalphax' not in z:break
            dt=hi(z['dt']);al=hi(z['moment'])
            if kind==1:
                grad=hi(z['dalphax'])+top*hi(z['dalpha'])
                density=up(np.hypot(grad,np.sqrt(weight*al)))
            else:density=up(np.sqrt(al))
            total=up(total+up(dt*suffix[i]*density))
            kl=(lo(z['km']) if not z['isgerm'] else lo(z['mu'])*max(0.,lo(z['t'])))
            if kl<=0:continue
            if kind==1:imp=up(np.sqrt(al/kl))
            elif n:imp=up(1/(n*np.sqrt(kl*lo(z['weakmin']))))
            else:imp=up(np.sqrt((weight+hi(z['driftTravel'])**2/lo(z['d']))/kl))
            cand=up(total+imp*suffix[i])
            if cand<best:best=cand;idx=i
        out.append([best,idx])
    # Uniform asymptotic for p>=29: instantaneous impulse at t=.0005 2^(-2(p-29)/3).
    # Coefficients cover the entire .0005 window. For p=29 the practical optimal atomic
    # cutoff is much earlier, hence use t0 times 2^(-2p/3) with the unscaled t0 free.
    local=[z for z in cells if lo(z['t'])<=.0005]
    al=max(hi(z['moment']) for z in local);damin=min(lo(z['weakmin']) for z in local)
    da=max(hi(z['dalpha']) for z in local);ax=max(hi(z['dalphax']) for z in local)
    mu=min(lo(z['mu']) for z in local)
    vals=[]
    for T in (.0125,.025,.05,.10,.20,.4,.8,1.6,3.2):
        if T*2**(-2*29/3)>.0005:continue
        # For the strong constant, the harmless zero-frequency terms can use 2^-29.
        val=(T*(6*da+(ax+np.sqrt(weight*al))*2**-29)+np.sqrt(al/(mu*T)) if kind==1
             else T*np.sqrt(al)+1/(3*np.sqrt(mu*damin*T)))
        vals.append(up(base*val))
    return dict(weight=weight,fullGain=base,bands=out,tail=min(vals))
def main(folder,side):
    cells,q,mid=half(folder,side,512,True,True)
    geometry(cells,side);z=cells[-1]
    return dict(side=side,mid=mid,midA=hi(z['a']),midK=hi(z['k']),
        strong=[one_weight(cells,side,1,w) for w in (1.,2.,4.,8.)],
        weak=[one_weight(cells,side,0,w) for w in (.25,.5,1.,2.)])
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('folder',type=Path);p.add_argument('out',type=Path);p.add_argument('--side',type=int,required=True);a=p.parse_args()
    v=main(a.folder,a.side);a.out.write_text(json.dumps(v)+'\n');print('PRICE',json.dumps(v),flush=True)
