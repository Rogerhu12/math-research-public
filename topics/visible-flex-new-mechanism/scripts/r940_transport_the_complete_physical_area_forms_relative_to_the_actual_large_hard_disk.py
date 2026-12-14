"""Relative, non-PDE area transport and independent shear prices on the actual two physical return disks."""
import json
import os
from pathlib import Path
import numpy as np
from r940_actual_marked_parabolic_initial_sphere_and_protected_polar_output_positions import Initial,Moving,jet,TARGET

PI=np.pi

def density(obj,s,y):
    out=[]
    for batch in np.array_split(np.arange(len(s)),max(1,len(s)//4200)):
        v=np.arcsin(np.clip(y[batch],-.99999999999,.99999999999))
        _,u,w,_=jet(obj,s[batch],v)
        out.append(np.linalg.norm(np.cross(u,w),axis=1))
    return np.concatenate(out)


def protect(s,y):
    v=np.arcsin(np.clip(y,-1.,1.))
    c=1.383+.323*np.exp(-(v/.185)**4)
    return (np.abs(s/c)**256+np.abs(v/1.009)**256)**(1/256)<1.015


class Transport:
    def __init__(self,old,obj,n,m):
        self.n=n;self.m=m;self.ds=PI/n;self.dy=2./m
        self.xgrid=np.linspace(0,PI,n+1);self.ygrid=np.linspace(-1,1,m+1)
        S,Y=np.meshgrid(self.xgrid,self.ygrid)
        def table(o):
            z=density(o,S.ravel(),Y.ravel()).reshape(S.shape)
            z[0,:]=np.mean(z[0]);z[-1,:]=np.mean(z[-1])
            return z
        self.old=table(old)
        area=lambda d:2*np.trapezoid(np.trapezoid(d,dx=self.ds,axis=1),dx=self.dy)
        self.area0=area(self.old)
        self.new=table(obj)
        self.area1=area(self.new)
        self.length_adjust=0.
        # Compensate the quadrature mass only on strictly free nodes.
        # Multiplicative correction keeps every tabulated density positive.
        hard=protect(S,Y)
        raw=self.new.copy()
        raw[hard]=self.old[hard]
        w=np.minimum(1.,np.maximum((S-1.75)/.35,0.)**2)
        w[hard]=0.
        from scipy.optimize import brentq
        mu=brentq(lambda a:area(raw*np.exp(a*w))-self.area0,-10.,10.)
        self.f=self.old-raw*np.exp(mu*w)
        self.remap_adjust=float(np.max(np.abs(self.f-(self.old-self.new))))
        if np.min(raw*np.exp(mu*w))<=0.:raise ArithmeticError('nonpositive target area table')
        row=self.ds*(self.f[:,:-1]+self.f[:,1:])/2
        self.primitive=np.concatenate([np.zeros((m+1,1)),np.cumsum(row,axis=1)],axis=1)
        self.M=self.primitive[:,-1]
        self.H=np.r_[0.,np.cumsum(self.dy*(self.M[:-1]+self.M[1:])/2)]
        if abs(self.H[-1])>1.e-9:raise ArithmeticError('uncancelled full flux')
        self.H[-1]=0.

    def field(self,t,s,y):
        # Mirror extension around s=0,pi also supplies the finite differences there.
        ang=(s+PI)%(2*PI)-PI
        sign=np.where(ang>=0,1.,-1.)
        a=np.abs(ang);yp=np.clip(y,-1.,1.)
        i=np.minimum(np.floor(a/self.ds).astype(int),self.n-1)
        j=np.minimum(np.floor((yp+1)/self.dy).astype(int),self.m-1)
        x=a/self.ds-i
        v=(yp+1)/self.dy-j
        def along_y(table,slots):
            return (1-v)*table[j,slots]+v*table[j+1,slots]
        f0=along_y(self.f,i);f1=along_y(self.f,i+1)
        dd=(1-x)*f0+x*f1
        den=(1-x)*along_y(self.old,i)+x*along_y(self.old,i+1)-t*dd
        af=along_y(self.primitive,i)+self.ds*x*(f0+.5*x*(f1-f0))
        M=(1-v)*self.M[j]+v*self.M[j+1]
        H=self.H[j]+self.dy*v*(self.M[j]+.5*v*(self.M[j+1]-self.M[j]))
        sb=self.back
        w=np.clip((a-sb)/(PI-sb),0.,1.)
        k=8*np.sin(PI*w/2)**4/(3*(PI-sb))
        K=w-4*np.sin(PI*w)/(3*PI)+np.sin(2*PI*w)/(6*PI)
        h=np.clip((np.abs(yp)-.865)/.10,0.,1.)
        mix=h**3*(10+h*(-15+6*h))
        dmix=np.sign(yp)*30*h*h*(1-h)**2/.10
        ky=dmix*(a/PI-K)
        k=(1-mix)*k+mix/PI;K=(1-mix)*K+mix*a/PI
        return sign*(af-K*M-ky*H)/den,k*H/den

    def advect(self,s,y,steps):
        s=s.copy();y=y.copy();h=1./steps
        for i in range(steps):
            t=i*h
            a,b=self.field(t,s,y)
            c,d=self.field(t+h/2,s+h*a/2,y+h*b/2)
            e,f=self.field(t+h/2,s+h*c/2,y+h*d/2)
            g,k=self.field(t+h,s+h*e,y+h*f)
            s+=h*(a+2*c+2*e+g)/6
            y+=h*(b+2*d+2*f+k)/6
            if np.max(np.abs(y))>=1.:
                raise ArithmeticError('step left the sphere chart; increase RK substeps')
        return s,y


def prices(old,obj,solver,s,y,steps):
    vs=np.arcsin(y);cv=np.cos(vs)
    h=2.e-5
    xx=np.tile(s,5);yy=np.tile(y,5);N=len(s)
    xx[N:2*N]+=h;xx[2*N:3*N]-=h
    yy[3*N:4*N]+=h;yy[4*N:]-=h
    u,z=solver.advect(xx,yy,steps)
    un=u[:N];zn=z[:N]
    AA=(u[N:2*N]-u[2*N:3*N])/(2*h);BB=(u[3*N:4*N]-u[4*N:])/(2*h)
    CC=(z[N:2*N]-z[2*N:3*N])/(2*h);DD=(z[3*N:4*N]-z[4*N:])/(2*h)
    vn=np.arcsin(zn);cn=np.cos(vn)
    _,U,V,positive=jet(obj,un,vn)
    u1=(cn*AA/cv)[:,None]*U+(CC/(cn*cv))[:,None]*V
    v1=(cn*cv*BB)[:,None]*U+(cv*DD/cn)[:,None]*V
    _,u0,v0,_=jet(old,s,vs)
    dot=lambda u,w:(u*w).sum(1)
    E0,F0,G0=dot(u0,u0),dot(u0,v0),dot(v0,v0)
    E,F,G=dot(u1,u1),dot(u1,v1),dot(v1,v1)
    area=np.sqrt(E0*G0-F0*F0)
    x=E/E0-1;w=(F-E*F0/E0)/area;z=(G-2*F*F0/E0+E*(F0/E0)**2)*E0/(area**2)-1
    err=(np.abs(x+z)+np.hypot(x-z,2*w))/2
    ratio=np.sqrt(np.maximum(0,E*G-F*F))/area
    i=np.argmax(err)
    return dict(peak=float(err[i]),peak_at=[s[i],y[i]],rms=float(np.sqrt(np.mean(x*x+z*z+2*w*w))),
                jac_min=float((AA*DD-BB*CC).min()),normal_radial_min=float(positive.min()),
                area_ratio_q=np.quantile(ratio,[0.,.01,.1,.5,.9,.99,1.]).tolist(),
                median_abs_area_error=float(np.median(np.abs(ratio-1))),
                p99_abs_area_error=float(np.quantile(np.abs(ratio-1),.99)),
                hard_shift=float(np.max(np.where(protect(s,y),np.hypot(un-s,zn-y),0.))))


def main():
    pose=int(os.environ['POSE']);old=Initial(1600);obj=Moving(pose)
    rows=[]
    for n,m in [(192,128),(384,256)]:
        solver=Transport(old,obj,n,m)
        sx=(np.arange(91)+.394)*PI/91;yv=-1+2*(np.arange(61)+.638)/61
        S,Y=np.meshgrid(sx,yv);s=S.ravel();y=Y.ravel()
        for back in [1.78,2.05]:
            solver.back=back
            result=prices(old,obj,solver,s,y,350 if n==192 else 420)
            info=dict(pose=pose,table=[n,m],back=back,area0=solver.area0,area1=solver.area1,
                      length=float(obj.length),length_adjust=float(solver.length_adjust),
                      density_adjust=float(solver.remap_adjust),validation=result)
            rows.append(info);print('TRUE_RELATIVE_AREA_TRANSPORT',json.dumps(info),flush=True)
    Path('relative-area-flow.json').write_text(json.dumps(rows,indent=2))

if __name__=='__main__':
    main()
