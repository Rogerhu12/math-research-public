"""Free radial metric on a mirror-closed torus with an exact eccentric flat cylinder."""
import argparse
import hashlib
import json

import numpy as np
from scipy.optimize import least_squares
from scipy.special import jv, roots_legendre
from numpy.polynomial import Polynomial, Legendre

P = 0.70
B = 0.23
L = 1.90
H = 0.11


def meridian(y):
    nodes, weights = roots_legendre(48)
    q = y[:, None] * (nodes + 1) / 2
    phi = np.pi * q**2 * (3 - 2 * q)
    phi1 = np.pi * y**2 * (3 - 2 * y)
    r = P + L * y / 2 * (np.sin(phi) @ weights)
    z = H + L * y / 2 * (np.cos(phi) @ weights)
    return r, z, L * np.sin(phi1), L * np.cos(phi1)


def inner(u):
    k = np.arange(-14, 15)
    a = P * jv(k, B) / (1 + 2 * k)
    phase = np.exp(2j * u[:, None] * k[None, :])
    v = phase @ a
    vu = phase @ (2j * k * a)
    vuu=phase@(-(2*k)**2*a)
    return np.stack((v.real-P, v.imag, 0*u), axis=-1), np.stack((vu.real, vu.imag, 0*u), axis=-1), np.stack((vuu.real,vuu.imag,0*u),-1)


