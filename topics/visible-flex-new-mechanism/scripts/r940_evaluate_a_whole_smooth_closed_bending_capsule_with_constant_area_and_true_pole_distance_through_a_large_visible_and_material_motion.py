"""A full thick physical seed with equal area and pole distance, explicit canonical meridian and pole charts."""
from pathlib import Path
import json,math,time
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre
from flint import arb,ctx
ctx.prec=128
H=1e-4;ELL=1e-4;A0=1.53;L0=6.54;K0=.04
def ramp(x):return x*x*x*(10+x*(-15+6*x))
def dramp(x):return 30*x*x*(1-x)**2
def integral_ramp(x):return x**4*(2.5+x*(-3+x))
def quad(fun,v,order=18):
    v=np.asarray(v);xi,wt=roots_legendre(order)
    return (v/2)*np.einsum('...k,k->...',fun((v[...,None]/2)*(1+xi)),wt)
def beta(v):
    v=np.asarray(v);x=np.minimum(v/H,1.)
    return np.where(v<=H,H*integral_ramp(x),v-H/2)
def constants(order=18):
    sr=quad(lambda v:np.sin(beta(v)),H,order)
    cs=quad(lambda v:np.cos(beta(v)),H,order)
    w=quad(lambda v:(H-v)*np.sin(beta(v)),H,order)
    r0=np.cos(H/2)+sr
    S=np.pi/2+H/2
    ac=2*(r0*H-w+1-np.sin(H/2))/r0**2
    dc=2*S/r0
    height=(cs+1-np.sin(H/2))/r0
    area=A0*L0+ac*A0**2
    length=L0-A0*K0+dc*A0
    return r0,S,ac,dc,height,area,length
R0,S,C_AREA,C_DIST,HEIGHT,AREA,DIST=constants()
def radius(h):return A0+(1.-A0)*h
def data(h):
    a=radius(h);L=AREA/a-C_AREA*a;K=AREA/a**2+C_DIST-C_AREA-DIST/a
    return a,L,K,K/(L-3*ELL)
def alpha(s,L,k):
    s=np.asarray(s);y=abs(s);t0=(L/2-2*ELL);u=np.clip((y-t0)/ELL,0.,1.)
    integral=np.where(y<=t0,y,t0+ELL*(u-integral_ramp(u)))
    return np.sign(s)*k*integral
def curvature(s,L,k):
    s=np.asarray(s);t0=L/2-2*ELL;u=np.clip((abs(s)-t0)/ELL,0.,1.)
    return k*(1-ramp(u)),-np.sign(s)*k*dramp(u)/ELL
def pose(s,L,k,order=18):
    s=np.asarray(s);y=abs(s);t0=L/2-2*ELL
    t=np.minimum(y,t0);theta=k*t
    xx=t*np.sinc(theta/np.pi)
    yy=.5*k*t*t*np.sinc(theta/(2*np.pi))**2
    v=np.clip(y-t0,0.,ELL)
    xx+=quad(lambda w:np.cos(k*(t0+w-ELL*integral_ramp(w/ELL))),v,order)
    yy+=quad(lambda w:np.sin(k*(t0+w-ELL*integral_ramp(w/ELL))),v,order)
    tail=np.maximum(y-(t0+ELL),0.)
    endangle=k*(t0+ELL/2)
    xx+=tail*np.cos(endangle);yy+=tail*np.sin(endangle)
    al=alpha(s,L,k);co=np.cos(al);si=np.sin(al);zero=np.zeros_like(co)
    return np.stack([np.sign(s)*xx,yy,zero],-1),np.stack([co,si,zero],-1),np.stack([-si,co,zero],-1)
def cap_profile(v,order=18):
    v=np.asarray(v);u=np.minimum(v,H);b=beta(v)
    x=quad(lambda t:np.cos(beta(t)),u,order)
    integral=quad(lambda t:np.sin(beta(t)),u,order)
    flag=v>H
    z=(x+np.where(flag,np.sin(b)-np.sin(H/2),0.))/R0
    rad=np.where(flag,np.cos(b)/R0,1-integral/R0)
    kp=R0*ramp(np.minimum(v/H,1.))
    return rad,z,np.sin(b),np.cos(b),kp
