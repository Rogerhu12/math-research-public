"""Periodic radial Gauss-Codazzi reconstruction on the q=23/20 Enneper shoulder.

The unknown is real mean curvature. Linear Codazzi is integrated separately in the
decaying direction for each complex Hopf mode. All lengths here are intrinsic.
"""
from pathlib import Path
import hashlib,json,sys,time
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import null_space
from scipy.optimize import least_squares
from scipy.integrate import cumulative_trapezoid
from scipy.special import comb

QDISK=23/20
POLE_RADIUS=.25
POLE_Z=-2.5
BOUND=1/.49
CHI=2*np.arctan(QDISK)

def trap(t):
    delta=np.diff(t)
    return .5*(np.r_[0.,delta]+np.r_[delta,0.])

def prefix_int(data,axis_grid):
    return cumulative_trapezoid(data,axis_grid,axis=0,initial=0.)

def bernstein(co,x):
    n=len(co)-1
    return sum(c*comb(n,i)*x**i*(1-x)**(n-i) for i,c in enumerate(co))

def profile(L,t):
    q=QDISK;w=1+q*q
    start=np.array([q,-q**3/3,q*q,0.]);end=np.array([POLE_RADIUS,0.,0.,POLE_Z])
    v=np.array([1,-q*q,2*q,0.])/w
    ac=np.array([-2*q,-2*q,2*(1-q*q),0.])/w**3
    ve=np.array([-1.,0.,0.,0.])
    co=np.stack((start,start+L*v/5,start+2*L*v/5+L**2*ac/20,end-2*L*ve/5,end-L*ve/5,end))
    def at(t,order):
        coeff=co
        for i in range(order):coeff=(5-i)*np.diff(coeff,axis=0)/L
        return np.stack([bernstein(col,t/L) for col in coeff.T],axis=-1)
    val=at(t,0);v=at(t,1);ac=at(t,2)
    ang=np.array([1.,9.,2.,0.]);rad=np.array([1.,1.,.5,1.])
    p=np.sqrt((val**2)@ang);pd=((val*v)@ang)/p
    pdd=((v*v+val*ac)@ang-pd*pd)/p
    E=(v*v)@rad;halfEd=(v*ac)@rad
    assert np.all(E>1.e-6) and np.all(p>.01)
    stretch=9/50 if L<6 else 19/100
    x=t/L
    bump=630*x**4*(1-x)**4
    bumpd=2520*x**3*(1-x)**3*(1-2*x)/L
    vel=np.sqrt(E)+stretch*bump;accel=halfEd/np.sqrt(E)+stretch*bumpd
    ps=pd/vel;k=-(pdd*vel-pd*accel)/(vel**3*p)
    ga,gw=np.polynomial.legendre.leggauss(10)
    lo=t[:-1];hi=t[1:]
    quad=(lo+hi)[:,None]/2+(hi-lo)[:,None]*ga/2
    speed=np.sqrt((at(quad,1)**2)@rad)+stretch*630*(quad/L)**4*(1-quad/L)**4
    ds=(hi-lo)/2*(speed@gw);s=np.r_[0.,np.cumsum(ds)]
    if L>6:
        # A different fixed radial metric with infinitely many true signs of K
        # accumulating at the flat pole interface. Only the final 0.40 in
        # physical arclength is affected. Every radial curvature derivative here
        # is from this declared function, not from numerical differentiation.
        remaining=s[-1]-s;delta=.4;y=remaining/delta;phase=6.
        mask=(y>0)&(y<1)
        o=np.zeros_like(y);od=np.zeros_like(y);odd=np.zeros_like(y)
        ym=y[mask];u=phase*np.log(ym);eps=4.e-5
        o[mask]=eps*ym**6*np.sin(u)
        od[mask]=-eps/delta*ym**5*(6*np.sin(u)+phase*np.cos(u))
        odd[mask]=eps/delta**2*ym**4*((30-phase**2)*np.sin(u)+11*phase*np.cos(u))
        tcoord=np.clip(2*(1-y),0.,1.);q0=tcoord**3*(10+tcoord*(-15+6*tcoord))
        q1=2/delta*30*tcoord**2*(1-tcoord)**2
        q2=(2/delta)**2*60*tcoord*(1-tcoord)*(1-2*tcoord)
        new=POLE_RADIUS+remaining+o;newd=-1+od;newdd=odd
        dd=-k*p
        pdd=(1-q0)*dd+q0*newdd+2*q1*(newd-ps)+q2*(new-p)
        ps=(1-q0)*ps+q0*newd+q1*(new-p)
        p=(1-q0)*p+q0*new;k=-pdd/p
    return s,p,ps,k,co