class Model:
    def __init__(self, radial, angular, y, u):
        self.y, self.u = y, u
        self.target=None
        rr, zz, ry, zy = meridian(y)
        self.r = rr[:, None]
        delta, deltau, deltauu = inner(u)
        q = Polynomial([1, 0, 0, -10, 15, -6])
        self.x0 = q(y)[:,None,None] * delta[None,:,:] + np.stack((rr, 0*rr, zz),-1)[:,None,:]
        self.v0 = q.deriv()(y)[:,None,None] * delta[None,:,:] + np.stack((ry,0*ry,zy),-1)[:,None,:]
        self.w0 = q(y)[:,None,None] * deltau[None,:,:]
        self.w0[:,:,0] -= self.x0[:,:,1]
        self.w0[:,:,1] += self.x0[:,:,0]
        rot=lambda t: np.stack((-t[...,1],t[...,0],0*t[...,0]),axis=-1)
        phi=np.pi*y**2*(3-2*y)
        speed=np.pi*6*y*(1-y)
        self.vv0=q.deriv(2)(y)[:,None,None]*delta+np.stack((L*speed*np.cos(phi),0*y,-L*speed*np.sin(phi)),-1)[:,None,:]
        self.vw0=q.deriv()(y)[:,None,None]*(deltau+rot(delta))+np.stack((0*y,ry,0*y),-1)[:,None,:]
        self.ww0=q(y)[:,None,None]*(deltauu+2*rot(deltau)+rot(rot(delta)))+np.stack((-rr,0*y,0*y),-1)[:,None,:]
        vv,vw,ww=[],[],[]
        self.keys=[]
        v, w, x = [],[],[]
        base = Polynomial([0,1,-1])**3 * 64
        for j in range(radial):
            f = base * Legendre.basis(j,domain=[0,1]).convert(kind=Polynomial)
            for m in range(angular+1):
                for c in (0,1,2):
                    if m == 0 and c == 1:
                        continue
                    n=2*m
                    t = np.zeros((len(u),3))
                    tu=t.copy()
                    if c==1:
                        t[:,c]=np.sin(n*u)
                        tu[:,c]=n*np.cos(n*u)
                    else:
                        t[:,c]=np.cos(n*u)
                        tu[:,c]=-n*np.sin(n*u)
                    tuu=-n*n*t+2*rot(tu)+rot(rot(t))
                    tu[:,0]-=t[:,1]
                    tu[:,1]+=t[:,0]
                    x.append(f(y)[:,None,None]*t)
                    v.append(f.deriv()(y)[:,None,None]*t)
                    w.append(f(y)[:,None,None]*tu)
                    vv.append(f.deriv(2)(y)[:,None,None]*t)
                    vw.append(f.deriv()(y)[:,None,None]*tu)
                    ww.append(f(y)[:,None,None]*tuu)
                    self.keys.append((j,m,c))
        self.vv,self.vw,self.ww=[np.stack(a,axis=-1) for a in (vv,vw,ww)]
        self.x, self.v, self.w = [np.stack(a,axis=-1) for a in (x,v,w)]

    def fields(self,coef):
        return self.x0+self.x@coef,self.v0+self.v@coef,self.w0+self.w@coef

    def curvature(self,coef,jac=False,limit=2.85):
        # Each curvature contact is an eigenvalue of II q = lambda I q.
        _,v,w=self.fields(coef)
        dot=lambda a,b: np.sum(a*b,axis=-1)
        normal=np.cross(v,w)
        area=np.linalg.norm(normal,axis=-1)
        normal/=area[:,:,None]
        sec=[self.vv0+self.vv@coef,self.vw0+self.vw@coef,self.ww0+self.ww@coef]
        E,F,G=dot(v,v),dot(v,w),dot(w,w)
        A,B,C=[dot(q,normal) for q in sec]
        det=area**2
        # Inverse Cholesky gives an orthonormal frame in tangent coordinates.
        l00=1/np.sqrt(E)
        l10=-F/np.sqrt(E*det)
        l11=np.sqrt(E/det)
        S=np.empty(E.shape+(2,2))
        S[:,:,0,0]=l00*l00*A
        S[:,:,0,1]=S[:,:,1,0]=l00*(l10*A+l11*B)
        S[:,:,1,1]=l10*l10*A+2*l10*l11*B+l11*l11*C
        val,evec=np.linalg.eigh(S)
        if not jac:
            return (np.maximum(abs(val)-limit,0)/limit).ravel()
        dnormal=np.cross(self.v, w[:,:,:,None],axisa=2,axisb=2,axisc=2)+np.cross(v[:,:,:,None],self.w,axisa=2,axisb=2,axisc=2)
        dnormal-=normal[:,:,:,None]*np.sum(normal[:,:,:,None]*dnormal,axis=2,keepdims=True)
        dnormal/=area[:,:,None,None]
        dy,dg,dw=[np.sum(s[:,:,:,None]*dnormal+n*normal[:,:,:,None],axis=2) for s,n in zip(sec,(self.vv,self.vw,self.ww))]
        ey=(2*v[:,:,:,None]*self.v).sum(2)
        eg=(v[:,:,:,None]*self.w+w[:,:,:,None]*self.v).sum(2)
        ew=(2*w[:,:,:,None]*self.w).sum(2)
        grads=[]
        for i in range(2):
            lam=val[:,:,i,None]
            r=(l00*evec[:,:,0,i]+l10*evec[:,:,1,i])[:,:,None]
            t=(l11*evec[:,:,1,i])[:,:,None]
            g=r*r*(dy-lam*ey)+2*r*t*(dg-lam*eg)+t*t*(dw-lam*ew)
            grads.append(g*np.sign(lam)*(abs(lam)>limit)/limit)
        return np.stack(grads,axis=2).reshape(-1,len(self.keys))

    def residual(self,coef,jac=False,physical=False):
        pos,v,w=self.fields(coef)
        if jac:
            a=(2*v[:,:,:,None]*self.v).sum(2)/L**2
            b=(v[:,:,:,None]*self.w+w[:,:,:,None]*self.v).sum(2)/(L*self.r[:,:,None])
            c=(2*w[:,:,:,None]*self.w).sum(2)/self.r[:,:,None]**2
        else:
            a=(v*v).sum(2)/L**2
            b=(v*w).sum(2)/(L*self.r)
            c=(w*w).sum(2)/self.r**2
        if self.target is not None:
            em,gm=self.target
            if jac:
                a=a/em[:,:,None]
                b=b/np.sqrt(em*gm)[:,:,None]
                c=c/gm[:,:,None]
            else:
                a=a/em-1
                b=b/np.sqrt(em*gm)
                c=c/gm-1
                if physical:
                    lam=abs(a+c)/2+np.hypot((a-c)/2,b)
                    return float(lam.max()),float(np.sqrt(np.mean(lam**2))),float(em.min()),float(gm.min())
        elif jac:
            e=(v*v).sum(2)/L**2
            g=(w*w).sum(2)/self.r**2
            f=(v*w).sum(2)/(L*self.r)
            em=e.mean(1,keepdims=True)[:,:,None]
            gm=g.mean(1,keepdims=True)[:,:,None]
            de=a.mean(1,keepdims=True)
            dg=c.mean(1,keepdims=True)
            a=a/em-e[:,:,None]*de/em**2
            c=c/gm-g[:,:,None]*dg/gm**2
            b=(b-.5*f[:,:,None]*(de/em+dg/gm))/np.sqrt(em*gm)
        elif physical:
            em=a.mean(1,keepdims=True)
            gm=c.mean(1,keepdims=True)
            A=a/em-1
            C=c/gm-1
            off=b/np.sqrt(em*gm)
            lam=np.abs(A+C)/2+np.hypot((A-C)/2,off)
            return float(lam.max()),float(np.sqrt(np.mean(lam**2))),float(em.min()),float(gm.min())
        else:
            em=a.mean(1,keepdims=True)
            gm=c.mean(1,keepdims=True)
            a=a/em-1
            c=c/gm-1
            b=b/np.sqrt(em*gm)
        d=np.stack([a,np.sqrt(2)*b,c],axis=2)
        return d.reshape(-1,len(self.keys)) if jac else d.ravel()


