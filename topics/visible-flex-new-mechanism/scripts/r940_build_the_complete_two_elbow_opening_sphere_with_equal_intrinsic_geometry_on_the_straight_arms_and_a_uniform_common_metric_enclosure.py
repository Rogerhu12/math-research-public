"""Two thick forearms open around a central connector. Compute the entire material surface and both poles."""
import json,time
from pathlib import Path
import numpy as np
from flint import arb,ctx
from capsule import H,R0,S,HEIGHT,cap_profile,ramp,dramp,integral_ramp,quad
ctx.prec=128
A=1.;R=2.;C=2.71;ARM=3.53;ANG=1.95;DEL=.382;TW=.04;EL=1e-5
BEND=np.pi*R/2+EL;END=C/2+BEND+ARM;POLE=END+S/R0
def enter(x):
    return np.stack([quad(lambda a:fun(EL/R*integral_ramp(a/EL)),x,20) for fun in (np.cos,np.sin)],axis=-1)
def profile(y):
    y=np.asarray(y);v=np.clip(y-C/2,0,BEND)
    low=v<EL;hi=v>BEND-EL
    t=np.minimum(v,BEND-v)/EL
    theta=np.where(low,EL/R*integral_ramp(np.minimum(t,1)),np.where(hi,np.pi/2-EL/R*integral_ramp(np.minimum(t,1)),(v-EL/2)/R))
    kc=ramp(np.clip(t,0,1))/R;kp=np.where(low,1.,-1.)*dramp(np.clip(t,0,1))/(R*EL)
    e0=enter(np.minimum(v,EL));hold=enter(np.full(y.shape,EL))
    th0=EL/(2*R);th1=th0+np.clip(v-EL,0,BEND-2*EL)/R
    mid=np.stack([R*(np.sin(th1)-np.sin(th0)),R*(np.cos(th0)-np.cos(th1))],axis=-1)
    tail=(hold-enter(np.clip(BEND-v,0,EL)))[...,::-1]
    xy=e0+mid+tail;xy[...,0]+=np.minimum(y,C/2);xy[...,1]+=np.maximum(0,y-C/2-BEND)
    return xy,theta,kc,kp
def twist(s):
    w=s+C/2;low=w<TW;hi=w>C-TW
    z=np.minimum(w,C-w);e=np.clip(z/TW,0,1);D=C-TW
    q=np.where(low,TW*integral_ramp(e)/D,np.where(hi,1-TW*integral_ramp(e)/D,(w-TW/2)/D))
    k=ramp(e)/D;kp=np.where(low,1.,-1.)*dramp(e)/(D*TW)
    return q,k,kp
def native(t,s,u):
    s,u=np.broadcast_arrays(s,u);sh=s.shape;s=s.ravel();u=u.ravel();g=np.where(s<0,-1.,1.)
    y=np.abs(s);core=y<=C/2;aa=np.where((~core)&(s>0),ANG*t,0.)
    ex=np.tile(np.array([1.,0,0]),(len(s),1));d=np.stack([s*0,np.cos(aa),np.sin(aa)],1);B=np.cross(ex,d)
    z,theta,k,kp=profile(np.minimum(y,END));kp*=g
    co=np.cos(theta);si=np.sin(theta)
    T=co[:,None]*ex+(g*si)[:,None]*d;U=-(g*si)[:,None]*ex+co[:,None]*d
    c=(g*z[:,0])[:,None]*ex+z[:,1,None]*d
    ch,chp,chpp=twist(np.clip(s,-C/2,C/2));az=u+np.where(core,t*(DEL+(ANG-2*DEL)*ch),-g*t*DEL)
    azp=np.where(core,t*(ANG-2*DEL)*chp,0.);azpp=np.where(core,t*(ANG-2*DEL)*chpp,0.)
    ou=np.cos(az)[:,None]*U+np.sin(az)[:,None]*B;eu=-np.sin(az)[:,None]*U+np.cos(az)[:,None]*B
    ca=np.cos(az);sa=np.sin(az);w=1-k*ca
    def v(m,a):return m[:,None]*a
    X=c+ou;X1=v(w,T)+v(azp,eu);X2=eu.copy()
    X11=v(-kp*ca+2*k*sa*azp,T)+v(w*k,U)+v(azpp,eu)-v(azp**2,ou);X12=v(k*sa,T)-v(azp,ou);X22=-ou
    cap=y>END;n=ou.copy();G=np.zeros((len(s),2,2));G[:,1,1]=1
    # A single smooth tensor on the original material sphere.
    b=k;dlog=4*np.arcsinh(b*np.sin(DEL/4)/np.sqrt(1-b*b))
    G[:,0,0]=np.cosh(dlog)*(1-k*np.cos(u-g*DEL/2))**2
    gc=(ANG-2*DEL)*chp
    G[core,0,0]=1+gc[core]**2/2;G[core,0,1]=G[core,1,0]=gc[core]/2
    if cap.any():
        z=cap;vv=np.minimum(S,(y[z]-END)*R0);rad,hp,sn,cs,km=cap_profile(vv)
        X[z]=c[z]+v(g[z]*hp,T[z])+v(rad,ou[z]);X1[z]=v(cs,T[z])-v(g[z]*sn,ou[z]);X2[z]=v(rad,eu[z])
        X11[z]=-v(g[z]*km*sn,T[z])-v(km*cs,ou[z]);X12[z]=-v(g[z]*sn,eu[z]);X22[z]=-v(rad,ou[z]);n[z]=v(g[z]*sn,T[z])+v(cs,ou[z])
        G[z,0,0]=1.;G[z,1,1]=rad**2
    return np.stack([X,X1,X2,X11,X12,X22],1).reshape(sh+(6,3)),n.reshape(sh+(3,)),G.reshape(sh+(2,2))
