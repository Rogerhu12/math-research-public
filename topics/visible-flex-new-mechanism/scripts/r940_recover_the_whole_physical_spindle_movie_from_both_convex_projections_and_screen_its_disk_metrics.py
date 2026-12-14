"""Actual polar positions and disk forms on the complete rebuilt spindle motion.

Every upper core projection minimizes in one absolute height over its clipped
circular slice. The two radial offset fronts and their mutual contact curve
supply the concave fillet. These are floating point diagnostics, separate
from the complete rolling and hard-position certificates.
"""
import json
import os
from pathlib import Path

import numpy as np
from contourpy import contour_generator
from scipy.spatial import cKDTree
from scipy.sparse.linalg import splu
from scipy.linalg import eigh, svdvals
from scipy.special import ellipeinc

from r940_move_the_two_convex_receiver_cores_and_rebuild_their_complete_rolling_fillets import (
    RectangularCore, TwoBodySurface, Quadrature, pair, global_axis, local, stiffness, unit, norm, dot,
)
from r940_verify_the_complete_moving_fillet_and_full_spindle_disk_for_two_deforming_rectangular_cores import (
    LOW, HIGH,
)
from r940_join_the_rebuilt_spindle_returns_to_a_nonconvex_initial_unit_diameter_guard import INITIAL


class ClippedCore:
    def __init__(self,a,inner_radius=.60,cuts=None):
        self.a = a
        self.inner_radius = inner_radius
        t = (a-.83)/.17
        if cuts is None:
            cuts = (-.26+.1952*t, .29*t, .57-.225*t)
        self.q, self.b, top = cuts
        v = np.linspace(0.,1.03,4591)
        G = a*np.sin(v)
        H = np.sqrt(1-G*G)
        z = ellipeinc(v,a*a)
        d = a*np.cos(v[-1])/H[-1]
        tip = z[-1]-d*G[-1]
        beta = np.linspace(np.arcsin(G[-1]), np.pi/2,3193)[1:]
        self.height = np.r_[z-inner_radius*G, tip+(d-inner_radius)*np.sin(beta)]
        self.radius = np.r_[a*np.cos(v)-inner_radius*H, (d-inner_radius)*np.cos(beta)]
        self.top = min(top,self.height[-1])
        if self.q+self.b*self.top > np.interp(self.top,self.height,self.radius):
            lo,hi=0.,self.top
            for _ in range(40):
                m=(lo+hi)/2
                if self.q+self.b*m <= np.interp(m,self.height,self.radius):
                    lo=m
                else:
                    hi=m
            self.top=lo
        assert np.all(np.diff(self.height)>0)

    def slice(self,X,xy,z):
        radius = np.interp(z,self.height,self.radius)
        wall = self.q+self.b*z
        scale = np.minimum(1.,radius/np.maximum(xy,1.e-24))
        px = scale*X[:,0]
        py = scale*X[:,1]
        clipped = px<wall
        y_edge = np.sqrt(np.maximum(0.,(radius-wall)*(radius+wall)))
        return np.where(clipped,wall,px),np.where(clipped,np.minimum(X[:,1],y_edge),py)

    def residual(self,X):
        # The caller uses y,z >= 0. The squared distance to a convex horizontal
        # slice after minimizing in x,y is convex in z.
        xy = np.hypot(X[:,0],X[:,1])
        def value(z):
            px,py = self.slice(X,xy,z)
            return (X[:,0]-px)**2+(X[:,1]-py)**2+(X[:,2]-z)**2
        low = np.zeros(len(X))
        high = low+self.top
        ratio = (np.sqrt(5.)-1)/2
        left = high-ratio*(high-low)
        right = low+ratio*(high-low)
        for _ in range(28):
            take = value(left) <= value(right)
            high = np.where(take,right,high)
            low = np.where(take,low,left)
            left = high-ratio*(high-low)
            right = low+ratio*(high-low)
        # The endpoint may carry a complete face and should be compared directly.
        z = (low+high)/2
        best = value(z)
        for trial in (np.minimum(X[:,2],self.top),np.zeros(len(X)),np.full(len(X),self.top)):
            cost=value(trial)
            z=np.where(cost<best,trial,z)
            best=np.minimum(best,cost)
        px,py=self.slice(X,xy,z)
        return X-np.column_stack((px,py,z))


def offset_radius(u,core,offset):
    radii=np.full(len(u),3.)
    for _ in range(11):
        X=radii[:,None]*u
        residual=core.residual(X)
        lengths=norm(residual)
        normal=residual/np.maximum(lengths,1.e-18)[:,None]
        rate=dot(normal,u)
        if rate.min()<=0:
            raise ValueError(('radial rate',rate.min()))
        change=(lengths-offset)/rate
        if np.max(abs(change)) < 7.e-8:
            return X,normal
        radii-=change
    if np.max(abs(change))>8.e-5:
        raise ValueError(('uncertain offset radius',max(abs(change))))
    X=radii[:,None]*u
    return X,unit(core.residual(X))


