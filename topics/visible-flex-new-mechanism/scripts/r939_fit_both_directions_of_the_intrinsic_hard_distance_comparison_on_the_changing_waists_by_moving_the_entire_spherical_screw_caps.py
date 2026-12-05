"""Use the reverse reach clearance between complete hard components together with actual initial path upper bounds."""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree
from flint import ctx
import r939_move_the_complete_pitched_polar_rims_agrees_with_the_true_initial_distances_to_the_new_equal_perimeter_waist as prior


class Windows:
    def __init__(self,waist,extra,limit,opp,dense,margin):
        self.waist=waist;self.tree=cKDTree(np.vstack((waist,extra)))
        self.target=self.tree.data;self.limit=limit**2*(1000001/999999)
        self.opp=opp[:48,48:]**2*(1000001/999999)
        self.rim=opp[:48,:48]**2*(1000001/999999);np.fill_diagonal(self.rim,np.inf)
        self.samples=prior.cap.sphere(np.full(48,.83),np.arange(48)*np.pi/24)
        n=72 if dense else 40;m=9 if dense else 5
        t,p=np.meshgrid(np.linspace(0.,prior.CUT,m),2*np.pi*(np.arange(n)+(.37 if dense else 0))/n)
        self.samples=np.vstack((self.samples,prior.cap.sphere(t.ravel(),p.ravel())))
        self.floor=(2*.29627+margin)**2
        self.gate=np.array([-.95,-.95,.67,-1.1,-1.1,-3.16,-.95,-.98,-.78,-.34])
        self.upper=np.array([.95,.95,1.74,1.1,1.1,3.16,.95,.98,.78,.34])
        self.quad=np.polynomial.legendre.leggauss(24) if dense else None
        if self.quad is not None:self.quad=((self.quad[0]+1)/2,self.quad[1]/2)

    def screen(self,q,ids=None):
        X,_=prior.disk(self.samples,q,self.quad)
        Y=X[:48];Z=Y*prior.SIG;both=np.r_[Y,Z]
        if ids is None:
            dist,near=self.tree.query(X)
            w0=self.limit-np.sum((self.waist[:,None]-both[None])**2,axis=2)
            w1=self.opp-np.sum((Y[:,None]-Z[None])**2,axis=2)
            w2=self.rim-np.sum((Y[:,None]-Y[None])**2,axis=2)
            out=[]
            for a in (w0,w1,w2):
                block=np.argsort(a,axis=None)[:20];out.append((float(a.flat[block[0]]),block))
            i=np.argsort(dist)[:20];out.append((float(dist[i[0]]**2-self.floor),np.c_[i,near[i]]))
            i=np.argsort(X[:,2])[:6];out.append((float(X[i[0],2]-.301),i))
            return out
        i,j=np.unravel_index(ids[0],self.limit.shape);a=self.limit[i,j]-np.sum((self.waist[i]-both[j])**2,axis=1)
        i,j=np.unravel_index(ids[1],self.opp.shape);b=self.opp[i,j]-np.sum((Y[i]-Z[j])**2,axis=1)
        i,j=np.unravel_index(ids[2],self.rim.shape);c=self.rim[i,j]-np.sum((Y[i]-Y[j])**2,axis=1)
        i,j=ids[3].T;e=np.sum((X[i]-self.target[j])**2,axis=1)-self.floor
        return np.r_[a,b,c,e,X[ids[4],2]-.301]


def solve(a,c):
    start=time.perf_counter();ctx.prec=160
    doc=json.loads((a.input/'waist_partial'/'summary.json').read_bytes())
    previous=json.loads((a.input/'saved_cap'/'summary.json').read_bytes())['poses']
    old={x['template']:x['fits'] for x in previous}
    with np.load(a.input/'graph_return'/c['graph_return']['vertices']['name']) as ar:L,H,marks=[ar[k] for k in ('lo','hi','marks')]
    with np.load(a.input/'graph_return'/c['graph_return']['paths']['name']) as ar:U=ar['upper']/int(ar['scale'])
    paths,op,*_=prior.source_bounds(L,H,marks,U)
    result=dict(status='fitting forward path ceilings and the new reverse clearance jointly',fits=[])
    def save():
        result['seconds']=time.perf_counter()-start
        (a.out/'summary.json').write_text(json.dumps(result,allow_nan=False)+'\n')
    with np.load(a.input/'waist_partial'/'new-waist-certified-fields.npz') as pool:
        for row in doc['retained']:
            f=Q(row['phase']);j=row['template']
            if row['marked_lower']<=.88883949:continue
            v=pool[f'lo_{j}_{f.numerator}_{f.denominator}'];w=pool[f'hi_{j}_{f.numerator}_{f.denominator}']
            target=(v+w)/2;waist=np.r_[target[::4],target[::4]*prior.SIG]
            seed=old.get(j,old[0])
            for mode,n in enumerate((0,1)):
                q=np.array(seed[n]['q']);q[2]=min(1.70,q[2]+(.076 if mode==0 else .14))
                work=Windows(waist,target,paths,op,False,.008)
                held=Windows(waist,target,paths,op,True,.008)
                ans=prior.optimize(work,held,q)
                ans['initial_seed']=q.tolist();ans['work_and_held_minimum']=min(ans['work']+ans['held'])
                result['fits'].append(dict(template=j,phase=str(f),waist_mark=row['marked_lower'],fit=ans));save()
    result['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for v in ('input','config','out'):p.add_argument('--'+v,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);solve(a,json.loads(a.config.read_bytes()))
