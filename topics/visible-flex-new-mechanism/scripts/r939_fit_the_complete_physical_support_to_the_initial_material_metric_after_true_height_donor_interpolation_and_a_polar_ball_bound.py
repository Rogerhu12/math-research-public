"""Metric changes in true registered tangent columns at fixed bearing, with curvature and area control on the spatial trials."""
import numpy as np
from scipy.optimize import linprog
from scipy import sparse
from numpy.polynomial.legendre import leggauss
import r939_interpolate_complete_polar_bridges_in_true_height_and_restore_the_moving_native_shoulder_and_spindle_on_both_open_collars as morph
geo=morph.geo;model=morph.model;old=morph.old;Jet=morph.Jet

def modes(z,u,p,coords):
    length=p.hi-p.lo;x=(z-p.lo)/length
    for a,width,k in coords:
        c=(x-a)/width;v=np.maximum(0.,1.-c*c);f=v**4
        fs=-8*c*v**3/(length*width);fss=(48*c*c*v*v-8*v**3)/(length*width)**2
        m=2*k;cs=np.cos(m*u);si=np.sin(m*u);g=np.sin(2*u)**2;g1=2*np.sin(4*u);g2=8*np.cos(4*u)
        h=cs*g;hp=cs*g1-m*si*g;rho=cs*(g+g2-g*m*m)-2*m*si*g1
        yield np.stack((f*h,fs*h,fss*h,f*hp,fs*hp,f*rho))

class Free:
    def __init__(self,frame,coords):
        self.frame=frame;self.cfg=coords;self.c=np.zeros(len(coords));self.original=frame.w.support
    def section(self,z,u):
        H=self.original(z,u)
        if self.c.any():
            for a,V in zip(self.c,modes(z,u,self.frame.p,self.cfg)):
                if a:H+=a*V
        return H

def changes(F,p,level,coords):
    h,sl,_,hp,b,rho=F['H'];z=F['Z'];u=F['phi'];X=F['X'];T=F['frame'];R=np.hypot(X[:,0],X[:,1])
    er=X.copy();er[:,2]=0;er/=R[:,None];et=np.c_[-er[:,1],er[:,0],0*R]
    dR=np.einsum('nij,nj->ni',T,er);du=np.einsum('nij,nj->ni',T,et)/R[:,None];dz=T[:,:,2]
    Z=Jet(z,dz[:,0],dz[:,1]);rr=Jet(R,dR[:,0],dR[:,1])
    phi_z=-(h*b-hp*sl)/(h*rho);phi_beta=R*R/(h*rho);out=[]
    for D in modes(z,u,p,coords):
        v=D[0]/h;vphi=(D[3]-v*hp)/h;vz=(D[1]-v*sl)/h+vphi*phi_z;vb=vphi*phi_beta
        dr=dR*v[:,None]+R[:,None]*(vz[:,None]*dz+vb[:,None]*du)
        delt=Jet(R*v,dr[:,0],dr[:,1]);eps=2e-6
        a=geo.clamp(rr+eps*delt,Z,p.raw.right.H,p.lo,p.hi,level)
        b0=geo.clamp(rr-eps*delt,Z,p.raw.right.H,p.lo,p.hi,level)
        res=(a-b0).a/(2*eps)
        out.append(res[1:3].T[:,:,None]*er[:,None,:]+(res[0,None,:].T*du)[:,:,None]*et[:,None,:])
    return np.stack(out,axis=-1)

