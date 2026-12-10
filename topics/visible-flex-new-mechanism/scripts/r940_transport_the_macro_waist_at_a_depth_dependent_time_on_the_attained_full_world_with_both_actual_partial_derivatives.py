"""Single-position world continuation by transporting the real initial waist at a depth-dependent physical time."""
import numpy as np
from r940_install_the_actual_initial_third_waist_jet_on_every_phase_of_the_same_frozen_metric_cap_movie import geometry,ellipse,raw,normalized,TAU,HALF

def jet(value,y,u,yy,yu,uu):return np.stack(np.broadcast_arrays(value,y,u,yy,yu,uu),axis=1)
def times(a,b):
    a0,ay,au,ayy,ayu,auu=a.T
    b0,by,bu,byy,byu,buu=b.T
    return jet(a0*b0,ay*b0+a0*by,au*b0+a0*bu,ayy*b0+2*ay*by+a0*byy,ayu*b0+ay*bu+au*by+a0*byu,auu*b0+2*au*bu+a0*buu)
def ratio(a,b):
    return times(a,jet(1/b[:,0],-b[:,1]/b[:,0]**2,-b[:,2]/b[:,0]**2,
        2*b[:,1]**2/b[:,0]**3-b[:,3]/b[:,0]**2,
        2*b[:,1]*b[:,2]/b[:,0]**3-b[:,4]/b[:,0]**2,2*b[:,2]**2/b[:,0]**3-b[:,5]/b[:,0]**2))

def compose(v,q1,h1,qh,h2,t,theta):
    # v_q, v_theta, v_qtheta and v_thetatheta are evaluated at constant q and theta.
    Qy,Qu,Qyy,Qyu,Quu=t[:,1:].T
    y,u,yy,yu,uu=theta[:,1:].T
    return jet(v,q1*Qy+h1*y,q1*Qu+h1*u,q1*Qyy+h1*yy+2*qh*Qy*y+h2*y*y,
        q1*Qyu+h1*yu+qh*(Qy*u+Qu*y)+h2*y*u,q1*Quu+h1*uu+2*qh*Qu*u+h2*u*u)

def support_modes(amplitude):
    """Even, mean-zero terms vanishing at both axis marks, normalized in curvature radius."""
    out={}
    for j,beta in zip((1,3,4,5,6,7),amplitude):
        row={}
        for k,c in ((2*j,.5),(2*(j+2),-.25),(abs(2*(j-2)),-.25)):
            row[k]=row.get(k,0.)+c
        bound=sum(abs((1-k*k)*c) for k,c in row.items())
        for k,c in row.items():out[k]=out.get(k,0.)+beta*c/bound
    k=np.array(sorted(out))
    return k,np.array([out[i] for i in k])

