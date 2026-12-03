"""Whole-surface material-angle warm start, with a directly integrated geodesic belt on the new waist."""
import numpy as np
from scipy.interpolate import CubicSpline,PchipInterpolator
from scipy.integrate import cumulative_simpson
from bbc97128_cap_order_three import Profile,quint
from bbc97128_weak_cylindrical import SLOTS

def material_grid(speed):
    ext=np.arange(len(speed)+1)*2*np.pi/len(speed)
    a=cumulative_simpson(np.r_[speed,speed[0]],x=ext,initial=0.)
    return 2*np.pi*a/a[-1]
def periodic(field,v):
    a=np.linspace(0.,2*np.pi,field.shape[-1]+1)
    return CubicSpline(a,np.concatenate((field,field[...,:1]),axis=-1),axis=-1,bc_type='periodic')(v)
def ck_belt(waist,profile,m=256):
    u0=np.arange(2048)*2*np.pi/2048;v=np.arange(m)*2*np.pi/m
    t0=waist.world(u0)[0][1];theta=PchipInterpolator(material_grid(np.linalg.norm(t0,axis=0)),np.r_[u0,2*np.pi])(v)
    g,_,kappa=waist.world(theta);one=np.ones_like(theta);zero=0*one
    X=np.vstack((zero,g[0]));U=np.vstack((one,zero,zero));T=np.vstack((zero,g[1]/np.linalg.norm(g[1],axis=0)))
    N=np.cross(U.T,T.T).T;state=np.vstack((X,U,T,N,zero,kappa));L=profile.l
    end=getattr(profile,'belt_t_end',.095);nref=241 if end==.095 else int(np.ceil(end/.0004))+1
    ts=np.linspace(0,end,nref);rr=np.asarray([profile.radial(t) for t in ts]);r,rl,rll,a=rr.T
    al=np.gradient(a,ts*L,edge_order=2);al[0]=0
    K=-(rll-rl*al/a)/(r*a*a);K[0]=waist.K
    V=np.column_stack((r,rl/a,a,al,K))
    def target(t):return np.array([np.interp(t,ts,V[:,i]) for i in range(V.shape[1])])
    k=np.arange(m//2+1);f=1j*k;f[k>m//3]=0
    def der(q):return np.fft.irfft(np.fft.rfft(q)*f,n=m)
    def ode(t,s):
        r,rp,a,al,K=target(t);U,T,N=s[3:6],s[6:9],s[9:12];m0,n=s[-2:]
        if abs(n).min()<.1:raise ArithmeticError('latitude became characteristic')
        l=(K+m0*m0)/n
        return L*a*np.vstack((U,l*N,m0*N,-l*U-m0*T,(der(l)-2*rp*m0)/r,(der(m0)+rp*(l-n))/r))
    def facts(t,s):
        r,rp,a,al,K=target(t);U,T,N=s[3:6],s[6:9],s[9:12];m0,n=s[-2:];l=(K+m0*m0)/n
        h=(l+n)/2;peak=np.max(abs(h)+np.sqrt(np.maximum(0,h*h-K)))
        V=np.fft.irfft(np.fft.rfft(s[:3],axis=-1)*f,n=m,axis=-1)
        e=float(np.max(np.linalg.norm(V-r*T,axis=0))/r)
        return float(peak),e,np.stack((s[:3],L*a*U,L**2*(al*U+a*a*l*N)))
    times=[0.];jets=[facts(0.,state)[2]];facts_last=facts(0.,state)[:2]
    dt=.00008
    limit=1100 if end==.095 else int(.93*end/dt)
    for j in range(1,limit+1):
        t=(j-1)*dt
        try:
            k1=ode(t,state);k2=ode(t+dt/2,state+k1*dt/2);k3=ode(t+dt/2,state+k2*dt/2);k4=ode(t+dt,state+k3*dt)
            state=state+dt*(k1+2*k2+2*k3+k4)/6
            kin,err,qs=facts(t+dt,state)
        except ArithmeticError:break
        if not np.isfinite(kin) or kin>3.86 or err>.002:break
        if j%5==0:
            times.append(t+dt);jets.append(qs);facts_last=(kin,err)
    return np.array(times),np.array(jets),dict(end_t=times[-1],accepted_stations=len(times),sampling_angles=m,
                       terminal_principal_abs=facts_last[0],terminal_frame_position_residual=facts_last[1],
                       reference_width=L,reference_t_r_rprime_speed_Gauss=np.column_stack((ts[::8],V[::8,0],V[::8,1],V[::8,2],V[::8,4])).tolist())
def whole_start(model,ref,body=None):
    if body is None:body=ref
    u=np.arange(512)*2*np.pi/512;ext=np.r_[u,2*np.pi];ww=model.waist
    g=ww.world(u)[0];v0=material_grid(np.linalg.norm(g[1],axis=0))[:-1]
    cached={}
    def original(t):
        if t not in cached:
            v=v0+quint(np.clip((t-.23)/.54,0.,1.))[0]*(u-v0)
            old=body.raw if body is not ref and ref.l*(1-t)<ref.rho else body
            w=np.linalg.norm(old.at([t],u,0,1)[:,0],axis=0)
            angle=PchipInterpolator(material_grid(w),ext)(v)
            cached[t]=old.at([t],angle)[:,0]
        return cached[t]
    times,js,diag=ck_belt(ww,model.reference);te=times[-1]
    if len(times)>1:
        belt=CubicSpline(times,js[:,0],axis=0,bc_type=((1,js[0,1]),(1,js[-1,1])))
    last=periodic(js[-1],v0);h=.0001
    if te>=h:
        o=original(te);d1=(original(te+h)-original(te-h))/(2*h);d2=(original(te+h)-2*o+original(te-h))/h**2
    else:
        o=original(te);v1,v2,v3=[original(te+h*i) for i in [1,2,3]]
        d1=(-3*o+4*v1-v2)/(2*h);d2=(2*o-5*v1+4*v2-v3)/h**2
    c0,c1,c2=last-np.array([o,d1,d2]);end=.45;span=end-te;t=np.linspace(0,1,16*model.j+1);arr=[]
    for q in t:
        if q<te:pos=periodic(belt(q),v0)
        else:
            z=np.clip((q-te)/span,0,1);ss=1-quint(z)[0]
            pos=original(q)+ss*c0+span*(z-6*z**3+8*z**4-3*z**5)*c1+.5*span**2*z*z*(1-z)**3*c2
        if q<ww.end:pos-=ww.lift([q],u)[0,:,0]
        if ref.l*(1-q)<ref.endcap.width:pos-=ref.endcap.jets([q],u,ref.l)[0,:,0]
        arr.append(pos)
    f=np.fft.rfft(arr,axis=2)/len(u);C=2*f.real;C[:,1]=-2*f[:,1].imag;C[:,:,0]*=.5
    DC=np.gradient(C,t,axis=0,edge_order=2);B=model.B(t);Bd=model.B(t,1);x=np.zeros(model.next)
    for c,k,A,p,idx in model.rows:
        mat=np.vstack((B@A,.016*Bd@A));rhs=np.r_[C[:,c,k]-B@p,.016*(DC[:,c,k]-Bd@p)]
        x[idx]=np.linalg.lstsq(mat,rhs,rcond=1e-12)[0]
    return x[model.kept],diag