def run(args):
    previous={}
    frozen=None
    if args.fixed_reference:
        read=np.load(args.fixed_reference)
        frozen=(read['keys'],read['coeff'])
        previous=dict(zip(map(tuple,frozen[0]),frozen[1]))
    def assign(model):
        if frozen is not None:
            j,m=frozen[0][:,:2].max(axis=0)
            ref=Model(j+1,m,model.y,np.arange(61)*np.pi/61)
            _,v,w=ref.fields(frozen[1])
            model.target=(((v*v).sum(2)/L**2).mean(1,keepdims=True),((w*w).sum(2)/ref.r**2).mean(1,keepdims=True))
    print('curve_radii',np.hypot(*inner(np.array([0,np.pi/2]))[0][:,:2].T+np.array([[P],[0]])).tolist(),flush=True)
    for m,j,ny,nu in args.level:
        model=Model(j,m,np.linspace(0,1,ny),np.arange(nu)*np.pi/nu)
        assign(model)
        x0=np.array([previous.get(k,0.) for k in model.keys])
        start=model.residual(x0,physical=True)
        bounds=np.array([(.07 if mm==0 else .16)/(1+jj/3) for jj,mm,cc in model.keys])
        def loss(x,jac=False):
            r=model.residual(x,jac)
            return np.concatenate([r,args.curvature_weight*model.curvature(x,jac)],axis=0) if args.curvature_weight else r
        result=least_squares(loss,x0,jac=lambda x:loss(x,True),max_nfev=args.max_nfev,
            bounds=(-bounds,bounds),ftol=1e-10,xtol=1e-10,gtol=1e-10,method='trf')
        dense=Model(j,m,(np.arange(63)+.37)/63,(np.arange(49)+.21)*np.pi/49)
        assign(dense)
        measured=dense.residual(result.x,physical=True)
        previous=dict(zip(model.keys,result.x))
        print(json.dumps(dict(m=m,j=j,ny=ny,nu=nu,n=len(x0),nfev=result.nfev,training_before=start,
              training_after=model.residual(result.x,physical=True),heldout=measured,heldout_curvature_excess=float(dense.curvature(result.x).max()),coefficient_norm=float(np.linalg.norm(result.x)),
              coefficient_hash=hashlib.sha256(result.x.astype('<f8').tobytes()).hexdigest(),optimality=result.optimality)),flush=True)
        if args.output:
            np.savez(args.output,keys=np.array(model.keys),coeff=result.x)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--level',action='append',type=lambda x:tuple(map(int,x.split(','))))
    p.add_argument('--max-nfev',type=int,default=25)
    p.add_argument('--output')
    p.add_argument('--fixed-reference')
    p.add_argument('--curvature-weight',type=float,default=0.0)
    a=p.parse_args()
    if not a.level: a.level=[(2,4,18,14),(3,6,23,18)]
    run(a)
