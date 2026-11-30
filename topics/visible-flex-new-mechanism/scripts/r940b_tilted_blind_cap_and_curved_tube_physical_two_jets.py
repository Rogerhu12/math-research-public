"""R940B: the original tilted blind-cap seed, its common target and genuine spatial coordinates."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from r859_material_two_jets_with_variations import Jet,lift,variable
from r932_released_two_hard_ports_and_whole_geometry import six_arrays
from r940_parallel_superellipse_and_two_complete_marked_open_ports import smooth,root6
from r935_shallow_stationary_relief_for_reach_one_tenth import cartesian as shallow

MATERIAL='R940B-tilted-blind-cap-mildly-nonflat-fixed-cylinder-v1'
L=6.5;B=1.18;R=1.19;A=B+R;CAP=.05;DELTA=.005;THETA=.84
NODES,WEIGHTS=leggauss(16)
HARMONICS=((0,'cos'),(1,'cos'),(1,'sin'),(2,'cos'),(2,'sin'))
ROWS=tuple((j,k,f) for j in (3,4,5) for k,f in HARMONICS)
N=len(ROWS)
SLICES=(slice(2,2+N),slice(2+N,2+2*N),slice(2+2*N,2+3*N),slice(2+3*N,2+4*N))
POSE=2+4*N
EDGE=POSE+6
COUNT=EDGE+6*len(HARMONICS)


def integrate_smooth(x):
    return x**4*(2.5+x*(-3+x))


def rising(x):
    y=np.clip(x,0.,1.)
    h=np.where(y<DELTA,DELTA*integrate_smooth(y/DELTA),
               np.where(y>1-DELTA,1-DELTA-DELTA*integrate_smooth((1-y)/DELTA),y-DELTA/2))
    z=np.minimum(y,1-y)/DELTA;z=np.clip(z,0,1)
    w=z**3*(10+z*(-15+6*z))
    return h/(1-DELTA),w/(1-DELTA)


def rates(s,q):
    # q[0] alters total turning angle; q[1] interpolates to the long bending band.
    a,b=rising((s-.1)/4.65);c,d=rising(s/L);theta=THETA+q[0];h=q[1]
    return theta*((1-h)*a+h*c),theta*((1-h)*b/4.65+h*d/L)


def centers(s,q):
    s=np.asarray(s,float);tot=np.zeros((*s.shape,2))
    cuts=np.unique([0.,L*DELTA,L*(1-DELTA),L,.1,.1+4.65*DELTA,.1+4.65*(1-DELTA),4.75])
    for u,v in zip(cuts[:-1],cuts[1:],strict=True):
        w=np.clip(s-u,0,v-u)/2
        th,_=rates(u+w[...,None]*(1+NODES),q)
        tot[...,0]+=w*(np.sin(th)@WEIGHTS)
        tot[...,1]-=w*(np.cos(th)@WEIGHTS)
    return tot


def dictionary(s,p):
    # Compact analytic functions vanish through two derivatives at both joins.
    from math import comb
    x=s/L
    def Bn(n,j):return 0 if j<0 or j>n else comb(n,j)*x**j*(1-x)**(n-j)
    fv=[];fs=[];fp=[];fss=[];fsp=[];fpp=[]
    for j,k,f in ROWS:
        b=Bn(8,j);bs=8*(Bn(7,j-1)-Bn(7,j))/L
        bss=56*(Bn(6,j-2)-2*Bn(6,j-1)+Bn(6,j))/L**2
        co=np.cos(k*p);sn=np.sin(k*p);v,vp=(co,-k*sn) if f=='cos' else (sn,k*co)
        for out,val in zip((fv,fs,fp,fss,fsp,fpp),(b*v,bs*v,b*vp,bss*v,bs*vp,-b*k*k*v),strict=True):out.append(val)
    return np.stack([np.stack(v,axis=-1) for v in (fv,fs,fp,fss,fsp,fpp)],axis=-2)


def maps(t,p,q):
    ar,aa=q[SLICES[2]],q[SLICES[3]]
    k=dictionary(t,p);dr=k@ar;s=t+dr[:,0]
    m=dictionary(s,p);dp=m@aa
    j=np.stack((1+dr[:,1],dr[:,2],dp[:,1]*(1+dr[:,1]),1+dp[:,2]+dp[:,1]*dr[:,2]),axis=1).reshape(-1,2,2)
    return s,p+dp[:,0],j


def local(s,p,q):
    k=dictionary(s,p);u=k@q[SLICES[0]];v=k@q[SLICES[1]]
    _,bend=rates(s,q);r=A+u[:,0];c=np.cos(p);n=np.sin(p)
    S=np.stack((u[:,1]+v[:,0]*bend*c,-v[:,0]*bend*n,1-r*bend*c+v[:,1]),axis=1)
    P=np.stack((u[:,2],r,v[:,2]),axis=1)
    return np.stack((S,P),axis=1)


def target(s):
    # Fixed before every shape and registration step.
    _,b=rates(s,np.zeros(COUNT))
    x=np.pi*s/L;g=A-np.sin(x)**4/512
    ds=-4*np.sin(x)**3*np.cos(x)*np.pi/(512*L)
    return np.stack((1+(A*b)**2+ds**2,g*g),axis=1)


def tube_xyz(s,p,q):
    cen=centers(s,q);theta,_=rates(s,q);c,z=np.cos(theta),np.sin(theta)
    er=np.stack((c*np.cos(p),np.sin(p),z*np.cos(p)),axis=1)
    axis=np.stack((z,np.zeros_like(s),-c),axis=1)
    ephi=np.stack((-c*np.sin(p),np.cos(p),-z*np.sin(p)),axis=1)
    K=dictionary(s,p);u=K[:,0]@q[SLICES[0]];v=K[:,0]@q[SLICES[1]]
    base=np.stack((cen[:,0],np.zeros_like(s),cen[:,1]),axis=1)
    xyz=base+er*(A+u)[:,None]+axis*v[:,None]
    frame=np.stack((er,ephi,axis),axis=1)
    deriv=local(s,p,q)@frame
    return xyz,deriv


def true_tube_second(s,p,q):
    # Differentiate the same physical frame and the same polynomial field.
    K=dictionary(s,p);u=K@q[SLICES[0]];v=K@q[SLICES[1]]
    theta,k=rates(s,q);h=q[1];tt=THETA+q[0]
    def second(y,start,width):
        x=(y-start)/width;z=np.clip(np.minimum(x,1-x)/DELTA,0,1)
        sign=np.where(x<.5,1,-1)
        return sign*30*z**2*(1-z)**2/((1-DELTA)*DELTA*width**2)
    kp=tt*((1-h)*second(s,.1,4.65)+h*second(s,0,L))
    c=np.cos(p);n=np.sin(p);r=A+u[:,0];v0=v[:,0]
    # Components in (e,ephi,tangent to spine). Differentiate the moving basis too.
    S,P=np.moveaxis(local(s,p,q),1,0)
    dS=np.stack((u[:,3]+(v[:,1]*k+v0*kp)*c,-(v[:,1]*k+v0*kp)*n,
                 -(u[:,1]*k+r*kp)*c+v[:,3]),axis=1)
    dP=np.stack((u[:,4],u[:,1],v[:,4]),axis=1)
    dPP=np.stack((u[:,5]-r,2*u[:,2],v[:,5]),axis=1)
    def vary(row):
        return np.stack((row[:,2]*k*c,-row[:,2]*k*n,-row[:,0]*k*c+row[:,1]*k*n),axis=1)
    return np.stack((dS+vary(S),dP+vary(P),dPP),axis=1)


def fold(x,start):
    pos=x.value>=0;a=x.where(pos,-x)
    b=lift(1.e-5).where(pos,-.75e-5)
    length=(a-start).where(a.value>start,0.);tail=(length-.1).where(length.value>.1,0.)
    length=length.where(length.value<.1,.1)
    cx=lift(0.);gz=lift(0.)
    for u,w in zip(NODES,WEIGHTS,strict=True):
        t=(u+1)*length/(2*.1);alpha=-b*t**3*(10+t*(-15+6*t))
        sn,_=alpha.sincos();sh,_=(alpha/2).sincos();cx-=2*w*sh**2;gz+=w*sn
    st,_=(-b).sincos();ht,_=(-b/2).sincos()
    cx=length*cx/2-2*tail*ht**2;gz=length*gz/2+tail*st
    return cx.where(pos,-cx),gz.where(pos,-gz)


def cap(v,p,lower,q,flat=False,folded=True):
    # v is in [0,1] from side to terminal circle, or is disk radius when flat=True.
    v=np.asarray(v);p=np.asarray(p);sh=v.shape
    t=variable(v,(1,0,0));angle=variable(p,(0,1,0));sn,cs=angle.sincos()
    rc=.32 if lower else 1.16
    if flat:rho=t;z=lift(CAP+R)
    else:
        g=smooth(2*t-.5)
        v0=(1-g)*t/(1+t)+g/(2-t)
        norm=root6((1-v0)**6+v0**6);P=(1-v0)/norm;w=v0/norm
        n_r=CAP*P**5;n_z=(B-rc)*w**5;den=(n_r*n_r+n_z*n_z).sqrt()
        rho=rc+(B-rc)*P+R*n_r/den;z=CAP*w+R*n_z/den
    x,y=rho*cs,rho*sn
    if folded:
        cx,gz=fold(x,.25 if lower else 1.132);gate=smooth(z/.4)
        x=x+gate*cx;z=z+gate*gz
    X=[x,y,z]
    if lower:
        th=THETA+q[0];cn=centers(np.asarray([L]),q)[0]
        X=[cn[0]+np.cos(th)*x+np.sin(th)*z,y,cn[1]+np.sin(th)*x-np.cos(th)*z]
    return six_arrays(X,sh)


def upper_static(x,y):
    x,y=np.broadcast_arrays(x,y)
    # The shared source itself requires radius <=.305; the rest is the same planar face.
    a=np.stack((x,y,np.full_like(x,CAP+R)),axis=-1);n=np.zeros_like(a);n[...,2]=1
    mask=x*x+y*y<=.305**2
    if np.any(mask):
        d=shallow(x[mask],y[mask],1);a[mask,2]+=d['relief']+d['mark'];n[mask]=d['normal']
    return a,n

def angle_jet(s,q):
    ang,k=rates(s,q)
    def second(start,width):
        x=(s-start)/width;v=np.clip(np.minimum(x,1-x)/DELTA,0,1)
        return np.where(x<.5,1.,-1.)*30*v*v*(1-v)**2/((1-DELTA)*DELTA*width**2)
    kp=(THETA+q[0])*((1-q[1])*second(.1,4.65)+q[1]*second(0,L))
    return Jet(coefficients={(0,0,0):ang,(1,0,0):k,(2,0,0):kp/2})


def spatial_jets(v,p,q,kind):
    t=variable(v,(1,0,0));pp=variable(p,(0,1,0));sn,cs=pp.sincos()
    if kind=='tube':
        s=t;theta=angle_jet(v,q);ct,st=theta.sincos()[::-1]
        er=(ct*cs,sn,st*cs);ep=(-ct*sn,cs,-st*sn);axis=(st,lift(0),-ct)
        cen=centers(v,q);ang,k=rates(v,q)
        cx=Jet(coefficients={(0,0,0):cen[:,0],(1,0,0):np.sin(ang),(2,0,0):np.cos(ang)*k/2})
        cz=Jet(coefficients={(0,0,0):cen[:,1],(1,0,0):-np.cos(ang),(2,0,0):np.sin(ang)*k/2})
        tab=dictionary(v,p)
        def from_rows(a):
            return Jet(coefficients={(0,0,0):a[:,0],(1,0,0):a[:,1],(0,1,0):a[:,2],
                (2,0,0):a[:,3]/2,(1,1,0):a[:,4],(0,2,0):a[:,5]/2})
        u=from_rows(tab@q[SLICES[0]]);shift=from_rows(tab@q[SLICES[1]])
        Y=[a+(A+u)*b+shift*c for a,b,c in zip((cx,lift(0),cz),er,axis,strict=True)]
    else:
        low=kind.startswith('lower');flat=kind.endswith('flat')
        ret=cap(v,p,low,q,flat=flat)
        Y=[Jet(coefficients={(0,0,0):x[:,0],(1,0,0):x[:,1],(0,1,0):x[:,2],
                         (2,0,0):x[:,3]/2,(1,1,0):x[:,4],(0,2,0):x[:,5]/2}) for x in ret.transpose(2,0,1)]
        rc=.32 if low else 1.16
        if flat:z=lift(CAP+R)
        else:
            g=smooth(2*t-.5);v0=(1-g)*t/(1+t)+g/(2-t);norm=root6((1-v0)**6+v0**6)
            P=(1-v0)/norm;w=v0/norm;nr=CAP*P**5;nz=(B-rc)*w**5
            z=CAP*w+R*nz/(nr*nr+nz*nz).sqrt()
        s=L+z if low else -z
        th=THETA+q[0] if low else 0.
        er=(np.cos(th)*cs,sn,np.sin(th)*cs);ep=(-np.cos(th)*sn,cs,-np.sin(th)*sn)
        axis=(lift(np.sin(th)),lift(0.),lift(-np.cos(th)))
    edge=q[EDGE:].reshape(2,len(HARMONICS),3)
    for side,org in enumerate((0.,L)):
        u=(s-org+.8)/1.6;u=u.where(u.value>0,0.).where(u.value<1,1.)
        bump=(4*u*(1-u))**3
        for (k,f),weights in zip(HARMONICS,edge[side],strict=True):
            if not np.any(weights):continue
            snk,csk=(k*pp).sincos();amp=bump*(csk if f=='cos' else snk)
            for j in range(3):Y[j]+=amp*(weights[0]*er[j]+weights[1]*ep[j]+weights[2]*axis[j])
    if np.any(q[POSE:EDGE]):
        w=smooth(s/L);pv=centers(np.array([L]),q)[0];origin=(pv[0],0.,pv[1])
        Y=[u-v for u,v in zip(Y,origin,strict=True)]
        for j,(i,k) in enumerate(((1,2),(2,0),(0,1))):
            sr,cr=(q[POSE+3+j]*w).sincos();Y[i],Y[k]=cr*Y[i]-sr*Y[k],sr*Y[i]+cr*Y[k]
        Y=[y+v+w*d for y,v,d in zip(Y,origin,q[POSE:POSE+3],strict=True)]
    return six_arrays(Y,v.shape)


def frozen(v,p,kind):
    if kind=='tube':return target(v)
    low=kind.startswith('lower');flat=kind.endswith('flat')
    raw=cap(v,np.zeros_like(v),low,np.zeros(COUNT),flat,folded=False)
    return np.stack((np.sum(raw[:,1]**2,axis=1),np.sum(raw[:,2]**2,axis=1)),axis=1)
