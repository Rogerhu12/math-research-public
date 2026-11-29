"""Closed-ring registration and seven genuine rigid and material velocities, with the full physical two-jet."""
import numpy as np


def average(q):return q.mean(axis=1,keepdims=True)
def dot(x,y):return np.sum(x*y,axis=-1)
def ex(x):return x[...,None]
def mat(A,v):return np.einsum('rij,rnj->rni',A,v)


def angular(x,order):
    n=x.shape[1];freq=np.fft.fftfreq(n,1/n)
    if order<0:
        mult=np.zeros(n,dtype=complex);mult[1:]=1/(1j*freq[1:])
    else:mult=(1j*freq)**order
    mult=mult.reshape((1,n)+(1,)*(x.ndim-2))
    def one(v):
        a=np.fft.ifft(np.fft.fft(v,axis=1)*mult,axis=1).real
        return a-a[:,:1] if order<0 else a
    return one(x.real)+1j*one(x.imag) if np.iscomplexobj(x) else one(x)


def product(a,b):
    v,r,rr=a;w,s,ss=b
    return v*w,r*w+v*s,rr*w+2*r*s+v*ss


def polynomial(s,order):
    co=[1.]
    for k in range(1,order+1):co.append(co[-1]*(1.5-k)/k)
    a=np.full_like(s,co[-1]);b=np.zeros_like(s);c=np.zeros_like(s)
    for v in reversed(co[:-1]):
        c=c*s+2*b;b=b*s+a;a=a*s+v
    return a,b,c


def register(r,gamma,degree,order):
    g,gr,grr=gamma;n=g.shape[1];r=np.asarray(r)[:,None]
    if not n%2 or n<4*order*degree+1:raise ValueError('Full finite speed polynomial required.')
    gp,grp,grrp=(angular(z,1) for z in gamma)
    H=gp/ex(r);Hr=grp/ex(r)-H/ex(r);Hrr=grrp/ex(r)-2*Hr/ex(r)
    s=dot(H,H)-1;sr=2*dot(H,Hr);srr=2*(dot(Hr,Hr)+dot(H,Hrr))
    coeff=np.fft.fft(s.real,axis=1)/n;k=2*degree
    delta=np.sum(abs(coeff[:,:k+1]),axis=1)+np.sum(abs(coeff[:,-k:]),axis=1)
    freq=np.fft.fftfreq(n,1/n)
    cur=np.sum(abs(coeff)*freq[None,:]**2,axis=1)
    delta=np.minimum(delta,np.max(abs(s.real),axis=1)+.5*(np.pi/n)**2*cur)
    leak=np.max(np.sum(abs(coeff[:,k+1:-k]),axis=1))
    if np.any(delta>=.93):raise FloatingPointError(f'Unclosed positive-speed series at r={r[np.argmax(delta),0]:.17g}, bound {delta.max():.8g}.')
    q,b,c=polynomial(s,order);qr=b*sr;qrr=c*sr**2+b*srr
    l,lr,lrr=map(average,(q,qr,qrr));inv=(1/l,-lr/l**2,2*lr**2/l**3-lrr/l**2)
    J,Jr,Jrr=product((q,qr,qrr),inv);P,Pr,Prr=product(gamma,tuple(ex(v) for v in inv))
    Pp,Ppp,Prp=angular(P,1),angular(P,2),angular(Pr,1)
    Jp=angular(J,1);br=angular(Jr,-1);brr=angular(Jrr,-1)
    phase=np.arange(n)*2*np.pi/n+angular(J-1,-1)
    beta=-br/J;betap=(-Jr-beta*Jp)/J;betar=(-brr-beta*Jr)/J
    T=Pp/ex(r*J);Pr0=Pr+ex(beta)*Pp
    Prr0=Prr+2*ex(beta)*Prp+ex(beta**2)*Ppp+ex(betar+beta*betap)*Pp
    Prp0=(Prp+ex(betap)*Pp+ex(beta)*Ppp)/ex(J)
    Tr=Prp0/ex(r)-T/ex(r)
    first=1.
    for j in range(1,order+2):first*=abs((1.5-j)/j)
    tail=first*delta**(order+1)/(1-delta)
    # Sum of the absolute nonconstant coefficients at delta is 1-sqrt(1-delta).
    # Every finite polynomial is therefore >=sqrt(1-delta) throughout this interval.
    bound=(2*np.sqrt(1+delta)+tail)*tail/(1-delta)
    return dict(P=P,Pr0=Pr0,Prr0=Prr0,T=T,Tr=Tr,Prp0=Prp0,Ppp0=(Ppp-ex(Jp/J)*Pp)/ex(J*J),
      J=J,phase=phase,r=r,speed_l1=delta,speed_leak=leak,computed_angular_metric_bound=bound,
      literal_J_mean_error=float(np.max(abs(average(J).real-1))),actual_period_error=[float(np.max(abs(average(y).real))) for y in (Jr,Jrr)],
      literal_angular_metric=(1+s)/q**2-1)


