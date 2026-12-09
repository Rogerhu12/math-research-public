"""Planar development for a frozen compact radial metric. Both angular primitives keep their full means."""
import numpy as np
from numpy.polynomial import chebyshev as ch
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp

class Position:
    def __init__(self,profile,state,K,N):
        self.profile=profile;self.beta=float(state[-1]);self.k=np.arange(K+1)[:,None]
        co=state[:-1].reshape(K+1,N)
        self.coefficients=(co,2*ch.chebder(co,axis=1),4*ch.chebder(co,m=2,axis=1))
        self.height=solve_ivp(lambda y,z:[2*float(self.mass(np.array([y]))[0])],(0.,1.),[1/40],
                    method="DOP853",rtol=4e-14,atol=8e-16,max_step=1/384,dense_output=True)
        if not self.height.success:raise ArithmeticError(self.height.message)
    def mass(self,y):
        s=(1-y)*(1+y)*(1+y*y)
        return self.profile.mass(y)*np.exp(self.beta*s*y**4)
    def radial_values(self,y):
        return [ch.chebval(2*y-1,a.T) for a in self.coefficients]
    def wave(self,y):
        k=self.k;s=(1-y)*(1+y)*(1+y*y);sp=-4*y**3;spp=-12*y*y
        v,d,dd=self.radial_values(y)
        power=lambda n:s[None,:]**np.maximum(0,k-n)
        w=power(0)*v;wy=power(0)*d+k*power(1)*sp*v
        wyy=power(0)*dd+2*k*power(1)*sp*d+k*(k-1)*power(2)*sp**2*v+k*power(1)*spp*v
        ang=power(1)*v;ang[0]=0
        angy=power(1)*d+(k-1)*power(2)*sp*v;angy[0]=0
        return s,w,7*w+y*wy,8*wy+y*wyy,ang,angy
    def axis(self,y,order):
        r=np.sqrt((1-y)*(1+y)*(1+y*y));t=y/(1+r)**.25
        knots=np.unique(np.r_[0.,t,1.]);a,b=knots[:-1],knots[1:];nodes,weights=leggauss(order)
        tt=(a[:,None]+(nodes+1)*(b-a)[:,None]/2).ravel();rr=(1-tt)*(1+tt)*(1+tt*tt);yy=tt*(1+rr)**.25
        s,w,U,_,_,_=self.wave(yy);v=U.sum(0);m=self.mass(yy);J=1-m*s*v-.25*s*yy**6*v*v
        if min(J)<=0:raise ArithmeticError(("nonpositive axis",float(min(J))))
        slices=((4*tt**3*np.sqrt(J)).reshape(len(a),order)@weights)*(b-a)/2
        return np.r_[np.cumsum(slices[::-1])[::-1],0.][np.searchsorted(knots,t)]
    def fields(self,y,theta):
        s,w,U,Uy,at,aty=self.wave(y);m=self.mass(y);beta=self.beta
        # The original Profile contains unrelated singular intermediates at the pole; Ms has a finite endpoint limit.
        with np.errstate(divide="ignore",invalid="ignore"):ms=self.profile.at(y)["Ms"]+beta*(1-2*s)
        k=2*self.k;cs=np.cos(k*theta);sn=np.sin(k*theta)
        z0=w.T@cs;v=U.T@cs;vy=Uy.T@cs
        bt=(-k*at).T@sn;btt=(-k**2*at).T@cs;bty=(-k*aty).T@sn;btty=(-k**2*aty).T@cs
        y=y[:,None];s=s[:,None];m=m[:,None];ms=ms[:,None];sy=-4*y**3;my=m*ms*sy;r=np.sqrt(s)
        zy=2*m+y**6*v;zyy=2*my+6*y**5*v+y**6*vy
        J=1-m*s*v-.25*s*y**6*v*v
        Jy=-(my*s*v+m*sy*v+m*s*vy)-.25*((sy*y**6+6*s*y**5)*v*v+2*s*y**6*v*vy)
        L=1-y**14*s*bt*bt
        Ly=-(14*y**13*s+y**14*sy)*bt*bt-2*y**14*s*bt*bty
        t=zy*y**4*s*bt/2;ty=((zyy*y**4*s+4*zy*y**3*s+zy*y**4*sy)*bt+zy*y**4*s*bty)/2
        D=J*L-t*t;Dy=Jy*L+J*Ly-2*t*ty
        if min(float(D.min()),float(L.min()))<=0:raise ArithmeticError(("lost horizontal metric",float(D.min()),float(L.min())))
        a=zy*y**4*s*btt/2;ay=((zyy*y**4*s+4*zy*y**3*s+zy*y**4*sy)*btt+zy*y**4*s*btty)/2
        Z=1-a/L;Zy=-ay/L+a*Ly/L**2
        return dict(r=r,b=r*np.sqrt(L),L=L,Ly=Ly,D=D,J=J,turn=Z/np.sqrt(D),turny=(Zy-Z*Dy/(2*D))/np.sqrt(D),
            z=self.height.sol(y[:,0])[0,:,None]+y**7*z0,zy=zy,zt=y**7*s*bt,aT=-zy*y**7*r*bt/np.sqrt(L),m=m)
def periods(v):
    k=np.fft.fftfreq(v.shape[1],1/v.shape[1]);a=np.fft.fft(v,axis=1)/(1j*np.where(k==0,1,k));a[:,0]=0
    f=np.fft.ifft(a,axis=1).real
    return f-f[:,:1],v.mean(1)
