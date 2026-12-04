"""Shoot the intrinsic geodesics of a specified nonconvex wide world from its entire lower circle."""
import numpy as np
from scipy.interpolate import BPoly

def dot(a,b):return np.sum(a*b,axis=-1)
def length(a):return np.linalg.norm(a,axis=-1)

class Table:
    def __init__(self,world,n):
        self.world=world;ph=2*np.pi*np.arange(n)/n;d=world.data(ph)
        raw=np.concatenate((d['co'],d['amp'][None],d['Z'][None],d['D'][None]))
        traces=np.moveaxis(raw,2,0).transpose(0,2,1).copy();traces[:,2]*=2
        vals=np.concatenate((traces,traces[:1]))
        self.poly=BPoly.from_derivatives(np.linspace(0,2*np.pi,n+1),vals)
    def field(self,x,phi):
        x=np.asarray(x);u=np.mod(phi,2*np.pi);states=[self.poly(u,nu=j) for j in range(3)]
        values=[]
        for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            a=states[j];values.append(np.einsum('ni,ni->n',self.world.base(x,i),a[:,:-3])+self.world.B(x,i)*a[:,-3])
        R,Rx,Ru,Rxx,Rxu,Ruu=values
        e=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)));v=np.column_stack((-np.sin(u),np.cos(u),np.zeros_like(u)))
        Z0,Z1,Z2=[s[:,-2]+x*s[:,-1] for s in states];D,Dp=states[0][:,-1],states[1][:,-1]
        f=np.stack((R[:,None]*e,Rx[:,None]*e,Ru[:,None]*e+R[:,None]*v,Rxx[:,None]*e,
                    Rxu[:,None]*e+Rx[:,None]*v,(Ruu-R)[:,None]*e+2*Ru[:,None]*v))
        for i,z in ((0,Z0),(1,D),(2,Z1),(4,Dp),(5,Z2)):f[i,:,2]=z
        return f
    def geometry(self,x,phi):
        f=self.field(x,phi);T,U=f[1:3]
        E,F,G=dot(T,T),dot(T,U),dot(U,U);det=E*G-F*F
        if np.min(det)<=1e-12:raise ArithmeticError('Degenerate physical interval in the intrinsic shooting chart')
        N=np.cross(U,T)/np.sqrt(det)[:,None]
        a,b,c=np.einsum('kni,ni->kn',f[3:],N)
        t,u=np.einsum('kni,ni->kn',f[3:],T),np.einsum('kni,ni->kn',f[3:],U)
        gamma=np.stack(((G*t-F*u)/det,(E*u-F*t)/det),axis=-1).transpose(1,0,2)
        return f,E,F,G,(a*c-b*b)/det,gamma
    def rhs(self,state):
        f,E,F,G,K,gam=self.geometry(np.clip(state[:,0],0.,1.),state[:,1]);v,w=state[:,2:4].T
        acc=-np.einsum('nj,njk->nk',np.stack((v*v,2*v*w,w*w),axis=1),gam)
        return np.column_stack((v,w,acc,state[:,5],-K*state[:,4]))
    def launch(self,u):
        ph,Z=self.world.P.material(u);p=ph[0,0];f,E,F,G,_,_=self.geometry(np.zeros_like(u),p)
        a=(E-F*F/G)**-.5;b=-a*F/G;T=f[1]*a[:,None]+f[2]*b[:,None]
        j=np.sqrt(G)*ph[0,1];q=-dot(f[5],T)*j/G
        data=self.world.data(p);xt=(Z[1,0]-data['Z'][1]*ph[1,0])/data['D'][0]
        Tang=xt[:,None]*f[1]+ph[1,0,:,None]*f[2];norm=length(Tang)
        return np.column_stack((np.zeros_like(u),p,a,b,j,q)),float(max(length(T-Tang/norm[:,None])))
    def compare_direct(self,n):
        phi=2*np.pi*(np.arange(n)+.371)/n
        xs=np.unique(np.r_[0,.019,.06122449,.127,.349,.593,.811,.961,1])
        raw=self.world.evaluate(xs,phi)[0]
        arr=np.stack([self.field(np.full(n,x),phi) for x in xs],axis=1)
        return np.max(abs(raw-arr),axis=(1,2,3)).tolist()