def chart(h,q,u,order=18):
    a,L,K,k=data(h);q=np.asarray(q);u=np.asarray(u);q,u=np.broadcast_arrays(q,u)
    qlim=(L-a*K)/2
    mask=abs(q)<=qlim
    qclip=np.clip(q,-qlim,qlim);x=qclip/(1-a*k)
    for it in range(5):
        cur,_=curvature(x,L,k)
        x=np.clip(x-(x-a*alpha(x,L,k)-qclip)/(1-a*cur),-L/2,L/2)
    C,T,n=pose(x,L,k,order);B=np.zeros_like(T);B[...,2]=1
    n0=np.cos(u)[...,None]*n+np.sin(u)[...,None]*B
    e=-np.sin(u)[...,None]*n+np.cos(u)[...,None]*B
    kk,kp=curvature(x,L,k);den=1-a*kk;w=1-a*kk*np.cos(u);s1=1/den;s2=a*kp*s1**3
    def v(g,t):return g[...,None]*t
    X=C+a*n0;Xs=v(w*s1,T);Xu=a*e
    Xss=v((-a*kp*np.cos(u))*s1*s1+w*s2,T)+v(w*kk*s1*s1,n)
    Xsu=v(a*kk*np.sin(u)*s1,T);Xuu=-a*n0
    W=np.stack([X,Xs,Xu,Xss,Xsu,Xuu],-2);normal=n0.copy()
    if np.any(~mask):
        qq=q[~mask];uv=u[~mask];sg=np.sign(qq)
        vr=np.clip((abs(qq)-qlim)*R0/a,0.,S)
        rad,z,sn,cs,kb=cap_profile(vr,order)
        c,t,n=pose(sg*L/2,L,k,order);b=np.zeros_like(t);b[:,2]=1
        n0=v(np.cos(uv),n)+v(np.sin(uv),b);eu=-v(np.sin(uv),n)+v(np.cos(uv),b)
        X=c+v(sg*a*z,t)+v(a*rad,n0)
        Xq=v(cs,t)-v(sg*sn,n0);Xu=v(a*rad,eu)
        Xqq=-v(sg*(kb/a)*sn,t)-v((kb/a)*cs,n0)
        Xqu=-v(sg*sn,eu);Xuu=-v(a*rad,n0)
        W[~mask]=np.stack([X,Xq,Xu,Xqq,Xqu,Xuu],axis=1)
        normal[~mask]=v(sg*sn,t)+v(cs,n0)
    return W,normal
def poles(h,side,xy):
    a,L,K,k=data(h);xy=np.asarray(xy);c,t,n=pose(np.array([side*L/2]),L,k);c,t,n=c[0],t[0],n[0]
    b=np.array([0.,0.,1.]);rr=a/R0
    origin=c+side*(a*HEIGHT-rr)*t
    root=np.sqrt(rr**2-np.sum(xy*xy,axis=1))
    X=origin+side*root[:,None]*t+xy[:,0,None]*n+xy[:,1,None]*b
    T=n-side*(xy[:,0]/root)[:,None]*t;U=b-side*(xy[:,1]/root)[:,None]*t
    Hs=[]
    for i,j in [(0,0),(0,1),(1,1)]:
        Hs.append(-side*((i==j)/root+xy[:,i]*xy[:,j]/root**3)[:,None]*t)
    return np.stack([X,T,U,*Hs],axis=1),(X-origin)/rr
def diag(W,N):
    T=W[...,1:3,:];G=T@T.swapaxes(-1,-2)
    II=-np.einsum('...i,...ji->...j',N,W[...,3:,:])[...,[0,1,1,2]].reshape(G.shape)
    vals,U=np.linalg.eigh(G);S=(U/np.sqrt(vals)[...,None,:])@U.swapaxes(-1,-2)
    return G,np.linalg.eigvalsh(S@II@S)
