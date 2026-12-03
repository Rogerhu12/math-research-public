"""Freeze one shared clock and solve its registered torsion equations around each full spindle rim."""
import argparse
import json
from pathlib import Path
import time
import traceback

import numpy as np
from scipy.interpolate import CubicSpline, make_interp_spline
from scipy.optimize import least_squares
from scipy.special import roots_legendre

import r938_design_one_hairpin_receiver_with_distinct_isometric_spindle_caps as design


class Cardinal:
    """One shared scalar quadrature definition, with partial integrals on each cell."""
    def __init__(self,clock,z,count,order):
        self.clock=clock;self.count=count
        self.L,self.bc,gc,yc=clock.controls(z)
        self.zeta=clock.lifts(z,self.L,self.bc,gc,yc)[0]
        self.edges=np.unique(np.r_[clock.edges,np.linspace(0,1,33),
            np.linspace(0,1,count+2),0,.04,.13,.82,.86,.98,1.])
        self.node,self.weight=roots_legendre(order); self.n=order
        self.x=(.5*((1-self.node)*self.edges[:-1,None]+(1+self.node)*self.edges[1:,None])).ravel()
        self.dx=np.diff(self.edges)
        self.qw=(.5*self.dx[:,None]*self.weight).ravel()
        b,db=self.raw(self.x);v,vx,_=self.vjet(self.x)
        self.norm=self.qw@(vx*b[:,-1])
        if self.norm<1e-9:raise ValueError('No usable terminal Gauss moment')
        wanted=np.zeros(b.shape[1]-1);wanted[2]=1.
        self.coef=(wanted-self.qw@(vx[:,None]*b[:,:-1]))/self.norm
        a=b[:,:-1]+b[:,-1:]*self.coef
        sample=np.column_stack((v,vx[:,None]*a))
        sw=sample.reshape(len(self.dx),order,-1)
        poly=np.polynomial.legendre
        inv=np.linalg.inv(poly.legvander(self.node,order-1))
        leg=inv@sw
        self.leg_int=np.moveaxis(poly.legint(np.moveaxis(leg,1,0),lbnd=-1,axis=0),0,1)
        total=.5*self.dx[:,None]*np.einsum('j,ijk->ik',self.weight,sw)
        self.before=np.vstack((np.zeros((1,sample.shape[1])),np.cumsum(total,axis=0)))
        self.moment_error=float(np.max(abs(self.before[-1,1:]-wanted)))

    def vjet(self,x):
        tab=self.clock.tables(x)
        v,_,_,_,vx,vxx=self.clock.meridian(tab,self.L,self.bc,self.zeta)
        return v,vx,vxx

    def raw(self,x):
        x=np.asarray(x)
        v,vx,vxx=self.vjet(x)
        w=64*x**3*(1-x)**3;wx=192*x*x*(1-x)**2*(1-2*x)
        wa=1-design.step(x/.04);dwa=-design.dstep(x/.04)/.04
        rb=design.step((x-.13)/.69);drb=design.dstep((x-.13)/.69)/.69
        end=design.step((x-.86)/.12);ed=design.dstep((x-.86)/.12)/.12
        free=design.basis(x,self.count);dfree=design.basis(x,self.count,1)
        b=np.column_stack((wa,rb,0*x,self.L*(x-1)*end,free,w*vx))
        db=np.column_stack((dwa,drb,0*x,self.L*(end+(x-1)*ed),dfree,wx*vx+w*vxx))
        return b,db

    def value(self,x):
        x=np.atleast_1d(x)
        b,db=self.raw(x)
        a=b[:,:-1]+b[:,-1:]*self.coef
        ax=db[:,:-1]+db[:,-1:]*self.coef
        cell=np.clip(np.searchsorted(self.edges,x,side='right')-1,0,len(self.dx)-1)
        local=2*(x-self.edges[cell])/self.dx[cell]-1
        weights=np.polynomial.legendre.legvander(local,self.n)
        integ=self.before[cell]+(.5*self.dx[cell])[:,None]*np.einsum('ij,ijk->ik',weights,self.leg_int[cell])
        v,vx,_=self.vjet(x)
        return a,ax,integ[:,1:],self.clock.R-self.L*integ[:,0],v,vx/self.L


