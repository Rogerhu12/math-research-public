"""Recover the original two-dimensional material layout on one positive horizontal-support surface and its two true hard collars."""
import numpy as np
from scipy.interpolate import CubicSpline

def clock(sz,z,L,U):
    zl,zr=sz;D=zr-zl;x=np.clip(z-zl,0,D);w=.06*D
    def edge(d):
        t=np.clip(d/w,0,1);g=1-t**3*(10+t*(-15+6*t));gp=-30*t*t*(1-t)**2/w
        I=w*(t-2.5*t**4+3*t**5-t**6)
        J=w*w*(.5*t*t-2*t**5+2.5*t**6-6*t**7/7)
        return g,gp,I,J
    g,gp,I,J=edge(x);h,hp,K,V=edge(D-x)
    m=(U[0]-L[0]-.5*w*(U[1]+L[1])-(w*w/7)*(L[2]-U[2]))/(D-w)
    # Integral t*(1-10t^3+15t^4-6t^5)dt=1/7 on [0,1].
    val=L[0]+m*x+(L[1]-m)*I+L[2]*J+(U[1]-m)*(.5*w-K)-U[2]*(w*w/7-V)
    der=m+(L[1]-m+x*L[2])*g+(U[1]-m-(D-x)*U[2])*h
    acc=(L[1]-m+x*L[2])*gp+L[2]*g-(U[1]-m-(D-x)*U[2])*hp+U[2]*h
    return val,der,acc

def samples(source,window,z,orig,ng):
    u=2*np.pi*np.arange(ng)/ng;left=np.full(ng,window[0]);right=np.full(ng,window[1])
    a=source(left,u)[0,:,2];b=source(right,u)[0,:,2];t=left+(right-left)*(z-a)/(b-a)
    for _ in range(35):
        W=source(t,u);res=W[0,:,2]-z
        if abs(res).max()<4e-13:break
        left=np.where(res<0,t,left);right=np.where(res>=0,t,right);tt=t-res/W[1,:,2]
        t=np.where(abs(res)<4e-13,t,np.where((tt>left)&(tt<right),tt,(left+right)/2))
    else:raise ArithmeticError('Original-material seam height inverse did not close')
    X,T,_,A=W[:4];c=X[:,0]+1j*X[:,1];q=(T[:,0]+1j*T[:,1])/c;p=(A[:,0]+1j*A[:,1])/c-q*q
    d=T[:,2];dd=A[:,2];phi=np.unwrap(np.angle(c))-u
    phi-=2*np.pi*np.rint(np.median(phi)/(2*np.pi))
    h=np.array([[t+orig,1/d,-dd/d**3],[phi,q.imag/d,p.imag/d**2-q.imag*dd/d**3]])
    return CubicSpline(np.r_[u,2*np.pi],np.concatenate((h,h[:,:,:1]),axis=2),axis=2,bc_type='periodic'),float(abs(res).max())