def subset_integral(s,v,force,n,reverse):
    """For every s integrate to nearby endpoint, always using |exponential| <=1."""
    out=np.zeros_like(force)
    if reverse:
        for j in range(len(s)-2,-1,-1):
            decay=np.exp(-n*(v[j+1]-v[j]))
            out[j]=decay*out[j+1]-.5*(s[j+1]-s[j])*(force[j]+decay*force[j+1])
    else:
        for j in range(1,len(s)):
            decay=np.exp(n*(v[j]-v[j-1]))
            out[j]=decay*out[j-1]+.5*(s[j]-s[j-1])*(decay*force[j-1]+force[j])
    return out

class Integral:
    def __init__(self,L,ns,nangle,nbase,maxmode):
        t=np.linspace(0.,L,ns+1);self.input_length=L;self.angle=2*np.pi*np.arange(nangle)/nangle
        s,p,ps,self.K,self.profile=profile(L,t);self.s=s;self.L=s[-1];self.p=p;self.ps=ps
        self.v=prefix_int(1/p,s)
        x=s/self.L
        knots=np.r_[np.zeros(4),np.linspace(0,1,nbase-2)[1:-1],np.ones(4)]
        self.B=BSpline.design_matrix(x,knots,3).toarray()[:,1:-1]
        self.modes=np.arange(0,maxmode+1,2);self.width=self.B.shape[1]
        self.size=len(self.modes)*self.width
        self.Hcoef=[];self.hopf=[];mat=[];target=[]
        for j,n in enumerate(self.modes):
            self.Hcoef.append(self.B)
            nn=[0] if n==0 else [n,-n]
            for sig in nn:
                f=(p*(sig-ps))[:,None]*self.B
                integ=subset_integral(s,self.v,f,sig,sig>0)
                q=.5*p[:,None]**2*self.B+integ
                self.hopf.append((sig,j,q))
                row=np.zeros(self.size)
                row[j*self.width:(j+1)*self.width]=q[0 if sig>0 else -1]
                tar=QDISK**2 if sig==2 else 0.
                scale=np.linalg.norm(row)
                assert scale>1.e-9
                mat.append(row/scale);target.append(tar/scale)
        self.A=np.array(mat);self.rhs=np.array(target)
        self.shape=(len(s),nangle)
        self.h,self.qr,self.qi=self.operators(self.angle)
        self.e0,self.e90=self.operators(np.array([0.,np.pi/2]))[:2]
        # Each reflection meridian has a forced lifted tangent endpoint -pi.
        turns=np.einsum('s,saj->aj',trap(s),self.e0+self.e90)
        target=np.array([-np.pi-CHI,-np.pi+CHI])
        rownorm=np.linalg.norm(turns,axis=1)
        self.A=np.vstack((self.A,turns/rownorm[:,None]))
        self.rhs=np.r_[self.rhs,target/rownorm]
        self.c0=np.linalg.lstsq(self.A,self.rhs,rcond=1.e-12)[0]
        self.Z=null_space(self.A,rcond=1.e-12)
        assert np.max(abs(self.A@self.c0-self.rhs))<1.e-9

    def operators(self,u,order=0):
        shape=(len(self.s),len(u),self.size)
        h=np.zeros(shape);re=np.zeros(shape);im=np.zeros(shape)
        for j,n in enumerate(self.modes):
            sl=slice(j*self.width,(j+1)*self.width)
            phi=(1 if n==0 else 2)*((1j*n)**order)*np.exp(1j*n*u)
            h[:,:,sl]=self.B[:,None,:]*phi.real[None,:,None]
        for n,j,q in self.hopf:
            sl=slice(j*self.width,(j+1)*self.width)
            phi=((1j*n)**order)*np.exp(1j*n*u)
            term=(2*q/self.p[:,None]**2)[:,None,:]*phi[None,:,None]
            re[:,:,sl]+=term.real
            im[:,:,sl]+=term.imag
        return h,re,im

    def rod(self,c,ret_jac):
        op=self.e0+self.e90
        k=op@c
        angle=np.array([CHI,-CHI])[None,:]+prefix_int(k,self.s)
        co=np.cos(angle);si=np.sin(angle);w=trap(self.s)
        xy=QDISK-QDISK**3/3
        out=np.r_[angle[-1]+np.pi,
                  xy+w@co-POLE_RADIUS,
                  np.array([QDISK**2,-QDISK**2])+w@si-POLE_Z]
        if not ret_jac:return out
        deriv=prefix_int(op,self.s)
        J=np.vstack((deriv[-1],np.einsum('s,sa,saj->aj',w,-si,deriv),
                     np.einsum('s,sa,saj->aj',w,co,deriv)))
        return out,J

    def quantities(self,c):
        h=self.h@c;z=self.qr@c;w=self.qi@c
        k0=h*h-z*z-w*w-self.K[:,None]
        amp=np.hypot(z,w)
        return h,z,w,k0,amp

    def fit(self,initial,iterations):
        c0=self.c0;Z=self.Z
        base=(self.h@Z,self.qr@Z,self.qi@Z)
        weights=np.sqrt((trap(self.s)*self.p)[:,None]/(np.dot(trap(self.s),self.p)*len(self.angle)))
        def task(v,jac=False):
            c=c0+Z@v
            h,z,w,ga,amp=self.quantities(c)
            high=np.maximum(0.,h+amp-BOUND);low=np.maximum(0.,-h+amp-BOUND)
            pose,jp=self.rod(c,True)
            if not jac:return np.r_[(weights*ga).ravel(),(weights*high).ravel(),
                                   (weights*low).ravel(),.8*pose,.0004*v]
            oh,oz,ow=base
            da=(z[:,:,None]*oz+w[:,:,None]*ow)/np.maximum(1.e-13,amp[:,:,None])
            dg=2*(h[:,:,None]*oh-z[:,:,None]*oz-w[:,:,None]*ow)
            def flatten(J):return (weights[:,:,None]*J).reshape(-1,Z.shape[1])
            return np.vstack((flatten(dg),flatten((high>0)[:,:,None]*(oh+da)),
                              flatten((low>0)[:,:,None]*(-oh+da)),.8*jp@Z,.0004*np.eye(len(v))))
        init=Z.T@(initial-c0) if initial is not None else np.zeros(Z.shape[1])
        opt=least_squares(task,init,jac=lambda z:task(z,True),method='trf',max_nfev=iterations,
                          ftol=3.e-10,xtol=3.e-10,gtol=3.e-10)
        return c0+Z@opt.x,dict(cost=opt.cost,nfev=opt.nfev,njev=opt.njev,status=opt.status,
                              optimality=opt.optimality,objective_before=float(np.linalg.norm(task(init))**2/2))

    def summary(self,c):
        h,z,w,ga,amp=self.quantities(c);minc=float(np.min(h-amp));maxc=float(np.max(h+amp))
        contrast=np.where(self.K>0,(BOUND-np.sqrt(np.maximum(self.K,0.)))**2/(2*np.pi*BOUND),
                          (BOUND**2+self.K)/(np.pi*BOUND))
        a=np.exp(-2*self.v)*(2-self.ps)
        b=np.exp(2*self.v)*(2+self.ps)
        valid=abs(b)>1.e-100
        ratios=a[valid]/b[valid];mass=(trap(self.s)*self.p*contrast*abs(b))[valid]
        order=np.argsort(ratios);median=ratios[order[np.searchsorted(np.cumsum(mass[order]),mass.sum()/2)]]
        price=np.sum(trap(self.s)*self.p*contrast*abs(a-median*b))
        return dict(sampled_metric_only_hopf_capacity=float(price),required_hopf_capacity=QDISK**2,
                    dual_c=float(median),Ltrue=float(self.L),input_clock=self.input_length,s_boxes=len(self.s)-1,theta=len(self.angle),Pmin=float(np.min(self.p)),Pmax=float(np.max(self.p)),
                    Kmin=float(np.min(self.K)),Kmax=float(np.max(self.K)),fourier_moment_peak=float(np.max(abs(self.A@c-self.rhs))),
                    gauss_peak=float(np.max(abs(ga))),gauss_rms=float(np.sqrt(np.mean(ga*ga))),prescribed_curvatures=[minc,maxc],pose=self.rod(c,False).tolist())