class Angles:
    def __init__(self,waist,cap,modes,target_modes=72):
        self.waist,self.cap,self.mode=waist,cap,modes
        n=4096; alpha=np.arange(n)*2*np.pi/n;u=alpha.copy();h=cap.h;r=cap.r
        sr,cr=np.sin(r),np.cos(r)
        def normals(u):
            zu=sr*np.cos(u);zr=cr*np.sin(u);z=sr*np.sin(u);d2=1-z*z
            b=np.sqrt(1-(h*z)**2)
            phi=np.arctan2(sr*np.cos(u),cr)/h;cs,sn=np.cos(phi),np.sin(phi)
            nx,ny=b*sn,h*z
            def da(zz,dp):
                xx=(-h*h*z*zz/b)*sn+b*cs*dp/h
                return (nx*h*zz-ny*xx)/(nx*nx+ny*ny)
            return np.arctan2(ny,nx),da(zu,-sr*cr*np.sin(u)/d2),da(zr,np.cos(u)/d2),b*cs
        for _ in range(7):
            obs,du,dr,y=normals(u)
            u-=np.arctan2(np.sin(obs-alpha),np.cos(obs-alpha))/du
        obs,du,dr,y=normals(u)
        self.inverse_error=float(abs(np.sin(obs-alpha)).max())
        self.mean_error=float(abs(y.mean()-cap.v))
        freq=np.arange(n//2+1)
        pr=np.fft.rfft(y-cap.v)
        pr[0]=0;pr[1:]/=(1j*freq[1:]);pr[-1]=0
        p=np.fft.irfft(pr,n=n)
        T=np.column_stack((u-alpha,p,dr/(cap.S*du)))
        cf=np.fft.rfft(T,axis=0)/n;cf[1:-1]*=2
        # The actual spindle is smooth. These finite source columns are a
        # numerical representation; exact endpoint positions are read separately.
        keep=2*target_modes
        self.tail=[float(np.sum(abs(cf[keep+1:])*freq[keep+1:,None]**d,axis=0).max()) for d in range(3)]
        self.f=np.arange(2,keep+1,2);self.cf=-cf[self.f].imag
        self.collar_data=cap
        self.k=2*np.arange(1,modes+1,dtype=float)

    def sample(self,a):
        original=self.waist.inverse(a)
        blocks=[];free=[]
        for d in range(3):
            s=np.sin(a[:,None]*self.f+d*np.pi/2)
            targets=(s*self.f**d)@self.cf
            blocks.append(np.vstack((original[d],targets.T)))
            free.append((np.sin(a[:,None]*self.k+d*np.pi/2)*self.k**(d-1)).T)
        return blocks,free,original[3]

    def labels(self,n):
        a=np.linspace(0,np.pi/2,n)
        # Resolve both real arclength and longitude, including both sides of
        # each narrow transition in the input curvature.
        p0=np.asarray(self.waist.cuts)/design_radius(self.waist)
        u=np.unique(np.r_[a,p0,(p0[:,None]+np.linspace(-.004,.004,15)).ravel()])
        u=u[(u>=0)&(u<=np.pi/2)]
        b=np.sort(np.clip(np.r_[a,self.waist.material(u)[0]],0.,np.pi/2))
        b=b[np.r_[True,np.diff(b)>2e-12]]
        b[0]=0.;b[-1]=np.pi/2
        return b


def design_radius(waist):
    return 2*waist.cuts[-1]/np.pi


def angle_weight(a):
    w=np.empty(len(a));w[1:-1]=(a[2:]-a[:-2])/2
    w[0]=(a[1]-a[0])/2;w[-1]=(a[-1]-a[-2])/2
    return w


class Field:
    def __init__(self,C,A,x,a,pole,original_area,stem,weights=None):
        self.C,self.A,self.x,self.a,self.pole=C,A,x,a,pole
        self.area,self.stem=original_area,stem
        self.ax,self.dx,self.ix,self.p,self.v,self.vp=C.value(x)
        self.base,self.trig,self.xy=A.sample(a)
        self.uB=a+self.base[0][1]
        self.target=A.cap.endpoint(self.uB)['X'].copy()
        self.target[:,2]+=pole
        self.wa=angle_weight(a)
        self.w=angle_weight(x) if weights is None else weights
        self.measure=np.sqrt(self.w[:,None]*self.wa[None,:])*np.sqrt(2/np.pi)
        self.er=np.stack((np.cos(a),np.sin(a),0*a),axis=-1)
        self.ea=np.stack((-np.sin(a),np.cos(a),0*a),axis=-1)
        self.ez=np.array([0.,0.,1.])

    def component(self,col,rad,d):
        return rad[:,:4]@self.base[d]+(rad[:,4:]@col)@self.trig[d]

    def defn(self,z):
        c=z.reshape(self.C.count,self.A.mode)
        A=self.component(c,self.ax,0);As=self.component(c,self.dx,0)/self.C.L
        j=1+self.component(c,self.ax,1)
        P=self.component(c,self.ix,0);Y=self.v[:,None]+self.component(c,self.ix,1)
        Ya=self.component(c,self.ix,2)
        return A,As,j,P,Y,Ya

    def state(self,z):
        A,As,j,P,Y,Ya=self.defn(z)
        p=self.p[:,None];v=self.v[:,None];vp=self.vp[:,None]
        r=np.sqrt(np.maximum(.0025,1-Y**2))
        phi=v*A-P;cs,sn=np.cos(phi),np.sin(phi)
        L=r*cs+Ya/r*sn;M=-r*sn+Ya/r*cs
        T=p*L*As-p*j*j*vp*sn/r+M
        N=r[...,None]*self.er+Y[...,None]*self.ez
        b=-Y[...,None]*self.er+r[...,None]*self.ez
        e=cs[...,None]*self.ea+sn[...,None]*b
        f=-sn[...,None]*self.ea+cs[...,None]*b
        V=f+(p*As)[...,None]*e
        X0=np.column_stack((self.xy,np.full(len(self.a),self.stem)))
        gap=X0+self.C.L*np.einsum('i,iaj->aj',self.w,V)-self.target
        projected=self.A.cap.area+4*self.C.L*(self.w@(p*j*Y)@self.wa)
        return locals()

    def gather(self,T,gap,projected,jbad,ybad):
        return np.r_[(self.measure*T).ravel(),(5*np.sqrt(self.wa)[:,None]*gap).ravel(),
                     2*projected,(9*self.measure*jbad).ravel(),(12*self.measure*ybad).ravel()]

    def residual(self,z):
        f=self.state(z)
        return self.gather(f['T'],f['gap'],f['projected']-self.area,
                           np.minimum(0.,f['j']-.025),np.maximum(0.,abs(f['Y'])-.995))

    def jacobian(self,z):
        a=self.state(z);Y,r,j,As,cs,sn=a['Y'],a['r'],a['j'],a['As'],a['cs'],a['sn']
        p=self.p[:,None];v=self.v[:,None];vp=self.vp[:,None]
        ya=a['Ya'];rr=-np.where(1-Y*Y>.0025,Y/r,0.)
        result=[]
        for h in range(self.C.count):
            R=self.ax[:,4+h,None];R1=self.dx[:,4+h,None]/self.C.L;I=self.ix[:,4+h,None]
            for k in range(self.A.mode):
                t=self.trig[0][k];t1=self.trig[1][k];t2=self.trig[2][k]
                dA=R*t;dAs=R1*t;dj=R*t1;dP=I*t;dY=I*t1;dYa=I*t2
                dr=rr*dY;dp=v*dA-dP
                dterm=dYa/r-ya*dr/r**2
                dL=dr*cs+dterm*sn+dp*a['M']
                dM=-dr*sn+dterm*cs-dp*a['L']
                dT=p*(a['L']*dAs+As*dL)-p*vp*(2*j*dj*sn/r+j*j*(cs*dp/r-sn*dr/r**2))+dM
                db=-dY[...,None]*self.er+dr[...,None]*self.ez
                de=dp[...,None]*a['f']+sn[...,None]*db
                df=-dp[...,None]*a['e']+cs[...,None]*db
                dV=df+(p*dAs)[...,None]*a['e']+(p*As)[...,None]*de
                dgap=self.C.L*np.einsum('i,iaj->aj',self.w,dV)
                darea=4*self.C.L*(self.w@(p*(j*dY+Y*dj))@self.wa)
                result.append(self.gather(dT,dgap,darea,np.where(j<.025,dj,0.),
                                     np.where(abs(Y)>.995,np.sign(Y)*dY,0.)))
        return np.array(result).T



def jet_const(x):
    z=np.asarray(x)
    out=np.zeros((3,3)+z.shape,dtype=z.dtype)
    out[0,0]=z
    return out


def multiply(a,b):
    out=np.zeros_like(a+b)
    for i in range(3):
        for j in range(3):
            for h in range(i+1):
                for k in range(j+1):
                    out[i,j]+=a[h,k]*b[i-h,j-k]
    return out


def formal_power(a,exponent):
    v=a[0,0]
    nil=a.copy();nil[0,0]=0;nil=nil/v
    term=jet_const(np.ones_like(v));out=term.copy()
    for n in range(1,5):
        term=multiply(term,nil)*(exponent-n+1)/n
        out+=term
    return out*v**exponent


def rim_angular(cap,u):
    """Three true meridian derivatives, each through two angular derivatives."""
    sr,cr=np.sin(cap.r),np.cos(cap.r)
    def separated(a,b):
        return np.einsum('i,ju->iju',np.asarray(a),np.asarray(b))
    cu,su=np.cos(u),np.sin(u)
    z=separated([sr,cr,-sr/2],[su,cu,-su/2])
    crj=separated([cr,-sr,-cr/2],[1+0*u,0*u,0*u])
    xc=separated([sr,cr,-sr/2],[cu,-su,-cu/2])
    one=jet_const(1+0*u)
    if np.any((cap.h*z[0,0])**2>=1):raise ValueError('Spindle branch')
    d=formal_power(one-multiply(z,z),.5)
    q=multiply(crj+1j*xc,formal_power(d,-1.))
    az=formal_power(q,1/cap.h)
    hor=cap.h*multiply(d,az)
    # Ordinary Taylor series for Z' evaluated at the real material point.
    z0=z[0,0];nil=z.copy();nil[0,0]=0
    def scalar_coeff(c,e):
        t=np.stack((1-c*z0*z0,-2*c*z0,-c+0*z0,0*z0))
        a=t/t[0];a[0]=0
        out=np.zeros_like(a);out[0]=1;term=out.copy()
        for n in range(1,4):
            prod=np.zeros_like(a)
            for j in range(4):
                for k in range(j+1):
                    prod[j]+=term[j-k]*a[k]
            term=prod*(e-n+1)/n;out+=term
        return out*t[0]**e
    a=scalar_coeff(cap.h**2,.5);b=scalar_coeff(1.,-.5)
    init=cap.evaluate(cap.r,u)['X'][:,1]/cap.S
    Z=jet_const(init);nt=jet_const(1+0*u)
    for n in range(1,5):
        nt=multiply(nt,nil)
        Z+=nt*(sum(a[j]*b[n-1-j] for j in range(n))/n)
    vals=cap.S*np.stack((hor.imag,Z,hor.real-cap.h*one),axis=-1)
    for i,fac in enumerate((1,-1/cap.S,2/cap.S**2)):
        vals[i]*=fac
    vals[:,2]*=2
    return vals


def trig_at(coeff,u,d):
    """Evaluate the exact real Fourier convention of the frozen finite field."""
    k=np.arange(coeff.shape[-2],dtype=float)
    scale=np.ones_like(k);scale[1:]=2;scale[-1]=1
    h=np.exp(1j*np.outer(k,u))*((1j*k)**d*scale)[:,None]
    return np.einsum('...kc,ku->...uc',coeff,h,optimize=True).real


def endpoint_tables(wa,cap,tag,u,pole,stem):
    if tag=='right':
        out=rim_angular(cap,u);out[0,0,:,2]+=pole
        return out
    alpha,xy,k=wa.material(u)
    out=np.zeros((3,3,len(u),3));R=design_radius(wa)
    er=np.stack((np.cos(alpha),np.sin(alpha),0*u),axis=-1)
    ea=np.stack((-np.sin(alpha),np.cos(alpha),0*u),axis=-1)
    out[0,0,:,:2]=xy;out[0,0,:,2]=stem
    out[0,1]=R*ea;out[0,2]=-R**2*k[:,None]*er
    out[1,0,:,2]=1.
    return out


def hermite_weight(x,side,j,i,L,width):
    dist=(x if side=='left' else 1-x)*L
    w=width*L
    K=((1,0,0,-10,15,-6),(0,1,0,-6,8,-3),(0,0,.5,-1.5,1.5,-.5))[j]
    poly=np.polynomial.Polynomial(K).deriv(i)
    sign=1 if side=='left' else -1
    return np.where((dist>=0)&(dist<=w),sign**(j+i)*w**(j-i)*poly(dist/w),0.)


class Closed:
    def __init__(self,raw,wa,cap,pole,stem,L,width):
        self.raw,self.wa,self.cap=raw,wa,cap
        self.H,self.stem,self.L,self.width=pole,stem,L,width

    def values(self,x,u):
        x=np.asarray(x);u=np.asarray(u)
        target={key:endpoint_tables(self.wa,self.cap,key,u,self.H,self.stem) for key in ('left','right')}
        jets=[]
        for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            J=trig_at(self.raw(x,nu=i),u,j)/self.L**i
            for tag,endpoint in (('left',0.),('right',1.)):
                for h in range(3):
                    gap=target[tag][h,j]-trig_at(self.raw(endpoint,nu=h),u,j)/self.L**h
                    J+=hermite_weight(x,tag,h,i,self.L,self.width)[:,None,None]*gap[None,:,:]
            jets.append(J)
        return np.array(jets)


def closed_result(F,z,cap,nr,nu,root,name):
    x=np.linspace(0,1,nr);a=F.A.labels(nu//3)
    field=Field(F.C,F.A,x,a,F.pole,F.area,F.stem)
    f=field.state(z);nonlinear_chart=(f['j'].min()>0 and np.min(1-f['Y']**2)>=.0025)
    out=dict(j_min=float(f['j'].min()),absY=float(abs(f['Y']).max()),
             raw_rim_gap=float(np.linalg.norm(f['gap'],axis=-1).max()),
             scope="Finite angular and radial reads of one frozen phase")
    uk=a[None,:]+f['A']
    least=float(np.min(np.diff(uk,axis=1)))
    out['sampled_min_registered_spacing']=least
    if nonlinear_chart and least>0:
        V=f['V'];out['position_seed']='fitted_normal_longitude_field'
    else:
        # Still return a concrete, closed hard-ended Cartesian map if the
        # Gauss chart loses regularity. This fallback has different curvatures
        # and earns no Gauss or torsion claim from the rejected field.
        step=design.step(x)[:,None];slope=design.dstep(x)[:,None]/F.C.L
        Aw,Ab,Pb,_=field.base[0]
        A=(1-step)*Aw+step*Ab
        As=slope*(Ab-Aw)
        Y=step*(cap.v+field.base[1][2])
        if np.max(abs(Y))>=1:raise ValueError('Spindle fallback target is not in its regular chart')
        r=np.sqrt(1-Y*Y);phi=field.v[:,None]*A-step*Pb
        c=np.cos(phi)[...,None];s=np.sin(phi)[...,None]
        b=-Y[...,None]*field.er+r[...,None]*field.ez
        V=-s*field.ea+c*b+(field.p[:,None]*As)[...,None]*(c*field.ea+s*b)
        uk=a[None,:]+A
        out['position_seed']='independent_monotone_two_ended_position'
    position=f['X0'][None]+F.C.L*design.primitive(V,x)
    uq=np.linspace(0,np.pi/2,nu//4+1)
    yy=[]
    for U,X in zip(uk,position,strict=True):
        U=U.copy();U[0]=0;U[-1]=np.pi/2
        P=CubicSpline(U,X,axis=0)(uq)
        P[0,1]=0;P[-1,0]=0
        left=P[:-1];rev=P[-1:0:-1]
        yy.append(np.concatenate((left,rev*np.array([-1,1,1]),
                     left*np.array([-1,-1,1]),rev*np.array([1,-1,1]))))
    coeff=np.fft.rfft(np.stack(yy),axis=1)/nu
    raw=make_interp_spline(x,coeff,k=5,axis=0)
    C=Closed(raw,F.A.waist,cap,F.pole,F.stem,F.C.L,.25)
    path=root/(name+'-closed-definition.npz')
    np.savez_compressed(path,knots=raw.t,coefficients=raw.c,degree=raw.k,
        L=F.C.L,angular_count=nu,phase=F.A.waist.phase,cap_h=cap.h,cap_S=cap.S,
        cap_r=cap.r,pole=F.pole,stem=F.stem,correction_fraction=.25,
        torsion_controls=z)
    out['closed_definition']=design.identity(path)
    seam_u=(np.arange(127)+.187)*2*np.pi/127
    actual=C.values(np.array([0.,1.]),seam_u)
    jj=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
    out['true_registered_sixjet_error']=[]
    for ii,tag in enumerate(('left','right')):
        target=endpoint_tables(F.A.waist,cap,tag,seam_u,F.pole,F.stem)
        out['true_registered_sixjet_error'].append([float(np.max(abs(actual[k,ii]-target[h,l])))
                                                    for k,(h,l) in enumerate(jj)])
    maxg=0.;area_min=np.inf;curv=0.;rad=0.;support=np.inf;worst=None
    held_u=(np.arange(nu)+.371)*2*np.pi/nu
    cloud=[];normal=[];label=[]
    lim=np.unique(np.r_[0,1,(np.arange(2*nr)+.31)/(2*nr)])
    for block in np.array_split(lim,max(1,len(lim)//15)):
        X,T,U,TT,TU,UU=C.values(block,held_u)
        p=F.C.value(block)[3][:,None]
        E=np.sum(T*T,axis=-1);Fv=np.sum(T*U,axis=-1)/p;G=np.sum(U*U,axis=-1)/p**2
        det=E*G-Fv**2;cross=np.cross(U,T);area=np.linalg.norm(cross,axis=-1)
        N=cross/np.maximum(area,1e-100)[...,None]
        dot=lambda A:np.sum(N*A,axis=-1)
        Htt=-dot(TT);Htu=-dot(TU)/p;Huu=-dot(UU)/p**2
        rel=.5*(abs(E+G-2)+np.hypot(E-G,2*Fv))
        ii,jj=np.unravel_index(rel.argmax(),rel.shape)
        if rel[ii,jj]>maxg:
            maxg=float(rel[ii,jj]);worst=[float(block[ii]),float(held_u[jj])]
        area_min=min(area_min,float((area/p).min()))
        detsafe=np.maximum(det,1e-100)
        H=(Htt*G-2*Fv*Htu+Huu*E)/(2*detsafe)
        K=(Htt*Huu-Htu**2)/detsafe
        curv=max(curv,float((abs(H)+np.sqrt(np.maximum(0,H**2-K))).max()))
        support=min(support,float(np.sum(X*N,axis=-1).min()))
        rad=max(rad,float(np.linalg.norm(X,axis=-1).max()))
        for i in range(0,len(block),3):
            cloud.append(X[i,::max(1,nu//32)]);normal.append(N[i,::max(1,nu//32)])
            label.append(np.array([[block[i],u] for u in held_u[::max(1,nu//32)]]))
    # Include the genuine disk and inlet cylinder in all-piece and reflected
    # pair diagnostics. Duplicate seam positions stay visible as such.
    rr,uu=np.meshgrid(np.linspace(0,cap.r,14),np.arange(32)*np.pi/16,indexing='ij')
    ca=cap.evaluate(rr.ravel(),uu.ravel());ca['X'][:,2]+=F.pole
    cloud.append(ca['X']);normal.append(ca['N']);label.append(np.c_[-1-rr.ravel(),uu.ravel()])
    hu=np.arange(64)*np.pi/32;al,xy,k=F.A.waist.material(hu)
    no=np.stack((np.cos(al),np.sin(al),0*al),axis=-1)
    for h in [0.,F.stem/2,F.stem]:
        cloud.append(np.column_stack((xy,0*hu+h)));normal.append(no)
        label.append(np.c_[-2-h+0*hu,hu])
    X=np.concatenate(cloud);N=np.concatenate(normal);la=np.concatenate(label)
    X=np.vstack((X,X*[1,1,-1]));N=np.vstack((N,N*[1,1,-1]));la=np.vstack((la,la))
    peak=0.;ball=np.inf;ident=0;idx=None;pair_d=None
    for start in range(0,len(X),36):
        d=X[None]-X[start:start+36,None]
        sq=np.einsum('ijk,ijk->ij',d,d)
        i,j=np.unravel_index(sq.argmax(),sq.shape)
        if sq[i,j]>peak:peak=float(sq[i,j]);pair_d=[start+i,int(j)]
        dotn=np.einsum('ijk,ik->ij',d,N[start:start+36])
        ident+=int(np.count_nonzero((sq>0)&(sq<=1e-20)))
        slack=np.where(sq>1e-20,1-.5*abs(dotn)/np.maximum(sq,1e-100),np.inf)
        i,j=np.unravel_index(slack.argmin(),slack.shape)
        if slack[i,j]<ball:ball=float(slack[i,j]);idx=[start+i,int(j)]
    curv=max(curv,float(np.max(k)),float(np.max([ca['ktheta'].max(),ca['kphi'].max()])))
    rad=max(rad,float(np.linalg.norm(X,axis=-1).max()))
    support=min(support,float(np.sum(X*N,axis=-1).min()))
    out.update(status='finite_closed_map_evaluated',relative_Gram=maxg,gram_label=worst,
        normalized_area_min=area_min,principal_curvature_peak=curv,origin_radius=rad,
        support_min=support,diameter_lower=peak**.5,diameter_labels=la[pair_d].tolist(),
        signed_ordered_ball_slack_r025=ball,ball_labels=la[idx].tolist(),near_pairs=ident,
        original_material_sixjets='Exact smooth seam trace functions plus one finite spline/Fourier field')
    return out



def field_report(F,z):
    a=F.state(z)
    mat=F.C.clock
    K=F.vp/F.p
    meanY=F.wa/(np.pi/2)
    Y=a['Y'];j=a['j'];T=a['T'];As=a['As']
    ga=4*F.C.L*(F.w@((F.p*K)[:,None]*Y*j)@F.wa)+F.A.cap.area/F.A.cap.S**2
    # Torsion-free need not be assumed to read the full linear shape map
    # in the registered frame. Evaluate dN along original material labels.
    r=a['r'];ya=a['Ya'];ph=a['phi'];c=a['cs'];s=a['sn']
    good=(j>.00001)&(1-Y**2>=.0025)
    sj=np.where(good,j,1.)
    Ns_a=F.vp[:,None]*j/r
    # alpha_s|u = -A_s/j; dN(alpha)=r ea+(Yalpha/r)b.
    dNf_e=Ns_a*s-As/sj*a['L']
    dNf_f=Ns_a*c-As/sj*a['M']
    dNe_e=a['L']/(F.p[:,None]*sj)
    dNe_f=a['M']/(F.p[:,None]*sj)
    H=dNf_f+dNe_e
    trace=4*F.C.L*(F.w@(F.p[:,None]*H*Y*j)@F.wa)+F.A.cap.trace
    vertical=[float(a['projected']),float(ga),float(trace)]
    # Paired mirror images cancel the two horizontal integrals identically.
    return dict(three_world_integrals_N_KN_traceN=[[0.,0.,v] for v in vertical],
            sites=list(T.shape),registered_domain=bool(good.all()),min_j=float(j.min()),
            max_absY=float(abs(Y).max()),max_torsion=float(abs(T).max()),
            torsion_L2=float(np.linalg.norm(F.measure*T)),max_seam_position=float(np.linalg.norm(a['gap'],axis=-1).max()),
            area_difference=float(a['projected']-F.area),gauss_difference=float(ga-np.pi),
            trace_difference=float(trace-2*np.pi*mat.R),end_integral_rule_error=F.C.moment_error,
            cap_inverse_angle_error=F.A.inverse_error,finite_cap_mean_error=F.A.mean_error,
            finite_cap_Fourier_tails=F.A.tail,valid_sampled_fraction=float(good.mean()),
            parallel_shape_skew=float(abs(dNf_e[good]-dNe_f[good]).max()) if np.any(good) else None)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--config',required=True,type=Path)
    parser.add_argument('--out',required=True,type=Path)
    args=parser.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out
    axes=json.loads((out/'summary.json').read_bytes())
    out=out/'all-angle';out.mkdir(exist_ok=True)
    start=time.perf_counter_ns()
    report=dict(status='entered',phases=[],old_PDE=0,repeated_axis_search=0)
    def save():
        report['inner_ns']=time.perf_counter_ns()-start
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(report,allow_nan=False)+'\n')
        tmp.replace(out/'summary.json')
    save()
    try:
        last=axes['levels'][-1]['independent']['file']
        path=out.parent/last['file']
        if design.identity(path)!=last:raise ValueError('Frozen shared meridian file changed')
        with np.load(path,allow_pickle=False) as data:
            z=data['controls'];pole=data['hpair'].copy()
        old=design.load_module(args.config.parent.parent/cfg['inlet_source'])
        inlet=design.Inlet(old,cfg['physical_phases'],cfg['angular_arc_widths'])
        mat=design.Clock(inlet,cfg['design'],cfg['levels'][-1]['held_sites'])
        opt=cfg['all_angles']
        C=Cardinal(mat,z,opt['radial'],opt['quadrature'])
        xt=np.unique(np.r_[np.linspace(0.,1.,opt['work_radial']),.01,.02,.04,.13,.82,.86,.98])
        for j,phase in enumerate(inlet.phases):
            wa=inlet.waists[j];cap=mat.caps[j]
            A=Angles(wa,cap,opt['modes'])
            F=Field(C,A,xt,A.labels(opt['work_angular']),pole[j],wa.area,mat.stem)
            row=dict(phase=phase,pole=float(pole[j]),cap_h=cap.h)
            report['phases'].append(row);save()
            size=C.count*A.mode;z0=np.zeros(size)
            row['initial']=field_report(F,z0)
            # Project the two axial normal/density traces into the new angular
            # columns as a competing initial field for the same frozen clock.
            context=mat.fields(z)
            axes=slice(2*j,2*j+2)
            headings=context['theta'][:,axes];gains=context['gain'][:,axes]
            cbet=np.cos(context['beta'])[:,None]
            yin=np.stack([np.interp(xt,mat.x,np.sin(q)) for q in headings.T],axis=1)
            jin=np.stack([np.interp(xt,mat.x,q) for q in (gains*np.cos(headings)/cbet).T],axis=1)
            d0=F.defn(z0)
            mids=[0,len(F.a)-1];rhs=np.r_[(np.log(np.maximum(jin,.02))-np.log(np.maximum(d0[2][:,mids],.02))).ravel(),
                                               (yin-d0[4][:,mids]).ravel()]
            jac=[]
            for h in range(C.count):
                for k in range(A.mode):
                    t=F.trig[1][k,mids]
                    jac.append(np.r_[(F.ax[:,4+h,None]*t/np.maximum(d0[2][:,mids],.02)).ravel(),
                                     (F.ix[:,4+h,None]*t).ravel()])
            M=np.array(jac).T
            seed=np.linalg.solve(M.T@M+.05*np.eye(size),M.T@rhs)
            proposals=[z0,.25*seed,.5*seed,seed]
            scores=[np.linalg.norm(F.residual(q)) for q in proposals]
            sel=int(np.argmin(scores));z0=proposals[sel]
            row['axial_projection']=dict(objectives=[float(t) for t in scores],selected=sel,
                scope='Measured axis fields supply a proposal. Interior meridians remain free in the torsion solve.')
            direction=np.sin(.34+np.arange(size));direction/=np.linalg.norm(direction)
            fd=(F.residual(z0+3e-7*direction)-F.residual(z0-3e-7*direction))/(6e-7)
            row['initial_jacobian_direction_error']=float(abs(fd-F.jacobian(z0)@direction).max());save()
            fit=least_squares(F.residual,z0,jac=F.jacobian,method='trf',x_scale='jac',
                    max_nfev=opt['evaluations'],ftol=2e-10,gtol=2e-10,xtol=2e-10)
            zz=fit.x
            name='phase-'+str(j)
            filename=out/(name+'-normal-coefficients.npz')
            np.savez_compressed(filename,shared_controls=z,phase=phase,pole=pole[j],controls=zz,
                moment_coefficients=C.coef,edges=C.edges,quadrature=C.n,cap_h=cap.h,
                angle_modes=A.mode,cap_modes=A.f,cap_trace_sine_coefficients=A.cf)
            row.update(iterations=int(fit.nfev),objective=float(fit.cost),
                       coefficients=design.identity(filename),trained=field_report(F,zz));save()
            # A separate rule integrates all annular quantities against dx and
            # the new full angular layout; the frozen design controls are unchanged.
            Ch=Cardinal(mat,z,opt['radial'],opt['quadrature'])
            FF=Field(Ch,A,Ch.x,A.labels(opt['held_angular']),pole[j],wa.area,mat.stem,Ch.qw)
            row['held']=field_report(FF,zz)
            read=FF.state(zz)
            geom=out/(name+'-held-normal-field.npz')
            np.savez_compressed(geom,x=FF.x,alpha=FF.a,p=FF.p,v=FF.v,vp=FF.vp,
                N=read['N'],T=read['T'],j=read['j'],Y=read['Y'],A=read['A'],P=read['P'],
                f=read['f'],e=read['e'],terminal_position_difference=read['gap'],
                target_position=FF.target,initial_position=read['X0'])
            row['held_fields']=design.identity(geom);save()
            row['closed']=closed_result(F,zz,cap,opt['cartesian_radial'],opt['cartesian_angular'],out,name)
            save()
            print('SPINDLE_FULL_ANGLE_RETURN',json.dumps(dict(phase=phase,held=row['held'],closed=row['closed'])),flush=True)
        report['status']='complete';save()
    except Exception as e:
        report.update(status='partial',exception=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':
    main()
