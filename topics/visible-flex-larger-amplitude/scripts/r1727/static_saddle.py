"""One physical saddle cap, one flat return disk, and true latitude arclength."""
import json
import os
from pathlib import Path
from math import comb
import numpy as np
from scipy.optimize import minimize
import jax
jax.config.update('jax_enable_x64', True)
import jax.numpy as j

R=.60
RC=.50
C=.36
WMIN=.035
WMAX=.82
N=64
RB=32


def hard_edge(v, speed):
    cv,sv=np.cos(v),np.sin(v)
    q=v.copy()
    def axis(x):
        t=np.sqrt(1-2*x*x)
        return .5*(x*t+np.arcsin(np.sqrt(2)*x)/np.sqrt(2)),t,-2*x/t
    for _ in range(9):
        cq,sq=np.cos(q),np.sin(q)
        X,ax,axx=axis(R*cq)
        Y,ay,ayy=axis(R*sq)
        den=R*(sv*ax*sq+cv*ay*cq)
        q-=(-sv*X+cv*Y)/den
    cq,sq=np.cos(q),np.sin(q)
    x,y=R*cq,R*sq
    X,ax,axx=axis(x)
    Y,ay,ayy=axis(y)
    den=R*(sv*ax*sq+cv*ay*cq)
    qr=(sv*ax*cq-cv*ay*sq)/den
    xd,yd=cq-y*qr,sq+x*qr
    x2,y2=-2*sq*qr-x*qr**2,2*cq*qr-y*qr**2
    qrr=(sv*(axx*xd**2+ax*x2)-cv*(ayy*yd**2+ay*y2))/den
    x2-=y*qrr
    y2+=x*qrr
    rh=X*cv+Y*sv
    rh1=cv*ax*xd+sv*ay*yd
    rh2=cv*(axx*xd**2+ax*x2)+sv*(ayy*yd**2+ay*y2)
    z=.5*(x*x-y*y)
    return polar(rh,z,speed*rh1,speed*(x*xd-y*yd),
                 speed**2*rh2,speed**2*(xd**2+x*x2-yd**2-y*y2))


def polar(r,z,rd,zd,rdd,zdd):
    X,Y=r-RC,z+C
    W=np.hypot(X,Y)
    t=np.arctan2(X,Y)
    wd=(X*rd+Y*zd)/W
    wdd=(rd*rd+zd*zd+X*rdd+Y*zdd-wd**2)/W
    td=(Y*rd-X*zd)/W**2
    tdd=(Y*rdd-X*zdd)/W**2-2*wd*td/W
    P=np.log((W-WMIN)/(WMAX-W))
    A=1/(W-WMIN)+1/(WMAX-W)
    B=-1/(W-WMIN)**2+1/(WMAX-W)**2
    return t,td,tdd,P,A*wd,A*wdd+B*wd**2


def bern(s,n):
    return np.array([comb(n,i)*s**i*(1-s)**(n-i) for i in range(n+1)]).T


def matrices(ns,nq,degree,nf):
    s=(1-np.cos(np.pi*np.arange(ns)/(ns-1)))/2
    ws=(-1.)**np.arange(ns)
    ws[[0,-1]]*=.5
    dif=s[:,None]-s[None,:]
    Ds=(ws[None,:]/ws[:,None])/(dif+np.eye(ns))
    Ds-=np.diag(Ds.sum(axis=1))
    v=np.arange(nq)*2*np.pi/nq
    F=np.cos(2*np.arange(nf+1)[:,None]*v)
    return s,v,Ds,F


