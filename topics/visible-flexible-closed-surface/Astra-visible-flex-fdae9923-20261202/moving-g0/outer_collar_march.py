"""Numerical continuation of the genuine Cauchy-normal isometry equation from the outer cuff."""
import argparse
from functools import lru_cache
import numpy as np
from accurate_shell import AccurateShell
from phase_kinematics import spin
from reference_audit import rot,dot
from pathlib import Path

def ops(n):
    k=np.fft.fftfreq(n,1/n);k[n//2]=0
    def diff(x,order):
        return np.fft.ifft(np.fft.fft(x,axis=0)*(1j*k[:,None])**order,axis=0).real
    def first(x):return diff(x,1)+rot(x)
    def second(x):return diff(x,2)+2*rot(diff(x,1))+rot(rot(x))
    return first,second

def march(a):
    f=AccurateShell(a.source,a.parent,768);n=a.rays;u=np.arange(n)*2*np.pi/n
    first,second=ops(n);ref=f.ring(1.);scale=a.divisions*768;dt=1./scale
    counts={int(round(s*scale)):s for s in a.depths};limit=max(counts)
    @lru_cache(maxsize=4096)
    def target(i2):
        t=i2/(2*scale);x,yt,yu,ytt,ytu,yuu=f.physical(1-t,u);yt=-yt;ytu=-ytu
        return (dot(yt,ytt),dot(yu,ytt),dot(yuu,ytt)-dot(ytu,ytu),dot(yt,yt),dot(yt,yu),dot(yu,yu),x)
    for s in a.phases:
        q,*_=ref.shift(u,s*np.pi/3)
        x=spin(f.physical(1.,q)[0],q-u);v=np.zeros_like(x);v[:,2]=.65;near=1e9
        def rhs(x,v,i2):
            xu=first(x);xuu=second(x);vu=first(v);co=target(i2)
            cr=np.cross(xu,xuu);det=dot(v,cr)
            if np.max(np.abs(x))>3 or abs(det).min()<a.det_floor or np.min(det)*np.max(det)<=0:raise ArithmeticError(float(abs(det).min()))
            # The ordered row inverse expressed by scalar triple products.
            z=(co[0][:,None]*cr+co[1][:,None]*np.cross(xuu,v)+(co[2]+dot(vu,vu))[:,None]*np.cross(v,xu))/det[:,None]
            return v,z,float(abs(det).min())
        for it in range(limit+1):
            if it in counts or it==0:
                co=target(2*it);xu=first(x);alpha=co[4]/co[5]
                P=(v-xu*alpha[:,None])/np.sqrt(co[3]-co[4]**2/co[5])[:,None];Q=xu/np.sqrt(co[5])[:,None]
                aa=dot(P,P)-1;bb=dot(P,Q);cc=dot(Q,Q)-1
                err=(abs(aa+cc)/2+np.hypot((aa-cc)/2,bb)).max()
                print('state',n,a.divisions,s,'t',it/scale,'gram',float(err),'detabs',float(np.min(abs(dot(v,np.cross(xu,second(x)))))),
                      'control0_position_difference',float(np.max(np.linalg.norm(x-co[6],axis=1))) if s==0 else None,flush=True)
                if it and (not np.isfinite(err) or err>a.abort):break
            if it==limit:break
            try:
                k1,p1,b1=rhs(x,v,2*it);k2,p2,b2=rhs(x+.5*dt*k1,v+.5*dt*p1,2*it+1)
                k3,p3,b3=rhs(x+.5*dt*k2,v+.5*dt*p2,2*it+1);k4,p4,b4=rhs(x+dt*k3,v+dt*p3,2*it+2)
            except ArithmeticError as e:
                print('stop',n,s,(it+1)/scale,'normal determinant or sign',e,flush=True);break
            x=x+dt*(k1+2*k2+2*k3+k4)/6;v=v+dt*(p1+2*p2+2*p3+p4)/6
            near=min(near,b1,b2,b3,b4)
        else:print('end',s,'min det',near,flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--parent',type=Path,required=True)
    p.add_argument('--rays',type=int,default=96);p.add_argument('--divisions',type=int,default=2);p.add_argument('--phases',nargs='+',type=float,default=[0,.25,.5,.75,1])
    p.add_argument('--depths',nargs='+',type=float,default=[1/256,1/64,1/32,1/16,1/12,1/8,1/6,1/4,1/3,5/12,1/2])
    p.add_argument('--det-floor',type=float,default=1e-4);p.add_argument('--abort',type=float,default=.1);a=p.parse_args();assert a.rays%6==0
    march(a)
