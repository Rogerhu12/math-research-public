"""Time-coupled normalized latitude shapes with a single unknown metric and positive circumference."""
import hashlib
import json
import os
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.sparse.linalg import LinearOperator, lsmr
from balanced_nonplanar_waist import Model,dot,norm
import join_real_polar_artifact as old
import latitude_pose_arclength as ar
import free_reflected_latitudes as band

TAU=2*np.pi


def circumference(y):
    u=y/2
    g=u*u*(1-u*u)**3
    dg=u*(1-u*u)**3-3*u**3*(1-u*u)**2
    p=np.array([1.,2*u*u-1.,(2*u*u-1.)**2])
    dp=np.array([0.,2*u,4*u*(2*u*u-1.)])
    return g*p,dg*p+g*dp


def radial(y,nr,m,t):
    ii,B,D=band.reflected_basis(y,nr,m)
    u=y/2;f=4*t*(1-t)
    s=u*u+(1-u*u)*f
    mask=np.ones(B.shape[1]);mask[:6*m]=s;mask[-1]=s
    dr=np.zeros_like(mask);dr[:6*m]=u*(1-f);dr[-1]=u*(1-f)
    # Thus both endpoint mark positions at y=0 are fixed. Interior phases keep a free waist.
    return ii,B*mask,D*mask+B*dr


def translate(values,theta):
    n=len(values)
    k=np.fft.fftfreq(n,1/n)
    a=values.reshape(n,-1)
    return np.fft.ifft(np.fft.fft(a,axis=0)*np.exp(1j*k*theta)[:,None],axis=0).real.reshape(values.shape)


def invariant(d,Basis,p,py,eta,jac):
    k=len(Basis);w=p[k:k+3];b=p[k+3:k+6]+d['cy']/d['v'];th=p[-1]
    pc,uc,T,parts=ar.shape(d,Basis,p[:k],py[:k],jac)
    Z=pc/d['v'];V=uc/d['v']+eta*Z+np.cross(w,Z)+b
    tang=dot(T,V);perp=V-tang[:,None]*T
    vals=np.stack([tang+py[-1],dot(perp,perp)],axis=-1)
    obs=translate(vals,th).T
    geo=Z,w,b,th
    if not jac:return obs,geo
    n=len(T);J=np.zeros((n,2,k+7));Jp=np.zeros_like(J)
    if k:
        dp,du,dt=parts;dz=dp/d['v']
        dv=du/d['v']+eta*dz+np.cross(w,dz)
        dh=dot(dt,V[None])+dot(T[None],dv)
        J[:,0,:k]=dh.T
        J[:,1,:k]=(2*(dot(V[None],dv)-tang[None]*dh)).T
        Jp[:,0,:k]=dot(T[None],dz).T
        Jp[:,1,:k]=(2*dot(perp[None],dz)).T
    J[:,0,k:k+3]=np.cross(Z,T);J[:,0,k+3:k+6]=T
    J[:,1,k:k+3]=2*np.cross(Z,perp);J[:,1,k+3:k+6]=2*perp
    J[:,:,-1]=ar.derivative(vals);Jp[:,0,-1]=1
    Je=np.stack([dot(Z,T),2*dot(Z,perp)],axis=-1)
    return obs,geo,(translate(J,th).transpose(1,0,2),
                    translate(Jp,th).transpose(1,0,2),translate(Je,th).T)


class Base:
    def __init__(self,spin):
        self.M=Model(.001);self.spin=spin
        a=ar.checked('WORLD_CAP','world-tilted-disk.npz','e1936364fef869a0ed52d713ff0c8ef7510d3520f6bf4e5828d51e4988c983ee')
        ix=np.argsort([0,8,4,2,6,1,3,5,7])
        self.seam=CubicSpline(np.arange(9)/8,a['seams'][ix][:,[0,1,3]],axis=0)
    def at(self,t,y,nq,nmat):
        cap=self.seam(t)
        R,a=old.start_pose(self.M,cap,t,self.spin)
        return band.records(y,nq,nmat,t,self.spin,self.M,cap,R,a)


