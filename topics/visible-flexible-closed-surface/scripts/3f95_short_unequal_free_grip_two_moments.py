"""Two moment closure on the entire exact-G strip with a freely registered holding rectangle."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('joint',HERE/'3f95_short_unequal_joint_turning_positions.py')
J=importlib.util.module_from_spec(spec);spec.loader.exec_module(J)
X=J.X;N=X.N;SHAPE=J.SHAPE;SCALE=J.SCALE


def smoother(t):
    z=t.clip(0.,1.)
    return z**3*(10-15*z+6*z**2),30*z*z*(1-z)**2*((t>=0)&(t<=1))


class Rule(J.Rule):
    def __init__(self,seed,x,y,order):
        # Add every new exact join, including the asymmetric plateau-preserving turn basis.
        h=seed.H_CENTER;w=seed.WIDTH
        from types import SimpleNamespace
        inp=SimpleNamespace(**vars(seed))
        inp.Y_KNOTS=np.unique(np.r_[seed.Y_KNOTS,h+np.array([-.0022,-.0002,.0002,.0022]),3*w,-3*w])
        super().__init__(inp,x,y,order)
        self.rad=[list(self.rder),[]]
        for i in range(3):
            even=self.rder[i]*np.sign(self.x)[:,None]
            self.rad[1].append(np.column_stack((np.full(len(self.x),float(i==0)),even[:,:-1])))
        yy=self.all_y;z=(yy-h)
        k,kd=smoother((abs(z)-.0002)/.002)
        b=z*k;bd=k+abs(z)*kd/.002
        edge=4*w;n=np.arange(1,X.NY+1)[None,:];freq=np.ceil(n/2)*np.pi/edge
        odd=(n.astype(int)%2)==1
        v=b[:,None]*freq
        f=np.where(odd,np.sin(v),np.cos(v)-1.)
        fd=np.where(odd,np.cos(v),-np.sin(v))*freq*bd[:,None]
        u=yy/edge;win=np.maximum(0.,1-u*u)
        self.turn=f*win[:,None]**3
        self.turn_y=fd*win[:,None]**3+f*(-6*u*win**2/edge)[:,None]
        gate,gated=smoother(4-abs(yy)/w)
        self.h=gate[None,:];self.hy=(-gated*np.sign(yy)/w)[None,:]
        self.last=None

    def data(self,t,gg):
        wd,xd=self.native(t)[1:]
        zc=np.einsum('hilt,t->hil',self.coefficient,J.time(t))*SCALE[:,None,None]
        def a(i,j,bg,knots=False):
            q=(self.rad[i][j]@zc[i])@bg.T
            return q[:,self.ordered:] if knots else q
        w,wx,wxx,wy=tuple(h+a(0,i,self.yder[j]) for h,(i,j) in zip(wd,((0,1),(1,1),(2,1),(0,2))))
        xx,Xx,Xxx=tuple(h+a(0,i,self.yder[0],True) for i,h in enumerate(xd))
        vb,vyb=N.turning(self,t)
        v=vb+a(1,0,self.turn);vx=a(1,1,self.turn);vxx=a(1,2,self.turn);vy=vyb+a(1,0,self.turn_y)
        h=self.h;z=gg[0]-w*w
        L=np.sqrt(1+z);Lm=z/(1+L)
        Lx=(gg[1]/2-w*wx)/L;Lxx=(gg[2]/2-wx*wx-w*wxx-Lx**2)/L;Ly=(gg[3]/2-w*wy)/L
        k=self.ordered;amp=self.a;active=amp>0
        def av(f):return np.einsum('nk...,k->n...',f[:,:k],self.w)
        # beta and gamma are scaled by a. The two residuals are divided by a^2 and a, respectively.
        beta=np.full(amp.shape,self.seed.THETA);gamma=np.zeros_like(amp)
        for i in np.flatnonzero(active):
            ai=amp[i];vi=v[i,:k];hi=h[0,:k];li=L[i,:k];lw=self.w*li
            z0=np.array([self.seed.THETA,0.])
            def residual(z0):
                p=ai*(z0[0]*vi+z0[1]*hi)
                rr=np.array((self.w@(Lm[i,:k]/(ai*ai))-2*lw@((np.sin(p/2)/ai)**2),lw@(np.sin(p)/ai)))
                ss=-lw*np.sin(p)/ai;cc=lw*np.cos(p)
                mat=np.array(((ss@vi,ss@hi),(cc@vi,cc@hi)))
                return rr,mat
            for j in range(12):
                rr,mat=residual(z0)
                if max(abs(rr))<1e-16:break
                dz=np.linalg.solve(mat,rr);z0-=dz
                if max(abs(dz))<3e-16:break
            rr,mat=residual(z0)
            if max(abs(rr))>5e-14 or not (.01<z0[0]<.12 and abs(z0[1])<.09):
                raise ArithmeticError(('two moments',self.x[i],t,rr,z0))
            beta[i],gamma[i]=z0
        lam=(amp*beta)[:,None];chi=(amp*gamma)[:,None];psi=lam*v+chi*h
        co=np.cos(psi);sn=np.sin(psi)
        e=np.stack((co,sn),axis=-1);n=np.stack((-sn,co),axis=-1)
        A=av(L*v*sn);B=av(L*h*sn);C=av(L*v*co);D=av(L*h*co)
        def solve(f,g):
            shape=(-1,)+(1,)*(f.ndim-1);aa,bb,cc,dd=[b[active].reshape(shape) for b in (A,B,C,D)]
            det=aa*dd-bb*cc;u=np.zeros_like(f);z=np.zeros_like(g)
            u[active]=(dd*f[active]-bb*g[active])/det;z[active]=(aa*g[active]-cc*f[active])/det
            return u,z
        part=lam*vx
        lx,cx=solve(av(Lx*co-L*sn*part),-av(Lx*sn+L*co*part))
        lx=lx[:,None];cx=cx[:,None];psix=lx*v+cx*h+part
        part=2*lx*vx+lam*vxx
        rhs0=Lxx-L*psix**2;rhs1=2*Lx*psix+L*part
        lxx,cxx=solve(av(rhs0*co-rhs1*sn),-av(rhs0*sn+rhs1*co))
        psixx=lxx[:,None]*v+cxx[:,None]*h+part;psiy=lam*vy+chi*self.hy
        def vt(a,b):return a[:,:,None]*e+b[:,:,None]*n
        U=vt(L,0*L);Ux=vt(Lx,L*psix);Uxx=vt(Lxx-L*psix**2,2*Lx*psix+L*psixx)
        xy=self.spline_primitive(np.concatenate((U[:,:k],Ux[:,:k],Uxx[:,:k]),axis=-1))[:,k:]
        xy[:,:,0]-=4*self.seed.WIDTH
        def vec(a,b):return np.concatenate((a[:,:,None],b),axis=-1)[:,self.knot_id]
        knots=k+np.arange(len(self.knots))
        field=(vec(xx,xy[:,:,:2]),vec(Xx,xy[:,:,2:4]),vec(w[:,knots],U[:,knots]),
               vec(Xxx,xy[:,:,4:]),vec(wx[:,knots],Ux[:,knots]),vec(wy[:,knots],vt(Ly,L*psiy)[:,knots]))
        closure=float(np.max(abs(xy[:,-1,:]-np.array([4*self.seed.WIDTH,0,0,0,0,0]))))
        if closure>1.1e-9:raise ArithmeticError(('six-jet closure',closure))
        self.state=(v,vx,lam,lx,psix,w,wx,L,Lx,sn,co,e,n,solve,av)
        self.last=(beta,gamma,closure)
        return field,beta

    def response(self):
        v,vx,lam,lx,px,w,wx,L,Lx,sn,co,e,n,solve,av=self.state
        h=self.h;k=self.ordered;idx=k+self.knot_id
        Mx=[av(((Lx*v+L*vx)*sn+L*v*co*px)),av(Lx*h*sn+L*h*co*px),
            av((Lx*v+L*vx)*co-L*v*sn*px),av(Lx*h*co-L*h*sn*px)]
        dl=-(w/L)[:,:,None]*self.yder[1][None,:,:];dlx=-(wx/L-w*Lx/L**2)[:,:,None]*self.yder[1][None,:,:]
        def make(d,dx,f,first,firsty):
            q0=lam[:,:,None]*f; q0x=lx[:,:,None]*f
            rr=d*co[:,:,None]-(L*sn)[:,:,None]*q0
            zz=-(d*sn[:,:,None]+(L*co)[:,:,None]*q0)
            u,z=solve(av(rr),av(zz))
            rrx=dx*co[:,:,None]-d*(sn*px)[:,:,None]-(Lx*sn+L*co*px)[:,:,None]*q0-(L*sn)[:,:,None]*q0x
            zzx=-dx*sn[:,:,None]-d*(co*px)[:,:,None]-(Lx*co-L*sn*px)[:,:,None]*q0-(L*co)[:,:,None]*q0x
            ux,zx=solve(av(rrx)-Mx[0][:,None]*u-Mx[1][:,None]*z,av(zzx)-Mx[2][:,None]*u-Mx[3][:,None]*z)
            q=u[:,None,:]*v[:,:,None]+z[:,None,:]*h[:,:,None]+q0
            qx=ux[:,None,:]*v[:,:,None]+u[:,None,:]*vx[:,:,None]+zx[:,None,:]*h[:,:,None]+q0x
            def rotated(x,y):
                return x[:,:,:,None]*e[:,:,None,:]+y[:,:,:,None]*n[:,:,None,:]
            yy=rotated(d,L[:,:,None]*q)
            mixed=rotated(dx-(L*px)[:,:,None]*q,d*px[:,:,None]+Lx[:,:,None]*q+L[:,:,None]*qx)
            def prim(a):return self.spline_primitive(a[:,:k].reshape(len(self.x),k,X.NY*2))[:,idx].reshape(len(self.x),len(idx),X.NY,2)
            def pack(x,s):return np.concatenate((np.broadcast_to(x,s.shape[:-1])[...,None],s),axis=-1)
            return np.array((pack(first,prim(yy)),pack(0.,prim(mixed)),pack(firsty,yy[:,idx])))
        zeros=np.zeros_like(dl)
        return np.stack((make(dl,dlx,0.,self.yder[0][idx][None,:,:],self.yder[1][idx][None,:,:]),
                         make(zeros,zeros,self.turn[None,:,:],0.,0.)),axis=1)


class Grid(J.Grid):
    def __init__(self,*args):
        super().__init__(*args);self.rule=Rule(args[0],self.x,self.y,args[-1])
        self.gg=self.rule.target()
        if self.gg.shape[2]!=self.rule.all_y.size:raise ValueError('material moment integration layout')


def jac_site(R,t,indices,field):
    r,rx,ry=R.response();ii,jj=indices
    V,U=field[1][indices],field[2][indices];rows=[]
    for j in range(2):
        b=R.rad[j][0][ii,:,None,None];bd=R.rad[j][1][ii,:,None,None]
        dv=bd*r[j,ii,jj][:,None,:,:]+b*rx[j,ii,jj][:,None,:,:];du=b*ry[j,ii,jj][:,None,:,:]
        rows.append(np.stack((2*np.einsum('sc,silc->sil',V,dv),np.einsum('sc,silc->sil',V,du)+np.einsum('sc,silc->sil',U,dv),
                              2*np.einsum('sc,silc->sil',U,du)),axis=1)*SCALE[j])
    return np.stack(rows,axis=2)[:,:,:,:,:,None]*J.time(t)


def grip(seed,co,t):
    yy=np.array([.00465,.00485,.00505]);xx=np.array([-.1109999,-.001,.1109999])
    R=Rule(seed,xx,yy,12);R.coefficient=co;j,_=R.phase(t,R.target())
    p=j[0];cen=p[1,1].copy();cen[0]=0
    u=j[2][1,1];angle=float(np.arctan2(u[2],u[1]))
    pp=p-cen;Y=pp[:,:,1].copy();Z=pp[:,:,2].copy()
    pp[:,:,1]=np.cos(angle)*Y+np.sin(angle)*Z+.00485
    pp[:,:,2]=-np.sin(angle)*Y+np.cos(angle)*Z
    target=np.zeros_like(pp);target[:,:,0]=xx[:,None];target[:,:,1]=yy
    return dict(delta=float(abs(pp-target).max()),angle=angle,center=cen.tolist())


def endcheck(seed,coef):
    a,b=[grip(seed,coef,t) for t in (0.,np.pi)]
    if a['angle']<b['angle']:a,b=b,a
    d=a['angle']-b['angle']
    held=(.699-a['center'][1])*np.sin(d)-2*.114028237*(1-np.cos(d))+a['center'][2]*np.cos(d)-b['center'][2]
    return dict(first=a,second=b,held_support=float(held))


def fixture():
    s=N.Surface(12).s;xx=np.array([-.31,-.251,-.167,0,.167,.251,.31]);yy=np.array([-.029,-.0194,-.0077,0,.00485,.0096,.0194,.031311])
    rr=Rule(s,xx,yy,12);gg=rr.target();t=.74
    c=np.zeros(SHAPE);c[0,2,3,0]=.47;c[1,0,3,1]=.61;c[1,4,2,2]=-.37;rr.coefficient=c
    field,bt=rr.phase(t,gg);ix=np.indices((len(xx),len(yy)));sel=(ix[0].ravel(),ix[1].ravel())
    jac=jac_site(rr,t,sel,field);vals=[]
    for group,i,j,h in [(0,3,2,2),(1,0,3,2),(1,4,2,1)]:
        v=np.zeros(SHAPE);v[group,i,j,h]=1.;ep=.002
        rr.coefficient=c+ep*v;plus=rr.phase(t,gg)[0];rr.coefficient=c-ep*v;minus=rr.phase(t,gg)[0]
        d=(s.first_form(plus)-s.first_form(minus))/(2*ep);p=jac[:,:,group,i,j,h];vals.append([float(abs(p-d[sel]).max()),float(abs(p).max())])
    rr.coefficient=c;field,_=rr.phase(t,gg)
    parity=0.
    for j,z in enumerate(field):
        # P is reflected in the spatial x=0 plane; each x derivative changes parity once.
        sign=np.array([-1.,1.,1.])*(-1 if j in (1,4) else 1)
        parity=max(parity,float(abs(z[:3]-z[:-4:-1]*sign).max()))
    e=endcheck(s,c)
    if max(q[0] for q in vals)>3e-11 or min(q[1] for q in vals)<1e-12 or parity>3e-12 or max(e['first']['delta'],e['second']['delta'])>2e-13:
        raise ArithmeticError((vals,parity,e))
    small=Grid(s,4,5,2,.47,6).physical(c)
    print(json.dumps(dict(first_actual_grid=small,nonzero_derivatives=vals,exact_x_reflection_test=parity,endpoints=e,root_vertical=rr.last[1].tolist())),flush=True)


def run(n):
    # Reuse the independently checked exchange and all actual observers with this true two-root position.
    J.Grid=Grid;J.jac_site=jac_site
    import inspect
    raw=inspect.getsource(J.run)
    source="if all(z['peak']<y['peak']"
    if raw.count(source)!=1:raise ValueError('observed source binding')
    raw=raw.replace(source,"if endcheck(s,c)['held_support']>.05536 and all(z['peak']<y['peak']")
    dst=dict(vars(J),endcheck=endcheck)
    exec(compile(raw,str(__file__),'exec'),dst)
    dst['run'](n)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--fixture',action='store_true');p.add_argument('--steps',type=int)
    args=p.parse_args()
    if args.fixture:fixture()
    if args.steps:run(args.steps)
