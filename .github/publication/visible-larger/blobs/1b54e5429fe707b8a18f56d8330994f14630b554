"""Finite C2 R945 Cartesian atlas. All jets differentiate its actual position."""
import numpy as np
from scipy.interpolate import BPoly
from r945_signed_hyperbolic_wave_and_frame import Wave
import r945_signed_return_and_moving_island_geometry as src
from r945_signed_return_and_moving_island_geometry import AlignedGeometry,FIRST,I1,I2


def scalar(x,i=None):
    a=np.asarray(x,float)
    r=np.zeros((*a.shape,6))
    r[...,0]=a
    if i is not None:r[...,i]=1.
    return r


def prod(a,b):
    a0,ax,ay,axx,axy,ayy=np.moveaxis(a,-1,0)
    b0,bx,by,bxx,bxy,byy=np.moveaxis(b,-1,0)
    return np.stack((a0*b0,ax*b0+a0*bx,ay*b0+a0*by,
                    axx*b0+2*ax*bx+a0*bxx,axy*b0+ax*by+ay*bx+a0*bxy,
                    ayy*b0+2*ay*by+a0*byy),-1)


def lift(x,p,v,w):
    _,a,b,c,d,e=np.moveaxis(x,-1,0)
    return np.stack((p,v*a,v*b,v*c+w*a*a,v*d+w*a*b,v*e+w*b*b),-1)


def clamp01(x):
    v=x[...,0];q=np.clip(v,0.,1.);m=(v>0)&(v<1)
    return lift(x,src.smooth(q),m*30*q*q*(1-q)**2,m*60*q*(1-q)*(1-2*q))


def absolute(x):
    return x*np.sign(x[...,0])[...,None]


def sinus(x,cos=False):
    v=x[...,0];a=np.cos(v) if cos else np.sin(v)
    b=-np.sin(v) if cos else np.cos(v)
    return lift(x,a,b,-a)


def samplejet(spl,x,col):
    p=x[...,0]
    return lift(x,spl(p)[...,col],spl(p,1)[...,col],spl(p,2)[...,col])


def merged(knots):
    q=np.sort(np.asarray(knots,float))
    return q[np.r_[True,np.diff(q)>2e-11]]


def table(fn,knots,delta):
    knots=merged(knots)
    vals=[]
    for s in knots:
        p=fn(s);m=fn(s-delta);v=fn(s+delta)
        vals.append([p,(v-m)/(2*delta),(v-2*p+m)/delta**2])
    return BPoly.from_derivatives(knots,vals)


