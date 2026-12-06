"""Seek complete moved surfaces matching two intrinsic integrals. Curvature signs use S=dN."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.spatial import ConvexHull

import entire
import move
import atlas


def axisymmetric(o,t,order,angles):
    sh=o.cfg['shape'];a=o.a;z=entire.EZ;ex=entire.EX;ey=entire.EY
    u=(np.arange(angles)+.237)*2*np.pi/angles;co=np.cos(u)[:,None];si=np.sin(u)[:,None]
    er=co*ex+si*ey;ea=-co*z+si*ey;normal=[];mean=[];gauss=[];mass=[];classes=[]
    def one(N,p,q,w,id):
        normal.extend(N);mean.extend(p+q+np.zeros(len(N)));gauss.extend(p*q+np.zeros(len(N)))
        mass.extend(w+np.zeros(len(N)));classes.extend([id]*len(N))
    one(z[None],0.,0.,np.pi*(sh['shell_radius']**2-o.body.r0**2),0)
    one(-z[None],0.,0.,np.pi*sh['shell_radius']**2,0)
    ga,weights=np.polynomial.legendre.leggauss(order)
    for seg in range(7):
        E=np.r_[0.,.024,.23,.5,.77,.976,1.]
        if seg==0:
            E=[0.,1.]
            for j in range(13):
                ell=.125/2**j
                E.extend(o.kt*o.body.r0*(-np.expm1(-ell*(1+np.array([0,.375,.5,.875,1.]))))/o.lengths[0])
            E=np.unique(np.clip(E,0,1))
        for lo,hi in zip(E[:-1],E[1:]):
            if hi==lo:continue
            for v,w in zip(lo+(hi-lo)*(1+ga)/2,weights*(hi-lo)/2):
                if seg==0:
                    rad,_,q,css=o.tail(v*o.lengths[0])
                    g=np.sqrt(1+q*q);N=(q*er+z)/g;p=-o.kt**2*css/g**3;q=q/(g*rad)
                    h=o.lengths[0]*rad*g/o.kt
                elif seg==1:
                    ct,st,rate=o.body.flare.at(v);rad=o.body.r1-o.rf*o.body.flare.curve(v)[0]
                    N=st*er+ct*z;p=-rate/o.lengths[1];q=st/rad;h=o.lengths[1]*rad
                elif seg==2:
                    N=er;p=0.;q=1/a;h=a*(o.cfg['vertical']-.96*t)
                elif seg==3:
                    ct,st,rate=o.body.nose.at(v);n=ct*ex-st*z;k=rate/o.lengths[3]
                    den=1-a*k*co[:,0];N=co*n+si*ey;p=-k*co[:,0]/den;q=1/a;h=a*den*o.lengths[3]
                elif seg==4:
                    N=ea;p=0.;q=1/a;h=a*o.cfg['horizontal']
                elif seg==5:
                    ct,st,rate=o.body.nose.at(v);rad=a-o.rn*o.body.nose.curve(v)[1]
                    N=st*ex+ct*ea;p=rate/o.lengths[5];q=ct/rad;h=o.lengths[5]*rad
                else:
                    ct,st,rate=o.body.full.at(v);rad=sh['shell_radius']+sh['outer_roll']*o.body.full.curve(v)[0]
                    N=st*er+ct*z;p=rate/(sh['outer_roll']*o.body.full.length);q=st/rad
                    h=sh['outer_roll']*o.body.full.length*rad
                if seg in [3,4,5]:N=move.rotate(N,-2.38*t)
                one(N,p,q,w*2*np.pi*h/angles,seg+1)
    return np.array(normal),np.array(mean),np.array(gauss),np.array(mass),np.array(classes)


def marked(o,b,t):
    P=move.initial_marks(dict(b,numerical_fraction=0.),t);N=[]
    for id in b['labels']+b['diameter_pair']:
        i,j=divmod(id,144);u=j*2*np.pi/144
        if i<53:
            c,s,_=o.body.full.at(i/52);N.append([s*np.cos(u),s*np.sin(u),c])
        else:
            c,s,_=o.body.nose.at((i-54)/52) if i>53 else (1.,0.,0.)
            N.append(move.rotate(np.array([s,c*np.sin(u),-c*np.cos(u)]),-2.38*t))
    return P,np.array(N)


def witness(budget,X):
    D=budget['diameter'];w=np.mean(budget['signed_quadratic_coefficients'],axis=1)
    chord=[X[1]-X[0],X[2]-X[0],X[1]-X[2]]
    f=np.mean(budget['constant'])+sum(c*(v@v) for c,v in zip(w,chord))
    e=np.array(budget['diameter_direction_numerators'])/budget['diameter_direction_denominator']
    return max(0.,f)**.5-.3*D,float(e@(X[3]-X[4])-D)/2


class Body:
    def __init__(self,o,b,t,order,angles):
        self.N,self.H,self.K,self.w,self.group=axisymmetric(o,t,order,angles)
        self.t=t;self.c0=self.w@(self.K*self.K);self.a0=self.w.sum()+2*np.pi*o.a*.96*t
        self.k0=self.w@self.K;self.b=b;self.X,self.normal=marked(o,b,t)
        self.m0=self.w@self.H
        zero=self.w>0
        if not zero.all() or abs(self.k0-4*np.pi)>2e-5:raise ValueError(('reference signed curvature',self.k0,self.w.min()))
        self.cache={}
    def axis(self,n):
        n=np.asarray(n);key=tuple(n)
        if key not in self.cache:
            self.cache[key]=np.clip((self.N@n)**2,0.,1.)
        return self.cache[key]
    def moments(self,m2,d,mu):
        J=1+d*self.H+d*d*self.K
        if J.min()<=0:return None
        q=np.sqrt(mu*mu*(1-m2)+m2);z=self.w@(J*q);V=self.w@(mu**4*self.K**2/(J*q**7))
        return z,V,np.sqrt(self.a0/z),z*V/(self.a0*self.c0)-1.
    def evaluate(self,n,d,mu):
        z,W,l,err=self.moments(self.axis(n),d,mu)
        n=np.array(n);q=self.X+d*self.normal;Y=l*(q+(mu-1)*(q@n)[:,None]*n);dm,de=witness(self.b,Y)
        reach=l*min(1.,mu)**2/max(1.,mu)*(1-abs(d))
        return dict(t=self.t,d=d,mu=mu,axis=n.tolist(),scale=l,reach_transfer=reach,
                    moment_error=err,marked_room=dm,unmarked_room=de,trace_E=self.k0,true_C0=self.c0,
                    inverse_area=self.a0,mean_integral=self.m0,measured=Y.tolist())
    def roots(self,n,d,mu_grid):
        m=self.axis(n);v=np.array([self.moments(m,d,mu)[-1] for mu in mu_grid]);z=[]
        for p in np.flatnonzero(v[:-1]*v[1:]<=0):
            a,b=mu_grid[p:p+2]
            z.append(brentq(lambda u:self.moments(m,d,u)[-1],a,b,xtol=8e-13))
        return z


def choices(body):
    N=body.N;w=body.w;c=w*body.K**2
    L=N.T@((7*c/c.sum()-w/w.sum())[:,None]*N)-2*np.eye(3)
    _,P=np.linalg.eigh(L);v=[*np.eye(3),*P.T]
    for q in ([1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1],[1,1,1],[1,-1,1]):
        a=np.array(q);v.append(a/np.linalg.norm(a))
    out=[]
    for n in v:
        if not any(abs(p@n)>1-1e-10 for p in out):out.append(n)
    return out


def pass_score(x,b):
    return min(x['reach_transfer']-b['diameter']/10,x['marked_room'],x['unmarked_room'])


def run(cfg,inp,out):
    o=entire.Body(cfg['body']);out.mkdir(parents=True,exist_ok=True)
    B=json.loads(next(inp.rglob('three-rigid-invariant-spatial-motion-budgets.json')).read_text())
    b=next(v for v in B if v['case']==cfg['case'])
    o1=Body(o,b,1.,cfg['order'],cfg['angles'])
    grid=np.array(cfg['mu_grid']);ds=np.array(cfg['offsets']);good=[];counts=[]
    for n in choices(o1):
        found=0
        for d in ds:
            for mu in o1.roots(n,d,grid):
                got=o1.evaluate(n,d,mu);found+=1;good.append(got)
        counts.append([n.tolist(),found])
    good.sort(key=lambda a:pass_score(a,b),reverse=True)
    if not good:raise ValueError('no joint area/curvature root on any tested branch')
    candidates=[]
    for g in good:
        if any(abs(np.dot(g['axis'],k['axis']))>.9999 and abs(g['d']-k['d'])<.011 for k in candidates):continue
        candidates.append(g)
        if len(candidates)>=cfg['retained']:break
    rows=[]
    for t in cfg['held_times']:
        h=Body(o,b,t,cfg['held_order'],cfg['held_angles'])
        for g in candidates:
            d=t*g['d'];n=g['axis'];mus=h.roots(n,d,grid)
            if not mus:continue
            mu=min(mus,key=lambda m:abs(m-(1+t*(g['mu']-1))))
            v=h.evaluate(n,d,mu);v['endpoint_input']=[g['axis'],g['d'],g['mu']];rows.append(v)
        (out/'actual-branches-of-the-two-integral-shape-change.json').write_text(json.dumps(dict(
            counts=counts,best=good[:36],held=rows),indent=1)+'\n')
        print('TWO_INTRINSIC_INTEGRALS_ACTUAL_SHAPES',t,[(q['d'],q['mu'],q['reach_transfer'],q['marked_room']) for q in rows if q['t']==t][:4],flush=True)
    print('BEST_TWO_INTEGRAL_ENDPOINT',json.dumps(good[0]),flush=True)
    np.savez_compressed(out/'initial-and-terminal-invariant-quadrature.npz',normal=o1.N,trace=o1.H,
                        K=o1.K,weight=o1.w,patch=o1.group)


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
