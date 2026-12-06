"""A complete new inward-core graph and its actual rounded rim for the horizontal lid.
The core is a graph over a nested planar disk, never the failed mixed XYZ field.
The upper rim is an actual normal-fan canal; this first object is piecewise C1.
All six position jets and both ordered balls belong to the same physical field.
No C2 seam smoothing, common metric, or continuous reach is claimed by this solve.
"""
import argparse,hashlib,json,math,time
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import cKDTree,ConvexHull

IJ=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(3,0),(2,1),(1,2),(0,3)]
POS={v:i for i,v in enumerate(IJ)}
FAC=np.array([1,1,1,2,1,2,6,2,2,6.])
PRODUCT=[[(POS[(a,b)],POS[(i-a,j-b)]) for a in range(i+1) for b in range(j+1)] for i,j in IJ]
class J:
    def __init__(self,a):self.a=np.asarray(a)
    @staticmethod
    def const(a):
        a=np.asarray(a,dtype=float);o=np.zeros((10,)+a.shape);o[0]=a;return J(o)
    @staticmethod
    def var(a,k):
        o=J.const(a);o.a[k]=1;return o
    def __add__(self,b):
        b=b if isinstance(b,J) else J.const(np.broadcast_to(b,self.a.shape[1:]))
        return J(self.a+b.a)
    __radd__=__add__
    def __neg__(self):return J(-self.a)
    def __sub__(self,b):return self+-b
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        if not isinstance(b,J):return J(self.a*b)
        return J(np.stack([sum(self.a[k]*b.a[l] for k,l in p) for p in PRODUCT]))
    __rmul__=__mul__
    def __pow__(self,n):
        if n==0:return J.const(np.ones_like(self.a[0]))
        if n<0:return compose(self,lambda x:(x**n,n*x**(n-1),n*(n-1)*x**(n-2),n*(n-1)*(n-2)*x**(n-3)))
        o=self
        for _ in range(n-1):o=o*self
        return o
    def __truediv__(self,b):return self*(b**-1 if isinstance(b,J) else 1/b)
def compose(x,fn):
    f0,f1,f2,f3=fn(x.a[0]);d=x-J.const(x.a[0]);return J.const(f0)+d*f1+d*d*(f2/2)+d*d*d*(f3/6)
def sin(x):return compose(x,lambda a:(np.sin(a),np.cos(a),-np.sin(a),-np.cos(a)))
def cos(x):return compose(x,lambda a:(np.cos(a),-np.sin(a),-np.cos(a),np.sin(a)))
def sqrt(x):return compose(x,lambda a:(np.sqrt(a),.5/np.sqrt(a),-.25/a**1.5,.375/a**2.5))
def smooth(x):
    v=np.clip(x.a[0],0,1);s=35*v**4-84*v**5+70*v**6-20*v**7
    d=140*v**3*(1-v)**3
    dd=420*v*v*(1-v)**2*(1-2*v)
    ddd=840*v*(1-v)*(1-5*v+5*v*v)
    return compose(x,lambda a:(s,d,dd,ddd))
def dot(a,b):return np.sum(a*b,axis=-1)
def unit(a):return a/np.linalg.norm(a,axis=-1)[...,None]
GL,GW=np.polynomial.legendre.leggauss(32)
def turn(s,rs,tau):
    end=np.pi*rs/2+tau;v=np.clip(s/tau,0,1);w=np.clip((end-s)/tau,0,1)
    a=np.where(s<tau,tau/rs*(v**3-v**4/2),np.where(s>end-tau,np.pi/2-tau/rs*(w**3-w**4/2),(s-tau/2)/rs))
    k=np.where(s<tau,(3*v*v-2*v**3)/rs,np.where(s>end-tau,(3*w*w-2*w**3)/rs,1/rs))
    kp=np.where(s<tau,(6*v-6*v*v)/(rs*tau),np.where(s>end-tau,-(6*w-6*w*w)/(rs*tau),0.))
    return a,k,kp
