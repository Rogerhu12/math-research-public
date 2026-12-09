"""Replace a matched waist trace by the periodic Gauss-Codazzi development on a true open strip."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.special import hyp2f1
import r940_reduce_the_entire_three_entry_metric_on_the_corrected_chiral_cap_by_trace_preserving_physical_fields as j


E3=np.array([0.,0.,1.])
PI=np.pi
JETS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def diff_u(arr,order=1):
    freq=np.arange(arr.shape[0]//2+1,dtype=float)
    b=(1j*freq)**order
    if order%2:b[-1]=0.
    sh=(len(b),)+(1,)*(arr.ndim-1)
    return np.fft.irfft(np.fft.rfft(arr,axis=0)*b.reshape(sh),n=arr.shape[0],axis=0)


def hermite_basis(x,derivative):
    # End value, first and second derivative at 0/1, in unit interval convention.
    coeff=np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
                    [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]])
    for i in range(derivative):coeff=coeff[:,1:]*np.arange(1,coeff.shape[1])[None,:]
    return np.polynomial.polynomial.polyval(x,coeff.T).T


class Developed:
    def __init__(self,core,cfg,n,steps,save):
        self.core=core;self.a=float(-j.model.reference(np.array([PI/2]))[7][0])
        self.lam=np.sqrt(12*cfg["strength"])/self.a**2
        self.zmax=self.a*cfg["end_y"];self.nr=save
        self.dz=self.zmax/save;self.du=2*PI/n;self.n=n
        u=2*PI*np.arange(n)/n
        tau,k=j.model.exact_waist(u)
        T0=np.column_stack((tau,np.zeros(n)))
        N0=np.column_stack((-tau[:,1],tau[:,0],np.zeros(n)))
        st=np.zeros((n,14));st[:,0]=1/k;st[:,5:8]=T0;st[:,8:11]=E3;st[:,11:14]=N0
        self.rows=[];self.errors=np.zeros(4)
        step=self.zmax/steps
        if steps%save:raise ValueError("nonintegral save stride")
        for it in range(steps+1):
            z=it*step
            if it%(steps//save)==0:self.cache(st,z,T0,N0,k)
            if it==steps:break
            a=self.rhs(z,st);b=self.rhs(z+step/2,st+step*a/2)
            c=self.rhs(z+step/2,st+step*b/2);d=self.rhs(z+step,st+step*c)
            st+=step*(a+2*b+2*c+d)/6
        self.rows=np.array(self.rows)

    def parameters(self,z,st):
        L=self.lam;J=np.sqrt(1+L*L*z**4/6);Jz=L*L*z**3/(3*J)
        p,v=st[:,0],st[:,1];d=L*z
        return J,Jz,d,1/p,d*v/p,-d*d*(p*p-v*v)/p

    def rhs(self,z,st):
        J,Jz,d,k,m,n=self.parameters(z,st)
        p,v=st[:,0],st[:,1];px,vx=diff_u(st[:,:2]).T
        out=np.empty_like(st);T,V,N=st[:,5:8],st[:,8:11],st[:,11:14]
        beta=Jz/J;velocity=d/(J*J);prod=d*d*(p*p-v*v)
        out[:,0]=velocity*(v*px-p*vx)+beta*p*(1+prod)
        out[:,1]=velocity*(v*vx-p*px)+beta*v*(prod-1)
        if z>0:out[:,1]-=v/z
        out[:,2:5]=(V-E3)/J
        out[:,5:8]=m[:,None]*N/J
        out[:,8:11]=n[:,None]*N/J
        out[:,11:14]=-(m[:,None]*T+n[:,None]*V)/J
        return out

    def cache(self,st,z,T0,N0,curv):
        J,Jz,d,k,m,n=self.parameters(z,st)
        X,T,V,N=st[:,2:5],st[:,5:8],st[:,8:11],st[:,11:14]
        first=(V-E3)/J;second=n[:,None]*N/J**2-first*Jz/J
        pack=np.empty((self.n,3,3,3))
        for i,B in enumerate((X,first,second)):
            pack[:,i,0]=B;pack[:,i,1]=diff_u(B);pack[:,i,2]=diff_u(B,2)
        self.rows.append(pack)
        Jl=J*Jz
        errs=(T0+pack[:,0,1]-J*T,
              curv[:,None]*N0+pack[:,0,2]-(J*J*k[:,None]*N-J*Jl*V),
              pack[:,1,1]-(Jl*T/J+m[:,None]*N),
              np.einsum("ni,ni->n",V,V)-1)
        self.errors=np.maximum(self.errors,[abs(w).max() for w in errs])

    def interpolate(self,z,u,dr,dt):
        zz=np.clip(z/self.dz,0,self.nr);uu=np.mod(u,2*PI)/self.du
        i=np.minimum(np.floor(zz).astype(int),self.nr-1)
        j0=np.floor(uu).astype(int)%self.n
        hz=hermite_basis(zz-i,dr);hu=hermite_basis(uu-np.floor(uu),dt)
        v=np.zeros((len(u),3))
        for h in range(6):
            for k in range(6):
                w=hz[:,h]*hu[:,k]*self.dz**(h%3-dr)*self.du**(k%3-dt)
                v+=w[:,None]*self.rows[i+h//3,(j0+k//3)%self.n,h%3,k%3]
        return v

    def jets(self,t,u):
        a=self.a;z=a*np.cos(t);zt=-a*np.sin(t);ztt=-z
        J=np.sqrt(1+self.lam**2*z**4/6)
        Jz=self.lam**2*z**3/(3*J)
        l=z*hyp2f1(.25,.5,1.25,-self.lam**2*z**4/6)
        base=self.core.phase(u);T,K=j.model.exact_waist(u)
        v0=self.interpolate(z,u,0,0);v0[:,:2]+=base;v0[:,2]+=.025+l
        vu=self.interpolate(z,u,0,1);vu[:,:2]+=T
        vuu=self.interpolate(z,u,0,2);vuu[:,:2]+=K[:,None]*np.stack((-T[:,1],T[:,0]),axis=1)
        vz=self.interpolate(z,u,1,0);vz[:,2]+=1/J
        vzz=self.interpolate(z,u,2,0);vzz[:,2]-=Jz/J**2
        vzu=self.interpolate(z,u,1,1)
        return np.stack((v0,vz*zt[:,None],vu,vzz*zt[:,None]**2+vz*ztt[:,None],vzu*zt[:,None],vuu))


class Parent:
    def __init__(self,data,cfg):
        self.core=j.chart.PairedWorld(data["base_coefficients"],data["correction"],cfg)
        self.first=j.installed.Installed(self.core,float(data["strength"]),data["width"])
        self.d=j.Directions(cfg);self.z=data["trace_preserving_world"]

    def jets(self,t,u):
        F=self.first.jets(t,u);B=self.d.basis(t,u,self.core)
        for k in range(3):
            mask=self.d.axes==k;F[:,:,k]+=B[:,:,mask]@self.z[mask]
        return F


class Blend:
    def __init__(self,parent,dev,low,high):
        self.parent=parent;self.dev=dev;self.low=low;self.high=high

    def jets(self,t,u):
        y=np.cos(t);Q=self.parent.jets(t,u);use=y<self.high
        if not use.any():return Q
        v=y[use];a=t[use];w=self.high-self.low
        b,B,C=j.installed.step((v-self.low)/w)
        g=1-b;gt=np.sin(a)*B/w;gtt=v*B/w-np.sin(a)**2*C/w**2
        delta=self.dev.jets(a,u[use])-Q[:,use,:]
        correction=delta*g[None,:,None]
        correction[1]+=gt[:,None]*delta[0];correction[3]+=2*gt[:,None]*delta[1]+gtt[:,None]*delta[0]
        correction[4]+=gt[:,None]*delta[2]
        Q[:,use,:]+=correction
        return Q


def price(world,q,J,scale,shape,rho,geom):
    data=[];stats=[]
    for i in range(0,len(q),640):
        a=q[i:i+640];F=world.jets(a[:,0],a[:,1])
        if geom:
            rk,N,diam,K,_=j.installed.geometry(F,rho);stats.append((rk.max(),N.min(),diam.max()))
        jj=J[i:i+640];U=np.einsum("njc,njk->nck",F[1:3].transpose(1,0,2),jj)/scale[i:i+640,None,:]
        data.append(U.swapaxes(1,2)@U)
    G=np.concatenate(data);n,m=shape;H=G.reshape(n,m,2,2).mean(axis=1)
    W=np.repeat(np.linalg.inv(np.linalg.cholesky(H)),m,axis=0);ev=np.linalg.eigvalsh(W@G@W.swapaxes(1,2))
    feet=np.max(abs(ev-1),axis=1);mark=int(np.argmax(feet))
    out={"gram":float(feet[mark]),"rms":float(np.sqrt(np.mean((ev-1)**2))),
         "worst_t_u":q[mark].tolist(),"ring_quantiles":np.quantile(feet.reshape(n,m).max(axis=1),[.25,.5,.75,.9]).tolist()}
    if geom:
        x=np.array(stats);out.update(rk=x[:,0].max(),support=x[:,1].min(),D=x[:,2].max())
    return out


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=next(Path(sys.argv[2]).rglob("repaired-trace-preserved-chiral-world.npz"))
    data=np.load(src);cfg["strength"]=float(data["strength"]);par=Parent(data,cfg)
    dev=Developed(par.core,cfg,*cfg["development"]);prior=Developed(par.core,cfg,*cfg["independent_development"])
    u=np.r_[2*PI*(np.arange(196)+.287)/196,par.core.breaks,par.core.breaks+.00093]
    t=np.arccos(np.linspace(.0001,cfg["end_y"],23));tt=np.repeat(t,len(u));uu=np.tile(u,len(t))
    h=0*tt;errors=np.zeros(6);gram=0.;old=0.
    for i in range(0,len(tt),640):
        a,b=tt[i:i+640],uu[i:i+640];F=dev.jets(a,b);G=prior.jets(a,b)
        errors=np.maximum(errors,np.max(np.abs(F-G),axis=(1,2)))
        z=dev.a*np.cos(a);J=np.sqrt(1+dev.lam**2*z**4/6);speed=dev.a*np.sin(a)/J
        for which,P in enumerate((F,G)):
            A=P[1]/speed[:,None];B=P[2]/J[:,None]
            gr=np.einsum("nci,ncj->nij",np.stack((A,B),axis=2),np.stack((A,B),axis=2))
            e=float(np.max(np.abs(np.linalg.eigvalsh(gr)-1)))
            if which==0:gram=max(gram,e)
            else:old=max(old,e)
    shape=tuple(cfg["metric_independent"]);q,L,sc,_=j.chart.grid(*shape,.617)
    for layer in data["comparison_layers"]:q,L=j.chart.Shear(cfg).apply(q,L,layer)
    geo=tuple(cfg["geometry_audit"]);t=(np.arange(geo[0])+.397)*PI/(2*geo[0]);u0=2*PI*(np.arange(geo[1])+.297)/geo[1]
    u=np.unique(np.mod(np.r_[u0,par.core.breaks,par.core.breaks+PI,par.core.breaks+.0013],2*PI))
    t=np.unique(np.r_[t,.0011,PI/2-.0002,np.arccos(np.linspace(.002,cfg["end_y"],53))])
    gq=np.column_stack((np.repeat(t,len(u)),np.tile(u,len(t))))
    gsc=np.ones((len(gq),2));gL=np.repeat(np.eye(2)[None],len(gq),axis=0)
    parent_price=price(par,q,L,sc,shape,cfg["radius"],False)
    if abs(parent_price["gram"]-.15302561302531692)>1e-7:raise ArithmeticError(("paired predecessor",parent_price))
    results=[]
    for lo,hi in cfg["blends"]:
        world=Blend(par,dev,lo,hi)
        metric=price(world,q,L,sc,shape,cfg["radius"],False)
        grids=price(world,gq,gL,gsc,(len(t),len(u)),cfg["radius"],True)
        results.append([lo,hi,metric,grids])
    winner=min(range(len(results)),key=lambda i:(max(0,results[i][3]["rk"]-.985,.012-results[i][3]["support"],
                    results[i][3]["D"]-2.839),results[i][2]["gram"],-results[i][0]))
    out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    d=dict(data);d.update(gc_shared_delta_jet=dev.rows,gc_zmax=dev.zmax,gc_rate=dev.lam,
                  gc_radial_scale=dev.a,gc_blend=np.array(results[winner][:2]))
    np.savez_compressed(out/"chiral-closed-cap-with-a-developed-periodic-negative-strip.npz",**d)
    report={"parent":hashlib.sha256(src.read_bytes()).hexdigest(),"lambda":dev.lam,"scale":dev.a,"zmax":dev.zmax,
            "two_grid_differences":errors.tolist(),"frame_checks":dev.errors.tolist(),"coarse_frame_checks":prior.errors.tolist(),
            "raw_whole_strip_gram":gram,"coarse_raw_strip_gram":old,"parent_metric":parent_price,"candidates":results,"chosen":winner}
    (out/"whole-new-periodic-core-and-closed-cap.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report))

if __name__=="__main__":main()
