"""Physical XYZ correction of the restored a925 family, guarding the two elliptic bands."""
import argparse
import hashlib
import importlib
import json
from pathlib import Path
import resource

import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cho_solve_banded
from scipy.optimize import minimize
from scipy.sparse import csr_matrix, vstack

D=importlib.import_module('3f95_strong_waist_r410_modal_gauss_newton')
A=D.A
curved=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-axial')
from copy import copy
def emit(st,**kw):print(json.dumps(dict(stage=st,**kw),allow_nan=False),flush=True)


class Bands:
    def __init__(self,F,s,phy,ix,nr,nt):
        self.blocks=[]
        for j in (5,0):
            v=np.linspace(.023,.027,nr)
            x=v if j==5 else 1-v
            u=np.pi/3*np.arange(nt+1)/nt
            q=A.qpos(s,j,x)
            data=F._data(j,x);v1=np.hypot(data[4],data[5]);v2=(data[4]*data[8]+data[5]*data[9])/v1
            rb=[s.bs(q)[:,ix],s.bs(q,1)[:,ix]*(v1/s.L)[:,None],
                s.bs(q,2)[:,ix]*(v1/s.L)[:,None]**2+s.bs(q,1)[:,ix]*(v2/s.L)[:,None]]
            h=[phy.angular(u,k) for k in range(3)]
            base=F._jets(j,x,u,0.,F.field,False)
            self.blocks.append((rb,h,base))
    def data(self,c,need_rays=False):
        rays=[];worst=[]
        for rb,h,base in self.blocks:
            Y=np.stack([base[...,k,:]+np.einsum('rk,ukd->rud',rb[a]@c,h[b],optimize=True)
                        for k,(a,b) in enumerate(A.W.JET)],axis=-2)
            _,V,U,VV,VU,UU=np.moveaxis(Y,-2,0)
            n=np.cross(V,U);area=np.linalg.norm(n,axis=-1);e=A.dd(V,V);g=A.dd(U,U)
            l=A.dd(n,VV)/(area*e);m=A.dd(n,VU)/(area*np.sqrt(e*g));z=A.dd(n,UU)/(area*g)
            low=(l+z)/2-np.hypot((l-z)/2,m)
            worst.append(float(low.min()))
            if not need_rays:continue
            for ii in range(len(rb[0])):
                kk=np.flatnonzero(low[ii]<.060)
                if not len(kk):continue
                theta=np.arctan2(2*m[ii,kk],l[ii,kk]-z[ii,kk])/2+np.pi/2
                p,q=np.cos(theta)/np.sqrt(e[ii,kk]),np.sin(theta)/np.sqrt(g[ii,kk])
                nn=n[ii,kk];T=p[:,None]**2*VV[ii,kk]+(2*p*q)[:,None]*VU[ii,kk]+q[:,None]**2*UU[ii,kk]
                VVweight=np.cross(U[ii,kk],T);UUweight=np.cross(T,V[ii,kk])
                def term(k,vec):return np.einsum('ukd,ud->uk',h[k][kk],vec)
                r1=term(0,VVweight)+(2*p*q)[:,None]*term(1,nn)
                r0=term(1,UUweight)+q[:,None]**2*term(2,nn);r2=p[:,None]**2*term(0,nn)
                J=sum(rr[ii][None,:,None]*a[:,None,:] for rr,a in zip(rb,(r0,r1,r2)))
                rays.append((low[ii,kk],csr_matrix((J/area[ii,kk,None,None]).reshape(len(kk),-1))))
        if not need_rays:return worst
        return worst,np.concatenate([r[0] for r in rays]),vstack([r[1] for r in rays],format='csr')


def protect(dc,low,J,sc,fac,floor):
    dx=dc.ravel();b=floor-low
    need=b-J@dx
    if need.max()<=0:return dc,0
    active=set()
    for outer in range(5):
        active.update(np.argsort(-need)[:22].tolist())
        ii=np.array(sorted(active));L=J[ii].toarray()
        Q=sc[:,None]*cho_solve_banded((fac,True),sc[:,None]*L.T,check_finite=False)
        K=L@Q;unit=np.sqrt(np.maximum(np.diag(K),1e-20))
        Gn=(K+K.T)/2/unit[:,None]/unit[None,:]
        rhs=(b[ii]-L@dc.ravel())/unit
        def objective(lam):
            h=Gn@lam-rhs
            return float((.5*(h-rhs))@lam),h
        res=minimize(objective,np.zeros(len(ii)),jac=True,method='L-BFGS-B',
                     bounds=[(0,None)]*len(ii),options={'ftol':1e-20,'gtol':1e-12,'maxiter':900})
        dx=dc.ravel()+Q@(res.x/unit)
        need=b-J@dx
        if need.max()<1e-5:break
    return dx.reshape(dc.shape),len(active)