def quarter(s,rs,tau):
    s=np.asarray(s);end=np.pi*rs/2+tau;w=np.zeros_like(s);d=w.copy()
    for lo,hi in ((0.,tau),(tau,end-tau),(end-tau,end)):
        length=np.clip(s-lo,0,hi-lo);nodes=lo+length[...,None]*(GL+1)/2
        a,_,_=turn(nodes,rs,tau);w+=length*np.sum(GW*np.cos(a),axis=-1)/2;d+=length*np.sum(GW*np.sin(a),axis=-1)/2
    a,k,kp=turn(s,rs,tau);return w,d,a,k,kp
def floor_values(rho,c):
    a,rs,tau,R,g=c["hole"],c["roll"],c["ramp"],c["offset_radius"],c["g"]
    end=np.pi*rs/2+tau;lo=np.zeros_like(rho);hi=np.full_like(rho,end);inside=rho<a
    for _ in range(55):
        s=(lo+hi)/2;w,d,ang,k,kp=quarter(s,rs,tau);large=a-w-R*np.sin(ang)>rho
        lo=np.where(large,s,lo);hi=np.where(large,hi,s)
    s=np.where(inside,(lo+hi)/2,0.);w,d,ang,k,kp=quarter(s,rs,tau);cc=np.cos(ang);ss=np.sin(ang)
    f=2*g-d+R*cc
    fp=np.tan(ang);fpp=-k/(cc**3*(1+R*k))
    fppp=kp/(cc**4*(1+R*k)**3)+3*k*k*ss/(cc**5*(1+R*k)**2)
    return f,fp,fpp,fppp
def floor_j(x,c):
    vals=floor_values(x.a[0],c);return compose(x,lambda _:vals)
def amplitude_j(p,c):
    p0,d,q=c["core_neck"],c["planar_ramp"],c["rho"]
    v=np.clip((p.a[0]-p0)/d,0,1)
    def integ(v):
        return d*sum(co*((1-p0*p0)*v**(j+1)/(j+1)-2*p0*d*v**(j+2)/(j+2)-d*d*v**(j+3)/(j+3)) for j,co in ((4,35),(5,-84),(6,70),(7,-20)))
    pe=p0+d;I=integ(np.ones_like(v))
    raw=integ(v)+np.where(p.a[0]>pe,p.a[0]-p.a[0]**3/3-(pe-pe**3/3),0.)
    Iq=float(integ(np.array(1.)))+q-q**3/3-(pe-pe**3/3)
    Aq=2*c["offset_radius"]*q/(1+q*q);scale=Aq/Iq
    S=35*v**4-84*v**5+70*v**6-20*v**7
    Sp=(140*v**3*(1-v)**3)/d
    Spp=420*v*v*(1-v)**2*(1-2*v)/d**2
    x=p.a[0];d1=scale*(1-x*x)*S;d2=scale*(-2*x*S+(1-x*x)*Sp)
    d3=scale*(-2*S-4*x*Sp+(1-x*x)*Spp)
    return compose(p,lambda _:(scale*raw,d1,d2,d3)),scale
def rim_j(u,c):
    q,R,H=c["rho"],c["offset_radius"],c["height"];A=2*R*q/(1+q*q);B=q**3/3
    P=[(q+A)*cos(u)-B*cos(3*u),(q-A)*sin(u)+B*sin(3*u),H+q*q*cos(2*u)-R*(1-q*q)/(1+q*q)]
    N=[-2*q*cos(u)/(1+q*q),2*q*sin(u)/(1+q*q),J.const(np.full_like(u.a[0],(1-q*q)/(1+q*q)))]
    return P,N
def true_derivatives(xs):
    return np.stack([x.a for x in xs],axis=-1)*FAC[:,None,None]
