"""Fit the full first forms of several complete physical disks to one actual initial disk.

The positive material maps fix the entire boundary. World radial graph changes
are smooth and supported away from the boundary. All reported prices are
discrete diagnostics, including the independently sampled rolling quotients.
"""
import json
import os
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix, diags, vstack
from scipy.sparse.linalg import lsmr
from scipy.spatial import cKDTree

from r940_balance_the_harmonic_disk_clocks_and_area_measures_of_three_short_physical_receivers import (
    material, transition, radial, boundary, mesh,
)
from r940_choose_the_true_initial_return_and_its_whole_spindle_continuation_against_massless_and_screened_disk_forms import Candidate
from r940_recover_the_whole_physical_spindle_movie_from_both_convex_projections_and_screen_its_disk_metrics import (
    make, global_axis, norm, unit, dot,
)

INITIAL=[.588261,-.091663,.290128,.382692,-.209253,.247268,.072215,.048412]
material.twist=transition
radial.radius=boundary


def cross(x,y):
    return x[:,0]*y[:,1]-x[:,1]*y[:,0]


def area2(p,t):
    return cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]])


def chart(p,obj):
    theta=np.arctan2(p[:,1],p[:,0])
    s,v,_=radial.coords(norm(p),theta)
    return unit(global_axis(obj,s,v))


def smoothstep(x):
    x=np.clip(x,0,1)
    return x**3*(10+x*(-15+6*x))


class WorldDisk:
    def __init__(self,a,centers,width):
        self.a=a
        self.obj=make(a) if a<=.830000001 else Candidate(a,INITIAL)
        self.centers=centers
        self.width=width

    def basis(self,p):
        radius=norm(p)
        cutoff=smoothstep((.985-radius)/.23)
        dr=p[:,None,:]-self.centers[None,:,:]
        bell=np.exp(-np.sum(dr*dr,axis=2)/(2*self.width**2))
        return bell*cutoff[:,None]

    def data(self,p,c,jet=False):
        ray=chart(p,self.obj)
        base,normal,_=self.obj.surface(ray)
        B=self.basis(p)
        scale=np.exp(B@c)
        X=base*scale[:,None]
        if not jet:
            return X,B
        cols=[]
        eps=1.e-6
        for j in range(2):
            h=np.zeros((1,2));h[0,j]=eps
            dr=(chart(p+h,self.obj)-chart(p-h,self.obj))/(2*eps)
            dh=((self.basis(p+h)-self.basis(p-h))@c)/(2*eps)
            db=norm(base)[:,None]*(dr-ray*(dot(normal,dr)/dot(ray,normal))[:,None])
            cols.append(scale[:,None]*db+X*dh[:,None])
        J=np.stack(cols,axis=2)
        return X,B,J


def spectrum(g0,g):
    h=np.linalg.cholesky(g0)
    inv=np.linalg.inv(h)
    eig=np.linalg.eigvalsh(inv@g@inv.transpose(0,2,1))
    k=np.maximum(eig[:,1],1/np.maximum(1.e-30,eig[:,0]))
    return (k-1)/(k+1)


def rolling(X,N):
    k=min(38,len(X))
    _,n=cKDTree(X).query(X,k=k)
    d=X[n[:,1:]]-X[:,None,:]
    den=np.sum(d*d,axis=2)
    q=2*.201*np.abs(np.sum(N[:,None,:]*d,axis=2))/np.maximum(den,1.e-12)
    return float(np.max(q))