def resonance(w,t):
    if abs(w)<.008:
        z=1j*w*t;v=np.ones(len(t),complex);f=np.zeros_like(v);g=f.copy()
        for j in range(15):
            f+=v/(j+1);g+=v/(j+2);v=v*z/(j+1)
        return t*f,1j*t*t*g
    return np.expm1(1j*w*t)/(1j*w),t*np.exp(1j*w*t)/w+1j*np.expm1(1j*w*t)/w**2
def spatial_integral(c,cy,v,vy,b,by,theta):
    # A nonintegral turning is a Floquet factor. Only the remaining periodic velocity is Fourier interpolated.
    n=len(theta);k=np.fft.fftfreq(n,1/n);t=np.r_[theta,2*np.pi]
    phase=1j*np.exp(1j*v);u=np.fft.fft(phase*b)/n;uy=np.fft.fft(phase*(by+1j*b*vy))/n
    w=k+c;j=int(np.argmin(abs(w)));d=w.copy();d[j]=1;ph,dp=resonance(w[j],t)
    exp=np.exp(1j*c*t)
    def ev(a):
        z=n*np.fft.ifft(a);return exp*np.r_[z,z[0]]
    def integral(a):
        z=a/(1j*d);z[j]=0;return ev(z)-z.sum()+a[j]*ph
    si=u/d;si[j]=0;sq=1j*u/d**2;sq[j]=0
    return integral(u),integral(uy)+cy*(t*ev(si)+ev(sq)-sq.sum()+u[j]*dp)

def reconstruct(profile,state,K,N,y,ntheta,axis_order=12,position=None):
    world=Position(profile,state,K,N) if position is None else position;th=2*np.pi*np.arange(ntheta)/ntheta
    f=world.fields(y,th);axis=world.axis(y,axis_order);v,c=periods(f["turn"]);vy,cy=periods(f["turny"])
    xyz=[];Dy=[];Dt=[];gram=[];returns=[];yaw=[];jet_return=[];connection=[]
    for i,yi in enumerate(y):
        r=f["r"][i,0]
        if yi==1:
            xyz.append(np.c_[np.zeros(ntheta),np.zeros(ntheta),f["z"][i]])
            Dy.append(np.full((ntheta,3),np.nan));Dt.append(np.zeros((ntheta,3)));gram.append(np.zeros((ntheta,3)))
            returns.append(0.);yaw.append(abs(2*np.pi*(c[i]-1)));jet_return.append(0.);connection.append(0.);continue
        ry=-2*yi**3/r;s=r*r;L=f["L"][i];b=f["b"][i];by=ry*np.sqrt(L)+r*f["Ly"][i]/(2*np.sqrt(L))
        P,Py=spatial_integral(c[i],cy[i],v[i],vy[i],b,by,th)
        P+=axis[i];Py+=ry*np.sqrt(f["J"][i,0])
        T=1j*np.exp(1j*(c[i]*th+v[i]));Pt=b*T
        expected=f["aT"][i]*T-2*yi**3*np.sqrt(f["D"][i])/(r*np.sqrt(L))*(-1j*T)
        ey=ry*ry+4*f["m"][i,0]**2
        X=np.c_[P[:-1].real,P[:-1].imag,f["z"][i]];V=np.c_[Py[:-1].real,Py[:-1].imag,f["zy"][i]];W=np.c_[Pt.real,Pt.imag,f["zt"][i]]
        a=V/np.sqrt(ey);b=W/r
        xyz.append(X);Dy.append(V);Dt.append(W);gram.append(np.c_[(a*a).sum(1)-1,(a*b).sum(1),(b*b).sum(1)-1])
        yaw.append(abs(2*np.pi*(c[i]-1)));returns.append(abs(P[-1]-P[0]))
        jet_return.append(abs(Py[-1]-Py[0])/np.sqrt(ey));connection.append(float(abs(Py[:-1]-expected).max()/np.sqrt(ey)))
    xyz=np.array(xyz);gram=np.array(gram);norm=abs(.5*(gram[:,:,0]+gram[:,:,2]))+np.hypot(.5*(gram[:,:,0]-gram[:,:,2]),gram[:,:,1])
    peak=np.unravel_index(norm.argmax(),norm.shape)
    values=dict(y=y,theta=th,xyz=xyz,derivative_y=np.array(Dy),derivative_theta=np.array(Dt),relative_gram_error=gram,turn_mean=c,axis=axis,
                horizontal_return=returns,angle_return=yaw,normalized_radial_return=jet_return,normalized_connection=connection)
    info=dict(shape=[len(y),ntheta],Gram_peak=float(norm.max()),where=[float(y[peak[0]]),float(th[peak[1]])],all_three=np.max(abs(gram),axis=(0,1)).tolist(),
      maximum_horizontal_return=float(max(returns)),maximum_turning_return=float(max(yaw)),maximum_normalized_radial_seam=float(max(jet_return)),
      radial_connection_discrepancy=float(max(connection)),minimum_horizontal_metric_ratio=float(f["D"].min()),axis_waist=float(axis[0]),
      waist_turning=float(yaw[0]),waist_horizontal_return=float(returns[0]),pole=xyz[-1,0].tolist(),pole_Cartesian_first_jet=[[1.,0.,0.],[0.,1.,0.]],
      max_conditional_paired_chord=float(np.max(abs(abs(xyz[:,0,2])-abs(xyz[:,ntheta//4,2])))))
    return values,info