def normal_jets(cj,sign=-1):
    C,Cp,Cu,Cpp,Cpu,Cuu,Cppp,Cppu,Cpuu,Cuuu=cj
    A=sign*np.cross(Cp,Cu);area=np.linalg.norm(A,axis=1);N=A/area[:,None]
    Ap=sign*(np.cross(Cpp,Cu)+np.cross(Cp,Cpu));Au=sign*(np.cross(Cpu,Cu)+np.cross(Cp,Cuu))
    App=sign*(np.cross(Cppp,Cu)+2*np.cross(Cpp,Cpu)+np.cross(Cp,Cppu))
    Apu=sign*(np.cross(Cppu,Cu)+np.cross(Cpp,Cuu)+np.cross(Cp,Cpuu))
    Auu=sign*(np.cross(Cpuu,Cu)+2*np.cross(Cpu,Cuu)+np.cross(Cp,Cuuu))
    def first(B):return (B-N*dot(N,B)[:,None])/area[:,None]
    Np,Nu=first(Ap),first(Au)
    def second(Bij,Bi,Bj,Ni,Nj):
        return (Bij-Nj*dot(N,Bi)[:,None]-N*(dot(Nj,Bi)+dot(N,Bij))[:,None])/area[:,None]-Ni*(dot(N,Bj)/area)[:,None]
    Npp=second(App,Ap,Ap,Np,Np);Npu=second(Apu,Ap,Au,Np,Nu);Nuu=second(Auu,Au,Au,Nu,Nu)
    return np.array([N,Np,Nu,Npp,Npu,Nuu]),area
def geometry(j,sign=1):
    X,Xp,Xu,Xpp,Xpu,Xuu=j;N=sign*unit(np.cross(Xp,Xu))
    E,F,G=dot(Xp,Xp),dot(Xp,Xu),dot(Xu,Xu);det=E*G-F*F
    L,M,Q=dot(N,Xpp),dot(N,Xpu),dot(N,Xuu)
    H=(G*L-2*F*M+E*Q)/(2*det);K=(L*Q-M*M)/det;disc=np.sqrt(np.maximum(0,H*H-K))
    return N,np.column_stack((E,F,G)),np.column_stack((H-disc,H+disc)),np.sqrt(np.maximum(0,det))
def invert_hard_core(target,c,nrad,nu):
    R,q,H=c["offset_radius"],c["rho"],c["height"];tt=target.reshape(nrad,nu,2);xy=np.empty_like(tt)
    previous=None;res=0.
    for i in range(nrad-1,-1,-1):
        if previous is None:
            angle=2*np.pi*np.arange(nu)/nu+c.get("angular_shift",0.)
            z=q*np.column_stack((np.cos(angle),np.sin(angle)))
        else:z=previous.copy()
        for _ in range(45):
            x,y=z.T;s=x*x+y*y;fac=2*R/(1+s)
            f=np.column_stack((x-x**3/3+x*y*y+fac*x,y+x*x*y-y**3/3-fac*y))-tt[i]
            er=np.linalg.norm(f,axis=1)
            if np.max(er)<3e-13:break
            zc=2*R/(1+s)**2
            j00=(1-x*x+y*y)*(1+zc);j11=(1+x*x-y*y)*(1-zc)
            j01=2*x*y*(1-zc);j10=2*x*y*(1+zc);det=j00*j11-j01*j10
            step=np.column_stack(((j11*f[:,0]-j01*f[:,1])/det,(-j10*f[:,0]+j00*f[:,1])/det))
            scale=np.ones(nu)
            for _ in range(28):
                zz=z-scale[:,None]*step;xx,yy=zz.T;ss=xx*xx+yy*yy;ff=2*R/(1+ss)
                ee=np.linalg.norm(np.column_stack((xx-xx**3/3+xx*yy*yy+ff*xx,yy+xx*xx*yy-yy**3/3-ff*yy))-tt[i],axis=1)
                bad=(ee>er)|(ss>(q+1e-10)**2)
                if not np.any(bad):break
                scale=np.where(bad,scale/2,scale)
            z=z-scale[:,None]*step
        xy[i]=z;previous=z
        res=max(res,float(np.max(er)))
    if res>2e-10:raise AssertionError("Original core graph inverse unresolved: "+str(res))
    x,y=xy.reshape(-1,2).T;s=x*x+y*y
    return H+x*x-y*y-R*(1-s)/(1+s),res