class Joint:
    def __init__(self,base,ts,y,nq,nmat,m,nr,nt,free):
        self.ts=ts;self.y=y;self.nq=nq;self.m=m;self.nr=nr;self.nk=nt
        self.free=free;self.nh=3 if free else 0;self.K=6*m+7
        self.Basis=ar.angular(nq,m)
        self.nctrl=(nr+2)*self.K;self.nall=nt*self.nctrl+self.nh
        self.T=CubicSpline(np.linspace(0.,1.,nt),np.eye(nt),axis=0,bc_type='natural')(ts)
        self.dat=[base.at(t,y,nq,nmat) for t in ts]
        self.rad=[[radial(u,nr,m,t) for u in y] for t in ts]
        self.hi=np.array([circumference(u)[1][:self.nh] for u in y])
        # Fixed physical scales for the two scalar invariants.
        self.scale=np.array([[(d['ref'][:,2]/d['v']**2)**-.5,
                              (d['ref'][:,2]/d['v']**2)**-1] for d in self.dat[0]])
    def unpack(self,x):
        sc=x[:self.nk*self.nctrl].reshape(self.nk,self.nctrl)
        z=x[self.nk*self.nctrl:]
        return (self.T@sc).reshape(len(self.ts),self.nr+2,self.K),z
    def eval(self,x,jac=False):
        coef,z=self.unpack(x);eta=self.hi@z;raw=[];allgeo=[]
        Js=[];Hs=[]
        for it,ds in enumerate(self.dat):
            obs=[];geoms=[];vv=[];ii=[];ee=[]
            for jy,(d,(ids,B,D)) in enumerate(zip(ds,self.rad[it])):
                cf=coef[it][ids]
                f=invariant(d,self.Basis,(B*cf).sum(0),(D*cf).sum(0),eta[jy],jac)
                sc=self.scale[jy]
                obs.append((sc*f[0]).ravel());geoms.append(f[1])
                if jac:
                    J,Jp,Je=f[2]
                    L=(sc[:,:,None,None]*(J[:,:,None,:]*B+Jp[:,:,None,:]*D)).reshape(2*self.nq,-1)
                    vv.append(L.ravel());ii.append(np.tile((ids[:,None]*self.K+np.arange(self.K)).ravel(),2*self.nq))
                    ee.append((sc*Je).ravel()[:,None]*self.hi[jy])
            raw.append(np.concatenate(obs));allgeo.append(geoms)
            if jac:
                ind=np.arange(len(raw[-1])+1,dtype=int)*4*self.K
                J=sparse.csr_matrix((np.concatenate(vv),np.concatenate(ii),ind),
                                    shape=(len(raw[-1]),self.nctrl))
                J.sum_duplicates();Js.append(J);Hs.append(np.concatenate(ee))
        raw=np.asarray(raw);r=raw-raw.mean(axis=0)
        return (r,allgeo,Js,Hs) if jac else (r,allgeo)
    def fit(self,x,nit):
        hist=[];damp=.035
        for i in range(nit):
            r,_,Js,Hs=self.eval(x,True)
            rows=r.shape; ww=1+np.minimum(4.,abs(r)/(np.sqrt(np.mean(r*r))+1e-10))**.65
            def mv(dx):
                c,z=self.unpack(dx)
                v=np.stack([j@cc.ravel()+h@z for j,h,cc in zip(Js,Hs,c)])
                return ((v-v.mean(axis=0))*ww).ravel()
            def tmv(a):
                z=a.reshape(rows)*ww;zz=z-z.mean(axis=0)
                c=np.stack([j.T@y for j,y in zip(Js,zz)])
                h=sum(j.T@y for j,y in zip(Hs,zz))
                return np.r_[(self.T.T@c).ravel(),h]
            ds=np.stack([np.asarray(j.power(2).T@(w*w)).ravel() for j,w in zip(Js,ww)])
            de=sum(np.sum((h*w[:,None])**2,axis=0) for h,w in zip(Hs,ww))
            inv=1/np.maximum(.03,np.sqrt(np.r_[((self.T**2).T@ds).ravel(),de]))
            op=LinearOperator((r.size,self.nall),matvec=lambda x:mv(inv*x),
                              rmatvec=lambda y:inv*tmv(y),dtype=float)
            ans=lsmr(op,-(r*ww).ravel(),damp=damp,atol=4e-7,btol=4e-7,maxiter=100+5*i)
            dx=inv*ans[0];dc,dz=self.unpack(dx)
            lim=max(1.,np.max(abs(dc[:,:,:6*self.m]))/.24,np.max(abs(dc[:,:,-1]))/.22)
            if self.free:lim=max(lim,np.max(abs(dz))/.25)
            dx/=lim
            score=lambda a:np.mean(a*a)+.02*np.sqrt(np.mean(a**4))
            best=score(r);take=0.;saved=x
            for alpha in [1.,.5,.25,.125,.0625]:
                xx=x+alpha*dx
                if self.free and np.max(abs(xx[-3:]))>2.:continue
                try:rr,_=self.eval(xx)
                except (FloatingPointError,AssertionError,np.linalg.LinAlgError):continue
                val=score(rr)
                if val<best:take=alpha;saved=xx;best=val
            hist.append([int(i),float(best),float(np.max(abs(r))),float(take),float(damp)])
            x=saved;damp=max(.0001,damp*.73) if take>=.25 else min(.4,2.1*damp)
        return x,hist