def update(frame,surface,free,reference,layout,z,u,level,opt):
    x,a=layout;p=frame.p;original=free.c.copy();F=surface.eval(x,a,True);Y=morph.saved.transform(F,p,level)
    G=reference;lam,Q,logs=old.flow.spectral(G,Y['I']);dT=changes(F,p,level,free.cfg);D=[]
    for j in (0,1):
        v=Q[:,:,j];w=np.einsum('ni,nij->nj',v,Y['T'])
        D.append(2*np.einsum('ni,nj,nijk->nk',v,w,dT)/lam[:,j,None])
    M=[];ub=[];num=len(free.c)
    def add(A,b,slack):
        M.append(sparse.csr_matrix(np.c_[A,np.full(len(b),slack)]));ub.append(b)
    for j,X in enumerate(D):
        for sign in (1.,-1.):add(sign*X,-sign*logs[:,j],-1.)
    H=frame.w.support(z,u);base=geo.physical(H,z,u,p,level)
    ev=base['K'];priority=np.argsort(-abs(ev).max(axis=1));hot=priority[:min(1150,len(priority))]
    ids=np.unique(np.r_[hot,np.arange(0,len(z),17)]);K=ev[ids];tol=np.maximum(opt['target_bend'],abs(K))+.001
    cols=[];rho=[];ds=[]
    for V in modes(z[ids],u[ids],p,free.cfg):
        e=4e-6;Ka=geo.physical(H[:,ids]+e*V,z[ids],u[ids],p,level)['K']
        Kb=geo.physical(H[:,ids]-e*V,z[ids],u[ids],p,level)['K']
        cols.append((Ka-Kb)/(2*e));rho.append(V[5]);ds.append(V[1])
    dK=np.stack(cols,axis=-1)
    for sign in (1.,-1.):
        add((sign*dK).reshape(-1,num),(tol-sign*K).ravel(),0.)
        add(sign*np.array(ds).T,np.full(len(ids),.12),0.)
    add(-np.array(rho).T,np.maximum(H[5,ids]-.24,.0001),0.)
    L=linprog(np.r_[np.zeros(num),1.],A_ub=sparse.vstack(M),b_ub=np.concatenate(ub),bounds=[(-.023,.023)]*num+[(0,None)],method='highs')
    if not L.success:raise RuntimeError(L.message)
    d=L.x[:-1];start=model.measure(G,Y['I']);best=(start['sup_log'],0.);attempts=[]
    for t in (1.,.5,.22,.085,.028,.008):
        free.c=original+t*d
        try:
            A=morph.saved.transform(surface.eval(x,a,True),p,level);m=model.measure(G,A['I'])
            H1=frame.w.support(z,u);P=geo.physical(H1,z,u,p,level);peak=np.max(abs(P['K']))
            ok=peak<=max(np.max(abs(ev)),opt['target_bend'])+.0025 and np.min(P['horizontal'])>0
            attempts.append(dict(rate=t,gram=m['gram'],log=m['sup_log'],peak=peak,accepted_by_geometry=bool(ok)))
            if ok:best=min(best,(m['sup_log'],t))
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as error:attempts.append(dict(rate=t,error=str(error)))
    free.c=original+best[1]*d
    return dict(prior=start,epigraph=L.fun,selected=best,trials=attempts)

class Area:
    def __init__(self,f,level,n,order,quarter):
        p=f.p;w=f.w;self.bl=[];g,ww=leggauss(order);u=(np.arange(n)+(.5 if quarter else .317))*(np.pi/2 if quarter else geo.PER)/n
        hard=geo.PER*(np.arange((4 if quarter else 1)*n)+.5)/((4 if quarter else 1)*n)
        self.left=old.compare.paths.hard_area(p,hard,((g+1)/2,ww/2));self.hard=sum(self.left[:2])
        length=p.hi-p.lo;cuts=np.unique(np.clip(np.r_[w.raw_breaks,w.z,np.linspace(p.lo,p.hi,37),
              p.lo+length*np.r_[.009,.025,.03,.05,.12,.18,.25,.27,.34,.4,.56,.69,.75,.84,.95,.968,.975,.991],
              p.lo+np.array([.00047,.00094,.00165,.00255,.004,.008,.018,.029,.031,.039]),p.hi-np.array([.00047,.00094,.00165,.00255,.004,.008,.018,.029,.031,.039])],p.lo,p.hi))
        zz=(cuts[:-1,None]+np.diff(cuts)[:,None]*(1+g)/2).ravel();wt=(np.diff(cuts)[:,None]*ww/2).ravel();self.count=len(zz)*n
        for first in range(0,len(zz),max(1,1600//n)):
            ii=slice(first,first+max(1,1600//n));z=np.repeat(zz[ii],n);a=np.tile(u,len(zz[ii]));H=w.support(z,a);V=f.area_change(z,a)
            self.bl.append((z,np.repeat(wt[ii]*geo.PER/n,n),H[[0,1,3,5]],V[[0,1,3,5]]))
        self.p=p;self.level=level
    def value(self,s):
        total=self.hard
        for z,w,H,V in self.bl:
            h,p,y,r=H+s*V;total+=w@geo.area_density((h,p,0,y,0,r),z,self.p,self.level)
        return float(total)
    def root(self,target):
        from scipy.optimize import brentq
        a=self.value(0.)-target;d=(self.value(.0001)-a-target)/.0001
        if abs(a)<2e-12:return 0.
        if abs(d)<1e-8:raise ArithmeticError('Physical area derivative vanished')
        s=-1.14*a/d
        for i in range(6):
            if abs(s)>.18:break
            if (self.value(s)-target)*a<=0:return brentq(lambda c:self.value(c)-target,min(0.,s),max(s,0.),xtol=3e-13)
            s*=1.6
        raise ValueError('No area root in the chosen physical direction')