class CoreModel:
    def __init__(self,c,p,u,exponent,do_inverse=True):
        self.c=c.copy();self.p=p;self.u=u;self.nr=len(p);self.nu=len(u);self.exponent=exponent
        pp,uu=np.meshgrid(p,u,indexing="ij");self.labels=np.column_stack((pp.ravel(),uu.ravel()))
        pJ=J.var(pp.ravel(),1);uJ=J.var(uu.ravel(),2)
        A,self.planar_scale=amplitude_j(pJ,c)
        ramp=smooth((pJ-c["core_neck"])/c["planar_ramp"]);B=pJ**3/3*ramp
        X=pJ*cos(uJ)+A*cos(uJ)-B*cos(3*uJ)
        Y=pJ*sin(uJ)-A*sin(uJ)+B*sin(3*uJ)
        rho=sqrt(X*X+Y*Y);floor=floor_j(rho,c)
        rim,_=rim_j(uJ,c);rimrho=sqrt(rim[0]*rim[0]+rim[1]*rim[1]);h=rim[2]-floor_j(rimrho,c)
        t=(pJ-c["core_neck"])/(c["rho"]-c["core_neck"])
        cutoff=smooth((pJ-c["core_neck"]-c["fixed_core_collar"])/c["fixed_core_collar"])
        W=t**exponent*cutoff;Z=floor+W*h
        self.base=true_derivatives([X,Y,Z]);self.floor=floor.a[0]
        degree=c["radial_degree"];K=c["angular_degree"];modes=[J.const(np.ones_like(pp.ravel()))]
        for k in range(1,K+1):modes += [cos(2*k*uJ),sin(2*k*uJ)]
        bases=[]
        for i in range(degree+1):
            br=math.comb(degree,i)*t**i*(1-t)**(degree-i)*t**4*(1-t)*cutoff
            for mo in modes:bases.append((br*mo).a*FAC[:,None])
        self.B=np.stack(bases,axis=-1);self.nvar=len(bases)
        self.top,self.inverse_error=invert_hard_core(self.base[0,:,:2],dict(c,angular_shift=float(u[0])),len(p),len(u)) if do_inverse else (np.zeros_like(pp.ravel()),0.)
        self.rim_index=(len(p)-1)*len(u)+np.arange(len(u))
    def core(self,z):
        out=self.base.copy();out[:,:,2]+=np.einsum("ipv,v->ip",self.B,z);return out
    def field(self,z):
        cj=self.core(z);nj,area=normal_jets(cj,-1);R=self.c["offset_radius"]
        fj=cj[:6]+R*nj;N,G,k,ar=geometry(fj,-1);CN,CG,ck,ca=geometry(cj[:6],-1)
        return dict(j=fj,N=N,G=G,k=k,area=ar,core=cj,core_N=CN,core_k=ck,core_area=area,nj=nj,normal_factor=(1-R*ck[:,0])*(1-R*ck[:,1]),height_excess=cj[0,:,2]-self.top,floor_deficit=self.floor-cj[0,:,2])
