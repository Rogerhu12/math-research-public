"""Implicit three-component endpoint moments under finite registered direction and speed changes."""
import numpy as np

from r885_complete_named_scientific_operands import aid
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_actual_broad_shoulder_and_shared_closed_material import B,step
from r935_three_direction_meridional_endpoint_moments_on_the_true_body import BASIS,moment


def pack(values,waist,h):
    # values=(nr+1, angles, columns, xyz). One set of radial 0/1/2 traces per common knot.
    n=len(values)-1
    slopes=np.zeros_like(values);slopes[1:-1]=(values[2:]-values[:-2])/(2*h)
    inc=h*(values[:-1]+values[1:])/2+h*h*(slopes[:-1]-slopes[1:])/12
    pos=np.concatenate([np.zeros_like(inc[:1]),np.cumsum(inc,axis=0)])+waist[None,None]
    residual=pos[-1].copy()
    t=np.linspace(0.,1.,n+1)
    def outer(a):return a[:,None,None,None]*residual
    pos-=outer(step(t));values=values-outer(30*t**2*(1-t)**2/B)
    slopes-=outer(60*t*(1-t)*(1-2*t)/B**2)
    pos[0]=waist[None];pos[-1]=0.
    for v in (values,slopes):v[[0,-1]]=0.
    controls=np.stack([pos,values,slopes],axis=2)
    return np.fft.rfft(controls,axis=1)/controls.shape[1],float(abs(residual).max())


class DirectionFamily:
    def __init__(self,parent,mesh):
        self.parent=parent;self.book=parent.book;self.base=parent.base
        nr,na,half=mesh
        if nr<8 or na<7 or na%2!=1 or not .01<=half<.5:raise ValueError('invalid moment training coordinates')
        self.mesh=list(mesh);self.n=nr;self.h=B/nr
        self.y=np.linspace(0.,B,nr+1);self.p=2*np.pi*np.arange(na)/na
        yy,pp=np.meshgrid(self.y[1:-1],self.p,indexing='ij');k=yy/B
        original=self.book.unit('meridional tangent fields at the fixed interpolation angles',
              [parent.tag(),mesh],lambda:parent.orbit(self.y[:,None],self.p[None,:],0.)['six'])
        self.raw=original[1:-1,:,1,:];self.speed=np.linalg.norm(self.raw,axis=-1)
        if not np.all(self.speed>0):raise ArithmeticError('singular original meridian')
        self.unit=self.raw/self.speed[...,None]
        self.m=np.sqrt(self.base.reference(self.y[1:-1])['M'][:,0,0])
        self.end=self.h*self.raw.sum(axis=0)
        self.logratio=np.log(self.m[:,None]/self.speed)
        self.w=step(np.minimum(k[:,0],1-k[:,0])/half)
        v=[];l=[];names=['waist x','waist y'];zero=np.zeros_like(k)
        ex=np.array([1.,0.,0.]);ey=np.array([0.,1.,0.]);ez=np.array([0.,0.,1.])
        def add(name,speed,tangent):
            names.append(name);l.append(speed);v.append(tangent)
        for j in range(2):
            l.append(zero);v.append(zero[...,None]*ex)
        for j,c in enumerate((.17,.45,.74,.92)):
            a=np.maximum(0.,1.-((k-c)/.31)**2)**3
            for mode,g in [('constant',np.ones_like(k)),('cos',np.cos(pp)),('sin',np.sin(pp))]:
                add(['speed',j,mode],a*g*self.logratio,zero[...,None]*ez)
            for mode,g,axis in [('x',np.ones_like(k),ex),('y',np.ones_like(k),ey),('z',np.ones_like(k),ez),
                                ('radial x',np.cos(pp),ex),('radial y',np.sin(pp),ey),
                                ('vertical cos',np.cos(pp),ez),('vertical sin',np.sin(pp),ez),
                                ('double cos',np.cos(2*pp),ez),('double sin',np.sin(2*pp),ez)]:
                add(['tangent',j,mode],zero,(self.w[:,None]*a*g)[...,None]*axis)
        self.names=names;self.count=len(names);self.v=np.stack(v,axis=2);self.log=np.stack(l,axis=2)
        self.dw=np.zeros((self.count,3));self.dw[0]=ex;self.dw[1]=ey
    def tag(self):return ['normalized meridional directions with endpoint moments and a moving waist v1',self.parent.tag(),self.mesh,self.names]
    def make(self,q,gradient,known=None):
        q=np.asarray(q,float);nr,na,_=self.mesh;h=self.h
        V=self.unit+np.einsum('iajc,j->iac',self.v,q)
        s=self.speed*np.exp(np.einsum('iaj,j->ia',self.log,q))
        if not np.all(np.isfinite(s)) or not np.all(s>0):raise ArithmeticError('invalid varied meridional speed')
        a=q@self.dw;z=np.zeros((nr+1,na,1,3));jz=np.zeros((nr+1,na,self.count,3)) if gradient else None
        roots=[];reports=[];dv=0.;rat=[]
        for i in range(na):
            mass=h*s[:,i];target=self.end[i]-a
            ratio=float(np.linalg.norm(target)/mass.sum());rat.append(ratio)
            # A nonzero physical meridian of constant direction can lie at capacity equality.
            # This particular positive-Hessian family only covers the strict interior.
            if not ratio<1:raise ArithmeticError('three-direction capacity failed at angle '+str(i))
            if known is None:
                T,lam,info=moment(V[:,i],self.w,mass,target,3e-13*max(1.,mass.sum()))
            else:
                lam=np.asarray(known['roots'][i],float);v=V[:,i]+self.w[:,None]*lam
                norm=np.linalg.norm(v,axis=1);T=v/norm[:,None]
                info=dict(minimum_tangent_numerator=float(norm.min()),minimum_hessian=known['minimum_hessian'],
                          residual=float(np.linalg.norm(mass@T-target)))
            roots.append(lam.tolist());reports.append(info)
            z[1:-1,i,0]=s[:,i,None]*T-self.raw[:,i]
            if gradient:
                lengths=np.linalg.norm(V[:,i]+self.w[:,None]*lam,axis=1)
                proj=(np.eye(3)-T[:,:,None]*T[:,None,:])/lengths[:,None,None]
                H=np.einsum('i,ijk->jk',mass*self.w,proj)
                tp=np.einsum('ijk,irk->irj',proj,self.v[:,i])
                dj=self.log[:,i,:,None]*T[:,None,:]+tp
                rhs=self.dw+np.einsum('i,irc->rc',mass,dj)
                dl=-np.linalg.solve(H,rhs.T).T
                dj+=self.w[:,None,None]*np.einsum('ick,rk->irc',proj,dl)
                jz[1:-1,i]=s[:,i,None,None]*dj
                dv=max(dv,float(abs(self.dw+h*jz[1:-1,i].sum(axis=0)).max()))
        c,off=pack(z,a[None],h);data=dict(roots=roots,minimum_tangent=min(x['minimum_tangent_numerator'] for x in reports),
                minimum_hessian=min(x['minimum_hessian'] for x in reports),maximum_closure_residual=max(x['residual'] for x in reports),
                actual_capacity_range=[min(rat),max(rat)],endpoint_correction=off)
        if not gradient:return c,data
        jc,offj=pack(jz,self.dw,h);data.update(linearized_endpoint_balance=dv,derivative_closure_debit=offj)
        return jc,data


