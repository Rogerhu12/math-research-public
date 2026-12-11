"""Price the actual moving support shell in spatial rays and strictly increasing latitude-volume columns."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.interpolate import make_interp_spline,RegularGridInterpolator,PchipInterpolator
from scipy.integrate import cumulative_trapezoid
from r940_price_the_global_periodic_rolling_clock_by_two_monotone_angular_and_latitude_area_integrals import Sphere,step,TWOPI,coordinate,rotating,load_single
from r940_move_the_entire_free_material_sphere_by_a_positive_flow_and_carry_the_physical_offsets import frames

ALPHA=757710209/2**40
RATIO=np.sqrt((8951253/121081692160)/(1257573/713744711680))

def support(N,j):
    x,y,z=N.T;k=np.maximum(4*x-3,0.);b=k**6;bx=24*k**5;bxx=480*k**4
    if j==0:g=y**3;gy=3*y*y;gz=0*y;gyy=6*y;gyz=0*y
    else:g=y**3*z;gy=3*y*y*z;gz=y**3;gyy=6*y*z;gyz=3*y*y
    f=b*g;grad=np.column_stack([bx*g,b*gy,b*gz]);mu=f-np.sum(N*grad,axis=1)
    H=np.zeros((len(x),3,3));H[:,0,0]=bxx*g;H[:,1,1]=b*gyy
    for a,c,v in [(0,1,bx*gy),(0,2,bx*gz),(1,2,b*gyz)]:H[:,a,c]=v;H[:,c,a]=v
    P=np.eye(3)-N[:,:,None]*N[:,None,:]
    return mu[:,None]*N+grad,P@H@P+mu[:,None,None]*P

class Physical(Sphere):
    def __init__(self,pg,w):super().__init__(pg,w,'outer')
    def safe(self,u):
        # A radial prefix of the true virtual cylinder; the center map is one-Lipschitz.
        a=np.arange(2048)*TWOPI/2048;rr=np.linspace(0,4.32,433);ans=[]
        for ua in np.array_split(a,64):
            s=(np.cos(ua)[:,None]*rr).ravel();y=(np.sin(ua)[:,None]*rr).ravel()
            g,_,_=self.c.base(s);X=np.column_stack([g[:,0],y,g[:,1]])
            sphere=self.c.S-np.linalg.norm(X-self.c.O,axis=1)
            gate=(.24+4*(X[:,0]+2.795)-abs(y))/np.sqrt(17.)
            # Covers the next radial interval and both adjacent angle centers.
            ok=np.minimum(sphere,gate).reshape(len(ua),-1)>(.012+4.32*TWOPI/2048+.001)
            count=np.sum(np.logical_and.accumulate(ok,axis=1),axis=1)
            ans.extend(rr[np.maximum(count-1,0)])
        ans=np.array(ans)
        return np.interp(u%TWOPI,np.r_[a,TWOPI],np.r_[ans,ans[0]])
    def coefficients(self,t,u):
        v=self.direction(t,u);h=4e-7
        dv=np.stack([(self.direction(t+h,u)-self.direction(t-h,u))/(2*h),
                     (self.direction(t,u+h)-self.direction(t,u-h))/(2*h)],axis=2)
        X,N,_,A=self.world.radial(v)
        good=self.world.last_res<1e-7
        G=A@dv
        delta=2**-24;q=np.clip(-2.45-X[:,0],0,1);s=step(q)
        m=(X[:,2]-.91)**2-X[:,1]**2
        df=np.column_stack([-2772*q**5*(1-q)**5*m,-2*s*X[:,1],2*s*(X[:,2]-.91)])
        # Recover the true shape differential, only on the free support cap.
        hit=N[:,0]>.75
        dn=np.zeros_like(G)
        if hit.any():
            z=X[hit]-self.c.r*N[hit]-self.c.C3;z/=np.linalg.norm(z,axis=1)[:,None]
            _,_,_,D0=self.c.ray(z,differential=True,parallel=0)
            _,_,_,D1=self.c.ray(z,differential=True)
            dn[hit]=(D1-D0)@np.linalg.pinv(D1,rcond=1e-12)@G[hit]/self.c.r
        X=X.copy();X[:,0]+=delta*s*m
        G[:,0]+=delta*(df[:,None,:]@G)[:,0]
        px,gx=[X],[G]
        for j,a in [(0,ALPHA),(1,ALPHA*RATIO)]:
            W,Q=support(N,j);px.append(a*W);gx.append(a*(Q@dn))
        return np.array(px),np.array(gx),good

class Columns:
    def __init__(self,world,nz,nu,block):
        self.w=world;self.u=np.arange(nu)*TWOPI/nu;self.z=np.linspace(0,1,nz)
        self.h=world.safe(self.u);self.uplus=np.r_[self.u,TWOPI];self.ht=2*np.arctan(self.h/world.scale)
        theta=np.broadcast_to(self.u,(nz,nu));T=self.ht[None]+(np.pi-self.ht)*self.z[:,None]
        K=[];bad=0
        for ix in np.array_split(np.arange(nu*nz),int(np.ceil(nz*nu/block))):
            _,D,good=world.coefficients(T.ravel()[ix],theta.ravel()[ix]);K.append(D);bad+=int(np.sum(~good))
        if bad:raise RuntimeError(('positive area columns need resolved spatial rays',bad))
        self.D=np.concatenate(K,axis=1).reshape(3,nz,nu,3,2);self.frozen=None
    def phase(self,ph):
        a=np.array([1.,np.cos(ph*np.pi/(2*.86)),np.sin(ph*np.pi/(2*.86))])
        D=np.einsum('j,jznav->znav',a,self.D);raw=np.linalg.norm(np.cross(D[...,0],D[...,1]),axis=-1)
        raw[-1]=0.
        U=cumulative_trapezoid(raw*(np.pi-self.ht),self.z,axis=0,initial=0)
        if np.min(np.diff(U,axis=0))<=0:raise ValueError('singular spatial column')
        M=.5*self.h**2+U[-1];self.numarea=float(TWOPI*M.mean())
        if self.frozen is None:self.frozen=M.mean()
        # Equalize only the tiny discrete total discrepancy, away from the true hard prefix.
        gain=(self.frozen-.5*np.mean(self.h**2))/U[-1].mean();self.gain=float(gain)
        M=.5*self.h**2+gain*U[-1];self.mean=M.mean()
        frac=U/U[-1];self.F=RegularGridInterpolator((self.z,self.uplus),np.column_stack([frac,frac[:,0]]))
        self.M1=make_interp_spline(self.uplus,np.r_[M,M[0]],k=1)
        dense=np.linspace(0,TWOPI,len(self.u)*16+1);self.floorcol=float(self.M1(dense).min())
        self.hu=lambda theta:np.interp(theta%TWOPI,self.uplus,np.r_[self.h,self.h[0]])
        self.rstar=4.325
        # Use the analytic hard latitude volume on the reference. Beyond it a single positive density fills its prescribed deficit.
        tt=np.linspace(2*np.arctan(self.rstar/self.w.scale),np.pi,4097);R=self.w.scale*np.tan(tt/2)
        weight=step((4.40-R)/.075);inner=weight*R*(.5*self.w.scale/np.cos(tt/2)**2)
        outer=(1-weight)*np.sin(tt);coef=(self.mean-.5*self.rstar**2-np.trapezoid(inner,x=tt))/np.trapezoid(outer,x=tt)
        if coef<=0:raise ValueError('insufficient global area')
        right=.5*self.rstar**2+cumulative_trapezoid(inner+coef*outer,tt,initial=0.);self.ref=PchipInterpolator(tt,right)
        # b need only cover the true protected subset, not the entire radial prefix at every angle.
        self.L=.18*min(self.mean-.5*self.rstar**2,np.min(M-.5*self.h**2))
        if self.L<=0:raise ValueError('no free angular column')
        soft=.5*(self.mean+M-np.sqrt((self.mean-M)**2+self.L**2))
        bv=soft-1.6*self.L
        self.b=make_interp_spline(self.uplus,np.r_[bv,bv[0]],k=1)
        self.E=[make_interp_spline(self.uplus,np.r_[k,k[0]],k=1) for k in [self.mean-bv-self.L,M-bv-self.L]]
        self.C=[z.antiderivative() for z in self.E]
        if min(np.min(z(dense)) for z in self.E)<=0:raise ValueError('nonpositive angular speed term')
    def move(self,t,u):
        u=u%TWOPI;R=self.w.scale*np.tan(t/2)
        V=np.where(R<=self.rstar,.5*R**2,self.ref(np.maximum(t,self.ref.x[0])))
        v=u.copy();W=V.copy();mask=V>self.b(u)
        def root(a,b,pred):
            lo=np.zeros_like(a)+a;hi=np.zeros_like(a)+b
            for it in range(46):
                mid=(lo+hi)/2;left=pred(mid);lo=np.where(left,mid,lo);hi=np.where(left,hi,mid)
            return (lo+hi)/2
        if np.any(mask):
            t0=u[mask];e0=self.E[0](t0);b0=self.b(t0);want=V[mask]
            s=root(0*want,1,lambda s:b0+self.L*s+step((s-.1)/.8)*e0<want)
            z=np.clip((s-.1)/.8,0,1);k=2772*z**5*(1-z)**5/.8
            targ=self.L*t0+k*(self.C[0](t0)-self.C[0](0))
            v1=root(t0*0,TWOPI,lambda a:self.L*a+k*(self.C[1](a)-self.C[1](0))<targ)
            v[mask]=v1;W[mask]=self.b(v1)+self.L*s+step(z)*self.E[1](v1)
        h=self.hu(v);b=.5*h*h;low=W<=b;t1=np.empty_like(W)
        t1[low]=2*np.arctan(np.sqrt(np.maximum(0,2*W[low]))/self.w.scale)
        if np.any(~low):
            th=v[~low];target=(W[~low]-b[~low])/(self.M1(th)-b[~low])
            if np.any((target<0)|(target>=1)):raise ValueError(('out of column',float(target.max())))
            z=root(th*0,1,lambda a:self.F(np.column_stack([a,th]))<target)
            t0=2*np.arctan(h[~low]/self.w.scale);t1[~low]=t0+z*(np.pi-t0)
        return t1,v

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());w=json.loads(Path(sys.argv[2]).read_text())['waists'];pg=load_single(sys.argv[3])
    folder=Path(sys.argv[4]);folder.mkdir(parents=True,exist_ok=True)
    world=Physical(pg,w[pg['waist']]);rows=[];j=np.arange(cfg['points'])
    m=np.array([[.2,.13],[-3.7,0.],[-4.285,0.],[2.085,-3.270],[3.27,-2.05]])
    t=np.r_[2*np.arctan(np.linalg.norm(m,axis=1)/world.scale),np.arccos(1-2*(j+.5)/len(j))]
    u=np.r_[np.arctan2(m[:,1],m[:,0]),j*np.pi*(3-np.sqrt(5))]
    mm=(world.scale*np.tan(t/2))[:,None]*np.column_stack([np.cos(u),np.sin(u)])
    dm=np.stack([.5*world.scale/np.cos(t/2)[:,None]**2*np.column_stack([np.cos(u),np.sin(u)]),
                 (world.scale*np.tan(t/2))[:,None]*np.column_stack([-np.sin(u),np.cos(u)])],axis=2)
    for nz,nu in cfg['meshes']:
        c=Columns(world,nz,nu,cfg['block']);old=None;H=cfg['difference']
        np.savez_compressed(folder/('physical-spatial-column-jets-%d.npz'%nz),jets=c.D,hard_radius=c.h,z=c.z,u=c.u)
        for ph in cfg['angles']:
            c.phase(ph)
            t1,v=c.move(t,u+ph);XY,G,ok=world.coefficients(t1,v)
            def diff(dt,du):
                a,b=c.move(t+dt,u+ph+du);d,e=c.move(t-dt,u+ph-du)
                return np.column_stack([a-d,np.arctan2(np.sin(b-e),np.cos(b-e))])/(2*H)
            mat=np.stack([diff(H,0),diff(0,H)],axis=2)
            a=np.array([1.,np.cos(ph*np.pi/(2*.86)),np.sin(ph*np.pi/(2*.86))])
            Y=np.einsum('j,jni->ni',a,XY);D=np.einsum('j,jnai->nai',a,G)@mat
            world.world.ph=ph;f,d=world.world.graph(mm);Y+=f;D+=d@dm
            if not ok.all():raise RuntimeError('unresolved independent ray')
            if old is None:
                old=np.linalg.inv(np.linalg.qr(D)[1])
            sv=np.linalg.svd(D@old,compute_uv=False)**2
            real=coordinate(world.c,m@rotating(ph).T)[0]+f[:len(m)]
            row=dict(mesh=[nz,nu],phase=ph,area=c.numarea,gain=c.gain,min_capacity=c.floorcol,physical_samples=len(t),
                min_jac=float(np.linalg.det(mat).min()),hard_error=float(np.linalg.norm(real-Y[:len(m)],axis=1).max()),
                low=float(sv[:,1].min()),high=float(sv[:,0].max()),area_error=float(np.max(abs(np.sqrt(np.prod(sv,axis=1))-1))))
            rows.append(row);print(json.dumps(row),flush=True);(folder/'actual-area-support-spatial-price.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':main()