def canal(model,d,v):
    c=model.c;u=model.u;nu=len(u);uj=J.var(u,2);Pj,Nj=rim_j(uj,c);P=true_derivatives(Pj);NN=true_derivatives(Nj)
    C,Cu,Cuu,Cuuu=P[0],P[2],P[5],P[9];N,Nu,Nuu=NN[0],NN[2],NN[5]
    speed=np.linalg.norm(Cu,axis=1);sp=dot(Cu,Cuu)/speed;spp=(dot(Cuu,Cuu)+dot(Cu,Cuuu)-sp*sp)/speed
    t=Cu/speed[:,None];tu=Cuu/speed[:,None]-Cu*(sp/speed**2)[:,None]
    tuu=Cuuu/speed[:,None]-2*Cuu*(sp/speed**2)[:,None]-Cu*(spp/speed**2)[:,None]+2*Cu*(sp*sp/speed**3)[:,None]
    T=np.cross(t,N);Tu=np.cross(tu,N)+np.cross(t,Nu);Tuu=np.cross(tuu,N)+2*np.cross(tu,Nu)+np.cross(t,Nuu)
    ids=model.rim_index;end,endu,enduu=d["nj"][0,ids],d["nj"][2,ids],d["nj"][5,ids]
    a,b=dot(N,end),dot(T,end);ap=dot(Nu,end)+dot(N,endu);bp=dot(Tu,end)+dot(T,endu)
    app=dot(Nuu,end)+2*dot(Nu,endu)+dot(N,enduu);bpp=dot(Tuu,end)+2*dot(Tu,endu)+dot(T,enduu)
    den=a*a+b*b;psi=np.mod(np.arctan2(b,a),2*np.pi);psip=(a*bp-b*ap)/den
    psipp=(a*bpp-b*app)/den-2*psip*(a*ap+b*bp)/den
    theta=v[:,None]*psi;thp=v[:,None]*psip;thpp=v[:,None]*psipp;co=np.cos(theta)[...,None];si=np.sin(theta)[...,None]
    Q=co*N+si*T;W=-si*N+co*T;U=co*Nu+si*Tu;V=-si*Nu+co*Tu
    Qu=U+thp[...,None]*W;Qv=psi[None,:,None]*W
    Quu=co*Nuu+si*Tuu+2*thp[...,None]*V+thpp[...,None]*W-thp[...,None]**2*Q
    Qvu=psi[None,:,None]*V+psip[None,:,None]*W-(psi[None,:]*thp)[...,None]*Q
    Qvv=-psi[None,:,None]**2*Q
    R=c["offset_radius"]
    j=np.array([C[None]+R*Q,R*Qv,Cu[None]+R*Qu,R*Qvv,R*Qvu,Cuu[None]+R*Quu]).reshape(6,-1,3)
    normal,G,k,area=geometry(j,1);kn=np.sum(Q*Cuu[None],axis=-1)/(speed[None,:]**2)
    return dict(j=j,N=normal,G=G,k=k,area=area,normal_factor=(1-R*kn).ravel(),edge_core_k=kn.ravel(),psi=psi,labels=np.array(np.meshgrid(v,u,indexing="ij")).reshape(2,-1).T)
def meridians(c,n):
    rs,tau,e=c["roll"],c["ramp"],c["cylinder"];end=np.pi*rs/2+tau
    s=np.unique(np.r_[np.linspace(0,end,n+1),np.linspace(0,tau,9),end-np.linspace(0,tau,9)])
    w,d,a,k,kp=quarter(s,rs,tau);g=float(w[-1])
    W=np.r_[w,np.full(9,g),w[::-1]];Z=np.r_[-d,-g-np.linspace(0,e,9),-2*g-e+d[::-1]]
    A=np.r_[a,np.full(9,np.pi/2),np.pi-a[::-1]];out={}
    for j in (-1,0,1):
        t=j*c["target_reach"];rr=c["top_radius"]+W+t*np.sin(A);zz=Z+t*np.cos(A)
        out[j]=np.column_stack((np.r_[rr,c["hole"],0.],np.r_[rr+c["eccentricity"],c["top_radius"]+c["eccentricity"],c["top_radius"]+c["eccentricity"]],np.r_[zz,t,-2*g-e-t]))
    return out
def near_static(P,tab):
    rho=np.linalg.norm(P[:,:2],axis=1);out=np.empty(len(P))
    for start in range(0,len(P),512):
        sl=slice(start,min(start+512,len(P)));rr=rho[sl,None];dr=rr-np.clip(rr,tab[None,:,0],tab[None,:,1])
        dz=P[sl,2,None]-tab[None,:,2];out[sl]=np.sqrt(np.min(dr*dr+dz*dz,axis=1))
    return out