def sample(C,y,p,beta):
    y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
    shape=y.shape;n,k,_,d,_=C.shape;yy=y.ravel();pp=p.ravel()
    o=np.zeros((len(yy),d,6,3));ids=np.flatnonzero((yy>=0.)&(yy<B))
    idx=np.arange(k);h=B/(n-1);orders=np.array([0,1,2,0,1,2])
    chunk=max(8,min(256,65536//(k*d)))
    for first in range(0,len(ids),chunk):
        ix=ids[first:first+chunk];x=yy[ix]/h;i=np.clip(np.floor(x).astype(int),0,n-2)
        t=x-i;theta=pp[ix]+beta;E=np.exp(1j*theta[:,None]*idx);E[:,1:]*=2.
        knots=np.concatenate((C[i],C[i+1]),axis=2)
        for z,(r,j) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
            a=np.polynomial.polynomial.polyder(BASIS.T,m=r,axis=0)
            b=np.polynomial.polynomial.polyval(t,a).T*h**(orders-r)
            o[ix,:,z]=np.einsum('nk,nj,nkjdc->ndc',E*(1j*idx)**j,b,knots,optimize=True).real
    return rotate(o.reshape(shape+(d,6,3)),beta)


class Differential:
    def __init__(self,S):
        self.S=S;self.count=S.family.count
    def jets(self,y,p,beta):
        C,_=self.S.controls(True)
        return sample(C,y,p,beta)


class Surface:
    def __init__(self,family,q):
        self.family=family;self.parent=family.parent;self.base=family.base;self.book=family.book
        self.q=np.asarray(q,float).copy()
        if self.q.shape!=(family.count,) or not np.isfinite(self.q).all():raise ValueError('invalid spatial moment coordinates')
        self.own_waist_translation=self.q[:2];self.basis=Differential(self);self._store={}
    def tag(self):return [self.family.tag(),self.q.tolist()]
    def original(self,*args):return self.parent.original(*args)
    def controls(self,diff=False):
        if diff not in self._store:
            known=self.controls(False)[1] if diff else None
            self._store[diff]=self.book.unit('implicit finite three-moment directions and their shared position table',
                [self.tag(),diff],lambda:self.family.make(self.q,diff,known))
        return self._store[diff]
    def added_displacement(self):
        C,_=self.controls();h=B/self.family.n
        # End values, four integrated endpoint derivatives and triangle inequality for the finite angular modes.
        norms=np.linalg.norm(C[:,:,0,0],axis=-1)+h*np.linalg.norm(C[:,:,1,0],axis=-1)+h*h*np.linalg.norm(C[:,:,2,0],axis=-1)
        return self.parent.added_displacement()+4.*float(np.max(np.sum(2*norms,axis=1)))
    def orbit(self,y,p,beta):
        if not np.any(self.q):return self.parent.orbit(y,p,beta)
        def read():
            C,_=self.controls()
            return dict(six=self.parent.orbit(y,p,beta)['six']+sample(C,y,p,beta)[...,0,:,:])
        return self.book.unit('entire moment-corrected physical surface at the registered phase',
            [self.tag(),aid(np.asarray(y)),aid(np.asarray(p)),float(beta)],read)