class Fit:
    def __init__(self,rings,count,shapes):
        r,_,self.p,self.faces=mesh(rings,4*rings)
        self.free=np.flatnonzero(r<.97)
        self.ids=np.full(len(r),-1,dtype=int)
        self.ids[self.free]=np.arange(len(self.free))
        self.base_area=area2(self.p,self.faces)
        edges=np.vstack([self.faces[:,[0,1]],self.faces[:,[1,2]],self.faces[:,[2,0]]])
        self.i,self.j=np.unique(np.sort(edges,axis=1),axis=0).T
        centers=np.array([(x,y) for x in np.arange(-.8,.801,.2)
                          for y in np.arange(-.8,.801,.2) if x*x+y*y<.78**2])
        self.ns=len(centers) if shapes else 0
        self.disks=[WorldDisk(a,centers[:self.ns],.235) for a in np.linspace(1.,.66,count)]
        self.nreg=2*len(self.free)
        self.starts=[0]+[self.ns+(j-1)*(self.nreg+self.ns) for j in range(1,count)]
        self.nvar=count*self.ns+(count-1)*self.nreg
        self.nedge=len(self.i)
        self.count=count
        self.nrows=(count-1)*self.nedge
        self.area_ratio=.12
        self.xy=[self.p.copy() for _ in self.disks]
        self.cs=[np.zeros(self.ns) for _ in self.disks]

    def weight(self):
        # Equal material-area weighting prevents the polar spokes at the
        # center from being counted as full outer edges.
        measure=np.zeros(len(self.p))
        np.add.at(measure,self.faces.ravel(),np.repeat(self.base_area/6,3))
        return np.sqrt((measure[self.i]+measure[self.j])*len(self.p)/(2*np.pi))

    def setup(self,calc):
        parts=[]
        for d,p,c in zip(self.disks,self.xy,self.cs):
            data=d.data(p,c,jet=calc)
            X,B=data[:2]
            delta=X[self.j]-X[self.i]
            D=np.sum(delta*delta,axis=1)
            if calc:
                IJ=data[2]
                left=-2*np.einsum('ni,nij->nj',delta,IJ[self.i])/D[:,None]
                right=2*np.einsum('ni,nij->nj',delta,IJ[self.j])/D[:,None]
                Q=2*(dot(delta,X[self.j])[:,None]*B[self.j]
                     -dot(delta,X[self.i])[:,None]*B[self.i])/D[:,None]
            else:left=right=Q=None
            parts.append((np.log(D),left,right,Q))
        weight=self.weight()
        raw=np.concatenate([weight*(part[0]-parts[0][0]) for part in parts[1:]])
        if not calc:return raw
        rows=[];cols=[];vals=[]
        for j,part in enumerate(parts[1:],1):
            rid=(j-1)*self.nedge+np.arange(self.nedge)
            for v,der in ((self.i,part[1]),(self.j,part[2])):
                take=self.ids[v]>=0
                for axis in range(2):
                    rows.append(rid[take])
                    cols.append(self.starts[j]+2*self.ids[v[take]]+axis)
                    vals.append(weight[take]*der[take,axis])
            if self.ns:
                for offset,block in [(0,-parts[0][3]),(self.starts[j]+self.nreg,part[3])]:
                    rows.append(np.repeat(rid,self.ns))
                    cols.append(np.tile(offset+np.arange(self.ns),self.nedge))
                    vals.append((weight[:,None]*block).ravel())
        A=coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),
                     shape=(self.nrows,self.nvar)).tocsr()
        return raw,A

    def step(self,iteration,shape_price):
        raw,A=self.setup(True)
        # Iteratively reweight large strains after the first average fits.
        power=min(2.,max(0.,(iteration-3)/3))
        row=(.12+abs(raw))**(power/2)
        A=diags(row)@A
        damp=np.full(self.nvar,.22)
        shape=np.zeros(self.nvar)
        if self.ns:
            for j,c in enumerate(self.cs):
                start=self.starts[j]+(self.nreg if j else 0)
                damp[start:start+self.ns]=shape_price
                shape[start:start+self.ns]=c
        rhs=np.r_[-row*raw,-damp*shape]
        S=vstack((A,diags(damp)),format='csr')
        scale=np.sqrt(np.asarray(S.power(2).sum(0)).ravel())
        step=lsmr(S@diags(1/scale),rhs,atol=4.e-7,btol=4.e-7,maxiter=260)[0]/scale
        oldxy,oldc=self.xy,self.cs
        oldval=np.sum((row*raw)**2)+np.sum((damp*shape)**2)
        for gain in (1,.6,.36,.2,.10,.05,.025,.0125):
            self.xy=[p.copy() for p in oldxy]
            self.cs=[c.copy() for c in oldc]
            for j in range(self.count):
                pos=self.starts[j]
                if j:
                    change=step[pos:pos+self.nreg].reshape(-1,2)
                    self.xy[j][self.free]+=gain*change
                    pos+=self.nreg
                self.cs[j]+=gain*step[pos:pos+self.ns]
            fraction=min((area2(p,self.faces)/self.base_area).min() for p in self.xy)
            if fraction<self.area_ratio:continue
            val=np.sum((row*self.setup(False))**2)+shape_price**2*sum(c@c for c in self.cs)
            if val<oldval:return float(gain),float(fraction)
        self.xy,self.cs=oldxy,oldc
        return 0.,float(min((area2(p,self.faces)/self.base_area).min() for p in self.xy))

    def check(self):
        T=self.faces
        inv=np.linalg.inv(np.stack((self.p[T[:,1]]-self.p[T[:,0]],
                                    self.p[T[:,2]]-self.p[T[:,0]]),axis=2))
        bary=np.array([[.20,.31,.49],[.57,.27,.16]])
        records=[]
        base=None
        for disk,p,c in zip(self.disks,self.xy,self.cs):
            D=np.stack((p[T[:,1]]-p[T[:,0]],p[T[:,2]]-p[T[:,0]]),axis=2)@inv
            gs=[];xyz=[];ns=[]
            for b in bary:
                site=np.einsum('k,ikj->ij',b,p[T])
                X,_,der=disk.data(site,c,jet=True)
                J=der@D
                g=J.transpose(0,2,1)@J
                gs.append(g);xyz.append(X)
                normal=unit(np.cross(J[:,:,0],J[:,:,1]))
                ns.append(normal*np.where(dot(normal,X)>0,1.,-1.)[:,None])
            g=np.concatenate(gs)
            if base is None:base=g
            error=spectrum(base,g)
            records.append(dict(a=float(disk.a),maximum=float(max(error)),p95=float(np.percentile(error,95)),
                rms=float(np.sqrt(np.average(error*error,weights=np.tile(self.base_area,len(bary))))),
                rolling=rolling(np.concatenate(xyz),np.concatenate(ns)),radial_log_amplitude=float(abs(disk.basis(self.p)@c).max())))
        return records


def main():
    rings=int(os.environ.get('RINGS','10'))
    count=int(os.environ.get('POSES','5'))
    price=float(os.environ.get('SHAPE_PRICE','1.8'))
    fit=Fit(rings,count,price<1000)
    before=fit.check()
    steps=[]
    for iteration in range(12):
        gain,minimum=fit.step(iteration,price)
        steps.append([gain,minimum])
        print('REGISTERED_WHOLE_STEP',iteration,gain,minimum,flush=True)
        if gain==0 and iteration>=5:break
    after=fit.check()
    result=dict(rings=rings,poses=count,shape_price=price,original=before,steps=steps,registered=after)
    print('INDEPENDENT_WHOLE_SPINDLE_TENSORS',json.dumps(result),flush=True)
    Path('complete-spindle-registered-tensors.json').write_text(json.dumps(result,indent=2))
    np.savez_compressed('complete-spindle-registered-fields.npz',positions=np.array(fit.xy),coefficients=np.array(fit.cs))


if __name__=='__main__':main()