def cap_slice(p,initial,u,parameter,modes=None,anchor=0.,return_normal_angle=False,macro_rate=1.,macro_start=None,offset_modes=None):
    tau=parameter[:,0];eta=tau-anchor
    t=tau if macro_start is None and macro_rate==1. else (anchor if macro_start is None else macro_start)+macro_rate*eta
    W=p.waist;w=p.w
    n,l,ld,b,bd,R0=geometry(w,u)
    g0=w.curve(u,0)
    initialNormal=jet(n,0,1j*n*b,0,0,n*(-b*b+1j*bd))
    T0=1j*initialNormal
    G0=jet(g0,0,w.curve(u,1),0,0,w.curve(u,2))*p.scale[0]
    X=initial[:,:,0]+1j*initial[:,:,1]-G0
    pt=times(X,T0.conj()).real
    pn=times(X,initialNormal.conj()).real
    arc=W.S0(u%TAU)
    if offset_modes is not None and modes is None:
        modes=(offset_modes[0],np.zeros_like(offset_modes[1]))
    if modes is not None:
        fmode,cc=modes;rc=(1-fmode*fmode)*cc
        if offset_modes is not None:
            if not np.array_equal(fmode,offset_modes[0]):raise ValueError('support offset and velocity use different angular modes')
            c0=offset_modes[1];rc0=(1-fmode*fmode)*c0
        def primitive(th):return np.sin(th[:,None]*fmode)@(rc/fmode)
    lo=np.zeros_like(t);hi=np.full_like(t,TAU)
    for _ in range(58):
        th=(lo+hi)/2
        f=(1-t)*W.r0(th)+t*W.r1(th)-arc
        if modes is not None:
            f+=eta*primitive(th)
            if offset_modes is not None:f+=np.sin(th[:,None]*fmode)@(rc0/fmode)
        hi=np.where(f>=0,th,hi);lo=np.where(f<0,th,lo)
    if abs(f).max()>2e-10:raise ArithmeticError(('support arc inversion',float(abs(f).max())))
    nt=np.exp(1j*th);T=1j*nt
    param=th+W.inv(th)
    for _ in range(2):
        na,_,_,beta,_,_=geometry(w,param)
        param-=np.angle(na/nt)/beta
    nsrc,_,_,_,_,ra=geometry(w,param)
    if abs(nsrc-nt).max()>2e-13:raise ArithmeticError('initial normal inversion')
    gsrc=w.curve(param,0);gtar,_=W.support(th)
    e=ellipse(nt.real,nt.imag,W.a,W.d);d=ellipse(nt.imag,nt.real,W.b,W.d)
    re=np.stack((W.R+e[0]+d[0],e[1]-d[1],e[2]+d[2]))
    rho,d1,d2=(1-t)*ra+t*re
    dr,dr1,_=re-ra
    A=W.r1(th)-W.r0(th)
    G0time=(1-t)*gsrc+t*gtar;Gspeed=gtar-gsrc
    if macro_rate!=1.:
        dr=macro_rate*dr;dr1=macro_rate*dr1;A=macro_rate*A;Gspeed=macro_rate*Gspeed
    if modes is not None:
        phase=th[:,None]*fmode;co=np.cos(phase);si=np.sin(phase)
        h=co@cc;hp=si@(-fmode*cc);point=(h+1j*hp)*nt
        rh=co@rc;rh1=si@(-fmode*rc);rh2=co@(-fmode*fmode*rc)
        rho=rho+eta*rh;d1=d1+eta*rh1;d2=d2+eta*rh2
        dr=dr+rh;dr1=dr1+rh1;A=A+primitive(th)
        G0time=G0time+eta*point;Gspeed=Gspeed+point
        if offset_modes is not None:
            G0time+=((co@c0)+1j*(si@(-fmode*c0)))*nt
            rho+=co@rc0;d1+=si@(-fmode*rc0);d2+=co@(-fmode*fmode*rc0)
        if np.any(rho<=0):raise ArithmeticError("loss of the true support curvature radius")
    qy,qu,qyy,qyu,quu=parameter[:,1:].T
    ty=-A*qy/rho
    tu=(l-A*qu)/rho
    tyy=-(A*qyy+2*dr*qy*ty+d1*ty*ty)/rho
    tyu=-(A*qyu+dr*(qy*tu+qu*ty)+d1*ty*tu)/rho
    tuu=(ld-A*quu-2*dr*qu*tu-d1*tu*tu)/rho
    theta=jet(th,ty,tu,tyy,tyu,tuu)
    nr=compose(nt,0,T,0,-nt,parameter,theta)
    rr=compose(rho,dr,d1,dr1,d2,parameter,theta)
    base=jet(R0[0],0,R0[1]*b,0,0,R0[2]*b*b+R0[1]*bd)
    G=compose(G0time,Gspeed,rho*T,dr*T,d1*T-rho*nt,parameter,theta)
    cp=G*p.scale[0]+times(pt,1j*nr)+times(times(pn,ratio(rr,base)),nr)
    value=np.stack((cp.real,cp.imag,initial[:,:,2]),axis=2)
    return (value,th) if return_normal_angle else value

def check_support_origin(p,initial,u,parameter,start,q0,b,c,velocity,shift):
    """Changing the time origin must preserve every actual spatial two-jet."""
    first=cap_slice(p,initial,u,parameter,support_modes(c),start,macro_rate=velocity,
                    macro_start=q0,offset_modes=support_modes(b))
    second=cap_slice(p,initial,u,parameter,support_modes(c),start+shift,macro_rate=velocity,
                     macro_start=q0+velocity*shift,offset_modes=support_modes(b+shift*c))
    err=float(np.max(abs(first-second)))
    if err>2e-9:raise ArithmeticError(('loss of attained waist or spatial two-jet under time-origin shift',err))
    return err

def time_profile(y,start,end,T,t):
    x=np.clip((y-start)/(end-start),0.,1.)
    k=1-x**3*(10-15*x+6*x*x)
    kp=-30*x*x*(1-x)**2/(end-start)
    kpp=-60*x*(1-x)*(1-2*x)/(end-start)**2
    return jet(T+(t-T)*k,(t-T)*kp,0,(t-T)*kpp,0,0)

class DepthContinuation:
    def __init__(self,M,start,end,base):
        self.M=M;self.start=start;self.finish=end;self.base=base
        self.ids=ids=np.flatnonzero(M.y<end)
        w=[v[ids] for v in M.w]
        self.original=raw(w,M.left[ids])
        self.reference=self.sample(M.end)
    def sample(self,t):
        M=self.M;ids=self.ids
        values=[]
        param=time_profile(M.y[ids],self.start,self.finish,M.end,t)
        for k in range(0,len(ids),384):
            sl=slice(k,k+384)
            values.append(cap_slice(M.previous.p,self.original[sl],M.u[ids[sl]],param[sl]))
        return np.concatenate(values)
    def at(self,t):
        if t==self.M.end:return self.base
        out=self.base.copy()
        w=[v[self.ids] for v in self.M.w]
        out[self.ids]+=normalized(w,self.sample(t)-self.reference)
        return out
