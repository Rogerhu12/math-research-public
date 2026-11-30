"""Apply the full Cartesian metric Jacobian to the actual inverse-marked R327 material coordinates."""
import hashlib
import inspect
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix


def install(S,coupled):
    base=S.module("3f95_short_toroidal_full_metric_lsmr")
    if hashlib.sha256(Path(base.__file__).read_bytes()).hexdigest()!="704ada15d37ded895fe24e8cafd20be644b7a1ffbd954fb1ab2f7cf6dbb660a5":raise ValueError("Different Cartesian transform and LSMR source")
    class Marked(base.MetricJacobian):
        def tangents(self,x):
            v,u=super().tangents(x)
            J=self.J
            return J[:,:,0,None]*v+J[:,:,1,None]*u,J[:,:,2,None]*v+J[:,:,3,None]*u
        def transpose(self,y):
            a,b,h=np.moveaxis(y*self.weights[:,:,None],-1,0)
            pv=(2*a)[:,:,None]*self.v+(b*np.sqrt(2.))[:,:,None]*self.u
            pu=(2*h)[:,:,None]*self.u+(b*np.sqrt(2.))[:,:,None]*self.v
            J=self.J
            vl=J[:,:,0,None]*pv+J[:,:,2,None]*pu
            ul=J[:,:,1,None]*pv+J[:,:,3,None]*pu
            vs=self.pack(self.even_t(vl[:,:,0]),self.odd_t(vl[:,:,1]),self.even_t(vl[:,:,2]))
            ra,ta,za=self.odd_t(ul[:,:,0]),self.even_t(ul[:,:,1]),self.odd_t(ul[:,:,2])
            us=self.pack(-self.freq*ra+ta,-ra+self.freq*ta,-self.freq*za)
            return self.rs.T@vs+self.r.T@us

    def physical_directions(S,D,oracle):
        F=oracle.F;n=F.nw;nu=max(112,F.M+21)
        t=np.unique(np.r_[(np.arange(2*n)+.5)/(2*n),(.157/183)*(np.arange(183)+.41),
                          .07486979166666666,.005741772151898734,.006519587628865979,
                          .025806652806652806,.02683298969072165])
        u=(np.arange(nu)+.5)*np.pi/(3*nu)
        V=np.empty((len(t),nu,3));U=np.empty_like(V);J=np.empty((len(t),nu,4))
        inv_err=0.
        for j in range(0,len(t),4):
            sl=slice(j,j+4);ts=t[sl]
            tt,uu=np.broadcast_arrays(ts[:,None],u)
            a,b,w,err=oracle.inverse(tt.ravel(),uu.ravel())
            inv_err=max(inv_err,err)
            E,G=F.target(a).T
            w[:,:2]/=np.sqrt(E[:,None]);w[:,2:]/=np.sqrt(G[:,None])
            J[sl]=w.reshape(-1,nu,4)
            vs,us=F.original_jets(tt.ravel(),uu.ravel())
            V[sl]=(w[:,0,None]*vs+w[:,1,None]*us).reshape(-1,nu,3)
            U[sl]=(w[:,2,None]*vs+w[:,3,None]*us).reshape(-1,nu,3)
        R=csr_matrix(F.br.radial(t,n,0))
        Rs=csr_matrix(F.br.radial(t,n,1)/F.L)
        jac=Marked(R,Rs,V,U,np.ones((len(t),2)),F.M,3)
        jac.J=J
        rr=[];infos=[]
        for ell,damp,it in ((.018,.00070,90),(.007,.00018,130)):
            hh=S.kernel.RadialRiesz(F,ell)
            pre=base.SobolevCoordinates(hh)
            delta,info=base.solve(jac,pre,damp,it,613)
            # Independently check the selected tensor against paired actual
            # spatial derivatives and the inverse material-map Jacobian.
            ii=np.unique(np.linspace(0,len(t)-1,11).astype(int));jj=np.unique(np.linspace(0,nu-1,9).astype(int))
            tt,uu=np.broadcast_arrays(t[ii,None],u[jj])
            vv,ww=S.full.paired(F.br,([0.,1.],F.M,delta),tt.ravel(),uu.ravel(),((1,0),(0,1)),F.L)
            q=J[np.ix_(ii,jj)].reshape(-1,4);nn=tt.shape
            dv=(vv*q[:,0,None]+ww*q[:,1,None]).reshape(*nn,3)
            du=(vv*q[:,2,None]+ww*q[:,3,None]).reshape(*nn,3)
            fv,fu=jac.tangents(delta)
            difference=max(float(abs(dv-fv[np.ix_(ii,jj)]).max()),float(abs(du-fu[np.ix_(ii,jj)]).max()))
            v0=V[np.ix_(ii,jj)];u0=U[np.ix_(ii,jj)]
            def value(h):
                v,w=v0+h*dv,u0+h*du
                return np.stack((jac.dot(v,v)-1,np.sqrt(2)*jac.dot(v,w),jac.dot(w,w)-1),axis=-1)
            weight=jac.weights[np.ix_(ii,jj)]
            indirect=weight[:,:,None]*(value(.001)-value(-.001))/.002
            direct=jac.forward(delta)[np.ix_(ii,jj)]
            fd=float(np.max(abs(indirect-direct)))
            if (difference>3e-10*max(1.,float(abs(fv).max()),float(abs(fu).max())) or fd>1e-10
                or not np.isfinite(delta).all() or info["linear_weighted"]>info["original_weighted"]*(1+1e-8)):
                raise ArithmeticError(("Actual full Cartesian metric Jacobian or physical gradient failed",difference,fd,info))
            info.update(method="inverse-marked-full-Cartesian-LSMR",smoothing=ell,damping=damp,
                        full_spatial_shape=list(F.W.shape),physical_evaluation=[len(t),nu],inverse_error=inv_err,
                        actual_original_tangent_error=difference,true_metric_FD=fd,raw_sha=S.green.array_sha(delta))
            infos.append(info)
            freq=np.array([k//3 for _,k in F.desc])
            for lo,hi in ((0,F.M),(0,3),(4,10),(11,24),(25,F.M)):
                z=np.where(((freq>=lo)&(freq<=hi))[None,:],delta,0.)
                mag=float(abs(z).max())
                if mag>1e-13:rr.append(z*min(1.,.0004/mag))
        S.emit("actual-full-Cartesian-three-component-metric-directions",rows=infos)
        return rr
    src=inspect.getsource(coupled.solutions);mark='    dirs=np.stack(masks(co))'
    if src.count(mark)!=1:raise ValueError("The coupled physical minimax exchange has changed")
    env=dict(coupled.__dict__,physical_directions=physical_directions)
    src=src.replace(mark,'    dirs=np.stack([*masks(co),*physical_directions(S,D,oracle)])')
    exec(compile(src,coupled.__file__,"exec"),env)
    coupled.solutions=env["solutions"]
    return physical_directions
