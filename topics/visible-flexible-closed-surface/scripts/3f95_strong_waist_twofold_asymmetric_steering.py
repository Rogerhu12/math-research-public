"""Observe fixed R395 inner/outer crossing geodesics with independent exact lower D2 amplitudes."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np


def sibling(name):
    path=Path(__file__).with_name(name+'.py')
    spec=importlib.util.spec_from_file_location(name,path);module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module);return module


A=sibling('3f95_strong_waist_twofold_asymmetric_shoulders')
C=sibling('3f95_strong_waist_twofold_clairaut_screen')


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('upper',type=Path);parser.add_argument('lower',type=Path)
    parser.add_argument('--amp',type=float,required=True);parser.add_argument('--third',type=float,default=0.)
    parser.add_argument('--K',type=float,default=2.67);parser.add_argument('--sites',type=int,default=48)
    parser.add_argument('--world-twists',type=float,nargs='+',default=[0.])
    o=parser.parse_args()
    upper=A.M.Outer(o.upper);lower=A.lower_module(o.amp,o.third).M.Outer(o.lower)
    u=2*np.pi*np.arange(o.sites)/o.sites;w=C.M.directions(288)
    fractions=np.r_[np.arange(-9,10)/10.,-.97,.97]
    rows=[]
    for yaw,twist in [(y,b) for y in np.linspace(0,np.pi/2,7) for b in o.world_twists]:
        pm={}
        for side,j in ((True,'outer'),(False,'inner')):
            radius=upper.rf if side else 1.
            X,V,U=upper.flat_jets([radius],u)[:3,0];X=X.copy();X[:,2]+=upper.h
            sign=1 if side else -1
            upper_bound=np.inf;worst=None
            for c,L,adv,sine in C.metric_paths(upper,side,fractions):
                Y,D,T=lower.flat_jets([radius],u+adv-yaw)[:3,0];Y=Y.copy();Y[:,2]+=lower.h
                Y,D,T=(s@C.M.W.rotate(yaw+twist) for s in (Y,D,T))
                for s in (Y,D,T):s[:,2]*=-1
                def tangent(v,z,s):
                    e=v/np.linalg.norm(v,axis=-1)[:,None]
                    ut=z-e*np.sum(z*e,axis=-1)[:,None]
                    return s*np.sqrt(1-sine*sine)*e+sine*ut/np.linalg.norm(ut,axis=-1)[:,None]
                d0=np.arccos(np.clip(tangent(V,U,sign)@w.T,-1,1))
                d1=np.arccos(np.clip(tangent(D,T,-sign)@w.T,-1,1))
                diff=C.M.ceiling(d0,d1,L,o.K)-(Y-X)@w.T
                mask=w[:,2]<-1e-8
                h=-diff[:,mask]/(2*w[mask,2])
                i,k=np.unravel_index(np.argmin(h),h.shape)
                if h[i,k]<upper_bound:
                    upper_bound=float(h[i,k]);worst=dict(u=float(u[i]),momentum=c,delta_u=adv,w=w[mask][k].tolist(),length=L)
            pm[j]=dict(upper=upper_bound,witness=worst)
        rows.append(dict(yaw=yaw,twist=twist,outer=pm['outer'],inner=pm['inner']))
    print(json.dumps(dict(stage='different-shoulder-Clairaut-screen',upper=upper.shoulder_archive,lower=lower.shoulder_archive,
        lower_amp=o.amp,lower_third=o.third,K=o.K,poses=rows)),flush=True)


if __name__=='__main__':main()
