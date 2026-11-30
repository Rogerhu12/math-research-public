"""Replace the marked planar annuli on the complete 93a parent by normal graphs on true rolled annuli."""
import argparse,importlib.util,json
from pathlib import Path
from fractions import Fraction as Q
import numpy as np

def load(n):
    s=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
P=load('3f95_strong_waist_complete_two_band_parent')
N=load('3f95_strong_waist_rolled_normal_marker')

def radial(jets,d,dd):
    p,v,u,a,b,c=jets
    d=np.asarray(d)[:,None,None];dd=np.asarray(dd)[:,None,None]
    return [p,v*d,u,a*d*d+v*dd,b*d,c]

class Outer(P.Outer):
    def __init__(self,shoulder,field,rates=(Q(1,5),Q(1,2),Q(2))):
        super().__init__(shoulder,field)
        self.normal_collar=N.MarkedCollar(self.shoulder.roll)
        rates=tuple(map(Q,rates))
        if len(set(rates))!=3 or min(rates)<=0:raise ValueError('three positive distinct reflection slopes required')
        weights=[]
        for i,k in enumerate(rates):
            others=[z for z in rates if z!=k];a,b=others
            weights.append((-1-a)*(-1-b)/((k-a)*(k-b)))
        assert [sum(w*k**i for w,k in zip(weights,rates)) for i in range(3)]==[1,-1,1]
        self.rates=[(float(k),float(w)) for k,w in zip(rates,weights)]
    def six(self,j,t,u,theta=0.,mark=True):
        t=np.atleast_1d(np.asarray(t,float));u=np.atleast_1d(np.asarray(u,float))
        old=super().six(j,t,u,theta,mark)
        if j in (0,5):return old
        upper=j<3;flat=1 if upper else 4
        sign=-1 if upper else 1
        if j in (1,4):
            r=self.rf-self.flat*t if upper else 1+self.flat*t
            take=r<=self.ra
            if np.any(take):
                n=self.normal_collar.six(r[take],u,theta,upper,mark);d=np.full(sum(take),sign*self.flat)
                for out,z in zip(old,radial(n,d,d*0),strict=True):out[take]=z
            return old
        sg=1 if j==2 else -1
        v=t if sg==1 else 1-t
        r,dr,dd,*_=P.R.S.H.terms(v,self.bs[1],-1,1,self.width);dr*=sg
        for k,w in self.rates:
            frozen=1+k*(1-r);take=(frozen<self.ra)&(frozen>=1-2e-14)
            if not np.any(take):continue
            x=frozen[take]
            near=self.normal_collar.six(x,u,theta,upper,False)
            tt=np.clip((self.rf-x)/self.flat if upper else (x-1)/self.flat,0.,1.)
            bare=P.Outer.six(self,flat,tt,u,theta,False)
            d=np.full(len(x),sign/self.flat)
            diff=[aa-bb for aa,bb in zip(near,radial(bare,d,d*0),strict=True)]
            for row,val in zip(old,radial(diff,-k*dr[take],-k*dd[take]),strict=True):row[take]+=w*val
        return old

def observe(parent):
    old=P.R.observe(parent,27,49,5)
    # Independently concentrate rows in the moved inner collar and around its
    # reflected joins. The broad observer is retained for the full six charts.
    grid=np.linspace(0,.082,77)
    stats=dict(gram=(0.,None),K=(0.,None),support=(10.,None))
    for j in (2,3):
        tt=grid if j==2 else 1-grid
        u=2*np.pi*(np.arange(167)+.21)/167
        for h in np.linspace(0,np.pi/3,5):
            x,v,w,a,b,c=parent.six(j,tt,u,h);n=-np.cross(v,w);n/=np.linalg.norm(n,axis=-1,keepdims=True)
            dot=lambda x,y:np.sum(x*y,axis=-1)
            e,f,g=dot(v,v),dot(v,w),dot(w,w);E,G=parent.target(j,tt);E=E[:,None];G=G[:,None]
            re=e/E-1;rg=g/G-1;rf=f/np.sqrt(E*G);gram=(abs(re+rg)+np.hypot(re-rg,2*rf))/2
            l,m,k=[dot(n,q) for q in (a,b,c)];det=e*g-f*f
            trace=(g*l-2*f*m+e*k)/det;kk=(abs(trace)+np.sqrt(np.maximum(0,trace**2-4*(l*k-m*m)/det)))/2
            rho=np.linalg.norm(x[...,:2],axis=-1)
            support=dot(n,x)-.8625*dot(n[...,:2],x[...,:2])/rho
            for key,val,sg in [('gram',gram,1),('K',kk,1),('support',support,-1)]:
                loc=np.unravel_index(np.argmax(sg*val),val.shape);p=float(val[loc])
                if sg*(p-stats[key][0])>0:stats[key]=p,(j,float(tt[loc[0]]),float(u[loc[1]]),float(h))
    return dict(whole=old,focused=stats)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('seed');p.add_argument('band');p.add_argument('--rates',default='1/5,1/2,2')
    o=p.parse_args();parent=Outer(o.seed,o.band,o.rates.split(','))
    print(json.dumps(P.R.checks(parent)),flush=True)
    print(json.dumps(observe(parent)),flush=True)