def interpolate_step(a,b,f,g,h,t):
    t=t[:,None];return (1-3*t*t+2*t**3)*a+(3*t*t-2*t**3)*b+h*(t-2*t*t+t**3)*f+h*(-t*t+t**3)*g

def shoot(table,n,steps,maxlen,shift):
    u=2*np.pi*(np.arange(n)+shift)/n;Y,hard_start=table.launch(u)
    step=maxlen/steps;flag=np.zeros(n,int);hit=np.full(n,np.nan);turn=np.zeros(n,bool)
    initial=Y.copy();samples=[Y.copy()];alive=[np.ones(n,bool)];greatest_drift=0.
    for t in range(steps):
        idx=np.flatnonzero(flag==0)
        if len(idx):
            a=Y[idx];k1=table.rhs(a);k2=table.rhs(a+step*k1/2);k3=table.rhs(a+step*k2/2);k4=table.rhs(a+step*k3)
            b=a+step*(k1+2*k2+2*k3+k4)/6;end=table.rhs(b)
            fraction=np.ones(len(a));code=np.zeros(len(a),int)
            for j,bound,sign,label in ((0,1.,1,1),(0,0.,-1,-1),(4,0.,-1,-2)):
                trial=(sign*(b[:,j]-bound)>=0)&(sign*(b[:,j]-a[:,j])>0)
                yes=np.flatnonzero(trial)
                if not len(yes):continue
                low=np.zeros(len(yes));high=np.ones(len(yes))
                for _ in range(30):
                    mid=(low+high)/2
                    s=interpolate_step(a[yes],b[yes],k1[yes],end[yes],step,mid)[:,j]
                    up=sign*(s-bound)>=0;high=np.where(up,mid,high);low=np.where(up,low,mid)
                take=high<fraction[yes]+1e-14;chosen=yes[take];fraction[chosen]=high[take];code[chosen]=label
            b=interpolate_step(a,b,k1,end,step,fraction)
            _,E,F,G,_,_=table.geometry(np.clip(b[:,0],0.,1.),b[:,1]);v,w=b[:,2:4].T
            speed=np.sqrt(E*v*v+2*F*v*w+G*w*w);greatest_drift=max(greatest_drift,float(max(abs(speed-1))))
            turn[idx]|=(a[:,2]>0)&(b[:,2]<=0);Y[idx]=b;flag[idx]=code
            stopped=code!=0;hit[idx[stopped]]=(t+fraction[stopped])*step
        samples.append(Y.copy());alive.append(flag==0)
    samples=np.array(samples);alive=np.array(alive);right,_=table.world.Q.material(u)
    endpoint=right[0,0];angle=np.angle(np.exp(1j*(Y[:,1]-endpoint)));ok=flag==1
    tangent=np.full(n,np.nan)
    if np.any(ok):
        _,E,F,G,_,_=table.geometry(np.ones(sum(ok)),Y[ok,1]);v,w=Y[ok,2:4].T
        tangent[ok]=(F*v+G*w)/np.sqrt(G)/np.sqrt(E*v*v+2*F*v*w+G*w*w)
    common=[]
    for f in (.10,.25,.40,.55,.70,.85,1.,1.15,1.30):
        j=min(steps,round(f/step))
        if np.all(alive[j]):
            lo,hi=float(min(samples[j,:,4])),float(max(samples[j,:,4]))
            common.append(dict(arclength=j*step,minimum=lo,maximum=hi,relative_squared_spread=(hi*hi-lo*lo)/(hi*hi+lo*lo)))
    report=dict(rays=n,arclength_step=step,exit_right=int(sum(ok)),exit_left=int(sum(flag==-1)),focal=int(sum(flag==-2)),still_inside=int(sum(flag==0)),
        first_focal=float(np.nanmin(hit[flag==-2])) if np.any(flag==-2) else None,
        arriving_length=[float(min(hit[ok])),float(max(hit[ok]))] if np.any(ok) else None,
        maximum_arrival_azimuth_error=float(max(abs(angle[ok]))) if np.any(ok) else None,
        maximum_arrival_tangential_component=float(max(abs(tangent[ok]))) if np.any(ok) else None,
        start_hard_tangent_discrepancy=hard_start,turn_count=int(sum(turn)),speed_drift=greatest_drift,whole_equal_arclengths=common)
    return report,dict(u=u,state=samples,alive=alive,flag=flag,hit=hit,end_angular_error=angle,end_tangential_component=tangent,initial=initial)
