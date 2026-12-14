"""Vary the physical initial body within a geometrically admissible full-time family."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.special import ellipeinc
from scipy.optimize import minimize_scalar
from scipy.stats import qmc

from r940_recover_the_whole_physical_spindle_movie_from_both_convex_projections_and_screen_its_disk_metrics import (
    UpperSurface, ClippedCore, RectangularCore, Quadrature, screened_forms, make, HIGH, INITIAL,
)

MARK_LIMIT=1.025
R=.202
L2=.427


def core_budget(radius):
    length=radius+R
    target=2*R
    return length-(target**2-np.sqrt((length**2-target**2)*(L2**2-target**2)))/length


def admissible(row):
    d1,q,b,zc,c,d,wx,wz=row
    core_radius=d+np.hypot(abs(c+.04)+wx,wz)
    if core_radius >= core_budget(d1)-.002 or d+wx <= abs(c)+.002:
        return False
    if d+np.hypot(max(0.,abs(c+.28)+wx-.12),max(0.,wz-.10))>.29:
        return False
    # Strict nonconvex circular seam on the initial equatorial ridge.
    gap=max(0.,c-q+d1+R-wx-d)
    if gap>=L2-.002 or np.sqrt(max(0.,L2**2-gap**2))>=np.sqrt((1-d1)**2-q*q)-.002:
        return False
    return (q+max(0.,b-.29)*(1-d1)*np.sin(MARK_LIMIT)<-.157*(1-d1)-.0008
            and zc>(1-d1)*np.sin(MARK_LIMIT)+.0008)


def candidate_rows(bank):
    yield [.60,-.0648,.29,.345,-.28,.29,.12,.10]
    seeds=[]
    for d1 in [.25,.28,.32,.37,.42,.48,.54,.59]:
        budget=core_budget(d1)
        for fraction in [.66,.82,.94]:
            c=-.04-.37*fraction*budget
            d=.57*fraction*budget
            wx=.04*fraction*budget
            wz=.12*fraction*budget
            q=-(1-d1)*.157-.0025
            seeds.append([d1,q,.29,(1-d1)*np.sin(MARK_LIMIT)+.003,c,d,wx,wz])
    sobol=qmc.Sobol(8,scramble=True,seed=91513+bank)
    for z in sobol.random_base2(9):
        d1=.24+.36*z[0]
        b=.23+.12*z[1]
        q=-(1-d1)*.157-max(0.,b-.29)*(1-d1)*np.sin(MARK_LIMIT)-.001-.037*z[2]
        zc=(1-d1)*np.sin(MARK_LIMIT)+.001+.032*z[3]
        budget=core_budget(d1)
        c=-.04-(.21+.22*z[4])*budget
        d=(.35+.30*z[5])*budget
        wx=(.03+.13*z[6])*budget
        wz=(.04+.23*z[7])*budget
        seeds.append([d1,q,b,zc,c,d,wx,wz])
    accepted=0
    for row in seeds:
        if admissible(row):
            yield row
            accepted+=1
            if accepted>=54:return


def interpolated(a,row):
    t=(a-.83)/.17
    di,qi,bi,zi,c,d,wx,wz=row
    p=HIGH[1]+t*(np.array([c,d,wx,0.,wz])-HIGH[1])
    inner=.60+t*(di-.60)
    q=-.26+t*(qi+.26)
    b=t*bi
    top=.57+t*(zi-.57)
    def lower(v):
        g=a*np.sin(v)
        h=np.sqrt(1-g*g)
        S=np.arccos((-.157+.29*np.sin(v))/np.cos(v))
        rr=a*np.cos(v)-inner*h
        return rr*np.cos(S/a)-b*(ellipeinc(v,a*a)-inner*g)
    v=np.linspace(0.,MARK_LIMIT,257)
    values=lower(v)
    lows=[float(values[0]),float(values[-1])]
    for i in np.flatnonzero((values[1:-1]<=values[:-2]) & (values[1:-1]<values[2:]))+1:
        fit=minimize_scalar(lower,method='bounded',bounds=(v[i-1],v[i+1]),options={'xatol':1.e-12})
        lows.append(fit.fun)
    q=min(q,min(lows)-.0006)
    top=max(top,ellipeinc(MARK_LIMIT,a*a)-inner*a*np.sin(MARK_LIMIT)+.0006)
    return inner,(q,b,top),p


class Candidate(UpperSurface):
    def __init__(self,a,row):
        self.inner,self.cuts,p=interpolated(a,row)
        super().__init__(a,RectangularCore(*p))

    def make_first_core(self):
        return ClippedCore(self.a,self.inner,self.cuts)


def distance(first,second):
    result=[]
    for base,now in zip(first,second):
        eig=eigh(now,base,eigvals_only=True)
        rat=max(eig[-1],1/eig[0])
        result.append(float((rat-1)/(rat+1)))
    return result


def main():
    bank=int(os.environ.get('BANK','0'))
    rings=int(os.environ.get('RINGS','18'))
    check=[.83,.7875,.745,.7025,.66]
    forms=[screened_forms(Quadrature(a,rings),make(a))[0] for a in check]
    quad=Quadrature(1.,rings)
    trials=[]
    for n,row in enumerate(candidate_rows(bank)):
        assert admissible(row),row
        obj=Candidate(1.,row)
        val,_,area,screen=screened_forms(quad,obj)
        scores=[distance(val,k) for k in forms]
        score=max(max(k) for k in scores)
        ans=dict(n=n,controls=row,area=area,score=score,prices=scores,contact_error=screen)
        trials.append(ans)
        if n==0 or score<min(x['score'] for x in trials[:-1]):
            print('INITIAL_DISK_SEARCH',json.dumps(ans),flush=True)
    chosen=min(trials,key=lambda q:q['score'])
    held=[]
    base=None
    for a in np.linspace(1.,.66,9):
        obj=make(a) if a<=.8300000001 else Candidate(a,chosen['controls'])
        val,_,area,screen=screened_forms(Quadrature(a,rings+20),obj)
        if base is None:base=val
        held.append(dict(a=float(a),price=distance(base,val),area=area,contact_error=screen))
    row=dict(bank=bank,trials=len(trials),seed=trials[0],best=chosen,held=held)
    Path('initial-whole-disk-search.json').write_text(json.dumps(row,indent=2))
    print('HELD_WHOLE_INITIAL_DISK_SEARCH',json.dumps(row),flush=True)


if __name__=='__main__':
    main()