class Material:
    def __init__(self,model,c,ls,rs,native,cap,orig,L,ng,width):
        self.world=model;self.c=c;self.sz=(ls.z,rs.z);self.native=native;self.cap=cap;self.orig=orig;self.L=L;self.width=width
        l,self.lr=samples(native,(ls.lo,ls.hi),ls.z,-orig,ng)
        r,self.rr=samples(cap,(rs.lo,rs.hi),rs.z,L-1,ng);self.edge=(l,r)
    def geometry(self,s,u):
        l,r=self.edge;s=np.asarray(s);u=np.asarray(u);fl=l(u);fr=r(u)
        left=s<fl[0,0];right=s>fr[0,0];mid=~(left|right)
        F=np.zeros((6,len(s),3));F[:,left]=self.native(self.orig+s[left],u[left]) if left.any() else F[:,left]
        F[:,right]=self.cap(1+s[right]-self.L,u[right]) if right.any() else F[:,right]
        if not mid.any():return F,{}
        q=u[mid];target=s[mid];zl,zr=self.sz
        ls=[l(q,d) for d in range(3)];rs=[r(q,d) for d in range(3)]
        lo=np.full_like(q,zl);hi=np.full_like(q,zr);z=lo+(hi-lo)*(target-ls[0][0,0])/(rs[0][0,0]-ls[0][0,0])
        for _ in range(37):
            S,Sz,Szz=clock(self.sz,z,ls[0][0],rs[0][0]);er=S-target
            if abs(er).max()<2e-13:break
            if Sz.min()<=0:raise ArithmeticError('The physical height clock loses monotonicity')
            lo=np.where(er<0,z,lo);hi=np.where(er>=0,z,hi);v=z-er/Sz
            z=np.where(abs(er)<2e-13,z,np.where((v>lo)&(v<hi),v,(lo+hi)/2))
        else:raise ArithmeticError('The positive height inverse did not close')
        Su,Szu,_=clock(self.sz,z,ls[1][0],rs[1][0]);Suu=clock(self.sz,z,ls[2][0],rs[2][0])[0]
        a,az,azz=clock(self.sz,z,ls[0][1],rs[0][1]);a+=q
        au,azu,_=clock(self.sz,z,ls[1][1],rs[1][1]);au+=1;auu=clock(self.sz,z,ls[2][1],rs[2][1])[0]
        if Sz.min()<=0 or au.min()<=0:raise ArithmeticError('The material plane reverses on the actual support')
        zs=1/Sz;zu=-Su/Sz;zss=-Szz*zs**2/Sz;zsu=-(Szz*zu+Szu)*zs/Sz;zuu=-(Szz*zu**2+2*Szu*zu+Suu)/Sz
        As=az*zs;Au=az*zu+au;Ass=azz*zs**2+az*zss;Asu=azz*zs*zu+azu*zs+az*zsu
        Auu=azz*zu**2+2*azu*zu+auu+az*zuu
        w=a.copy();lo=a-np.pi/2;hi=a+np.pi/2
        freq=self.world.mfull;co=self.world.b((z-zl)/(zr-zl))@self.world.coefficients(self.c)
        for it in range(43):
            E=np.exp(1j*w[:,None]*freq)*co
            v=E.real.sum(axis=1);k=-(E.imag@freq);t=-E.real@(freq*freq);r2=v*v+k*k;rho=v+t
            da=w+np.arctan2(k,v)-a
            if abs(da).max()<3e-13:break
            if rho.min()<=0:raise ArithmeticError('The positive curvature chart has a numerical reversal')
            lo=np.where(da<0,w,lo);hi=np.where(da>=0,w,hi);ww=w-da*r2/(v*rho)
            w=np.where(abs(da)<3e-13,w,np.where((ww>lo)&(ww<hi),ww,(hi+lo)/2))
        else:raise ArithmeticError('The horizontal normal inverse did not close')
        H=self.world.field(z,w,self.c,True);v,p,k,d,b,t=H;r2=v*v+k*k;rho=v+t
        # Evaluate each paired point in its own physical azimuth. No derivative of h beyond the second is used.
        rad=np.sqrt(r2);e=np.column_stack((np.cos(a),np.sin(a),0*a));et=np.column_stack((-np.sin(a),np.cos(a),0*a))
        pz=p/v;pa=k/v;f=b/v-p*k/v**2;g=-r2/v**2
        rz=rad*pz;ra=rad*pa;rzz=rad*(d/v-v/rho*f*f);rza=rad*(pz*pa-v/rho*f*g)
        raa=rad*(pa*pa+r2/v**2-v/rho*g*g)
        X=rad[:,None]*e;X[:,2]=z
        Z=rz[:,None]*e;Z[:,2]=1;A=ra[:,None]*e+rad[:,None]*et
        ZZ=rzz[:,None]*e;ZA=rza[:,None]*e+rz[:,None]*et;AA=(raa-rad)[:,None]*e+2*ra[:,None]*et
        def one(i,j):return i[:,None]*Z+j[:,None]*A
        def two(i,j,k,l,m,n):return one(m,n)+(i*k)[:,None]*ZZ+(j*l)[:,None]*AA+(i*l+j*k)[:,None]*ZA
        F[:,mid]=np.array([X,one(zs,As),one(zu,Au),two(zs,As,zs,As,zss,Ass),two(zs,As,zu,Au,zsu,Asu),two(zu,Au,zu,Au,zuu,Auu)])
        for side,donor,source_t in [(0,self.native,self.orig+s[mid]),(1,self.cap,1+s[mid]-self.L)]:
            sign=1-2*side;dist=sign*(z-self.sz[side]);take=dist<self.width
            if not take.any():continue
            full=np.flatnonzero(mid)[take];old=donor(source_t[take],q[take]);base=F[:,full].copy();delta=base-old
            a0=.15*self.width;ww=self.width-a0;v=np.clip((dist[take]-a0)/ww,0.,1.)
            gate=v**3*(10-15*v+6*v*v);gd=sign*30*(v*(1-v))**2/ww;gdd=60*v*(1-v)*(1-2*v)/ww**2
            S,U,SS,SU,UU=[v0[take] for v0 in (zs,zu,zss,zsu,zuu)]
            V0,Vs,Vu,Vss,Vsu,Vuu=delta
            for j,dj in enumerate(delta):F[j,full]=old[j]+gate[:,None]*dj
            gs=gd*S;gu=gd*U
            F[1,full]+=gs[:,None]*V0;F[2,full]+=gu[:,None]*V0
            F[3,full]+=2*gs[:,None]*Vs+(gdd*S*S+gd*SS)[:,None]*V0
            F[4,full]+=gs[:,None]*Vu+gu[:,None]*Vs+(gdd*S*U+gd*SU)[:,None]*V0
            F[5,full]+=2*gu[:,None]*Vu+(gdd*U*U+gd*UU)[:,None]*V0
        return F,dict(z_inverse=float(abs(er).max()),angle_inverse=float(abs(da).max()),minimum_clock=float(Sz.min()),minimum_angle_density=float(au.min()),minimum_section_radius=float(rho.min()),middle_points=int(mid.sum()))