def hard(c,nr,nu):
    p=c["rho"]*np.linspace(0,1,nr+1);u=2*np.pi*(np.arange(nu)+.137)/nu
    P,U=np.meshgrid(p,u,indexing="ij");z=P*np.exp(1j*U);h=z-np.conj(z)**3/3
    X=np.stack((h.real,h.imag,c["height"]+(z*z).real),axis=-1).reshape(-1,3)
    N=np.stack((-2*z.real,2*z.imag,1-P*P),axis=-1)/(1+P*P)[...,None]
    return X,N.reshape(-1,3)
def far_static(P,c):
    h=np.maximum(np.linalg.norm(P[:,:2],axis=1),np.linalg.norm(P[:,:2]-[0,c["eccentricity"]],axis=1))
    radial=c["top_radius"]+c["ramp"]+c["smoothing"]+h
    zz=np.maximum(abs(P[:,2]+c["roll"]),abs(P[:,2]+c["roll"]+c["cylinder"]+2*c["ramp"]))
    return c["roll"]+c["target_reach"]+np.hypot(radial,zz)
class Physical:
    def __init__(self,c,p,u,exponent,independent=False):
        self.c=c;self.model=CoreModel(c,p,u,exponent);self.v=np.linspace(0,1,c["held_canal"] if independent else c["solve_canal"])
        self.tables=meridians(c,c["held_meridians"] if independent else c["solve_meridians"])
        X,N=hard(c,c["held_hard_radii"] if independent else c["hard_radii"],c["held_hard_angles"] if independent else c["hard_angles"])
        self.hard={j:X+j*c["target_reach"]*N for j in (-1,0,1)};self.ht={j:cKDTree(a) for j,a in self.hard.items()}
        self.orders=((1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,-1,2),(-1,1,2))
        self.best=np.inf;self.trace=[];self.states=[];self.last=None
    def evaluate(self,z,save=False):
        c=self.c;r=c["target_reach"];R=c["offset_radius"];d=self.model.field(z);e=canal(self.model,d,self.v)
        X=np.r_[d["j"][0],e["j"][0]];N=np.r_[d["N"],e["N"]];S={j:X+j*r*N for j in(-1,0,1)}
        tree={j:cKDTree(v) for j,v in S.items()};loss=[];lo=[];hi=[];selfg=[]
        for a,b,f in self.orders:
            vl=near_static(S[a],self.tables[b])-f*r
            vh=self.ht[b].query(S[a],workers=1)[0]-f*r
            vs=tree[b].query(S[a],workers=1)[0]-f*r
            lo.append(float(vl.min()));hi.append(float(vh.min()));selfg.append(float(vs.min()))
            loss.extend([c["ball_weight"]*np.minimum(0,vl),c["ball_weight"]*np.minimum(0,vh),c["ball_weight"]*np.minimum(0,vs)])
        threshold=c["core_curvature_factor"]/(R+r)
        loss.extend([c["curvature_weight"]*np.maximum(0,d["core_k"][:,1]-threshold),c["curvature_weight"]*np.maximum(0,e["edge_core_k"]-threshold)])
        loss.extend([c["height_weight"]*np.maximum(0,d["height_excess"]),c["height_weight"]*np.maximum(0,d["floor_deficit"])])
        linez=np.clip(S[1][:,2],-2*c["g"]-c["cylinder"]+r,c["height"]-r)
        axis=np.sqrt(np.sum(S[1][:,:2]**2,axis=1)+(S[1][:,2]-linez)**2)-2*r
        loss.append(c["ball_weight"]*np.minimum(0,axis))
        D=far_static(S[-1],c)-c["diameter_limit"];loss.append(c["diameter_weight"]*np.maximum(0,D))
        # Actual far pairs of the new centers, including the fixed upper centers.
        joined=np.r_[S[-1],self.hard[-1]]
        hull=joined[ConvexHull(joined).vertices]
        far=np.empty(len(S[-1]))
        for k in range(0,len(far),256):
            dd=S[-1][k:k+256,None,:]-hull[None,:,:];far[k:k+256]=np.sqrt(np.max(dot(dd,dd),axis=1))
        DF=far+2*r-c["diameter_limit"];loss.append(c["diameter_weight"]*np.maximum(0,DF))
        loss.append(c["regularization"]*z)
        residual=np.concatenate(loss);value=float(dot(residual,residual))
        stat=dict(cost=value,core_positive_curvature=float(d["core_k"][:,1].max()),edge_positive_curvature=float(e["edge_core_k"].max()),
             minimum_offset_factor=float(min(d["normal_factor"].min(),e["normal_factor"].min())),
             physical_curvature_low=float(min(d["k"][:,0].min(),e["k"][:,0].min())),
             physical_curvature_high=float(max(d["k"][:,1].max(),e["k"][:,1].max())),
             lower_ball_gaps=lo,upper_ball_gaps=hi,self_ball_gaps=selfg,axis_gap=float(axis.min()),
             diameter_excesses=[float(D.max()),float(DF.max())],height_excess=float(d["height_excess"].max()),floor_deficit=float(d["floor_deficit"].max()),
             min_core_area=float(d["core_area"].min()),max_fan=float(e["psi"].max()),points=len(X),
             original_core_inverse_error=self.model.inverse_error,planar_amplitude_scale=self.model.planar_scale)
        if save:
            self.best=min(self.best,value);self.trace.append(stat);self.states.append(np.array(z).copy());self.last=(d,e)
        return residual,stat,d,e
    def residual(self,z):return self.evaluate(z)[0]
