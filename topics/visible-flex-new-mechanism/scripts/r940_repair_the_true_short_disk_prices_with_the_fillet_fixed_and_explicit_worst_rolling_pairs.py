"""Refine the whole short disk repair away from the old rolling fillet."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import minimize
from r940_change_both_short_return_surfaces_to_pay_the_certified_boundary_signal_with_curvature_and_area_prices import (
    Short, V, S, spindle, directions, Surface as OriginalSurface, Fit as OriginalFit,
    held_boundary_response
)


def actuator(a):
    t=np.linspace(-V,V,1101)
    side=S(t)
    s=np.linspace(-S(V),S(V),1101)
    values=[spindle(a,k*side,t)[0] for k in [-1,1]]
    values +=[spindle(a,s,k*V+0*s)[0] for k in [-1,1]]
    rim=np.vstack(values);rim/=np.linalg.norm(rim,axis=1)[:,None]
    tree=cKDTree(rim)
    sigma=.9294921875 if a==.83 else .9091796875
    physical=Short(a,sigma).receiver
    direction=physical.x/np.linalg.norm(physical.x,axis=1)[:,None]
    critical=cKDTree(direction)
    center=[];width=[]
    for n,nominal_width in [(530,.72),(1280,.44),(2200,.27)]:
        pts=directions(n)
        pts=pts[(pts[:,1]>0)&(pts[:,2]>0)]
        # The material latitude on the star projection of the prescribed patch.
        true=spindle(a,0*t,t)[0]
        zp=true[:,2]/np.linalg.norm(true,axis=1)
        v=np.interp(pts[:,2],zp,t)
        yes=(pts[:,2]<=zp[-1]) & (np.arctan2(pts[:,1],pts[:,0])<S(v)/a)
        pts=pts[~yes]
        dist,_=tree.query(pts)
        crease,_=critical.query(pts)
        w=np.minimum(np.minimum(nominal_width,.91*np.maximum(0.,dist-.012)),.83*np.maximum(0.,crease-.012))
        keep=w>max(.12,nominal_width*.38)
        center.extend(pts[keep]);width.extend(w[keep])
    return np.array(center),np.array(width)


class Surface(OriginalSurface):
    def __init__(self,*args):
        super().__init__(*args)
        sep=self.xx[self.q]-self.xx[self.p]
        self.allow=np.maximum(1.,2*.201*np.abs(np.sum(self.nn[self.p]*sep,axis=1))/np.sum(sep**2,axis=1)+.001)

    def rolling(self,coeff,penalty):
        h=self.base_h+np.einsum('nik,k->ni',self.fd,coeff)
        w=np.sqrt(1+(h*h).sum(1))
        N=(self.full-h)/w[:,None]
        X=self.xx*np.exp(self.fb@coeff)[:,None]
        i,j=self.p,self.q
        delta=X[j]-X[i]
        d2=np.sum(delta*delta,axis=1)
        normal=(N[i]*delta).sum(1)
        signed=2*.201*normal/d2
        bad=np.maximum(0.,np.abs(signed)-self.allow)
        # Smooth fourth-power tail cost penalizes the actual large deviations.
        ntop=min(180,len(bad))
        ix=np.argpartition(bad,-ntop)[-ntop:]
        weight=np.full(len(i),.15/len(i))
        weight[ix]+=.85/ntop
        cost=penalty*(weight@(bad**4+bad**2))
        price=penalty*weight*np.sign(signed)*(4*bad**3+2*bad)
        s=2*.201/d2
        source=(price*s)[:,None]*N[i]-(2*price*signed/d2)[:,None]*delta
        gx=np.zeros_like(X);gn=np.zeros_like(N)
        np.add.at(gx,j,source);np.add.at(gx,i,-source)
        np.add.at(gn,i,(price*s)[:,None]*delta)
        dh=-(gn-(gn*N).sum(1)[:,None]*N)/w[:,None]
        grad=self.fb.T@np.sum(gx*X,axis=1)+np.einsum('ni,nik->k',dh,self.fd,optimize=True)
        return cost,grad,np.quantile(abs(signed),[.95,.99,.999,1]).tolist()



class Fit(OriginalFit):
    def __init__(self,rule,degree,acts):
        self.g=[Surface(a,sigma,rule,degree,*ac) for (a,sigma),ac in
                zip([(.83,.9294921875),(.66,.9091796875)],acts)]


def main():
    rule=int(os.environ.get('RINGS','28'))
    acts=[actuator(a) for a in [.83,.66]]
    print('PHYSICAL_ACTUATORS',[len(a[0]) for a in acts],flush=True)
    train=Fit(rule,5,acts);hold=Fit(rule+15,7,acts)
    x=np.zeros(sum(len(a[0]) for a in acts))
    rows=[]
    for stage,(deg,rp,bp) in enumerate([([2],.0,.0),([2],.15,.000025),([2,4],1.5,.000035),([2,5],20.,.000045),([2,5],300.,.000045)]):
        if stage:
            if stage==1:
                rng=np.random.default_rng(76313)
                u=rng.normal(size=len(x));u/=np.linalg.norm(u)
                pt=.0005*rng.normal(size=len(x))
                eps=2.e-7
                fd=(train.evaluate(pt+eps*u,deg,4.,rp,bp)[0]-train.evaluate(pt-eps*u,deg,4.,rp,bp)[0])/(2*eps)
                grad=train.evaluate(pt,deg,4.,rp,bp)[1]@u
                print('TRUE_WORLD_SHAPE_GRADIENT',fd,grad,flush=True)
                assert abs(fd-grad)<3.e-5*(1+abs(fd))
            opt=minimize(lambda y:train.evaluate(y,deg,4.,rp,bp),x,jac=True,method='L-BFGS-B',
                         bounds=[(-.22,.22)]*len(x),options=dict(maxiter=90,maxls=20,ftol=2e-9))
            x=opt.x
        row=dict(stage=stage,train=train.evaluate(x,deg,4.,rp,bp,True),
                 independent=hold.evaluate(x,[2,4,7],4.,rp,bp,True),
                 held_boundary=held_boundary_response(acts,x,rule+23))
        rows.append(row);print('STRICT_SHORT_RETURN_REPAIR',json.dumps(row),flush=True)
        Path('strict-short-world.json').write_text(json.dumps(rows,indent=2))
        np.savez_compressed('strict-short-world.npz',coeff=x)

if __name__=='__main__':
    main()
