"""A real two-sided space-time Cauchy splice on one fully angular material metric."""
import argparse
import hashlib
from functools import lru_cache
import numpy as np
from scipy.interpolate import BSpline,make_interp_spline
from two_primary_cuffs import Family,forms
from two_primary_time import Nodes,angular,splines,dot
from two_primary_cauchy import J

def smooth(t):
    q=np.clip(t,0,1)
    return 1-q**3*(10+q*(-15+6*q))

class SavedPosition:
    def __init__(self,raw):
        self.c=raw['coeff'];self.s=int(raw['spans']);self.m=int(raw['modes']);self.ts=int(raw['time'])
    def at(self,t,u):
        tc=(splines([t],self.ts,3,1,0)[0]@self.c.reshape(self.c.shape[0],-1)).reshape(self.c.shape[1:])
        au=angular(u,self.m)
        return tc,au
    def jets(self,y,pack):
        co,au=pack
        bb=splines([y],self.s,5,3,3)
        return [((bb[i]@co)@au[j].T).reshape(-1,3) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]

class CauchyMap:
    def __init__(self,raw,old,angles,cut,rate,nt,radial):
        self.raw,self.old=raw,old
        self.modes=np.arange(cut//3+1)*3
        u=np.arange(angles)*2*np.pi/(3*angles)
        freq=np.fft.rfftfreq(angles,1/angles)*3
        hi=freq>cut
        def proj(v):
            a=np.fft.rfft(v,axis=0);a[hi]=0
            return np.fft.irfft(a,n=angles,axis=0)
        def der(v,j):
            a=np.fft.rfft(v,axis=0);a[hi]=0
            return np.fft.irfft(a*(1j*freq[:,None])**j,n=angles,axis=0)
        def du(v):return der(v,1)+J(v)
        def duu(v):return der(v,2)+2*J(der(v,1))+J(J(v))
        w0=raw.windows(u,0.)
        @lru_cache(maxsize=6*rate)
        def anchor(y):return raw.jets(y,u,0.,w0)
        self.time=[];self.yknots=[]
        assert rate%radial==0 and radial%32==0
        ts=np.arange(nt+1)/nt
        for side,band,hold in [(0,15/32,11/32),(1,3/16,5/64)]:
            extent=int(round(band*rate));sg=1-2*side
            y_samples=side+sg*np.arange(round(band*radial)+1)/radial
            data=[]
            for index,t in enumerate(ts):
                h=t*np.pi/3;theta=t*np.pi;w=raw.windows(u+h,theta);pack=old.at(t,u)
                native=raw.jets(float(side),u+h,theta,w);base=anchor(float(side))
                d=proj(native[0]-base[0]);e=proj(native[1]-base[1])
                store=[];observed=[]
                def rhs(y,d,e,metrics=False):
                    x,a,b,aa,ab,bb=anchor(y)
                    d1,d2,e1=du(d),duu(d),du(e)
                    v=a+e;w=b+d1;cc=bb+d2;m=ab+e1
                    cv=np.cross(v,w);det=dot(cv,cc)
                    assert np.min(abs(det))>1e-6
                    r1=-dot(e,aa);r2=-dot(d1,aa);r3=dot(e1,2*ab+e1)-dot(d2,aa)
                    wyy=(np.cross(w,cc)*r1[:,None]+np.cross(cc,v)*r2[:,None]+cv*r3[:,None])/det[:,None]
                    if not metrics:return e,proj(wyy)
                    gg,cur,_=forms((x+d,v,w,aa+wyy,m,cc))
                    g0,_,_=forms(anchor(y));E,F,G=g0;de,df,dg=gg-g0
                    tr=(G*de+E*dg-2*F*df)/(E*G-F*F)
                    val=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*(de*dg-df*df)/(E*G-F*F))))/2
                    return val.max(),cur.max()
                dt=sg/rate
                for step in range(extent+1):
                    y=side+dt*step
                    if step%(rate//radial)==0:
                        a=raw.jets(y,u+h,theta,w)[0]
                        cur=old.jets(y,pack)[0]
                        corr=anchor(y)[0]+d-a-cur
                        if step in (0,extent) or index==0:corr=np.zeros_like(corr)
                        weight=smooth((abs(y-side)-hold)/(band-hold))
                        store.append(np.fft.rfft(weight*corr,axis=0)[:len(self.modes)]/angles)
                        if abs(y-side)<=hold and index:observed.append(rhs(y,d,e,True))
                    if step==extent:break
                    if index:
                        d1,e1=rhs(y,d,e);d2,e2=rhs(y+dt/2,d+dt*d1/2,e+dt*e1/2)
                        d3,e3=rhs(y+dt/2,d+dt*d2/2,e+dt*e2/2);d4,e4=rhs(y+dt,d+dt*d3,e+dt*e3)
                        d+=dt*(d1+2*d2+2*d3+d4)/6;e+=dt*(e1+2*e2+2*e3+e4)/6
                values=np.array(store)[::sg]
                zero=np.zeros_like(values[0]);bc=([(1,zero),(2,zero)],[(1,zero),(2,zero)])
                spline=make_interp_spline(y_samples[::sg],values,k=5,bc_type=bc)
                spline.c[:3]=0;spline.c[-3:]=0
                data.append(spline.c)
                if observed:
                    print('protected CK nodes',side,t,'max Gram/curvature',np.max(observed,axis=0),flush=True)
            self.yknots.append(spline.t.copy())
            self.time.append(make_interp_spline(ts,np.array(data),k=3,axis=0))
            anchor.cache_clear()
    def windows(self,native,theta):
        t=theta/np.pi;u=native-theta/3
        mode=self.modes
        phase=np.exp(1j*np.outer(u,mode))
        phase[:,1:]*=2
        return (self.raw.windows(native,theta),self.old.at(t,u),
                [BSpline(k,sp(t),5) for k,sp in zip(self.yknots,self.time)],
                [phase*(1j*mode)**j for j in range(3)])
    def jets(self,y,native,theta,wp):
        oldw,pack,radials,au=wp
        jets=[a+b for a,b in zip(self.raw.jets(y,native,theta,oldw),self.old.jets(y,pack))]
        if y<15/32:rad=radials[0]
        elif y>13/16:rad=radials[1]
        else:return jets
        d=[rad(y,nu=j) for j in range(3)]
        v,dy,dyy=[(au[0]@w).real for w in d]
        j=(au[1]@d[0]).real
        add=[v,dy,j+J(v),dyy,(au[1]@d[1]).real+J(dy),(au[2]@d[0]).real+2*J(j)+J(J(v))]
        return [a+b for a,b in zip(jets,add)]
    def data_hash(self):
        h=hashlib.sha256()
        for ts in self.time:h.update(ts.c.astype('<c16').tobytes())
        return h.hexdigest()

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--start',required=True);p.add_argument('--output',required=True)
    p.add_argument('--angles',type=int,default=96);p.add_argument('--cut',type=int,default=54)
    p.add_argument('--rate',type=int,default=1024);p.add_argument('--time',type=int,default=12)
    p.add_argument('--radial',type=int,default=128)
    a=p.parse_args();raw=Family();old=SavedPosition(np.load(a.start))
    family=CauchyMap(raw,old,a.angles,a.cut,a.rate,a.time,a.radial)
    print('actual Cauchy space-time splines',family.data_hash(),flush=True)
    for ny,nu,n,shift in [(67,29,13,.37),(101,37,17,.61),(137,47,21,.233)]:
        t=np.unique(np.r_[0.,(np.arange(n)+shift)/n,.125,.25,.5,.75,1.])
        y=np.unique(np.r_[0.,(np.arange(ny)+shift)/ny,11/32,15/32,13/16,59/64,1.])
        u=2*np.pi/3*(np.arange(nu)+shift)/nu
        node=Nodes(family,t,y,u,12,3,3);c=np.zeros(node.shape)
        er=node.state(c)[3];ii=np.unravel_index(er.argmax(),er.shape)
        print('three Cauchy-spliced complete grids',ny,nu,len(t),float(er.max()),node.geometry(c),
              'protected true-window Gram',er[:,y<=11/32].max(),er[:,y>=59/64].max(),
              'hot',t[ii[0]],y[ii[1]],u[ii[2]],flush=True)
    kw={'modes':family.modes}
    for i in range(2):
        kw['yt'+str(i)]=family.yknots[i]
        kw['tt'+str(i)]=family.time[i].t;kw['coeff'+str(i)]=family.time[i].c
    np.savez(a.output,**kw)

if __name__=='__main__':main()
