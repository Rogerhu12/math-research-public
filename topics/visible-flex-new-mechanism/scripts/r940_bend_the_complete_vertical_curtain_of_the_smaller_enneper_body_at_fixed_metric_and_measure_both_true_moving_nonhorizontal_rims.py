"""A genuinely bent closed developable curtain on the smaller receiver's exact material metric."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
from small_model import configuration, model

TAU = 2*np.pi
def dot(x,y):
    return np.einsum('...i,...i->...',x,y)

def vector(x,y):
    return np.stack([x.real,x.imag,y],axis=-1)

def spline(u,y):
    return CubicSpline(np.r_[u,TAU],np.concatenate((y,y[:1])),axis=0,bc_type='periodic')

class Reference:
    def __init__(self,w,n):
        self.w=w
        self.q=w.c['rho']
        self.R=w.c['offset_radius']
        self.u=TAU*np.arange(n)/n
        self.zstar=w.c['height']-.35
        theta,speed,*_=self.plane(self.u)
        self.lint=spline(self.u,speed).antiderivative()
        self.length=self.lint(TAU)-self.lint(0.)
        self.means=np.array([np.mean(speed*np.cos(2*theta)),np.mean(speed*np.sin(2*theta))])/np.mean(speed)
        self.lnodes=self.lint(np.r_[self.u,TAU])-self.lint(0.)
        self.zrim=[]
        self.exact_heights=False
        self.cached_heights={}
        for native_x in (0.,w.W[2]):
            jets=w.raw(2,np.full(n,native_x),self.u)
            err=np.linalg.norm(self.plane(self.u)[4]-jets[:,0,:2],axis=1).max()
            if err>1e-9:
                raise ValueError(('planar source convention',err))
            self.zrim.append(spline(self.u,jets[:,0,2]))
        self.zbounds=[float(min(z(self.u).min() for z in self.zrim)),
                      float(max(z(self.u).max() for z in self.zrim))]

    def plane(self,u):
        p=self.q;R=self.R;A=p+2*R*p/(1+p*p);D=p-2*R*p/(1+p*p);B=p**3/3
        c=np.cos(u);s=np.sin(u);C=np.cos(3*u);S=np.sin(3*u)
        z=A*c-B*C+1j*(D*s+B*S)
        v=-A*s+3*B*S+1j*(D*c+3*B*C)
        a=-A*c+9*B*C+1j*(-D*s-9*B*S)
        j=A*s-27*B*S+1j*(-D*c-27*B*C)
        mag=abs(v);w=v.conjugate()*a
        theta_u=w.imag/mag**2
        theta_uu=(v.conjugate()*j).imag/mag**2-2*theta_u*w.real/mag**2
        l1=mag+R*theta_u
        l2=w.real/mag+R*theta_uu
        gamma=z-1j*R*v/mag
        return np.angle(v),l1,l2,theta_u/l1,np.stack([gamma.real,gamma.imag],axis=-1)

    def arc(self,u):
        turn=np.floor(u/TAU)
        return turn*self.length+self.lint(u-turn*TAU)-self.lint(0.)

    def inverse_arc(self,l):
        turn=np.floor(l/self.length)
        return turn*TAU+np.interp(l-turn*self.length,self.lnodes,np.r_[self.u,TAU])

    def material(self,x,u):
        if self.exact_heights:
            nodes,idx=np.unique(np.mod(u,TAU),return_inverse=True)
            key=nodes.tobytes()
            if key not in self.cached_heights:
                self.cached_heights[key]=[self.w.raw(2,np.full(len(nodes),edge),nodes)[:,[0,2,5],2]
                                          for edge in (0.,self.w.W[2])]
            A,B=(v[idx] for v in self.cached_heights[key])
            C=(1-x[:,None])*A+x[:,None]*B
            return C[:,0],B[:,0]-A[:,0],C[:,1],B[:,1]-A[:,1],C[:,2]
        s=np.mod(u,TAU);zh,zl=self.zrim
        h=zh(s);l=zl(s);z=(1-x)*h+x*l
        z1,z2=zh(s,1),zl(s,1)
        return z,l-h,(1-x)*z1+x*z2,z2-z1,(1-x)*zh(s,2)+x*zl(s,2)

class Bent:
    def __init__(self,ref,param):
        self.ref=ref
        self.param=np.asarray(param)
        T=self.frame(ref.plane(ref.u)[0])[0]
        speed=ref.plane(ref.u)[1]
        self.bint=spline(ref.u,T*speed[:,None]).antiderivative()
        self.mass=self.bint(TAU)-self.bint(0.)
        self.b0=-(self.bint(np.pi)-self.bint(0.))/2
        self.b0[2]=0.

    def frame(self,th):
        a,b,d,e=self.param[:4]
        C=np.cos(2*th);S=np.sin(2*th)
        k=a*(C-self.ref.means[0])+b*(S-self.ref.means[1])
        kp=2*(-a*S+b*C);kpp=-4*(a*C+b*S);kppp=-4*kp
        h=np.sqrt(1-k*k);hp=-k*kp/h
        hpp=-(kp*kp+k*kpp+hp*hp)/h
        hppp=-(3*kp*kpp+k*kppp+3*hp*hpp)/h
        phi=th+d*S+e*C;fp=1+2*d*C-2*e*S
        fpp=-4*d*S-4*e*C;fppp=-8*d*C+8*e*S
        z=np.exp(1j*phi)
        T=vector(z*h,k);D=vector(z*(hp+1j*h*fp),kp)
        DD=vector(z*(hpp+2j*fp*hp+(1j*fpp-fp*fp)*h),kpp)
        DDD=vector(z*(hppp+3j*fp*hpp+3*(1j*fpp-fp*fp)*hp+
                      (1j*fppp-3*fp*fpp-1j*fp**3)*h),kppp)
        m=np.sqrt(dot(D,D));n=D/m[:,None];B=np.cross(T,n)
        tx=np.cross(T,D)
        Q=dot(tx,DD)/m**3
        Qt=dot(tx,DDD)/m**3-3*Q*dot(D,DD)/m**2
        return T,n,B,Q,Qt,m

    def compare(self,u):
        th,_,_,base_k,_=self.ref.plane(u)
        *_,Q,Qt,m=self.frame(th)
        return np.array([1+(z-self.ref.zstar)*Qt*base_k for z in self.ref.zbounds]).min(),Q

    def geometry(self,x,u):
        r=self.ref;dp=self.param[4];z,zx,zu,zxu,zuu=r.material(x,u)
        s=z-r.zstar;target=r.arc(u)+dp
        v=r.inverse_arc(target)
        for it in range(14):
            th,lv,_,kn,_=r.plane(v)
            T,n,B,Q,Qt,m=self.frame(th)
            D=1+s*Qt*kn;res=r.arc(v)+s*Q-target
            if np.max(np.abs(res))<2e-13:break
            v-=np.clip(res/(lv*np.maximum(D,.06)),-.25,.25)
        if np.max(abs(res))>2e-9 or min(D)<=0:
            raise ArithmeticError(('ruled inverse',float(max(abs(res))),float(min(D))))
        v0=v%TAU
        b=self.bint(v0)-self.bint(0.)+self.b0
        X=b+s[:,None]*(B+Q[:,None]*T);X[:,2]+=r.zstar
        l1,l2=r.plane(u)[1:3]
        L2=kn*m/D
        def hess(ai,bi,aj,bj,lij,zij):
            return (L2*(ai-Q*bi)*(aj-Q*bj))[:,None]*n+lij[:,None]*T+zij[:,None]*B
        zero=0*x
        Y=np.stack([X,zx[:,None]*B,l1[:,None]*T+zu[:,None]*B,
                    hess(zero,zx,zero,zx,zero,zero),hess(zero,zx,l1,zu,zero,zxu),
                    hess(l1,zu,l1,zu,l2,zuu)],axis=1)
        return Y,D,L2*(1+Q**2),n

def orient(Y,t,p):
    R=Rotation.from_rotvec(p[5:8]).as_matrix()
    c=np.cos(t);s=np.sin(t)
    U=np.array([[c,s,0],[-s,c,0],[0,0,1]])
    ans=Y@R.T
    ans[:,0]+=p[8:11]
    return ans@U.T

def target(r,t,x,u):
    th,_,_,_,G=r.plane(u+t);z=r.material(x,u+t)[0]
    c=np.cos(t);s=np.sin(t)
    P=np.column_stack((c*G[:,0]+s*G[:,1],-s*G[:,0]+c*G[:,1],z))
    N=np.column_stack((np.sin(th-t),-np.cos(th-t),0*th))
    return P,N

def fit(r,t,guess):
    grid=TAU*(np.arange(48)+.31)/48
    x=np.repeat([0.,1.],len(grid));u=np.tile(grid,2)
    P,N=target(r,t,x,u)
    bg=r.u[::max(1,len(r.u)//192)]
    ns=6*len(u)+4
    def cost(p):
        obj=Bent(r,p)
        margin,_=obj.compare(bg)
        if margin<=.06:
            return np.full(ns,10.+.06-margin)
        try:
            Y,J,K,n=obj.geometry(x,u)
        except ArithmeticError:
            return np.full(ns,10.)
        Y=orient(Y,t,p)
        normal=np.cross(Y[:,1],Y[:,2]);normal/=np.linalg.norm(normal,axis=1)[:,None]
        return np.r_[(Y[:,0]-P).ravel(),.25*(normal-N).ravel(),
                     4*max(0.,.16-margin),2*max(0.,max(abs(K))-2.13),.015*p[2:4]]
    bounds=np.array([.085,.085,.14,.14,1.9,.22,.22,.33,.45,.45,.7])
    sol=least_squares(cost,np.clip(guess,-.999*bounds,.999*bounds),
                      bounds=(-bounds,bounds),max_nfev=38,ftol=2e-7,xtol=2e-7)
    return sol.x,sol.cost,sol.nfev

def main(parent,small,out):
    c=configuration(json.loads(parent.read_text()),json.loads(small.read_text()))
    w=model(c);out.mkdir(exist_ok=True,parents=True)
    rf=Reference(w,512);r=Reference(w,4096);rc=Reference(w,2048)
    r.exact_heights=True
    ts=np.linspace(0,np.pi/2,9);params=[np.zeros(11)];rows=[]
    for i,t in enumerate(ts):
        if i:
            guess=params[-1].copy()
            guess[4]+=rf.length/32
            p,obj,nf=fit(rf,t,guess)
            params.append(p)
        else:
            p=params[0];obj=0.;nf=0
        for reduction in range(16):
            if Bent(r,p).compare(r.u)[0]>.12:
                break
            p[:4]*=.75
        body=Bent(r,p);mid=Bent(rc,p);ugrid=TAU*(np.arange(233)+.317)/233
        grid=np.linspace(0,1,43);x,u=np.meshgrid(grid,ugrid,indexing='ij');x=x.ravel();u=u.ravel()
        Y,Jc,K,n=body.geometry(x,u);Y=orient(Y,t,p)
        low=orient(mid.geometry(x,u)[0],t,p)
        P,N=target(r,t,x,u);rims=(x==0)|(x==1)
        l1=r.plane(u)[1];z,zx,zu,_,_=r.material(x,u)
        T=Y[:,1:3];G=T@T.swapaxes(1,2)
        T0=np.stack([np.column_stack((0*z,zx)),np.column_stack((l1,zu))],axis=1)
        L=np.linalg.inv(T0);gram=L@G@L.swapaxes(1,2)
        n3=np.cross(Y[:,1],Y[:,2]);n3/=np.linalg.norm(n3,axis=1)[:,None]
        band=np.linalg.norm(Y[:,0]-P,axis=1)
        h=r.zrim[0](u)-r.zrim[1](u)
        ht=r.zrim[0]((u+t)%TAU)-r.zrim[1]((u+t)%TAU)
        row=dict(index=i,time=t,coefficients=p.tolist(),fit_cost=obj,fit_evaluations=nf,
                 reference_perimeter=r.length,height_range=r.zbounds,closure_residual=abs(body.mass).max(),
                 jacobian=np.min(Jc),full_height_jacobian=body.compare(r.u)[0],
                 curvature=np.max(abs(K)),max_full_spectrum=np.max(abs(np.linalg.eigvalsh(gram)-1)),
                 finer_xyz=np.max(np.linalg.norm(Y[:,0]-low[:,0],axis=1)),
                 finer_twojets=np.max(abs(Y-low)),positions=[band[x==a].max() for a in (0,1)],
                 rim_normal_error=np.linalg.norm(n3[rims]-N[rims],axis=1).max(),
                 necessary_joint_rim_move=max(0.,np.max(ht-h))/2,
                 bending_parameters=np.linalg.norm(p[:2]))
        # A Cartesian difference uses only the position evaluator; restore all four components of its gradient.
        zids=np.arange(0,len(x),353)
        xf=x[zids];uf=u[zids];eps=2e-6
        fd=[]
        for dx,du,col in [(eps,0.,1),(0.,eps,2)]:
            yp=orient(body.geometry(xf+dx,uf+du)[0],t,p)
            ym=orient(body.geometry(xf-dx,uf-du)[0],t,p)
            fd.append(np.max(abs((yp[:,0]-ym[:,0])/(2*eps)-Y[zids,col])))
        row['cartesian_fd_first']=fd
        row['reductions']=reduction
        rows.append(row)
        np.savez_compressed(out/f'bent-true-curtain-{i}.npz',x=x,u=u,jets=Y,normal=n3,
                            jacobian=Jc,curvature=K,metric=G,targets=P,params=p)
        (out/'all-fields.json').write_text(json.dumps(rows,indent=2,allow_nan=False))
        print('CLOSED_RULED_CURTAIN',json.dumps(row),flush=True)

if __name__=='__main__':
    main(*map(Path,sys.argv[1:4]))
