"""Use one physical height and one actual world bearing when replacing both narrow wide donor collars."""
import numpy as np
import r938_translate_each_complete_wide_horizontal_section_and_vary_its_curvature_against_actual_two_sided_rolling_balls as centers
import r938_build_two_ended_horizontal_slope_primitives_and_pay_both_full_angular_support_moments as primitive

def unpack(saved):
    P=primitive.Primitive.__new__(primitive.Primitive)
    P.lo=float(saved['z0']);P.hi=float(saved['z1'])
    for a,b in (('m','m'),('acc','acc'),('vel','vel'),('pos','pos'),('z','z')):setattr(P,a,saved[b])
    model=centers.Translated(P,saved['shift'][:2],saved['spline_knots'][6:-6],saved['knobs'].shape[1]-2);model.freeze(saved['knobs'])
    if not np.array_equal(model.ref,saved['addition']):raise ValueError('The reconstructed physical support controls changed')
    return model

def coordinates(F):
    P=F[:,:,0]+1j*F[:,:,1];ph=np.angle(P[0]);r=np.abs(P[0])
    if r.min()<.04:raise ArithmeticError('The donor approaches the fixed vertical axis in this collar')
    sig=P[1:3]/P[:1];a2=P[3:]/P[:1]-sig[[0,0,1]]*sig[[0,1,1]]
    az=np.vstack((ph,sig.imag,a2.imag));rr=np.vstack((r,r*sig.real,r*(a2.real+sig[[0,0,1]].real*sig[[0,1,1]].real)))
    return F[:,:,2],az,rr

def physical_radius(F):
    z,a,r=coordinates(F);J=np.stack((z[1:3].T,a[1:3].T),axis=1)
    if np.linalg.det(J).min()<1e-8:raise ArithmeticError('The donor height and true world bearing lose local orientation')
    I=np.linalg.inv(J);g=np.einsum('ni,nij->nj',r[1:3].T,I)
    C=r[3:].T-z[3:].T*g[:,:1]-a[3:].T*g[:,1:];C=C[:,[0,1,1,2]].reshape(-1,2,2)
    H=I.transpose(0,2,1)@C@I
    return np.stack((r[0],g[:,0],g[:,1],H[:,0,0],H[:,0,1],H[:,1,1]))

def invert(source,z,a,guess,span):
    s,u=guess;u=u.copy();s=np.clip(s,span[0],span[1])
    for _ in range(28):
        f=source(s,u);zz,aa,_=coordinates(f);e=zz[0]-z;b=np.angle(np.exp(1j*(aa[0]-a)))
        if max(abs(e).max(),abs(b).max())<3e-13:break
        det=zz[1]*aa[2]-zz[2]*aa[1]
        if det.min()<1e-8:raise ArithmeticError('The donor ray has no regular inverse')
        ds=(aa[2]*e-zz[2]*b)/det;du=(-aa[1]*e+zz[1]*b)/det
        s=np.clip(s-np.clip(ds,-.055,.055),span[0],span[1]);u-=np.clip(du,-.24,.24)
    else:raise ArithmeticError('The fixed-height true donor inverse did not converge')
    return physical_radius(f)

def bare(model,z,a):
    lo=a-np.pi/2;hi=a+np.pi/2;co=model.radial_coefficients(z,0);m=model.mfull
    for _ in range(52):
        theta=(lo+hi)/2;V=co*np.exp(1j*theta[:,None]*m);val=V.real.sum(axis=1);hp=-(V.imag@m)
        diff=theta+np.arctan2(hp,val)-a;lo=np.where(diff<0,theta,lo);hi=np.where(diff>=0,theta,hi)
    w=(lo+hi)/2;h,p,k,d,b,t=model.field(z,w,None,True);rho=h+t;R=np.hypot(h,k)
    if rho.min()<=0 or abs(w+np.arctan2(k,h)-a).max()>3e-11:raise ArithmeticError('The central physical bearing failed its strict inversion')
    v=p/h;g=k/h;F=b/h-p*k/h**2;G=-R**2/h**2
    return R*np.stack((np.ones_like(z),v,g,d/h-h/rho*F**2,v*g-h/rho*F*G,g*g+R*R/h**2-h/rho*G**2))

def product(A,B):
    a,x,y,xx,xy,yy=A;b,s,t,ss,st,tt=B
    return np.stack((a*b,x*b+a*s,y*b+a*t,xx*b+2*x*s+a*ss,xy*b+x*t+y*s+a*st,yy*b+2*y*t+a*tt))

def recompose(R,z,a):
    # The height and bearing are measured on the original smooth material map at this same point.
    r,p,k,d,b,t=R
    Fs=[r,p*z[1]+k*a[1],p*z[2]+k*a[2]]
    for i,j,l in ((1,1,3),(1,2,4),(2,2,5)):
        Fs.append(p*z[l]+k*a[l]+d*z[i]*z[j]+b*(z[i]*a[j]+a[i]*z[j])+t*a[i]*a[j])
    C=np.cos(a[0]);S=np.sin(a[0]);co=[C,-S*a[1],-S*a[2]];si=[S,C*a[1],C*a[2]]
    for i,j,l in ((1,1,3),(1,2,4),(2,2,5)):
        co.append(-S*a[l]-C*a[i]*a[j]);si.append(C*a[l]-S*a[i]*a[j])
    return np.stack((product(Fs,co),product(Fs,si),z),axis=-1)

def repair(F,model,ports,s,u,width,oldwidth):
    org=F.shape;data=F.reshape(6,-1,3).copy();ss,uu=np.broadcast_arrays(s,u)
    ss=ss.ravel();uu=uu.ravel()
    for side,(source,offset,window) in enumerate(ports):
        sign=1-2*side;zc=(model.lo.z,model.hi.z)[side];distance=sign*(data[0,:,2]-zc)
        ids=np.flatnonzero((distance>=0)&(distance<1.14*max(width,oldwidth)))
        for group in np.array_split(ids,max(1,(len(ids)+111)//112)):
            if len(group)==0:continue
            Z,A,_=coordinates(data[:,group]);z=Z[0];a=A[0];R=bare(model,z,a);t0=np.clip(distance[group]/width,0,1)
            take=t0<1
            if take.any():
                H=invert(source,z[take],a[take],(ss[group][take]+offset,uu[group][take]),window)
                x=t0[take];w=x**3*(10-15*x+6*x*x);wp=sign*30*x*x*(1-x)**2/width
                wpp=60*x*(1-x)*(1-2*x)/width**2
                zero=0*x;psi=np.stack((w,wp,zero,wpp,zero,zero))
                R[:,take]=H+product(psi,R[:,take]-H)
            data[:,group]=recompose(R,Z,A)
    return data.reshape(org)