def circle_native(thet,p):
    u=thet;t=np.exp(1j*u);h=np.exp(-3j*u);co=np.cos(2*u);si=np.sin(2*u)
    def pack(c,z):return np.stack((c.real,c.imag,z),axis=-1)
    w=1+p*p
    return pack(p*t-p**3*h/3,p*p*co),pack((t-p*p*h)/w,2*p*co/w),pack(1j*(t+p*p*h)/w,-2*p*si/w)

def angle_diff(x,j):
    n=x.shape[0];f=np.fft.fftfreq(n,1/n)
    scale=((1j*f)**j).reshape((n,)+(1,)*(x.ndim-1))
    return np.fft.ifft(np.fft.fft(x,axis=0)*scale,axis=0).real

def develop(obj,c):
    assert (len(obj.s)-1)%2==0
    n=len(obj.angle);ns=(len(obj.s)+1)//2
    x,V,T=circle_native(obj.angle,QDISK);N=np.cross(V,T)
    R=np.stack((V,T,N),axis=-1)
    RR=np.stack([angle_diff(R,j) for j in range(3)])
    XX=np.stack([angle_diff(x,j) for j in range(3)])
    k=[];m=[]
    for j in range(3):
        h,qr,qi=obj.operators(obj.angle,j)
        k.append((h+qr)@c);m.append((-qi)@c)
    def A(i,j):
        a=np.zeros((n,3,3));a[:,2,0]=k[j][i];a[:,0,2]=-k[j][i]
        a[:,2,1]=m[j][i];a[:,1,2]=-m[j][i];return a
    def deriv(RR,ii):
        a=A(ii,0);da=A(ii,1);dda=A(ii,2)
        return np.stack((RR[0]@a,RR[1]@a+RR[0]@da,
                         RR[2]@a+2*RR[1]@da+RR[0]@dda)),RR[:,:,:,0]
    W=np.empty((6,ns,n,3));cons=np.empty((ns,n))
    def save(i):
        sr=RR[0,:,:,0];T=RR[0,:,:,1];N=RR[0,:,:,2]
        W[:,i//2]=np.stack((XX[0],sr,XX[1],k[0][i,:,None]*N,RR[1,:,:,0],XX[2]))
        cons[i//2]=np.linalg.norm(XX[1]-obj.p[i]*T,axis=1)
    save(0)
    for i in range(0,len(obj.s)-1,2):
        # RK4 on two unequal radial intervals. Interpolate coefficients at the physical
        # midpoint, not the midpoint of the input Hermite clock.
        step=obj.s[i+2]-obj.s[i]
        xmid=.5*(obj.s[i+2]+obj.s[i])
        l0=(xmid-obj.s[i+1])*(xmid-obj.s[i+2])/((obj.s[i]-obj.s[i+1])*(obj.s[i]-obj.s[i+2]))
        l1=(xmid-obj.s[i])*(xmid-obj.s[i+2])/((obj.s[i+1]-obj.s[i])*(obj.s[i+1]-obj.s[i+2]))
        l2=1-l0-l1
        previous=[]
        for z in k+m:
            previous.append(z[i+1].copy())
            z[i+1]=l0*z[i]+l1*z[i+1]+l2*z[i+2]
        da,xa=deriv(RR,i);db,xb=deriv(RR+step*da/2,i+1)
        dc,xc=deriv(RR+step*db/2,i+1);dd,xd=deriv(RR+step*dc,i+2)
        RR=RR+step*(da+2*db+2*dc+dd)/6
        XX=XX+step*(xa+2*xb+2*xc+xd)/6
        for z,e in zip(k+m,previous):z[i+1]=e
        save(i+2)
    p=obj.p[::2]
    x,v,u,ss,su,uu=W
    cross=np.cross(v,u);area=np.linalg.norm(cross,axis=-1)
    N=cross/np.maximum(area[:,:,None],1.e-30)
    G=np.stack((v,u),axis=2);G=G@G.swapaxes(2,3)
    B=np.empty_like(G);B[:,:,0,0]=np.sum(N*ss,axis=-1)
    B[:,:,0,1]=B[:,:,1,0]=np.sum(N*su,axis=-1);B[:,:,1,1]=np.sum(N*uu,axis=-1)
    gnorm=G.copy();gnorm[:,:,0,1]/=p[:,None];gnorm[:,:,1,0]/=p[:,None];gnorm[:,:,1,1]/=p[:,None]**2
    roots,axes=np.linalg.eigh(G);I=(axes*(1/np.sqrt(np.maximum(roots,1.e-24)))[:,:,None,:])@axes.swapaxes(2,3)
    physK=np.linalg.eigvalsh(I@B@I)
    a=obj.angle;out=np.stack((POLE_RADIUS*np.cos(a),POLE_RADIUS*np.sin(a),POLE_Z*np.ones(n)),axis=-1)
    et=np.stack((-np.sin(a),np.cos(a),np.zeros(n)),axis=-1)
    er=np.stack((np.cos(a),np.sin(a),np.zeros(n)),axis=-1)
    exact=np.stack((out,-er,POLE_RADIUS*et,np.zeros_like(er),-et,-POLE_RADIUS*er))
    fields=dict(W=W,G=G,true_II=B,true_N=N,true_curvatures=physK,metric_radius=p,s=obj.s[::2],
                angle=a,codazzi_target_hoop_vector_error=cons,raw_pencil=obj.profile)
    result=dict(true_Gram_peak=float(np.max(abs(np.linalg.eigvalsh(gnorm)-1))),
                min_immersion_area=float(np.min(area)),max_curl_position_error=float(np.max(cons)),
                actual_curvature_range=[float(physK.min()),float(physK.max())],
                outer_six_component_errors=np.max(np.linalg.norm(W[:,-1]-exact,axis=-1),axis=1).tolist(),
                radial_RK4_final_frame_orth_error=float(np.max(abs(RR[0].swapaxes(1,2)@RR[0]-np.eye(3)))))
    return fields,result

def ball_sample(fields,r):
    from scipy.spatial import cKDTree
    # Use both fully prescribed pieces, plus the actual developed shoulder. The two
    # free output seams may disagree; this joint cloud measures the resulting pose.
    X=[fields['W'][0].reshape(-1,3)];N=[fields['true_N'].reshape(-1,3)]
    u=fields['angle']
    for pp in np.linspace(0,QDISK,16):
        x,v,t=circle_native(u,pp);X.append(x);N.append(np.cross(v,t))
    for a in np.linspace(0,POLE_RADIUS,7):
        X.append(np.stack((a*np.cos(u),a*np.sin(u),POLE_Z*np.ones(len(u))),axis=-1))
        N.append(np.tile([0.,0.,-1.],(len(u),1)))
    X=np.concatenate(X);N=np.concatenate(N);tree=cKDTree(X);rec=[]
    for sign in [-1,1]:
        distance,target=tree.query(X+sign*r*N,k=1)
        loc=int(np.argmin(distance));tar=int(target[loc])
        rec.append(dict(sign=sign,gap=float(distance[loc]-r),source=loc,target=tar))
    D,target=cKDTree(X-r*N).query(X+r*N);loc=int(np.argmin(D))
    rec.append(dict(opposed_gap=float(D[loc]-2*r),source=loc,target=int(target[loc])))
    return rec

def main(path,cfg):
    cfg=json.loads(Path(cfg).read_bytes());path.mkdir(exist_ok=True);start=time.perf_counter()
    results=[]
    for name,L in [('mean58_stretched',5.8),('mean62_stretched',6.2)]:
        t=time.perf_counter()
        args=(cfg['basis'],cfg['max_even_mode'])
        obj=Integral(L,cfg['work_s'],cfg['work_u'],*args)
        c,opt=obj.fit(None,cfg['max_evaluations'])
        chk=Integral(L,cfg['held_s'],cfg['held_u'],*args)
        fields,world=develop(chk,c);ball=ball_sample(fields,.49)
        file=path/(name+'-actual-periodic-developed-shoulder-six-jet.npz')
        np.savez_compressed(file,**fields,mean_curvature_coefficients=c,finite_constraint_matrix=obj.A,
                            finite_constraint_rhs=obj.rhs,work_radial_knots=obj.s,work_v=obj.v)
        rec=dict(name=name,work=obj.summary(c),held=chk.summary(c),optimization=opt,
                 developed=world,ball_cloud=ball,seconds=time.perf_counter()-t,member=file.name,
                 bytes=file.stat().st_size,sha256=hashlib.sha256(file.read_bytes()).hexdigest())
        results.append(rec);print('PERIODIC_HOPF_SHOULDER',json.dumps(rec),flush=True)
        (path/'summary.json').write_text(json.dumps(dict(models=results,elapsed=time.perf_counter()-start),indent=2)+'\n')
if __name__=='__main__':main(Path(sys.argv[3]),sys.argv[1])