class Finite:
    def __init__(self, g, density):
        self.g,self.t=g,g.t
        self.nz=density
        self.waves={(j,i):Wave(g,i,j,density) for j,indices in ((1,(1,)),(-1,(0,2)))
                    for i in indices}
        self.end=src.END.length
        self.sideheight=g.edge[1]+g.endarc(self.end)[1]
        self.cuts=np.cumsum(np.r_[0.,2*src.SE,self.end,2*self.sideheight,
                                  self.end,2*src.SE,self.end,2*self.sideheight,self.end])
        self.period=self.cuts[-1]
        self.ang=self.angular_grid(density,with_knots=False)
        self.sec=table(lambda s:self.section(s)[:4],self.ang,2e-5)
        moving=self.angular_grid(density,with_knots=True)
        self.move=table(lambda s:self.section(s)[4:],moving,2e-5)
        self.cap_poly,self.cap_knots=self.cap_table(density)
        k=self.radial_grid(density)
        slopes=[]
        for u in k:
            ab=src.radial_angle(u)
            ap=src.radial_rate(u)
            slopes.append([g.rad(u),[np.sin(ab),np.cos(ab)],
                           [ap*np.cos(ab),-ap*np.sin(ab)]])
        self.rad=BPoly.from_derivatives(k,slopes)

    def radial_grid(self,n):
        return merged(np.r_[src.radial_marks(),np.linspace(0,src.L,max(14,n//2)),
                            np.linspace(0,src.U2,max(9,n//6)),
                            np.linspace(src.LONG,src.L,max(10,n//3))])

    def angular_grid(self,n,with_knots=False):
        g=self.g;e=self.end;v=2*self.sideheight
        marks=[]
        for j in (1,-1):
            extra=g.cuts[j] if with_knots else np.r_[src.angular_marks(),I1,I2]
            points=np.unique(np.r_[0.,.019,.02,.065,src.A0-.04,src.B0+.04,src.SE,extra,
                                  np.linspace(0,src.SE,max(8,n//4)+1)])
            arms=np.unique(np.r_[-points,points])
            marks.extend((self.cuts[0]+src.SE+arms if j==1
                          else self.cuts[4]+src.SE-arms).tolist())
        for i in (1,3,5,7):
            small=src.END.knots if i in (1,5) else [e-x for x in src.END.knots]
            marks.extend((self.cuts[i]+np.r_[small,np.linspace(0,e,max(5,n//12)+1)]).tolist())
        for i in (2,6):
            marks.extend((self.cuts[i]+np.linspace(0,v,max(5,n//12)+1)).tolist())
        return merged(np.r_[marks,self.cuts])

    def addr(self,S):
        z=S%self.period
        i=np.searchsorted(self.cuts,z,side="right")-1
        return i,z-self.cuts[i]

    def section(self,S):
        g=self.g;i,k=self.addr(S)
        normal_change=np.zeros(2)
        if i in (0,4):
            j=1 if i==0 else -1
            s=k-src.SE if i==0 else src.SE-k
            p=g.mark(s,j,False)
            t=j*np.sign(s)*src.theta0(abs(s),j)
            inward=j*np.array([np.sin(t),-np.cos(t)])
            disp=g.mark(s,j)-p if self.t else np.zeros(2)
            if self.t:
                a=np.sign(s)*g.angle(abs(s),j)
                normal_change=j*np.array([np.sin(a),-np.cos(a)])-inward
        elif i in (2,6):
            q=g.edge+g.endarc(self.end)
            if i==2:p=np.array([q[0],q[1]-k]);inward=np.array([-1.,0.])
            else:p=np.array([-q[0],-q[1]+k]);inward=np.array([1.,0.])
            disp=np.array([g.delta if i==6 else 0.,0.])
        else:
            right=1 if i in (1,3) else -1
            arm=1 if i in (1,7) else -1
            l=k if i in (1,5) else self.end-k
            a=src.END.angle(l)
            p=(g.edge+g.endarc(l))*[right,arm]
            inward=np.array([right*np.sin(a),-arm*np.cos(a)])
            disp=np.array([g.delta if right<0 else 0.,0.])
        return np.r_[p,inward,disp,normal_change]

    def cap_table(self,n):
        lens=self.g.lens
        m,w,a=lens.m,src.GAP,lens.extent
        core=np.r_[lens.rise.knots,lens.b+.12,lens.b+src.PLATEAU,[m-x for x in lens.rise.knots]]
        edge=np.r_[core,m-core]
        p=[-40.,40.,-.5*w,.5*w]
        for q in (-a,-a+m,w/2,w/2+m):
            p.extend(q+edge)
        p.extend([-.5*w+.001*w,.5*w-.001*w])
        p=merged(np.r_[p,np.linspace(-a,a,2*n+1)])
        def values(s):
            g,T,D,N,eta,k=lens.chart(s)
            return np.r_[g-s*src.EX,D+eta*T-src.EZ-eta*src.EX,eta]
        return table(values,p,8e-6),p

    def cap(self,x,z,sg):
        original_z=z
        z=z-scalar(np.full_like(z[...,0],src.ZC))
        xc,zc=x[...,0],z[...,0]
        poly=self.cap_poly
        lo=xc-(.201*np.abs(zc)+1e-5)
        hi=xc+(.201*np.abs(zc)+1e-5)
        for it in range(42):
            m=.5*(lo+hi)
            flag=m+zc*poly(m)[...,6]<xc
            lo=np.where(flag,m,lo);hi=np.where(flag,hi,m)
        foot=(lo+hi)/2
        eta=poly(foot)[...,6];v=poly(foot,1)[...,6];w=poly(foot,2)[...,6]
        den=1+zc*v
        f=scalar(foot)
        for i in (1,2):
            f[...,i]=(x[...,i]-z[...,i]*eta)/den
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
            f[...,k]=(x[...,k]-z[...,k]*eta-v*(z[...,i]*f[...,j]+z[...,j]*f[...,i])
                      -zc*w*f[...,i]*f[...,j])/den
        xyz=[samplejet(poly,f,i)+prod(z,samplejet(poly,f,3+i)) for i in range(3)]
        xyz[0]+=x
        xyz[1]=(xyz[1]+scalar(np.zeros_like(xc)+src.B+self.g.pL))*sg
        xyz[2]+=original_z
        return np.stack(xyz,-1)

    def material(self,S,U):
        s,u=np.broadcast_arrays(S,U)
        x,y=scalar(s%self.period,1),scalar(u,2)
        q=[samplejet(self.sec,x,i) for i in range(4)]+[samplejet(self.move,x,i) for i in range(4)]
        d,p=(samplejet(self.rad,y,i) for i in range(2))
        return x,y,q,d,p

    def center(self,S,Y):
        x,y=np.broadcast_arrays(S,Y)
        s=scalar(x%self.period,1)
        c=[samplejet(self.sec,s,i) for i in (0,1)]+[samplejet(self.move,s,i) for i in (0,1)]
        return np.stack((c[0]+c[2],scalar(y,2),c[1]+c[3]),-1)

    def references(self,S,U,sg):
        x,u,q,d,p=self.material(S,U)
        X=q[0]+prod(d,q[2]);Z=q[1]+prod(d,q[3])
        Y=sg*(p+scalar(np.zeros_like(u[...,0])+src.B))
        ref=np.stack((X,Y,Z),-1)
        zero=scalar(np.zeros_like(X[...,0]))
        one=scalar(np.ones_like(X[...,0]))
        def const(a):return a*one
        d0=absolute(q[0])
        outer=clamp01((const(12.755)-d0)/.015)
        # On the waist and both angular taper collars use actual material s.
        material=self.local_s(x)
        near=clamp01((absolute(material)-const(.020))/.045)
        chi=prod(near,outer)
        t=(u-const(src.U1+.010))/.035
        arg=np.clip(t[...,0],0.,1.)
        pint=src.smooth_integral(arg)+np.maximum(t[...,0]-1.,0.)
        stop=u-.035*(1-.0005)*lift(t,pint,src.smooth(arg),30*arg**2*(1-arg)**2)
        v=u+self.g.tau*prod(chi,stop-u)
        dv,pv=(samplejet(self.rad,v,i) for i in range(2))
        P=np.stack((q[0]+q[4]+prod(dv,q[2]+q[6]),
                    sg*(const(src.B)+pv),q[1]+q[5]+prod(dv,q[3]+q[7])),-1)
        Q=self.cap(X,Z,sg)
        Q[...,1]+=sg*(p-const(self.g.pL))
        W=clamp01((u-const(src.U1+.055))/(src.L-.001-src.U1-.055))
        # q[4:6] on these right/left end collars is the rigid translation.
        trans=scalar((q[0][...,0]<0)*self.g.delta)
        rigid=ref.copy()
        rigid[...,0]+=trans
        def blend(a,b,w):
            return a+np.stack([prod(w,b[...,i]-a[...,i]) for i in range(3)],-1)
        main=blend(P,Q,W)
        full=np.stack((q[0]+q[4]+prod(d,q[2]+q[6]),Y,
                       q[1]+q[5]+prod(d,q[3]+q[7])),-1)
        for j,i,sign,loc,gate,take in self.wave_windows(x,u):
            w=self.waves[j,i]
            dw=np.zeros_like(main)
            if np.any(take):
                for col,mult in ((0,sign),(1,sg),(2,1.)):
                    p0,ps,pu,pss,psu,puu=w.derivatives(loc[...,0][take],u[...,0][take],col)
                    vs=loc[...,1][take]
                    jet=np.stack((p0,ps*vs,pu,pss*vs**2,psu*vs,puu),-1)
                    fac=mult[take] if isinstance(mult,np.ndarray) else mult
                    if isinstance(fac,np.ndarray):fac=fac[...,None]
                    dw[...,col][take]=fac*jet
            main=blend(main,full+dw,gate)
        return blend(rigid,main,outer),ref,X

    def local_s(self,x):
        idx=np.searchsorted(self.cuts,x[...,0]%self.period,side='right')-1
        a=x-scalar(np.full_like(x[...,0],src.SE))
        b=scalar(np.full_like(x[...,0],self.cuts[4]+src.SE))-x
        return np.where((idx==0)[...,None],a,np.where((idx==4)[...,None],b,
                        scalar(np.full_like(x[...,0],src.SE))))

    def wave_windows(self,x,u):
        one=scalar(np.ones_like(u[...,0]))
        idx=np.searchsorted(self.cuts,x[...,0]%self.period,side="right")-1
        signed=self.local_s(x)
        sign=np.sign(signed[...,0])
        loc=absolute(signed)
        for (j,i),wave in self.waves.items():
            a,b,c,d=wave.bounds
            g=prod(clamp01((loc-a*one)/.014),clamp01((b*one-loc)/.014))
            g=prod(g,prod(clamp01((u-c*one)/.004),clamp01((d*one-u)/.012)))
            g*=((idx==(0 if j==1 else 4))[...,None])
            yield j,i,sign,loc,g,g[...,0]>0

    def collar(self,S,U):
        x,u,q,d,p=self.material(S,U)
        one=scalar(np.ones_like(u[...,0]))
        loc=absolute(self.local_s(x))
        low=clamp01((loc-.020*one)/.045)
        high=clamp01((12.740*one-absolute(q[0]))/.16)
        idx=np.searchsorted(self.cuts,x[...,0]%self.period,side="right")-1
        def band(a,b):
            left=clamp01((loc-(a-.020)*one)/.020)
            right=clamp01(((b+.020)*one-loc)/.020)
            return prod(left,right)
        crest=band(src.SCUT[1],src.SCUT[2])
        lower=band(src.SCUT[0],src.SCUT[1])+band(src.SCUT[2],src.SCUT[3])
        positive=np.where((idx==0)[...,None],crest,
                    np.where((idx==4)[...,None],lower,0.))
        prefix=clamp01(((src.U1+.055)*one-u)/.055)
        permitted=prod(prod(low,high),one-prod(positive,prefix))
        for j,i,sign,loc,gate,take in self.wave_windows(x,u):
            permitted=prod(permitted,one-gate)
        return permitted


def bases(sf,stations,meridians,ang,rad):
    si=scalar(np.asarray(stations,float),1)*(2*np.pi/sf.period)
    ai=[scalar(np.ones_like(stations))]
    for k in range(1,ang+1):
        ai.extend([sinus(si*k),sinus(si*k,True)])
    angular=np.stack(ai,1)[...,[0,1,3]]
    end=src.L-.001
    u=scalar(np.asarray(meridians,float),2)
    tr=u*(np.pi/end)
    v=sinus(tr)
    env=prod(v,prod(v,v))
    env*=((meridians>0)&(meridians<end))[...,None]
    radial=np.stack([prod(env,sinus(tr*k,True)) for k in range(rad)],1)[...,[0,2,5]]
    return angular,radial


class Grid:
    def __init__(self,sf,stations,meridians,ang,rad):
        self.sf=sf
        self.s,self.u=np.asarray(stations),np.asarray(meridians)
        S,U=np.meshgrid(self.s,self.u,indexing='ij')
        self.S,self.U=S,U
        self.base=[];self.reference=[]
        for side in (-1,1):
            p,o,X=sf.references(S,U,side)
            self.base.append(p);self.reference.append(o)
        self.base=np.array(self.base);self.reference=np.array(self.reference)
        self.C=sf.collar(S,U)
        self.A,self.V=bases(sf,self.s,self.u,ang,rad)
        ix=np.searchsorted(sf.cuts,self.s%sf.period,side='right')-1
        self.rows=[np.flatnonzero(ix==a) for a in (0,4)]
        self.shape=(2,2,self.A.shape[1],rad,3)

    def correction(self,co,first=False):
        nslots=3 if first else 6
        out=np.zeros((2,len(self.s),len(self.u),nslots,3))
        orders=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)][:nslots]
        for arm,ids in enumerate(self.rows):
            a=self.A[ids];c=self.C[ids]
            av=[np.einsum("sa,habv->hsvb",a[:,:,k],co[:,arm],optimize=True)
                for k in range(2 if first else 3)]
            v=[np.einsum("hsvb,ub->hsuv",av[k],self.V[:,:,l],optimize=True)
               for k,l in orders]
            raw=[v[0]*c[None,:,:,0,None],
                 v[1]*c[None,:,:,0,None]+v[0]*c[None,:,:,1,None],
                 v[2]*c[None,:,:,0,None]+v[0]*c[None,:,:,2,None]]
            if not first:
                raw.extend((v[3]*c[None,:,:,0,None]+2*v[1]*c[None,:,:,1,None]+v[0]*c[None,:,:,3,None],
                            v[4]*c[None,:,:,0,None]+v[2]*c[None,:,:,1,None]+v[1]*c[None,:,:,2,None]+v[0]*c[None,:,:,4,None],
                            v[5]*c[None,:,:,0,None]+2*v[2]*c[None,:,:,2,None]+v[0]*c[None,:,:,5,None]))
            out[:,ids]=np.stack(raw,-2)
        return out

    def adjoint(self,ds,du):
        out=np.zeros(self.shape)
        for arm,ids in enumerate(self.rows):
            a=self.A[ids];c=self.C[ids]
            q0=ds[:,ids]*c[None,:,:,1,None]+du[:,ids]*c[None,:,:,2,None]
            for v,k,l in ((q0,0,0),(ds[:,ids]*c[None,:,:,0,None],1,0),(du[:,ids]*c[None,:,:,0,None],0,1)):
                q=np.einsum("hsuv,ub->hsvb",v,self.V[:,:,l],optimize=True)
                out[:,arm]+=np.einsum("sa,hsvb->habv",a[:,:,k],q,optimize=True)
        return out

    def actual(self,co):
        return self.base+self.correction(co)