class UpperSurface(TwoBodySurface):
    def make_first_core(self):
        return ClippedCore(self.a)

    def make_fillet(self):
        self.first=self.make_first_core()
        self.first_length=self.first.inner_radius+.202
        density=int(os.environ.get('CONTOUR','120'))
        lat=np.linspace(0.,np.pi/2,density+1)
        phi=np.linspace(0.,np.pi,2*density+1)
        v,s=np.meshgrid(lat,phi,indexing='ij')
        directions=np.stack((np.cos(v)*np.cos(s),np.cos(v)*np.sin(s),np.sin(v)),axis=-1)
        Y,_=offset_radius(directions.reshape(-1,3),self.core,.427)
        E=(norm(self.first.residual(Y))-self.first_length).reshape(v.shape)
        pieces=contour_generator(x=phi,y=lat,z=E).lines(0)
        pieces=[p[:-1]+f*(p[1:]-p[:-1]) for p in pieces if len(p)>1
                for f in np.arange(5)/5.]
        if not pieces:raise ValueError('missing double contact')
        s,v=np.concatenate(pieces).T
        directions=np.column_stack((np.cos(v)*np.cos(s),np.cos(v)*np.sin(s),np.sin(v)))
        Y,_=offset_radius(directions,self.core,.427)
        for k in range(7):
            first=self.first.residual(Y);second=self.core.residual(Y)
            one,two=norm(first),norm(second)
            e1,e2=one-self.first_length,two-.427
            n1,n2=first/one[:,None],second/two[:,None]
            mix=dot(n1,n2)
            den=1-mix*mix
            if den.min()<1.e-8:raise ValueError(('nearly tangent seam',den.min()))
            Y-=((e1-mix*e2)/den)[:,None]*n1+((e2-mix*e1)/den)[:,None]*n2
            Y[:,1:]=abs(Y[:,1:])
        first=self.first.residual(Y);second=self.core.residual(Y)
        self.screen=float(max(np.max(abs(norm(first)-self.first_length)),np.max(abs(norm(second)-.427))))
        if self.screen>2.e-5:raise ValueError(('contact residual',self.screen))
        t=np.linspace(0.,1.,137)[None,:,None]
        self.fn=unit((1-t)*unit(first)[:,None,:]+t*unit(second)[:,None,:]).reshape(-1,3)
        self.fx=(Y[:,None,:]-.202*self.fn.reshape(len(Y),-1,3)).reshape(-1,3)
        self.ftree=cKDTree(unit(self.fx))

    def surface(self,direction):
        signs=np.ones_like(direction)
        signs[:,1:]=np.where(direction[:,1:]>=0,1.,-1.)
        u=direction*signs
        X,N=offset_radius(u,self.first,self.first.inner_radius)
        kept=norm(self.core.residual(X+.202*N))>=.427-1.e-8
        indices=np.flatnonzero(~kept)
        if len(indices):
            Y,V=offset_radius(u[indices],self.core,.225)
            exposed=norm(self.first.residual(Y+.202*V))>=self.first_length-1.e-8
            take=indices[exposed]
            X[take]=Y[exposed];N[take]=V[exposed]
            kept[take]=True
        indices=np.flatnonzero(~kept)
        if len(indices):
            distances,neighbors=self.ftree.query(u[indices],k=12)
            weight=1/(distances**4+1.e-25)
            weight/=weight.sum(1)[:,None]
            normal=self.fn[neighbors]
            denom=(u[indices,None,:]*normal).sum(2)
            radial=((dot(normal,self.fx[neighbors])/denom)*weight).sum(1)
            X[indices]=radial[:,None]*u[indices]
            N[indices]=unit((normal*weight[:,:,None]).sum(1))
        if min(dot(N,u))<=0:raise ValueError('nonpositive recovered radial normal')
        return X*signs,N*signs,len(indices)


def make(a):
    if a<=.8300000001:
        t=(a-.66)/.17
        p=LOW+t*(HIGH[1]-LOW)
        return TwoBodySurface(a,RectangularCore(*p))
    t=(a-.83)/.17
    p=HIGH[1]+t*(INITIAL-HIGH[1])
    return UpperSurface(a,RectangularCore(*p))


def screened_forms(quad,obj):
    X,N,fil=obj.surface(unit(global_axis(obj,quad.s,quad.v)))
    _,inv,areas=local(X,quad.faces)
    L=stiffness(inv,areas,quad.faces,len(X))
    from scipy.sparse import coo_matrix
    fi,bd=quad.free,quad.bdy
    labels=np.column_stack((np.ones(len(bd)),quad.labels))
    M=coo_matrix((np.repeat(areas/3,3),(quad.faces.ravel(),quad.faces.ravel())),
                 shape=L.shape).tocsr()
    out=[]
    for mu in (0.,1.,4.):
        K=L+mu*M
        U=np.empty((len(X),labels.shape[1]))
        U[bd]=labels
        U[fi]=splu(K[fi][:,fi].tocsc()).solve(-K[fi][:,bd]@labels)
        E=labels.T@(K@U)[bd];E=.5*(E+E.T)
        out.append(E if mu else E[1:,1:])
    return out,int(fil),float(areas.sum()),float(obj.screen)


def main():
    rings=int(os.environ.get('RINGS','27'))
    curves=[]
    allforms=[]
    for a in np.linspace(1.,.66,9):
        obj=make(a);quad=Quadrature(a,rings)
        forms,fil,area,err=screened_forms(quad,obj)
        allforms.append(forms)
        prices=[]
        for base,new in zip(allforms[0],forms):
            eig=eigh(new,base,eigvals_only=True)
            K=max(eig[-1],1/eig[0])
            prices.append(float((K-1)/(K+1)))
        curves.append(dict(a=float(a),prices=prices,area=area,fillet=fil,seam_error=err))
        print('ACTUAL_COMPLETE_REBUILT_DISK',json.dumps(curves[-1]),flush=True)
    Path('whole-rebuilt-metrics.json').write_text(json.dumps(curves,indent=2))
    np.savez_compressed('whole-rebuilt-metrics.npz',**{
        'pose'+str(i)+'_mu'+str(j):v for i,row in enumerate(allforms) for j,v in enumerate(row)})


if __name__=='__main__':
    main()