def mesh(c,nr,nu,shift=0.):
    p0,q=c["core_neck"],c["rho"]
    # The inner exact floor is handled by the actual lower roll definition.
    t=np.linspace(0,1,nr);p=p0+(q-p0)*(c["minimum_radial_fraction"]+(1-c["minimum_radial_fraction"])*t)
    u=2*np.pi*(np.arange(nu)+shift)/nu
    return p,u
def dump(path,phys,z):
    _,stat,d,e=phys.evaluate(z,True)
    data={"parameters":z,"core_labels":phys.model.labels,"canal_labels":e["labels"],"source_config_json":json.dumps(phys.c)}
    for prefix,v in (("core_graph",d),("rim_canal",e)):
        for key in("j","N","G","k","area","normal_factor"):
            data[prefix+"_"+key]=v[key]
    data["actual_core_third_jets"]=d["core"];data["core_normal_jets"]=d["nj"]
    for j,tab in phys.tables.items():data["true_lower_meridians_"+str(j)]=tab
    np.savez_compressed(path,**data);return stat

def actual_jet_check(model,z):
    c=model.c;R=c["offset_radius"];rows=[]
    for t,u in ((.27,.27),(.53,1.11),(.81,2.09),(.63,4.39)):
        p=c["core_neck"]+(c["rho"]-c["core_neck"])*t
        def val(x,y):
            m=CoreModel(c,np.array([x]),np.array([y]),model.exponent,False)
            return m.field(z)["j"][:,0]
        j=val(p,u)
        for h in (2e-5,1e-5):
            xp,xm,up,um=val(p+h,u)[0],val(p-h,u)[0],val(p,u+h)[0],val(p,u-h)[0]
            mix=(val(p+h,u+h)[0]-val(p+h,u-h)[0]-val(p-h,u+h)[0]+val(p-h,u-h)[0])/(4*h*h)
            fd=np.array([(xp-xm)/(2*h),(up-um)/(2*h),(xp-2*j[0]+xm)/(h*h),mix,(up-2*j[0]+um)/(h*h)])
            err=np.max(np.linalg.norm(fd-j[1:],axis=1)/(1+np.linalg.norm(j[1:],axis=1)))
            rows.append(dict(p=p,u=u,h=h,true_position_six_jet_error=float(err)))
    d=model.field(z);edge=canal(model,d,np.array([0.,1.]))
    nu=model.nu;q=c["rho"];u=model.u;w=q*np.exp(1j*u);xy=w-np.conj(w)**3/3
    hardrim=np.column_stack((xy.real,xy.imag,c["height"]+(w*w).real))
    endpoint=max(float(np.max(abs(edge["j"][0,:nu]-hardrim))),
        float(np.max(abs(edge["j"][0,nu:]-d["j"][0,model.rim_index]))),
        float(np.max(abs(edge["j"][2,nu:]-d["j"][2,model.rim_index]))),
        float(np.max(abs(edge["j"][5,nu:]-d["j"][5,model.rim_index]))))
    regular=(1-R*d["core_k"][:,1])>.1
    mapped=d["core_k"][regular]/(1-R*d["core_k"][regular])
    identity=float(np.max(abs(mapped-d["k"][regular])/(1+abs(mapped)))) if np.any(regular) else None
    if endpoint>3e-8:raise AssertionError("Actual seam position/angular jets disagree "+str(endpoint))
    if identity is not None and identity>2e-6:raise AssertionError("Actual offset curvature identity disagrees "+str(identity))
    return dict(finite_differences=rows,actual_seam_angular_jet_error=endpoint,regular_offset_eigenvalue_error=identity,regular_identity_points=int(regular.sum()))