def gauge(st,pose):
    r=st['r'];P=st['P'];T=st['T'];Pr=st['Pr0'];J=st['J']
    Q,Qr,Qrr,t,tr,trr=pose;QT=np.swapaxes(Q,1,2)
    Om=QT@Qr;Omr=np.swapaxes(Qr,1,2)@Qr+QT@Qrr
    v=mat(QT,tr[:,None]);vr=mat(QT,trr[:,None])-mat(Om,v)
    D=Pr+v+mat(Om,P);Dr=st['Prr0']+vr+mat(Omr,P)+mat(Om,Pr)
    g=average(J*dot(T,T));a=average(J*dot(D,T))
    ar=average(J*(dot(Dr,T)+dot(D,st['Tr'])));gr=2*average(J*dot(T,st['Tr']))
    rate=-a/(r*g);rate_r=-(ar+(g+r*gr)*rate)/(r*g)
    return rate[:,0],rate_r[:,0]


def physical(st,pose,rate,rate_r):
    Q,Qr,Qrr,t,tr,trr=pose;r=st['r'];c=rate[:,None,None];dc=rate_r[:,None,None]
    P,T=st['P'],st['T'];Pp=ex(r)*T;D=st['Pr0']+c*Pp
    F=t[:,None]+mat(Q,P);Fr=tr[:,None]+mat(Qr,P)+mat(Q,D)
    rr=trr[:,None]+mat(Qrr,P)+2*mat(Qr,D)+mat(Q,st['Prr0']+2*c*st['Prp0']+c*c*st['Ppp0']+dc*Pp)
    return F,Fr,mat(Q,T),rr,mat(Qr,T)+mat(Q,(st['Prp0']+c*st['Ppp0'])/ex(r)),mat(Q,st['Ppp0']/ex(r*r))


def complete_velocity_observations(st,scales):
    P,T,J=st['P'],st['T'],st['J'];a=dot(st['Pr0'],T)
    A=np.concatenate((T,np.cross(P,T),ex(st['r']*dot(T,T))),axis=2);rows=[]
    for k,(ak,H,w) in enumerate(zip(a,A,J)):
        W=np.sqrt(w[:,None]/len(w));U,s,Vh=np.linalg.svd(W*H*scales,full_matrices=False)
        rhs=U.T@(W[:,0]*ak);threshold=np.finfo(float).eps*max(H.shape)*s[0];keep=s>threshold
        coef=np.divide(-rhs,s,out=np.zeros_like(rhs),where=keep);z=scales*(Vh.T@coef);h=ak+H@z
        rows.append(dict(r=float(st['r'][k,0]),singular=s.tolist(),Vh=Vh.tolist(),least_squares_velocity=z.tolist(),
            floating_rank=int(keep.sum()),floating_threshold=float(threshold),complete_rhs_projection=rhs.tolist(),
            residual_rms=float(np.linalg.norm(W[:,0]*h)),residual_max=float(np.max(abs(h)))))
    return rows