def curvature_constraints(grids,c,limit=2.690):
    blocks=[]
    for grid in grids:
        h=grid.harm
        for _,_,rb,base,_,_ in grid.records:
            if not any(np.any(r) for r in rb):continue
            Y=np.stack([base[...,k,:]+np.einsum('rk,ukd->rud',rb[a]@c,h[b],optimize=True)
                        for k,(a,b) in enumerate(A.W.JET)],axis=-2)
            _,V,U,VV,VU,UU=np.moveaxis(Y,-2,0)
            n=-np.cross(V,U);area=np.linalg.norm(n,axis=-1);norm=n/area[...,None]
            speed=np.linalg.norm(V,axis=-1);aa,bb,dd=1/speed,-A.dd(V,U)/(speed*area),speed/area
            a,b,d=[A.dd(norm,z) for z in (VV,VU,UU)]
            k0=a*aa**2;k1=aa*(a*bb+b*dd);k2=a*bb**2+2*b*bb*dd+d*dd**2
            theta=.5*np.arctan2(2*k1,k0-k2)
            for sig in (-1,1):
                val=sig*.5*(k0+k2)+np.hypot((k0-k2)/2,k1)
                mask=val>2.45
                if not np.any(mask):continue
                choices=np.argwhere(mask)
                # At most 50 actual high sites per chart block and sign.
                if len(choices)>50:
                    order=np.argsort(-val[mask]);choices=choices[order[:50]]
                ii,kk=choices.T;signed_k=sig*val[ii,kk]
                phi=theta[ii,kk]+(np.pi/2 if sig<0 else 0.)
                p=aa[ii,kk]*np.cos(phi)+bb[ii,kk]*np.sin(phi);q=dd[ii,kk]*np.sin(phi)
                nn=norm[ii,kk];T=p[:,None]**2*VV[ii,kk]+(2*p*q)[:,None]*VU[ii,kk]+q[:,None]**2*UU[ii,kk]
                tangent=p[:,None]*V[ii,kk]+q[:,None]*U[ii,kk]
                residual=(T-signed_k[:,None]*nn)/area[ii,kk,None]
                v=-np.cross(U[ii,kk],residual)-(2*signed_k*p)[:,None]*tangent
                u=-np.cross(residual,V[ii,kk])-(2*signed_k*q)[:,None]*tangent
                def angular(order,z):return np.einsum('ukd,ud->uk',h[order][kk],z)
                r1=angular(0,v)+(2*p*q)[:,None]*angular(1,nn)
                r0=angular(1,u)+q[:,None]**2*angular(2,nn);r2=p[:,None]**2*angular(0,nn)
                J=sum(r[ii,:,None]*t[:,None,:] for r,t in zip(rb,(r0,r1,r2),strict=True))
                blocks.append((limit-val[ii,kk],csr_matrix(-sig*J.reshape(len(ii),-1))))
    if not blocks:return np.empty(0),csr_matrix((0,c.size))
    return np.concatenate([b[0] for b in blocks]),vstack([b[1] for b in blocks],format='csr')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('native','parent','reference','out'):p.add_argument(key,type=Path)
    p.add_argument('--steps',type=int,default=5);p.add_argument('--spans',type=int,default=128)
    p.add_argument('--degree',type=int,default=13);p.add_argument('--floor',type=float,default=.0007)
    p.add_argument('--damping',type=float,default=3e-7);p.add_argument('--curvature',type=float,default=2.694)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    F=curved.CurvedFamily(a.native,a.reference,a.parent)
    if F.metric_id!='53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d':raise ValueError('requires original 53d')
    sf=F.real.s;pf=A.N.Physical(sf);base=A.unpack(pf,np.load(a.parent)['c'])
    true_space=A.N.Eq.space(A.N.A,F.m,a.spans,np.arange(1,a.degree+1),3)
    phy=A.N.Physical(true_space)
    s=copy(true_space);d=F.real.base.cap-1.02
    s.m=copy(s.m);s.m.ri+=d;s.core-=d;s.L-=2*d
    knots=s.bs.t;ix=(knots[9:9+s.nr]<=.16)|(knots[3:3+s.nr]>=.84)
    c=np.zeros((int(ix.sum()),phy.n))
    b=BSpline(knots,np.eye(len(knots)-6)[:,3:-3],5)
    for q in np.unique(sf.bs.t):
        if q not in b.t:b=b.insert_knot(q)
    if not np.array_equal(b.t,sf.bs.t):raise ValueError('non-nested radial knots')
    P=b.c[3:-3,ix]
    def save(path,y):
        z=base.copy();z[:,:phy.n]+=P@y
        tmp=path.with_suffix('.tmp.npz')
        with np.load(a.parent,allow_pickle=False) as orig:packet={k:orig[k] for k in orig.files}
        packet['c']=pf.pack(z);np.savez(tmp,**packet)
        tmp.replace(path)
    def mk(nr,nu,off):
        g=curved.RF.P.Grid(F.real.base,true_space,phy,nr,nu,off)
        g.records=[(j,t,[r[:,ix] for r in rb],F._jets(j,t,g.u,0.,F.field,False),e,z)
                   for j,t,rb,old,e,z in g.records]
        return g
    grids=[mk(*k) for k in [(256,103,0.),(256,106,.5),(268,109,.217),(521,129,.7291),(601,143,.3511),(757,157,.417)]]
    guard=Bands(F,s,phy,ix,19,193);ind=Bands(F,s,phy,ix,35,263)
    save(a.out/'field.npz',c)
    emit('branch-fit-start',parent=F.field_id,metric=F.metric_id,controls=c.size,
         bands=ind.data(c),rows=[g.score(c)[0] for g in grids])
    for it in range(a.steps):
        peaks=[g.score(c)[0]['peak'] for g in grids];before=max(peaks)
        signs,low,J=guard.data(c,True)
        gap,krows=curvature_constraints(grids,c,a.curvature)
        low=np.r_[low,a.floor+gap];J=vstack((J,krows),format='csr');del krows
        winner=None
        # Retain all six physical grids. Only three enter this weighted normal factor.
        for power in (2.,9.):
            op=D.System([grids[0],grids[2],grids[4]],c,power,a.damping)
            dc,info,sc,fac=op.solve_banded(return_factor=True)
            for corrected in (True,False):
                d,na=protect(dc,low,J,sc,fac,a.floor) if corrected else (dc,0)
                for scale in (1.,.7,.4,.20,.10,.05,.02,.008,.003,.001):
                    y=c+scale*d
                    bb=ind.data(y)
                    if min(bb)<a.floor:continue
                    obs=[]
                    for g in grids:
                        r=g.score(y)[0]
                        if r['peak']>=before or r['K']>=2.700 or r['support']<=.370 or r['offset']>=1.8 or r['D']>=3.70 or r['rho']<=.4:break
                        obs.append(r)
                    if len(obs)!=len(grids):continue
                    peak=max(r['peak'] for r in obs)
                    if winner is None or peak<winner[0]:
                        winner=peak,y,obs,bb,scale,na,power,corrected,info
                    break
            del op
        if winner is None:emit('branch-fit-stop',step=it+1,peaks=peaks,guard=signs);break
        peak,c,obs,bb,scale,na,power,corr,info=winner
        path=a.out/f'step-{it+1}.npz';save(path,c);save(a.out/'field.npz',c)
        material=float(curved.MAT.Triangle(a.native).lower(np.load(path)['c'],sf))
        if material<=.1852:raise ValueError('material')
        emit('branch-fit-accepted',step=it+1,peak=peak,rows=obs,bands=bb,material=material,scale=scale,
             dual_rows=na,curvature_rays=len(gap),power=power,projected=corr,normal=info,
             peak_RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
             field=hashlib.sha256(np.load(path)['c'].tobytes()).hexdigest(),
             archive=hashlib.sha256(path.read_bytes()).hexdigest())

if __name__=='__main__':main()
