"""Price the actual periodic rolling sphere using an area coordinate and canonical maps of its complementary disk."""
from pathlib import Path
import json,sys

import numpy as np
from scipy.integrate import cumulative_simpson,simpson
from scipy.interpolate import CubicSpline,PchipInterpolator,RegularGridInterpolator
from scipy.special import betainc
from r940_move_the_entire_free_material_sphere_by_a_positive_flow_and_carry_the_physical_offsets import (
    AccurateSpatial,coordinate,load_single,frames,rotating,outer
)

TWOPI=2*np.pi
def unit(v):return v/np.linalg.norm(v,axis=-1)[...,None]
def step(x):return betainc(6,6,np.clip(x,0,1))


class Sphere:
    def __init__(self,pg,w,kind):
        pg['rolling_background']['left']=[-6.688,-6.688];pg['rolling_background']['right']=[5.945,5.945]
        self.world=AccurateSpatial(w,pg,0.)
        self.world.bour.L=0.
        self.c=self.world.c;self.kind=kind;self.a=3.;self.scale=4.
        aa=np.linspace(-np.pi,np.pi,10001)
        s=self.a*np.tan(np.clip(aa,-1.15,1.15));g,T,k=self.c.base(s)
        if kind=='outer':
            g=g+self.c.r*np.stack([T[:,1],-T[:,0]],axis=1);speed=np.ones_like(s)
        else:speed=1/(1+self.c.r*k)
        d=g-self.c.C
        z=d[len(s)//2];self.n=z/np.linalg.norm(z);self.e=np.array([-self.n[1],self.n[0]])
        arg=np.unwrap(np.arctan2(d@self.e,d@self.n));arg-=arg[len(s)//2]
        h=np.linalg.norm(d,axis=1)
        dlon=speed*(d[:,0]*T[:,1]-d[:,1]*T[:,0])/h**2*self.a/np.cos(np.clip(aa,-1.15,1.15))**2
        cutoff=step((np.arctan(5.36/self.a)-abs(aa))/(np.arctan(5.36/self.a)-np.arctan(4.44/self.a)))
        c0=(TWOPI-simpson(cutoff*dlon,x=aa))/simpson(1-cutoff,x=aa);assert c0>0
        vals=cumulative_simpson(cutoff*dlon+c0*(1-cutoff),x=aa,initial=0.);vals-=vals[len(s)//2]
        self.lon=CubicSpline(aa,vals-aa,bc_type='natural')
        self.height=CubicSpline(aa,cutoff*np.log(np.hypot(self.a,s)/h),bc_type='natural')

    def direction(self,t,u):
        t=np.asarray(t);u=np.asarray(u);ref=(t<0)|(t>np.pi);u=np.where(ref,u+np.pi,u);t=np.where(t<0,-t,np.where(t>np.pi,TWOPI-t,t));rr=self.scale*np.tan(t/2)
        w0=rr/(self.a+np.hypot(self.a,rr))
        sw=step((rr-4.43)/.54)
        w=(1-sw)*w0+sw*(rr/self.a)
        d=1+w*w
        A=(1-w*w)/d;B=2*w*np.cos(u)/d;V=2*w*np.sin(u)/d
        lon=np.arctan2(B,A);tau=np.arctanh(np.clip(V,-1+1.e-14,1-1.e-14))
        logw=self.height(lon)
        prop=np.arcsinh(np.exp(logw)*np.sinh(tau))
        tau=tau+step((18-abs(tau))/12)*(prop-tau)
        lon=lon+step((18-abs(tau))/12)*self.lon(lon)
        hc=np.cos(lon)[:,None]*self.n+np.sin(lon)[:,None]*self.e
        c=1/np.cosh(tau)
        return np.stack([hc[:,0]*c,np.tanh(tau),hc[:,1]*c],axis=1)

    def actual(self,t,u):
        v=self.direction(t,u);h=5e-7
        vt=(self.direction(t+h,u)-self.direction(t-h,u))/(2*h)
        vu=(self.direction(t,u+h)-self.direction(t,u-h))/(2*h)
        W=np.stack([vt,vu],axis=2)
        if self.kind=='core':
            X,N,k,A=self.c.ray(v,differential=True);res=np.ones(len(v),bool)
        else:
            X,N,k,A=self.world.radial(v);res=self.world.last_res<1e-7
        D=A@W
        delta=2.**-24;z=-2.45-X[:,0];s=step(z);q=np.clip(z,0,1);sp=2772*q**5*(1-q)**5
        m=(X[:,2]-.91)**2-X[:,1]**2
        dF=np.column_stack([-sp*m,-2*s*X[:,1],2*s*(X[:,2]-.91)])
        X[:,0]+=delta*s*m
        D[:,0]+=delta*(dF[:,None,:]@D)[:,0]
        return X,D,res


def real_density(world,tt,uu,block):
    flat=np.indices((len(tt),len(uu))).reshape(2,-1).T;out=np.zeros(len(flat));bad=0
    for i in range(0,len(flat),block):
        a,b=flat[i:i+block].T;_,g,ok=world.actual(tt[a],uu[b]);bad+=sum(~ok)
        out[i:i+len(a)]=np.linalg.norm(np.cross(g[...,0],g[...,1]),axis=1)
    a=out.reshape(len(tt),len(uu));a[[0,-1]]=0
    return a,int(bad)


class PeriodicClock:
    def __init__(self,world,pg,nr,nu,block):
        self.world=world;self.t=np.linspace(0,np.pi,nr);self.u=np.linspace(0,TWOPI,nu,endpoint=False);self.nu=nu
        t,u=self.t,self.u
        raw,self.failed=real_density(world,t,u,block)
        # Angular area mass on the real stationary surface, tabulated without assuming a round density.
        dt=np.diff(t)[:,None]
        self.mass=np.vstack([0*raw[:1],np.cumsum(.5*dt*(raw[1:]+raw[:-1]),axis=0)])
        total=self.mass[-1];self.M=total.mean();self.area=TWOPI*self.M
        self.mu=RegularGridInterpolator((t,np.r_[u,TWOPI]),np.column_stack([self.mass,self.mass[:,0]]),bounds_error=False,fill_value=None)
        # Positive target density in the material plane, agreeing with R dR on the full protected disk.
        R=world.scale*np.tan(t/2);dr=.5*world.scale/np.cos(t/2)**2;w=step((4.40-R)/.075)
        inner=w*R*dr;outer=(1-w)*np.sin(t)
        int1=np.trapezoid(inner,x=t);int2=np.trapezoid(outer,x=t)
        c=(self.M-int1)/int2;self.c=float(c)
        if c<=0:raise ValueError('discrete radial mass has insufficient capacity')
        # Exact target mass on R<=4.325; positive quadrature thereafter.
        tg=inner+c*outer;P=np.r_[0,np.cumsum(np.diff(t)*(tg[1:]+tg[:-1])/2)]
        self.P=PchipInterpolator(t,P)
        self.M1=CubicSpline(np.r_[u,TWOPI],np.r_[total,total[0]],bc_type='periodic')
        q=self.M1.antiderivative();vp=q(u)-q(0)-self.M*u
        self.p=CubicSpline(np.r_[u,TWOPI],np.r_[vp,vp[0]],bc_type='periodic')
        # Each angular column above the compact swept disk has positive spare area.
        th=np.arange(561)*.86/560;angles=u[:,None]-th[None,:]
        P=np.array(pg['material_vertices_ccw']);e=np.roll(P,-1,axis=0)-P
        normals=np.column_stack([e[:,1],-e[:,0]]);h=np.sum(normals*P,axis=1)
        dots=normals[:,0,None,None]*np.cos(angles)+normals[:,1,None,None]*np.sin(angles)
        radius=np.min(np.where(dots>0,h[:,None,None]/np.maximum(dots,1e-12),1.e6),axis=0)
        sec=(angles-np.pi+np.pi)%TWOPI-np.pi
        radius=np.maximum(radius,np.where((sec>=-.924)&(sec<=.064),4.31,0.))
        ang=(angles+.43+np.pi)%TWOPI-np.pi;disc=.36**2-3.68**2*np.sin(ang)**2
        radius=np.maximum(radius,np.where((disc>=0)&(np.cos(ang)>0),3.68*np.cos(ang)+np.sqrt(np.maximum(0,disc)),0))
        self.gap=float(np.min(np.minimum(total,self.M)-.5*np.max(radius,axis=1)**2))
        # A finite chart can reveal inadequate resolution or an unnecessarily narrow free angular column.
        self.width=max(.025,min(1.4,.50*self.gap))
        self.tg=tg
        # Change the latitude wedge areas with two monotone scalar inversions.
        # The comparison latitude volumes coincide exactly in the underlying area construction.
        d=max(.0001,.18*min(max(0.,self.gap),self.M,total.min()))
        soft=(self.M+total-np.sqrt((self.M-total)**2+d*d))/2
        b=np.maximum(0,soft-2*d)
        self.b=CubicSpline(np.r_[u,TWOPI],np.r_[b,b[0]],bc_type='periodic')
        self.length=d
        self.Me=[CubicSpline(np.r_[u,TWOPI],np.r_[m,m[0]],bc_type='periodic') for m in
                 [np.full(nu,self.M)-b-d,total-b-d]]
        self.Ce=[z.antiderivative() for z in self.Me]

    def lookup_mass(self,t,u):
        return self.mu(np.column_stack([t,np.mod(u,TWOPI)]))

    def move(self,t,u,iterations):
        A=self.P(t);u=u%TWOPI;v=u.copy();W=A.copy()
        mask=A>self.b(u)
        if np.any(mask):
            U=A[mask];theta=u[mask];base=self.b(theta);L=self.length;E0=self.Me[0](theta)
            lo=np.zeros_like(U);hi=lo+1
            for _ in range(39):
                s=(lo+hi)/2;left=base+s*L+step((s-.1)/.8)*E0<U
                lo=np.where(left,s,lo);hi=np.where(left,hi,s)
            s=(lo+hi)/2;zp=np.clip((s-.1)/.8,0,1)
            B=step(zp);Bprime=2772*zp**5*(1-zp)**5/.8
            target=L*theta+Bprime*(self.Ce[0](theta)-self.Ce[0](0))
            lo=np.zeros_like(U);hi=lo+TWOPI
            for _ in range(39):
                z=(lo+hi)/2;left=L*z+Bprime*(self.Ce[1](z)-self.Ce[1](0))<target
                lo=np.where(left,z,lo);hi=np.where(left,hi,z)
            vu=(lo+hi)/2
            v[mask]=vu;W[mask]=self.b(vu)+s*L+B*self.Me[1](vu)
        lo=np.zeros_like(t);hi=lo+np.pi
        for j in range(39):
            m=(hi+lo)/2
            left=self.lookup_mass(m,v)<W
            lo=np.where(left,m,lo);hi=np.where(left,hi,m)
        return (lo+hi)/2,v,W


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());ws=json.loads(Path(sys.argv[2]).read_text())['waists']
    pg=load_single(sys.argv[3]);out=Path(sys.argv[4]);out.mkdir(parents=True,exist_ok=True)
    world=Sphere(pg,ws[pg['waist']],cfg['ray']);rows=[]
    for nr,nu,steps in cfg['meshes']:
        clock=PeriodicClock(world,pg,nr,nu,cfg['block'])
        j=np.arange(cfg['points']);t=np.arccos(1-2*(j+.5)/len(j));u=(j*np.pi*(3-np.sqrt(5)))%TWOPI
        # Include actual protected rays up to the end of the attached saddle.
        m=np.array([[0.2,.13],[-3.7,0],[-4.285,0],[2.085,-3.270],[3.27,-2.05]])
        t=np.r_[2*np.arctan(np.linalg.norm(m,axis=1)/world.scale),t];u=np.r_[np.arctan2(m[:,1],m[:,0]),u]
        def at(t,u,ph):
            v=u+ph
            tr,ur,_=clock.move(t,v,steps)
            X,G,valid=world.actual(tr,ur)
            # Explicit graphs in the fixed material coordinates; the curved Bour strip has been removed.
            mm=np.column_stack([np.cos(u),np.sin(u)])*(world.scale*np.tan(t/2))[:,None]
            src=world.world;src.ph=ph
            f,g=src.graph(mm)
            return X+f,valid
        allph=[];old=None;h=cfg['difference']
        for ph in cfg['angles']:
            stack=[at(t+dt,u+du,ph) for dt,du in [(0,0),(h,0),(-h,0),(0,h),(0,-h)]]
            X=stack[0][0];D=np.stack([(stack[1][0]-stack[2][0])/(2*h),(stack[3][0]-stack[4][0])/(2*h)],axis=2)
            if old is None:
                old=np.linalg.pinv(np.linalg.qr(D)[1],rcond=1.e-12)
            sv=np.linalg.svd(D@old,compute_uv=False)**2
            good=np.logical_and.reduce([q[1] for q in stack])
            hardv=m@rotating(ph).T
            target=coordinate(world.c,hardv)[0]+world.world.graph(m)[0]
            hard=float(np.max(np.linalg.norm(X[:len(m)]-target,axis=1)))
            row=dict(phase=ph,valid=int(sum(good)),n=len(t),hard_position_error=hard,low=float(sv[good,1].min()),high=float(sv[good,0].max()),
                     area_error=float(np.max(abs(np.sqrt(np.prod(sv[good],axis=1))-1))),p90=float(np.quantile(np.max(abs(np.log(np.maximum(sv[good],1e-300))),axis=1),.9)))
            allph.append(row);print(json.dumps(row),flush=True)
        summary=dict(mesh=[nr,nu,steps],sampled_area=clock.area,unresolved_rays=clock.failed,angular_free_mass=clock.gap,layer_width=clock.width,rows=allph)
        rows.append(summary);print(json.dumps({k:x for k,x in summary.items() if k!='rows'}),flush=True)
        np.savez_compressed(out/('periodic-latitude-mass-%d.npz'%nr),meridian=clock.t,angle=clock.u,integral=clock.mass,radial_density=clock.tg)
        (out/'global-periodic-clock-audit.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':main()
