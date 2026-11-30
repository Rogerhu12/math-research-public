"""Clairaut geodesic endpoint tests on both complete R395 returns.

Each row uses its own material longitude advance and terminal tangent. The
floating ray search is an obstruction screen for prescribed physical rim poses.
"""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss


spec=importlib.util.spec_from_file_location('meridian',Path(__file__).with_name('3f95_strong_waist_twofold_meridian_steering.py'))
M=importlib.util.module_from_spec(spec);spec.loader.exec_module(M)


def metric_paths(field,outer,frac):
    j=5 if outer else 2
    node,weight=leggauss(120)
    parts=[(0,.045),(.045,1.)]
    v=np.concatenate([(node+1)*(b-a)/2+a for a,b in parts])
    wt=np.concatenate([weight*(b-a)/2 for a,b in parts])
    e,g=field.m.target(j,v)
    # Also evaluate both actual rims and the equatorial turning radius.
    gmin=min(np.min(g),np.min(field.m.target(j,np.array([0.,1.,.045]))[1]))
    f0=np.sqrt(field.m.target(j,np.array([0.]))[1][0])
    for pref in frac:
        c=pref*np.sqrt(gmin)
        q=np.sqrt(1-c*c/g)
        L=2*(wt@(np.sqrt(e)/q));du=2*c*(wt@(np.sqrt(e)/(g*q)))
        yield float(c),float(L),float(du),float(c/f0)


def actual_ends(field,outer,u,advance,yaw,sine):
    # Upper meridian goes away from its rim. At the lower rim its continuation
    # points back into a flat annulus, reversing the radial sign but not longitude.
    radius=field.rf if outer else 1.
    side=1 if outer else -1
    def plane(angle,lower):
        P,V,U=field.flat_jets([radius],angle)[:3,0]
        P=P.copy();P[:,2]+=field.h
        if lower:
            P,V,U=(a@M.W.rotate(yaw) for a in (P,V,U))
            for a in (P,V,U):a[:,2]*=-1
        er=V/np.linalg.norm(V,axis=-1)[:,None]
        ut=U-er*np.sum(U*er,axis=-1)[:,None]
        et=ut/np.linalg.norm(ut,axis=-1)[:,None]
        velocity=(side*(-1 if lower else 1))*np.sqrt(1-sine*sine)*er+sine*et
        return P,velocity
    A,V=plane(u,False);B,W=plane(u+advance-yaw,True)
    return B-A,V,W


def run(field,K,n,ns,yaws):
    u=2*np.pi*np.arange(n)/n
    ws=M.directions(ns)
    base=np.r_[np.linspace(.12,.84,7),.93,.97]
    fractions=np.r_[0.,base,-base]
    tables={o:list(metric_paths(field,o,fractions)) for o in (True,False)}
    all_rows=[]
    for yaw in yaws:
        lo,hi=-np.inf,np.inf
        wit_lo=wit_hi=None
        margin={h:(np.inf,None) for h in [-.4,-.30,-.20,-.13,0.,.06]}
        for outer in (True,False):
            for c,L,du,sine in tables[outer]:
                ch,v,w=actual_ends(field,outer,u,du,yaw,sine)
                a=np.arccos(np.clip(v@ws.T,-1,1));b=np.arccos(np.clip(w@ws.T,-1,1))
                slack=M.ceiling(a,b,L,K)-ch@ws.T
                fp=ws[:,2]>1e-8;fm=ws[:,2]<-1e-8
                for positive,mask in ((True,fp),(False,fm)):
                    z=-slack[:,mask]/(2*ws[mask,2])
                    ix=np.unravel_index(np.argmax(z) if positive else np.argmin(z),z.shape)
                    val=float(z[ix])
                    if (positive and val>lo) or (not positive and val<hi):
                        obj=dict(outer=outer,u=float(u[ix[0]]),constant=c,length=L,advance=du,direction=ws[mask][ix[1]].tolist())
                        if positive:lo,wit_lo=val,obj
                        else:hi,wit_hi=val,obj
                for h,old in margin.items():
                    actual=slack+2*h*ws[None,:,2]
                    i,j=np.unravel_index(np.argmin(actual),actual.shape)
                    val=float(actual[i,j])
                    if val<old[0]:margin[h]=(val,dict(outer=outer,constant=c,u=float(u[i]),advance=du,direction=ws[j].tolist()))
        row=dict(stage='complete-clairaut-path-screen',K=K,yaw=float(yaw),range=[lo,hi],
                 lower_mark=wit_lo,upper_mark=wit_hi,height_clearance=margin)
        all_rows.append(row)
        print(json.dumps(row),flush=True)
    return all_rows


if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('shoulder',type=Path);a.add_argument('--nu',type=int,default=48)
    a.add_argument('--sphere',type=int,default=288);a.add_argument('--K',type=float,default=2.67)
    a.add_argument('--yaw-divisions',type=int,default=8)
    o=a.parse_args()
    run(M.M.Outer(o.shoulder),o.K,o.nu,o.sphere,np.linspace(0,np.pi/2,o.yaw_divisions+1))
