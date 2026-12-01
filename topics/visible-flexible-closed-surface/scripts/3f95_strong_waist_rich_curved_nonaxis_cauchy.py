"""Shoot a threefold non-axisymmetric Cauchy circle through a curved R434 elliptic wall.

Each retained file is an actual Hermite--Fourier position with independently
reevaluated derivatives, not a table of unconstrained shape operators.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline

sp=importlib.util.spec_from_file_location('front',Path(__file__).with_name('3f95_strong_waist_rich_equator_cauchy.py'))
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)


class Outward:
    def __init__(self,metric,v0):
        self.base=metric
        self.v0=v0

    def jets(self,t):
        x=1-self.v0-np.atleast_1d(t)
        e,et,f,fs,k=self.base.jets(x).T
        return np.stack((e,-et,f,-fs,k),axis=-1)


def circle(angles,r,alpha,frequency,side,z0):
    dense=np.linspace(0,2*np.pi,16385)
    v=alpha*np.sin(frequency*dense)
    vp=frequency*alpha*np.cos(frequency*dense)
    norm=np.sqrt(np.cos(v)**2+vp**2)
    arc=cumulative_simpson(norm,x=dense,initial=0.)
    speed=arc[-1]/(2*np.pi)
    u=np.arange(angles)*2*np.pi/angles
    xi=CubicSpline(arc/speed,dense)(u)
    v=alpha*np.sin(frequency*xi);vp=frequency*alpha*np.cos(frequency*xi)
    si,co=np.sin(xi),np.cos(xi);a,b=np.cos(v),np.sin(v)
    T=np.c_[-si*a,co*a,b]
    derivative=np.c_[-co*a+si*b*vp,-si*a-co*b*vp,a*vp]
    # T_u has length speed. The circle closes exactly for frequency >= 2:
    # vertical sin(alpha*sin(m xi)) has zero weighted mean by reflection,
    # and horizontal modes transform with e^(2pi i/m) after a sector.
    B=np.cross(T,derivative)/np.linalg.norm(derivative,axis=1)[:,None]
    out=np.fft.rfft(T,axis=0)
    mx=np.max(np.abs(out[0]))/angles
    harmonic=np.arange(1,len(out))
    out[0]=0;out[1:]*=r/(1j*harmonic[:,None])
    gamma=np.fft.irfft(out,n=angles,axis=0)
    gamma[:,2]+=z0
    return gamma,side*B,speed,mx


def main():
    p=argparse.ArgumentParser()
    p.add_argument('reference',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--start',type=float,default=.023)
    p.add_argument('--ends',nargs='+',type=float,default=[.08,.18,.33])
    p.add_argument('--alpha',type=float,default=.04);p.add_argument('--frequency',type=int,default=3)
    p.add_argument('--modes',type=int,default=36);p.add_argument('--angles',type=int,default=192)
    p.add_argument('--step',type=float,default=.0007);p.add_argument('--spacing',type=float,default=.0015)
    p.add_argument('--sides',nargs='+',type=int,default=[0,5])
    o=p.parse_args()
    if o.frequency<2 or o.angles<3*o.modes+5 or any(not o.start<x<1 for x in o.ends):
        raise ValueError('invalid front or angular grid')
    o.out.mkdir(parents=True,exist_ok=True)
    waist=F.W.Waist(o.reference,o.reference)
    for j in o.sides:
        if j not in (0,5):raise ValueError('curved chart index')
        g=Outward(F.FittedMetric(waist,j),o.start)
        E,Et,r,fs,K=g.jets([0.])[0]
        u=np.arange(o.angles)*2*np.pi/o.angles
        x=1-o.start if j==0 else o.start
        z0=waist.jets(j,[x],u,0.)[0,:,0,2].mean()
        gamma,direction,speed,avg=circle(o.angles,r,o.alpha,o.frequency,-1 if j==0 else 1,z0)
        print(json.dumps(dict(chart=j,start=o.start,reference=waist.metric_id,f=r,f_s=fs,K=K,
                              tangent_speed=speed,tangent_mean_residual=avg,
                              latitude_curvature_squared=(speed**2-fs**2)/r**2)),flush=True)
        for end in o.ends:
            times=np.linspace(0,end-o.start,max(8,int(np.ceil((end-o.start)/o.spacing)))+1)
            front=F.Front(g,gamma,direction,o.angles,o.modes,times[-1])
            try:
                co=front.solve(times,o.step)
            except (ArithmeticError,ValueError) as exc:
                print(json.dumps(dict(chart=j,end=end,failed=str(exc))),flush=True)
                break
            path=o.out/f'chart-{j}-to-{end:.6f}.npz'
            np.savez(path,coefficient=co,radial=times+o.start,start=o.start,chart=j,alpha=o.alpha,
                     frequency=o.frequency,reference=waist.metric_id,reference_archive=F.sha(o.reference))
            band=F.Band(times,co)
            obs=F.observe(band,g,np.unique(np.r_[times,(times[:-1]+times[1:])/2]),
                2*np.pi*(np.arange(2*o.angles+3)+.273)/(2*o.angles+3))
            yy=band.jets(np.linspace(0,times[-1],31),u)
            V,U,A,M,D=[yy[:,:,k] for k in range(1,6)]
            N=np.cross(V,U);N/=np.linalg.norm(N,axis=-1)[...,None]
            l=F.dot(A,N);m=F.dot(M,N);n=F.dot(D,N)
            det=l*n-m*m
            print(json.dumps(dict(chart=j,start=o.start,end=end,archive=F.sha(path),physical_coefficients_sha=hashlib.sha256(co.tobytes()).hexdigest(),
                min_oriented_latitude_sample=float((n*(-1 if j==0 else 1)/F.dot(U,U)).min()),
                positive_determinant_fraction=float(np.mean(det>0)),**obs)),flush=True)


if __name__=='__main__':main()