def main(c,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True);start=time.monotonic()
    c=dict(c);g=float(quarter(np.array([np.pi*c["roll"]/2+c["ramp"]]),c["roll"],c["ramp"])[0][0]);c["g"]=g
    c["core_neck"]=c["hole"]-g-c["offset_radius"]
    if not (0<c["core_neck"] and c["target_reach"]<c["offset_radius"]<.5):raise AssertionError("Invalid positive core or radius margin")
    p,u=mesh(c,c["solve_radial"],c["solve_angles"])
    previews=[];best=None
    for power in c["initial_powers"]:
        obj=Physical(c,p,u,power);z=np.zeros(obj.model.nvar);rr,stat,_,_=obj.evaluate(z)
        previews.append(dict(power=power,**stat));print("NEW_CORE_PREVIEW",json.dumps(previews[-1],allow_nan=False),flush=True)
        if best is None or stat["cost"]<best[0]:best=(stat["cost"],power,obj,z)
    _,power,obj,z=best;initial=dump(out/"initial-complete-core-and-rim.npz",obj,z)
    derivative=actual_jet_check(obj.model,z);print("ACTUAL_CORE_JETS",json.dumps(derivative,allow_nan=False),flush=True)
    def accepted_step(x):
        obj.evaluate(x,True)
        np.savez_compressed(out/"latest-accepted-parameters.npz",parameters=x)
        (out/"live-accepted-trace.json").write_text(json.dumps(obj.trace,ensure_ascii=False,allow_nan=False)+"\n")
    fit=least_squares(obj.residual,z,method="trf",jac="2-point",max_nfev=c["max_nfev"],bounds=(-c["coefficient_bound"],c["coefficient_bound"]),ftol=2e-8,xtol=2e-9,gtol=2e-8,verbose=0,callback=accepted_step)
    accepted=dump(out/"accepted-complete-core-and-rim.npz",obj,fit.x)
    pp,uu=mesh(c,c["held_radial"],c["held_angles"],.173)
    held=Physical(c,pp,uu,power,True);ind=dump(out/"independent-complete-core-and-rim.npz",held,fit.x)
    np.savez_compressed(out/"every-accepted-core-parameter.npz",parameters=np.array(obj.states))
    record=dict(scientific_seconds=time.monotonic()-start,selected_power=power,initial=initial,accepted=accepted,independent=ind,previews=previews,
                nfev=fit.nfev,njev=fit.njev,status=fit.status,message=fit.message,trace=obj.trace,derivative=derivative,
                scope="A fully defined new core graph, actual offset position and rounded upper rim, with all six true physical jets. Piecewise C1 at the core corner; no C2 smoothing or common-g/refinement/continuous-reach claim.")
    (out/"actual-trace.json").write_text(json.dumps(record,ensure_ascii=False,indent=2,allow_nan=False)+"\n")
    record["files"]=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.iterdir()) if p.is_file()]
    print("ACTUAL_COMPLETE_CORE_RESULT",json.dumps(record,allow_nan=False),flush=True)
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--config",required=True);ap.add_argument("--out",required=True);a=ap.parse_args()
    main(json.loads(Path(a.config).read_text()),a.out)
