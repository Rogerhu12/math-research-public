"""An actual closed initial torus and periodic material rings evolving with their common binormal speed."""
import json,time
from pathlib import Path
import numpy as np
from scipy.special import beta,betainc
from scipy.fft import rfft,irfft
from flint import arb,ctx
ctx.prec=144
m=384
P=3.035;L=2*np.pi*P;BEND=2.148;SIDE=.36;EPS=3.e-5;SMOOTH=.0001;RWORK=.994
r0=1.012;r1=1.07
mu=float(np.prod([(2*j-1)/(2*j) for j in range(1,m+1)]))
def integ(v,deg):
    return .5*beta(.5,(deg+1)/2)*betainc(.5,(deg+1)/2,np.sin(v)**2)
def ring(t,u):
    r=(1-t)*r0+t*r1;a=(P-r)/mu
    g=np.mod(u+t*L/4,L);n=(g/(L/4)).astype(int).clip(0,3)
    k=g-(L/4)*n;v=np.where(n%2==0,k,L/4-k)
    low=v*0;high=low+np.pi/2
    for j in range(51):
        x=(low+high)/2;s=r*x+a*integ(x,2*m)
        low=np.where(s<v,x,low);high=np.where(s<v,high,x)
    x=(low+high)/2;co=np.cos(x);si=np.sin(x)
    nx=np.where((n==0)|(n==3),co,-co);ny=np.where(n<2,si,-si)
    xx=np.sign(nx)*(r*co+a*co**(2*m+1)/(2*m+1))
    yy=np.sign(ny)*(r*si+a*integ(x,2*m+1))
    rho=r+a*co**(2*m);kap=1/rho;kp=2*m*a*ny*(nx**(2*m-1))/rho**3
    v0=np.zeros_like(xx);vec=lambda a,b,c:np.stack([a,b,c],-1)
    xyz=vec(v0,xx,yy);T=vec(v0,-ny,nx);N=vec(v0,-nx,-ny);B=vec(1+v0,v0,v0)
    return xyz,T,N,B,kap,kp,nx,ny
def fixed_side(s):
    # sin^4 on an exactly straight half-side, with C3 joining to the unchanged smooth convex bends.
    v=np.pi*s/SIDE;k=np.pi/SIDE
    h=EPS*(3-4*np.cos(2*v)+np.cos(4*v))/8
    hp=EPS*k*(np.sin(2*v)-.5*np.sin(4*v))
    hpp=EPS*k*k*(2*np.cos(2*v)-2*np.cos(4*v))
    hppp=EPS*k**3*(-4*np.sin(2*v)+8*np.sin(4*v))
    sig=np.hypot(1,hp);sgp=hp*hpp/sig;turn=hpp/sig**2;tp=hppp/sig**2-2*hpp*sgp/sig**3
    return h,hp,sig,sgp,turn,tp
def bend(z):
    from scipy.special import roots_legendre
    end=np.pi*BEND+SMOOTH;z=np.asarray(z)
    def geo(u):
        a=np.clip(np.minimum(u,end-u)/SMOOTH,0,1);smooth=a**3*(10-15*a+6*a*a)
        small=(SMOOTH/BEND)*a**4*(2.5-3*a+a*a)
        theta=np.where(u<SMOOTH,small,np.where(u>end-SMOOTH,np.pi-small,(u-SMOOTH/2)/BEND))
        rate=smooth/BEND
        acc=np.where(u<end/2,1.,-1.)*30*a*a*(1-a)**2/(SMOOTH*BEND)
        return theta,rate,acc
    xs,wt=roots_legendre(36);dx=np.zeros_like(z);dy=np.zeros_like(z)
    for a,b in [(0.,SMOOTH),(SMOOTH,end-SMOOTH),(end-SMOOTH,end)]:
        width=np.clip(z-a,0,b-a);x=a+width[...,None]*(xs+1)/2;theta=geo(x)[0]
        dx+=width*np.sum(wt*np.cos(theta),axis=-1)/2;dy-=width*np.sum(wt*np.sin(theta),axis=-1)/2
    return dx,dy,*geo(z)