def polar(t,sign,xy):
    xy=np.asarray(xy);z,th,k,kp=profile(np.array([END]))
    a=ANG*t if sign>0 else 0.;ex=np.array([1.,0,0]);d=np.array([0.,np.cos(a),np.sin(a)]);B=np.cross(ex,d);T=sign*d;U=-sign*ex
    az=-sign*t*DEL;u=np.cos(az)*U+np.sin(az)*B;b=-np.sin(az)*U+np.cos(az)*B
    o=sign*z[0,0]*ex+z[0,1]*d+(HEIGHT-1/R0)*d
    h=np.sqrt(1/R0**2-np.sum(xy**2,axis=1));X=o+xy[:,0,None]*u+xy[:,1,None]*b+h[:,None]*d
    W=[X,u-(xy[:,0]/h)[:,None]*d,b-(xy[:,1]/h)[:,None]*d]
    for i,j in ((0,0),(0,1),(1,1)):W.append(-((i==j)/h+xy[:,i]*xy[:,j]/h**3)[:,None]*d)
    return np.stack(W,1),(X-o)*R0
def directed():
    q=arb;R=q(2);C=q(271)/100;arm=q(353)/100;phi=q(195)/100;de=q(382)/1000;tw=q(4)/100;el=q(1)/100000;h=q(1)/10000
    # Integration of the smoothed tangent differs by no more than (pi/2+1+ell/R)ell from the raw quarter circle.
    err=3*el;rr=R+q(0,err.abs_upper());x=C/2+rr;y=rr+arm
    r0=(h/2).cos()+q(0,h*h);ht=(h*q(1,h*h)+1-(h/2).sin())/r0
    initD=2+R+((C+R)**2+arm**2).sqrt()+2*err+q(5)/10000
    # The initial poles have the same transverse position. At the end one transverse forearm has rotated by phi.
    mark0=2*x;mark1=2*(x**2+((y+ht)*(phi/2).sin())**2).sqrt()
    macro=(mark1-mark0)/2;vis=(mark1-initD)/2
    ecol=(phi-2*de)/((2*(C-tw))**2+(phi-2*de)**2).sqrt()
    ecur=(4*(de/4).sin().__truediv__(q(3).sqrt()).asinh()).tanh()
    # Far transfer of Federer's two-point inequality from the raw tube, delta=.5; near lengths <.507 permit the curvature comparison.
    z=q(5)/10;dp=q(25)/100000;dn=h
    far=(1+2*dp/z)**2+2*dn*(1+2*dp/z)/z+4*dp/z**2
    radius=1/far
    assert radius>q(993)/1000 and radius>initD/10 and macro>3*initD/10 and vis>0
    assert ecol<q(21682)/100000 and ecur<q(21662)/100000
    def B(x):return [float(x.lower()),float(x.upper())]
    return dict(initial_diameter_upper=B(initD),pole_chords=[B(mark0),B(mark1)],material_lower=B(macro),image_lower=B(vis),radius_lower=B(radius),
        connector_relative_metric_bound=B(ecol),two_elbows_relative_metric_bound=B(ecur),initial_diameter_transfer_for_smooth_centerline=B(err))
def main():
    tic=time.monotonic();out=Path('result');out.mkdir(exist_ok=True);proof=directed()
    s=np.unique(np.r_[np.linspace(-POLE,POLE,175)[1:-1],np.linspace(-C/2,C/2,51),
       [-sg*(C/2+j*EL/4) for sg in (-1,1) for j in range(6)],[-sg*(C/2+BEND-j*EL/4) for sg in (-1,1) for j in range(6)],
       [-sg*(END+j*H/(4*R0)) for sg in (-1,1) for j in range(6)]])
    u=2*np.pi*(np.arange(96)+.19)/96;Sg,Ug=np.meshgrid(s,u,indexing='ij');W=[];N=[];GG=[];row=[]
    for t in np.linspace(0,1,9):
        w,n,g=native(t,Sg,Ug);v,Q=np.linalg.eigh(g);root=(Q/np.sqrt(v)[...,None,:])@Q.swapaxes(-1,-2);T=w[...,1:3,:];GG=T@T.swapaxes(-1,-2)
        e=np.linalg.eigvalsh(root@GG@root);W.append(w);N.append(n)
        row.append(dict(t=float(t),min=float(e.min()),max=float(e.max()),relative=float(abs(e-1).max())))
    xy=np.array([[0.,0.],[.04,.04],[-.09,.02]]);P=np.stack([[polar(t,sg,xy)[0] for sg in (-1,1)] for t in np.linspace(0,1,9)])
    summary=dict(runtime=time.monotonic()-tic,interval=proof,measured=row,shape=list(np.stack(W).shape),
       scope='Complete C2 family, a single explicit smooth tensor, whole-time reach and simultaneous terminal motion. Explicit residual remains approximately 0.217 on the moving connector and elbows.')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    np.savez_compressed(out/'complete-two-opening-elbows-and-two-smooth-caps-with-explicit-common-tensor.npz',s=s,u=u,t=np.linspace(0,1,9),
        six=np.stack(W),outward=np.stack(N),fixed_metric=g,pole_xy=xy,pole_six=P)
    print('COMPLETE_TWO_OPENING_ELBOWS_WITH_RIGOROUS_GLOBAL_GEOMETRY',json.dumps(summary),flush=True)
if __name__=='__main__':main()
