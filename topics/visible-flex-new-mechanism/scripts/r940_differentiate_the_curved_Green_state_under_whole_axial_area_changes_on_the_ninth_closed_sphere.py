"""Whole-world vertical deformations and differentiated curved Green prices on a fixed radial metric."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from closed_rational_ritz import Grid
from tilted_height_world import changed, pack
from ray_graph_world import geodesic, ray_six
from true_side_refinement import SideWorld


class SideSix(SideWorld):
    def full_point(self,x,t):
        old_x,old_d,ar,ai=self.evaluate(x,t)
        self.atlas.tensors('side',x,float(t))
        _,_,_,W,_=self.atlas.records.pop()
        w=W.copy()
        h,p,a=self.vertical.values(W[:,0,1],self.yc)
        w[:,0,1]=h;w[:,1:3,1]*=p[:,None]
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
            w[:,k,1]=p*W[:,k,1]+a*W[:,i,1]*W[:,j,1]
        w=changed(w,self.tilt,self.tc)
        for fun,c in self.rays:w=ray_six(w,fun,c)
        for c in self.last:w=self.shape.map(w[:,0],w[:,1:3],c,w[:,3:])
        if np.max(abs(w[:,0]-old_x)/(1+abs(old_x)))>3e-11:
            raise ArithmeticError('full world jets and the previously repriced material disagree')
        return old_x[:,1],old_d[:,:,1],pack(w),ar,ai


class Slopes:
    edges=np.array([(1.08,2.50),(1.09,2.05),(1.35,3.10),(1.70,3.72),(2.05,3.65),
                    (2.38,3.72),(2.70,3.75),(1.10,3.78),(1.85,2.60),(2.05,2.94)])
    n=len(edges)
    def basis(self,y):
        width=self.edges[:,1]-self.edges[:,0]
        t=np.clip((abs(y)[:,None]-self.edges[:,0])/width,0,1);sg=np.sign(y)[:,None]
        return sg*t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2/width,sg*60*t*(1-t)*(1-2*t)/width**2
    def packed(self,P,c):
        W=geodesic(P);b,s,k=self.basis(W[:,0,1]);y=W.copy()
        p=1+s@c;a=k@c
        if min(p)<=0:raise ArithmeticError('vertical map lost orientation')
        y[:,0,1]+=b@c;y[:,1:3,1]*=p[:,None]
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
            y[:,k,1]=p*W[:,k,1]+a*W[:,i,1]*W[:,j,1]
        return pack(y)
    def global_speed_lower(self,c):
        # Each unit-height quintic has derivative between 0 and 15/(8 width).
        return 1+np.sum(np.minimum(c,0)*1.875/np.diff(self.edges,axis=1)[:,0])


class PhysicalLevel:
    def __init__(self,base,y,dy):
        self.base=base;self.y=y;self.dy=dy
        self.slopes=Slopes().basis(y)[1]
        Ginv=base['A']/base['area'][:,None,None]
        self.hy=(Ginv@dy[:,:,None])[:,:,0]
        self.tan=np.einsum('ni,ni->n',self.hy,dy)
        if min(self.tan)<-2e-12 or max(self.tan)>1+2e-10:
            raise ArithmeticError('vertical tangential length')
    def at(self,c):
        p=1+self.slopes@c;u=p*p-1
        det=1+u*self.tan
        ar=self.base['area']*np.sqrt(det)
        A=np.sqrt(det)[:,None,None]*self.base['A']-(ar*u/det)[:,None,None]*self.hy[:,:,None]*self.hy[:,None,:]
        lv=dict(self.base,area=ar,A=A)
        hy=self.hy/det[:,None]
        q=p[:,None]*self.slopes
        return Grid(lv,2,3),hy,self.tan/det,q


def operator(grid):
    rr=[];cc=[];vv=[];nx=grid.nx;nd=(grid.pa+1)*(grid.pr+1)
    for b,j,k,x,t,w,A,_ in grid.quadrature():
        ids,_,B=grid.basis_at(b,j,x,t);ids=ids[::3]
        block=np.einsum('nix,nxy,njy,n->nij',B,A,B,w,optimize=True).reshape(nx,3,nd,nd).sum(1)
        if k==0:total=block
        else:total+=block
        if k==2:
            rr.append(np.repeat(ids,nd,axis=1).ravel().astype(np.int32))
            cc.append(np.tile(ids,(1,nd)).ravel().astype(np.int32));vv.append(total.ravel())
    K=sparse.coo_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),
                        shape=(grid.n,grid.n)).tocsc()
    h=grid.nang
    return K,splu(K[h:,h:])


def state(world,c,old=None,derivative=False):
    grid,hy,tan,q=world.at(c)
    K,lu=operator(grid);h=grid.nang;n=grid.n
    load=np.zeros(n);load[-1]=2*np.pi
    if old is None:
        u=np.zeros(n);u[h:]=lu.solve(load[h:])
    else:u=old
    err=float(np.max(abs((K@u-load)[h:])))
    if err>3e-7:raise ArithmeticError(('true current Green residual',err))
    if not derivative:return grid,u,None
    rhs=np.zeros((n,q.shape[1]));offset=0
    for b,j,k,x,t,w,A,ar in grid.quadrature():
        ids,_,B=grid.basis_at(b,j,x,t);sl=slice(offset,offset+len(x));offset+=len(x)
        du=np.einsum('ni,nij->nj',u[ids],B)
        flux=(A@du[:,:,None])[:,:,0]
        hydu=np.einsum('ni,ni->n',hy[sl],du)
        dflux=tan[sl,None]*flux-2*(ar*hydu)[:,None]*hy[sl]
        basisflux=np.einsum('nij,nj->ni',B,dflux)
        rhs_increment=-(w[:,None]*basisflux)[:,:,None]*q[sl,None,:]
        np.add.at(rhs,ids.ravel(),rhs_increment.reshape(-1,q.shape[1]))
    deriv=np.zeros_like(rhs);deriv[h:]=lu.solve(rhs[h:])
    if np.max(abs((K@deriv-rhs)[h:]))>1e-7:raise ArithmeticError('full Green material derivative residual')
    return grid,u,deriv


def price(solution, check, c, target):
    trial,u,ducoef=solution
    grid,hy,tan,q=check.at(c)
    J=np.zeros(2);dJ=np.zeros((2,q.shape[1]));darea=np.zeros(q.shape[1])
    area=0.;mass=0.;big=0.;i0=0
    for b,j,k,x,t,w,A,ar in grid.quadrature():
        row=int(np.clip(np.searchsorted(trial.rad[b],t,'right')-1,0,len(trial.rad[b])-2))
        ids,B,dB=trial.basis_at(b,row,x,t)
        uu=np.einsum('ni,ni->n',B,u[ids]);d=np.einsum('nij,ni->nj',dB,u[ids])
        vv=(A@d[:,:,None])[:,:,0];T=np.sum(d*vv,axis=1)
        if min(T)<=0:raise ArithmeticError('zero Green gradient at a physical quadrature point')
        e=np.log(target.F(uu)*T/ar)
        ea=np.exp(np.maximum(e,0));ww=w*ar;vol=float(ww.sum());area+=vol
        mass+=float(ww@np.exp(e));big=max(big,float(np.max(abs(e))))
        sl=slice(i0,i0+len(x));i0+=len(x)
        dlogar=tan[sl,None]*q[sl];darea+=ww@dlogar
        if ducoef is not None:
            dval=np.einsum('ni,nip->np',B,ducoef[ids])
            dgrad=np.einsum('nij,nip->njp',dB,ducoef[ids])
            logder=target.g.fields(uu)[1]-2*np.tanh(uu)
            along=np.sum(hy[sl]*d,axis=1)
            de=logder[:,None]*dval+2*np.einsum('nj,njp->np',vv,dgrad)/T[:,None]
            de-=2*(ar*along**2/T)[:,None]*q[sl]
        for i,p in enumerate((2,6)):
            phi=ea*e**p;J[i]+=ww@phi
            if ducoef is not None:
                prime=ea*(p*e**(p-1)+(e>0)*e**p)
                dJ[i]+=(ww*prime)@de+(ww*phi)@dlogar
    normalized=(J/area)**(1/np.array([2.,6.]))
    grad=(dJ/J[:,None]-darea[None,:]/area)/np.array([2.,6.])[:,None]
    return dict(norms=normalized.tolist(),sup=big,physical_area=area,represented_target_area=mass,
                dlognorm=grad.tolist(),darea=darea.tolist())