def whole_initial(v,u):
    v,u=np.broadcast_arrays(v,u);shape=v.shape;v=v.ravel();u=u.ravel()
    bend_length=np.pi*BEND+SMOOTH;half=SIDE+bend_length
    v=np.mod(v,2*half);sg=np.where(v<half,1.,-1.);v=np.mod(v,half)
    Y=-bend(np.array([bend_length]))[1][0]/2
    side=v<=SIDE;cx=np.zeros_like(v);cy=cx.copy();sig=cx.copy();sigp=cx.copy();jj=cx.copy();jp=cx.copy();az=cx.copy()
    vv=v[side];hh,hp,sig[side],sigp[side],theta,tp=fixed_side(vv)
    jj[side]=-theta;jp[side]=-tp;cx[side]=vv-SIDE/2;cy[side]=Y+hh;az[side]=np.arctan(hp)
    ix=~side
    if np.any(ix):
        dx,dy,th,rt,ac=bend(v[ix]-SIDE)
        cx[ix]=SIDE/2+dx;cy[ix]=Y+dy;az[ix]=-th;sig[ix]=1.;jj[ix]=rt;jp[ix]=ac
    z=v*0;vec=lambda a,b,c:np.stack([a,b,c],-1)
    T=vec(sg*np.cos(az),sg*np.sin(az),z);nr=vec(-sg*np.sin(az),sg*np.cos(az),z);up=vec(z,z,z+1)
    cg=ring(0,u);x,y=cg[0][:,1],cg[0][:,2];nx,ny=cg[6:8];kap=cg[4]
    sc=lambda q,a:q[:,None]*a
    nu=sc(nx,nr)+sc(ny,up);v0=sig+jj*x
    W=np.stack([vec(sg*cx,sg*cy,z)+sc(x,nr)+sc(y,up),sc(v0,T),sc(-ny,nr)+sc(nx,up),
                sc(sigp+jp*x,T)-sc(v0*jj,nr),sc(-jj*ny,T),-sc(kap,nu)],axis=1)
    return W.reshape(shape+(6,3)),nu.reshape(shape+(3,)),v0.reshape(shape)

def proof():
    q=arb;R=q(2148)/1000;l=q(36)/100;e=q(3)/100000;smooth=q(1)/10000;rr=q(994)/1000
    r=q(1012)/1000;rT=q(107)/100;per=q(3035)/1000;pi=q.pi();mu=q(1)
    for j in range(1,m+1):mu*=q(2*j-1)/(2*j)
    A=(per-r)/mu;AT=(per-rT)/mu
    def diag(v):
        cs=v.cos();sn=v.sin();I=sn
        for j in range(3,2*m+2,2):I= (sn*cs**(j-1)+(j-1)*I)/j
        return r*cs+A*cs**(2*m+1)/(2*m+1),r*sn+A*I
    num=1024;best=q(0);xmax=r+A/(2*m+1)
    for j in range(num):
        x,_=diag(pi*j/(2*num));_,y=diag(pi*(j+1)/(2*num))
        upper=((R+l/2+x)**2+y**2).sqrt().upper();best=max(best,upper)
    _,ytop=diag(pi/2);terminal_x=rT+AT/(2*m+1)
    slope=4*pi*e/l;dp=e;dn=slope
    far_distance=q(2)/5
    inv=(1+2*dp/far_distance)**2/R+2*dn*(1+2*dp/far_distance)/far_distance+4*dp/far_distance**2
    rcurve=1/inv
    oldlength=2*R*((far_distance+2*dp)/(2*R)).asin()
    newlength=oldlength*(1+slope**2).sqrt()
    D=2*(best+2*smooth+e+xmax*slope)
    assert rcurve>xmax+rr and newlength<pi*R/2
    assert 4*e*(pi/l)**2<1/R and rr<r and D<10*rr and ytop-terminal_x>3*D/10
    A=lambda x:[float(x.lower()),float(x.upper())]
    return dict(raw_spindle_radius=A(best),curved_spine_tube_lower=A(rcurve),close_spine_length_upper=A(newlength),
                profile_half_width=A(xmax),initial_diameter_upper=A(D),whole_initial_radius_lower=A(rr),
                two_mark_conditional_lower=A(ytop-terminal_x),macro_margin=A(ytop-terminal_x-3*D/10),
                joint_lower_passage_over_any_same_meridian='d0(u1,u2)=circle_distance(u1,u2) on the full material torus')