class Shell:
    def __init__(self,args,ns,nq,k,nf):
        H,B,vin,vout=args
        self.H,self.B,self.k,self.nf=H,B,k,nf
        self.ns,self.nq=ns,nq
        self.shape=(2,k+1,nf+1)
        s,v,Ds,F=matrices(ns,nq,k,nf)
        self.s=j.array(s)
        self.v=j.array(v)
        self.D=j.array(Ds)
        self.K=j.array(np.fft.fftfreq(nq,1/nq))
        self.F=j.array(F)
        e=hard_edge(v,vin)
        b=list(polar(B+0*v,-H+0*v,-vout+0*v,0*v,0*v,0*v))
        b[0]=np.where(b[0]<0,b[0]+2*np.pi,b[0])
        fixed=np.array([e[1],e[1]+e[2]/N,b[1]-b[2]/N,b[1]])
        bud=(N+1)*(b[0]-e[0])-fixed.sum(axis=0)
        assert fixed.min()>0 and bud.min()>0
        self.fixed,self.bud=j.array(fixed),j.array(bud)
        self.t0=j.array(e[0])
        bg=bern(s,N+1)
        self.I=j.array(np.cumsum(bg[:,::-1],axis=1)[:,::-1][:,1:]/(N+1))
        self.W=j.array(bern(s,RB))
        P=np.linspace(e[3],b[3],RB+1)
        P[1]=e[3]+e[4]/RB
        P[2]=e[3]+2*e[4]/RB+e[5]/(RB*(RB-1))
        P[-2]=b[3]-b[4]/RB
        P[-3]=b[3]-2*b[4]/RB+b[5]/(RB*(RB-1))
        self.P=j.array(P)
        self.Tx=j.array(np.cos(np.pi*np.arange(k+1)[None,:]*np.arange(2,N-1)[:,None]/N))
        self.Px=j.array(np.cos(np.pi*np.arange(k+1)[None,:]*np.arange(3,RB-2)[:,None]/RB))

    def qdiff(self,A,n=1):
        coeff=j.fft.fft(A,axis=1)
        mult=(1j*self.K)**n
        if n%2==1:mult=mult.at[self.nq//2].set(0.)
        return j.fft.ifft(coeff*mult[None,:],axis=1).real

    def primitive(self,A):
        mult=1/(1j*j.where(self.K==0,1.,self.K))
        mult=mult.at[0].set(0.).at[self.nq//2].set(0.)
        u=j.fft.ifft(j.fft.fft(A,axis=1)*mult[None,:],axis=1).real
        return u-u[:,:1]+j.mean(A,axis=1,keepdims=True)*self.v[None,:]

    def results(self,cc,weight,report=False):
        c=j.reshape(cc,self.shape)
        a=jax.nn.softmax(self.Tx@c[0]@self.F,axis=0)*self.bud
        speeds=j.concatenate([self.fixed[:2],a,self.fixed[2:]],axis=0)
        t=self.t0+self.I@speeds
        P=self.P.at[3:-3].add(self.Px@c[1]@self.F)
        W=WMIN+(WMAX-WMIN)*jax.nn.sigmoid(self.W@P)
        r=RC+W*j.sin(t)
        z=-C+W*j.cos(t)
        rs,zs=self.D@r,self.D@z
        rv,zv=self.qdiff(r),self.qdiff(z)
        h=j.sqrt(rv*rv+r*r+zv*zv)
        L=j.mean(h,axis=1,keepdims=True)
        chi=self.primitive(h)/L
        Vshift=-(self.D@chi)*L/h
        E0=rs*rs+zs*zs
        F0=rs*rv+zs*zv
        F=F0/h+Vshift*h
        E=E0+2*Vshift*F0+(Vshift*h)**2
        Ebar=j.mean(E*h,axis=1,keepdims=True)/L
        ee=E/j.maximum(Ebar,1.e-9)-1
        ff=F/j.sqrt(j.maximum(Ebar,1.e-9))
        # Cylindrical components of C_s x C_v, outward on both joins.
        Nr,Nt,Nz=-zs*r,zs*rv-rs*zv,rs*r
        ar=j.sqrt(Nr*Nr+Nt*Nt+Nz*Nz+1.e-22)
        Nr,Nt,Nz=Nr/ar,Nt/ar,Nz/ar
        ss=Nr*(self.D@rs)+Nz*(self.D@zs)
        sv=Nr*self.qdiff(rs)+Nt*rs+Nz*self.qdiff(zs)
        vv=Nr*(self.qdiff(r,2)-r)+2*Nt*rv+Nz*self.qdiff(z,2)
        det=ar*ar
        hm=(ss*h*h-2*sv*F0+vv*E0)/(2*det)
        ga=(ss*vv-sv*sv)/det
        curv=j.abs(hm)+j.sqrt(j.maximum(hm*hm-ga,1.e-12))
        # The center of the reported bounding sphere has fixed world height -0.26.
        rad=j.sqrt(r*r+(z+.26)**2)
        pos=lambda f:j.maximum(f,0)
        normal_speed=ar/h
        loss=j.mean(ee**2+2*ff**2)+.20*j.mean(ee**4+2*ff**4)
        loss+=weight*(.035*j.mean(pos(curv-5.65)**2)+8*j.mean(pos(rad-.875)**2)
                      +2*j.mean(pos(.40-normal_speed)**2))
        loss+=.000008*j.sum(c*c)
        if not report:return loss
        return [loss,ee,ff,E,F,L,chi,curv,rad,normal_speed,r,z,t]


def word():
    name=os.environ['STATIC_SADDLE']
    inputs={'wide':(.70,.51,.72,.76),'short':(.63,.48,.64,.73),
            'low':(.77,.47,.68,.78)}[name]
    saved={}
    rows=[]
    old=None
    for i,(ns,nq,k,nf,guard,its) in enumerate(((33,48,4,3,.025,230),(49,80,7,5,.09,470),
                                                 (65,128,11,8,.20,650))):
        m=Shell(inputs,ns,nq,k,nf)
        c=np.zeros(m.shape)
        if old is not None:c[:,:old.shape[1],:old.shape[2]]=old
        fg=jax.jit(jax.value_and_grad(lambda p:m.results(p,guard)))
        def obj(p):
            f,d=fg(j.array(p))
            return float(f),np.asarray(d)
        fit=minimize(obj,c.ravel(),jac=True,method='L-BFGS-B',
                     options={'maxiter':its,'maxcor':28,'maxls':30,'ftol':4e-15,'gtol':2e-9})
        old=fit.x.reshape(m.shape)
        check=Shell(inputs,2*ns-1,3*nq,k,nf)
        out=jax.jit(lambda p:check.results(p,guard,True))(j.array(fit.x))
        loss,e,f,E,F,L,chi,cv,rad,spd,r,z,t=map(np.asarray,out)
        g=0.
        q=np.linspace(0,2*np.pi,check.nq,endpoint=False)
        for h in range(len(E)):
            E_q=np.interp(q,chi[h],E[h],period=2*np.pi)
            F_q=np.interp(q,chi[h],F[h],period=2*np.pi)
            for theta in np.linspace(0,np.pi/2,17):
                Ei=np.interp((q+theta)%(2*np.pi),chi[h],E[h],period=2*np.pi)
                Fi=np.interp((q+theta)%(2*np.pi),chi[h],F[h],period=2*np.pi)
                g=max(g,np.max(np.abs(Ei/E_q-1)),np.max(np.abs(Fi-F_q)/np.sqrt(E_q)))
        row=dict(stage=i,iterations=int(fit.nit),nfev=int(fit.nfev),termination=str(fit.message),
                 physical=str(name),data=list(inputs),diag=[2*ns-1,3*nq],
                 loss=float(loss),actual_seventeen_phase_gram=float(g),radial_ss=float(np.max(np.abs(e))),
                 radial_sq=float(np.max(np.abs(f))),principal=float(cv.max()),radius_diameter=float(2*rad.max()),
                 min_normal_speed=float(spd.min()),height_min=float(z.min()),height_max=float(z.max()),
                 min_azimuth_radius=float(r.min()))
        print('STATIC_RETURN',json.dumps(row,allow_nan=False),flush=True)
        rows.append(row)
        saved['stage'+str(i)]=old
        np.savez('static_saddle.npz',inputs=inputs,**saved)
        Path('static_saddle.json').write_text(json.dumps(rows,allow_nan=False)+'\n')
        jax.clear_caches()


if __name__=='__main__':
    word()