def bound(x):return [float(x.lower()),float(x.upper())]
def directed():
    # Enclose three definite cap integrals by nonnegative integrands, then all phases in 4096 intervals.
    a=arb;pi=a.pi();h=a(1)/10000;ell=h;r0=(h/2).cos()+a(0,h*h)
    capdist=(pi+h)/r0
    areaC=2*(r0*h+a(0,h**3)+1-(h/2).sin())/r0**2
    ht=(h*a(1,h*h)+1-(h/2).sin())/r0
    A0r=a(153)/100;L0r=a(654)/100;K0r=a(4)/100
    A=A0r*L0r+areaC*A0r**2
    d=L0r-A0r*K0r+capdist*A0r
    def pars(v):
        L=A/v-areaC*v;K=A/v**2+capdist-areaC-d/v
        k=K/(L-3*ell)
        return L,K,k
    min_regular=100.;min_farc=100.;max_total=0.;max_curv=0.
    for j in range(4096):
        v=a(1)+a(53)*(2*j+1)/(200*4096)+a(0,a(53)/(200*4096))
        L,K,k=pars(v);theta=k*L/2
        assert k>0 and k*(v+a(101)/100)<1 and 2*theta<2*pi
        min_regular=min(min_regular,float((1/k-v).lower()))
        max_total=max(max_total,float((2*theta).upper()))
        if not (2*theta<pi):
            sep=2*theta.sin()/k-4*k*ell**2
            assert sep>2*(v+a(101)/100),(j,bound(sep))
            min_farc=min(min_farc,float((sep/2-v).lower()))
        max_curv=max(max_curv,float((k/(1-v*k)).upper()))
    def tip(v,base=False):
        L,K,k=pars(v)
        # Actual center endpoint agrees with the circle through the last 2ell except for at most 2k ell^2.
        return 2*((k*L/2).sin()/k+v*ht*(K/2).cos())+a(0,4*k*ell**2)
    # At the initial point avoid dependency between the constants defining L,K and their inversions.
    ki=K0r/(L0r-3*ell);l_i=2*((ki*L0r/2).sin()/ki+A0r*ht*(K0r/2).cos())+a(0,4*ki*ell**2)
    l_e=tip(a(1));Dupper=L0r+2*A0r*(1+a(25)/100000)
    # Each changed cap point is within .00025 of the corresponding radius-a hemisphere.
    Le,Ke,ke=pars(a(1));diamEnd=2/ke+2+4*ke*ell**2+a(5)/10000
    assert l_i-l_e>a(6)/10*Dupper and l_i>diamEnd and a(98)/100>a(1)/10*Dupper
    return dict(area_constant=bound(A),pole_distance=bound(d),cap_height_factor=bound(ht),diameter_upper=bound(Dupper),
       initial_axis_chord=bound(l_i),terminal_axis_chord=bound(l_e),terminal_diameter_upper=bound(diamEnd),
       material_quotient_lower=float(((l_i-l_e)/2).lower()),image_quotient_lower=float(((l_i-diamEnd)/2).lower()),
       smallest_focal_radius_minus_tube_radius=min_regular,smallest_far_half_chord_minus_tube_radius=min_farc,
       largest_total_angle=max_total,largest_inward_axial_curvature=max_curv,all_time_reach_lower=.98)
def main():
    tic=time.monotonic();out=Path('result');out.mkdir(exist_ok=True)
    proof=directed();ts=np.array([0.,.125,.25,.375,.5,.625,.75,.875,1.])
    q=np.linspace(-DIST/2,DIST/2,193)[1:-1]
    # Include every actual cap and curvature transition on both sides in the same registered meridian chart.
    extra=[]
    for t in ts:
        a,L,K,k=data(t)
        for s in [L/2-2*ELL,L/2-1.5*ELL,L/2-ELL,L/2]:
            y=s-a*alpha(s,L,k);extra.extend([y,-y])
        y=(L-a*K)/2+a*H/R0;extra.extend([y,-y])
    q=np.unique(np.round(np.r_[q,extra],12));u=2*np.pi*np.arange(96)/96
    Q,U=np.meshgrid(q,u,indexing='ij');records=[];steps=[];Ns=[]
    for t in ts:
        W,N=chart(t,Q,U);G,K=diag(W,N)
        if t==0:G0=G;ev,U0=np.linalg.eigh(G0);inv=(U0/np.sqrt(ev)[...,None,:])@U0.swapaxes(-1,-2)
        A=inv@G@inv;e=np.linalg.eigvalsh(A)
        high=chart(t,Q[::9,::8],U[::9,::8],32)[0]
        discrepancy=float(np.max(abs(W[::9,::8]-high)))
        steps.append(W);Ns.append(N);records.append(dict(t=float(t),radius=radius(t),pole_distance=DIST,
            peak_relative_gram=float(np.max(abs(e-1))),minimum_relative=float(e.min()),
            negative_gaussian_mass=2*data(t)[2],
            principal_curvatures=[float(K.min()),float(K.max())],quadrature_order_18_vs_32=discrepancy))
    xy=np.array([[0.,0.],[.003,.007],[-.08,.12],[.11,-.14]])
    Wp=np.stack([[poles(t,s,xy)[0] for s in (-1,1)] for t in ts])
    Np=np.stack([[poles(t,s,xy)[1] for s in (-1,1)] for t in ts])
    summary=dict(runtime=time.monotonic()-tic,constants=constants(),proof=proof,records=records,rows=len(q),
      old_fixed_radius_inner_meridian_upper=7.6-7.6/2.1+np.pi,
      definitions='h in [0,1], q is signed arclength along the globally shortest inner pole-to-pole meridian, angle u is material. Pole charts use the actual Cartesian transverse disk. Axis changing, cap seam width and area/pole distance normalization are fixed independently of resolution.')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    np.savez_compressed(out/'nine-actual-closed-bending-capsules-with-equal-area-pole-distance-and-full-material-six-jets.npz',
        q=q,u=u,time=ts,six=np.stack(steps),outward=np.stack(Ns),Pxy=xy,pole_six=Wp,pole_outward=Np,
        A0=A0,L0=L0,K0=K0,h=H,ell=ELL,area=2*np.pi*AREA,pole_distance=DIST)
    print('COMPLETE_CLOSED_AREA_AND_POLE_DISTANCE_PRESERVING_GEOMETRY',json.dumps(summary),flush=True)
if __name__=='__main__':main()