def spectral(n):
    freq=2*np.pi*np.arange(n//2+1)/L
    def D(v):return irfft(1j*freq*rfft(v,axis=-1),n=n,axis=-1)
    def mask(v,cut):
        # Dealising the new right-hand sides only; compare distinct truncations and position derivatives.
        a=rfft(v,axis=-1);a[...,cut+1:]=0
        return irfft(a,n=n,axis=-1)
    return D,mask
def solve(t,n,nstep,save):
    u=L*np.arange(n)/n;g0=ring(0,u);g=ring(t,u);xx=g0[0][:,1];kap0=g0[4];kpu=g0[5];c0=g0[6];s0=g0[7]
    D,mask=spectral(n);cut=n//3
    X,T,N,B,k,_,_,_=g;Y=np.concatenate([k[None],np.zeros((1,n)),X.T,T.T,N.T,B.T])
    def metric(s):
        h,hp,sig,sgp,theta,tp=fixed_side(s)
        return sig-theta*xx,theta*s0,theta*kap0*c0,theta*(kpu*c0-kap0**2*s0),sgp-tp*xx
    def rhs(s,y):
        w,wu,wuu,wuuu,ws=metric(s);k,q=y[:2];X,T,N,B=y[2:5],y[5:8],y[8:11],y[11:14]
        if not(np.min(k)>.003 and np.max(k)<3 and np.max(abs(q))<4):raise ArithmeticError('positive-Frenet/finite-curvature integration gate')
        ku=D(k);qu=D(q);Z=(wuu-w*q*q)/k
        ks=-w*qu-2*wu*q
        qs=(wuuu-wu*q*q-2*w*q*qu-Z*ku)/k+k*wu
        return mask(np.concatenate([ks[None],qs[None],w*B,wu*B-w*q*N,w*q*T+Z*B,-wu*T-Z*N]),cut)
    def fields(s,y):
        w,wu,wuu,wuuu,ws=metric(s);k,q=y[:2];X,T,N,B=y[2:5],y[5:8],y[8:11],y[11:14]
        Z=(wuu-w*q*q)/k
        W=np.stack([X.T,(w*B).T,T.T,(ws*B+w*(-wu*T-Z*N)).T,(wu*B-w*q*N).T,(k*N).T],axis=1)
        sx=W[:,1];tu=W[:,2];dx=D(X).T;D2=D(T).T
        # FFT errors against the initial arrays themselves are retained as a baseline, with no t0 subtraction.
        gram=np.stack([np.sum(sx*sx,1)/w**2-1,np.sum(sx*dx,1)/w,np.sum(dx*dx,1)-1],-1)
        ev=(np.abs(gram[:,0]+gram[:,2])+np.hypot(gram[:,0]-gram[:,2],2*gram[:,1]))/2
        kk=np.sqrt((k+Z/w)**2+4*q*q)
        vals=dict(s=float(s),position_angular_derivative=float(np.max(np.linalg.norm(dx-tu,axis=1))),
            tangent_angular_derivative=float(np.max(np.linalg.norm(D2-W[:,5],axis=1))),fixed_gram_independent=float(np.max(ev)),
            curvature=[float(np.min((k-Z/w-kk)/2)),float(np.max((k-Z/w+kk)/2))],
            k_min=float(k.min()),torsion_abs=float(np.max(abs(q))),metric_speed_min=float(w.min()))
        if t==0:
            h,hp,sig,sgp,th,tp=fixed_side(s);Xexact=np.column_stack([s-hp*xx/sig,h+xx/sig,g0[0][:,2]])
            vals['closed_initial_side_position_error']=float(np.max(np.linalg.norm(W[:,0]-Xexact,axis=1)))
        return W,vals
    saved=[];rows=[];dt=SIDE/nstep;interval=nstep//12
    for j in range(nstep+1):
        s=j*dt
        if j%interval==0 or j==nstep:
            W,v=fields(s,Y);rows.append(v)
            if save:saved.append(W.copy())
        if j==nstep:break
        try:
            a=rhs(s,Y);b=rhs(s+dt/2,Y+dt*a/2);c=rhs(s+dt/2,Y+dt*b/2);d=rhs(s+dt,Y+dt*c)
        except (ArithmeticError,FloatingPointError) as err:
            return rows,saved,dict(t=float(t),s=float(s),message=str(err))
        Y+=(dt/6)*(a+2*b+2*c+d)
    return rows,saved,None
def main():
    tic=time.monotonic();out=Path('result');out.mkdir(exist_ok=True);bounded=proof()
    print('COMPLETE_NONCONVEX_SPINE_AND_INITIAL_REACH',json.dumps(bounded),flush=True)
    half=SIDE+np.pi*BEND+SMOOTH;v=np.unique(np.r_[np.arange(192)*2*half/192,np.linspace(0,SIDE,37),half+np.linspace(0,SIDE,37)]);u=L*np.arange(192)/192
    vv,uu=np.meshgrid(v,u,indexing='ij');w0,nn0,ws0=whole_initial(vv,uu)
    np.savez_compressed(out/'complete-initial-nonconvex-spine-torus.npz',v=v,u=u,six=w0,outward=nn0,speed=ws0)
    rows=[];banks={}
    for n,steps in [(256,240),(512,480),(1024,960)]:
        for k,t in enumerate(np.linspace(0,1,9)):
            r,ww,stop=solve(float(t),n,steps,n in (512,1024))
            rows.append(dict(n=n,steps=steps,t=float(t),status=stop,rows=r))
            if n in (512,1024):banks[(n,k)]=ww
            print('GENUINE_PERIODIC_BINORMAL_CAUCHY',n,float(t),len(r),r[-1],stop,flush=True)
    comp=[]
    for j in range(9):
        aa,bb=banks[(512,j)],banks[(1024,j)];diff=[]
        for a,b in zip(aa,bb):diff.append(np.max(abs(a-b[::2]),axis=(0,2)).tolist())
        comp.append(dict(t=j/8,common_saved_rows=len(diff),absolute_six_differences=diff))
        np.savez_compressed(out/('periodic-binormal-band-phase-%d.npz'%j),s=np.arange(len(bb))*SIDE/12,
            u=L*np.arange(0,1024,4)/1024,six=np.array(bb)[:,::4],phase=j/8)
    report=dict(physical_initial=bounded,computations=rows,position_refinement=comp,runtime=time.monotonic()-tic,
                scope='The actual initial torus is closed. Mid/terminal periodic u data and true spatial derivatives are evaluated on the first width only. No whole s-period or all-time alternative closed embedding is asserted.')
    (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print('PERIODIC_BINORMAL_POSITION_END',json.dumps(dict(runtime=report['runtime'],last=[(r['n'],r['t'],r['rows'][-1]['s'],r['rows'][-1]['fixed_gram_independent']) for r in rows],shape_errors=[v['absolute_six_differences'][-1] for v in comp])),flush=True)
if __name__=='__main__':main()