def physical(J,x):
    _,allgeo=J.eval(x);_,z=J.unpack(x)
    y=J.y;N=J.nq;q=np.arange(N)*TAU/N
    zz=np.array([circumference(u)[0][:J.nh]@z for u in y])
    shapes=[];metrics=[];Cmax=[];seams=[];dmin=[]
    H=np.array([d['v'] for d in J.dat[0]])*np.exp(zz)
    for it,geos in enumerate(allgeo):
        w=CubicSpline(y,[g[1] for g in geos],axis=0)
        b=CubicSpline(y,H[:,None]*np.array([g[2] for g in geos]),axis=0)
        def ode(s,x):
            O=x[:9].reshape(3,3)
            return np.r_[np.cross(O,w(s)[None,:]).ravel(),O@b(s)]
        sol=solve_ivp(ode,(0.,2.),np.r_[np.eye(3).ravel(),np.zeros(3)],t_eval=y,
                      rtol=3e-11,atol=4e-13,method='DOP853')
        assert sol.success
        P=[]
        for j,(p,_,_,th) in enumerate(geos):
            O=sol.y[:9,j].reshape(3,3)
            P.append(H[j]*band.spectrum(p,q+th)@O.T+sol.y[9:,j])
        P=np.array(P)
        yy=np.r_[-y[:0:-1],y]
        whole=np.concatenate([-np.roll(P[:0:-1],N//2,axis=1),P])
        mer=CubicSpline(yy,whole,axis=0)
        U=mer(y,1);V=ar.derivative(P,axis=1)
        VV=ar.derivative(V,axis=1);UV=ar.derivative(U,axis=1);UU=mer(y,2)
        cross=np.cross(V,U);area=norm(cross);n=cross/area[:,:,None]
        E=dot(U,U);F=dot(U,V);G=dot(V,V);det=area**2
        l,m,bb=dot(n,UU),dot(n,UV),dot(n,VV)
        hh=(l*G+bb*E-2*m*F)/(2*det)
        curv=abs(hh)+np.sqrt(np.maximum(hh**2-(l*bb-m*m)/det,0.))
        Cmax.append(float(np.max(curv)));dmin.append(float(np.min(area/(H[:,None]**2))))
        seams.append(float(np.max(norm(P[0]+np.roll(P[0],N//2,axis=0)))))
        shapes.append(P);metrics.append(np.stack([E,F,G]))
    shapes=np.asarray(shapes);metrics=np.asarray(metrics)
    E,F,G=metrics[0];scale=np.stack([E,np.sqrt(E*G),G])
    delta=abs((metrics-metrics[:1])/scale[None])
    center=abs((metrics-metrics.mean(axis=0))/scale[None])
    # Same original marked angle, in the common normalized material clock.
    qstar=-ar.PH
    m=Model(.001);x0,y0=m.jets([0],q,ar.PH)
    vv=norm((x0+y0)[2,0]);cc=ar.derivative(vv/vv.mean(),order=-1)
    ustar=qstar+band.spectrum(cc,np.array([qstar]))[0]
    chords=[float(norm(np.diff(band.spectrum(p[0],np.array([ustar,ustar+np.pi])),axis=0)[0])) for p in shapes]
    out=dict(initial_relative=np.max(delta,axis=(0,2,3)).tolist(),time_mean=np.max(center,axis=(0,2,3)).tolist(),
             phase_rows=np.max(delta,axis=(2,3)).tolist(),marked_chords=chords,
             endpoint_chord_halfdifference=abs(chords[-1]-chords[0])/2,
             central_seam=max(seams),max_band_curvatures=Cmax,min_area_over_H2=min(dmin),
             band_radius=np.max(norm(shapes),axis=(1,2)).tolist(),log_H_coefs=z.tolist())
    return out,shapes[:,0],shapes[:,-1]


def main():
    word=os.environ['COMMON_ARC']
    spin,free={'linear_fixedH':(0.,False),'linear_freeH':(0.,True),
               'rotating_fixedH':(1.,False),'rotating_freeH':(1.,True)}[word]
    base=Base(spin);m=3;nr=7;nt=5
    x=np.zeros(nt*(nr+2)*(6*m+7)+(3 if free else 0));log=[];saved={}
    for lev,(ntest,ny,nq,nit) in enumerate([(5,17,32,11),(9,25,48,16)]):
        ts=np.linspace(0.,1.,ntest);y=np.linspace(0.,2.,ny)
        j=Joint(base,ts,y,nq,256,m,nr,nt,free)
        x,hist=j.fit(x,nit)
        vf=Joint(base,np.linspace(0.,1.,2*ntest-1),np.linspace(0.,2.,2*ny-1),2*nq,384,
                 m,nr,nt,free)
        out,p,q=physical(vf,x)
        out.update(stage=lev,spin=spin,freeH=free)
        print('COMMON_ARC_RETURN',json.dumps(out,allow_nan=False),flush=True)
        out['history']=hist;log.append(out)
        saved['x%d'%lev]=x.copy();saved['waist%d'%lev]=p;saved['cap%d'%lev]=q
        np.savez_compressed('common_arc.npz',**saved)
        Path('common_arc.json').write_text(json.dumps(log,allow_nan=False)+'\n')
if __name__=='__main__':main()
