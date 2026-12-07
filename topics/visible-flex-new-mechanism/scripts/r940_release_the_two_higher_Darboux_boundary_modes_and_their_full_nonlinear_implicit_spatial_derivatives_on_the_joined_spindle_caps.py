"""Two higher physical Dirichlet modes in addition to spindle aspect and cap height.

The four parameters are (aspect, relative height, cos(4*theta) boundary height,
cos(6*theta) boundary height), in world length units except for aspect. The
central vertical translation of the Darboux solve is removed. All four columns
are evaluated at the actual nonlinear parameter value. Native physical arrays
have six slots in the ordering X,Xs,Xv,Xss,Xsv,Xvv, followed in the station
list by the two regular Cartesian polar charts.
"""
import os
import numpy as np
from numpy.polynomial.legendre import leggauss,legvander,Legendre
from scipy.linalg import lstsq,solve
from scipy.special import eval_jacobi
try:
    import released_spindle_caps as mod
except ImportError:
    import r940_released_spindle_cap_physical_six_jets_and_its_two_parameter_jacobian as mod
mul=mod._product
unary=mod._unary
R=11.
disk=.80
def const(v):
    y=np.zeros(np.shape(v)+(6,));y[...,0]=v
    return y

def scalar(x):
    return const(np.asarray(x,dtype=float))

def reciprocal(x):
    t=1/x[...,0]
    return unary(x,t,-t*t,2*t**3)

def sine(x):
    a=x[...,0];return unary(x,np.sin(a),np.cos(a),-np.sin(a))

def cosine(x):
    a=x[...,0];return unary(x,np.cos(a),-np.sin(a),-np.cos(a))

def one(x):
    return const(np.ones(x.shape[:-1]))

def coords(x,z):
    return one(x)+ (mul(x,x)+mul(z,z))/(4*R*R)

def sphere_angles(x,z):
    den=coords(x,z)
    a=mul(z,reciprocal(R*den));t=a[...,0];s=np.sqrt(1-t*t)
    lat=unary(a,np.arcsin(t),1/s,t/s**3)
    at=mul(x,reciprocal(R*(2*one(x)-den)));t=at[...,0];b=1+t*t
    th=unary(at,np.arctan(t),1/b,-2*t/b**2)
    return lat,th

def reference_height(x,z,h):
    x=scalar(x);z=scalar(z);x[...,1]=1.;z[...,2]=1.
    la,th=sphere_angles(x,z)
    return h*R*(mul(cosine(la),cosine(th/h))-one(la))

def modes(order):
    return [(m,j) for m in range(0,order+1,2) for j in range((order-m)//2+1)]

def basis(x,z,indices):
    """Cartesian two-jets of even Zernike modes, with zero or prescribed trace."""
    x=np.array(x,copy=False)/disk;z=np.array(z,copy=False)/disk
    w=x+1j*z;t=x*x+z*z;u=2*t-1
    res=np.empty((len(x),6,len(indices)))
    for i,(m,j) in enumerate(indices):
        c=w**m
        c1=m*w**max(0,m-1)
        c2=m*(m-1)*w**max(0,m-2)
        H=np.stack([c.real,c1.real,-c1.imag,c2.real,-c2.imag,-c2.real],axis=1)
        if j>=0:
            p=eval_jacobi(j,1,m,u)
            dp=(j+m+2)*eval_jacobi(j-1,2,m+1,u) if j>0 else 0.
            ddp=(j+m+2)*(j+m+3)*eval_jacobi(j-2,3,m+2,u) if j>1 else 0.
            v=(1-t)*p;d=(1-t)*dp-p;dd=(1-t)*ddp-2*dp
            Q=np.stack([v,2*x*d,2*z*d,2*d+4*x*x*dd,4*x*z*dd,2*d+4*z*z*dd],axis=1)
            H=mul(H,Q)
        H[:,1:3]/=disk;H[:,3:]/=disk**2;res[:,:,i]=H
    return res

def chart(x,z):
    den=1+(x*x+z*z)/(4*R*R)
    return 1/den**2,-x/(2*R*R*den),-z/(2*R*R*den)

def cov(jet,lx,lz):
    return (jet[...,3]-lx*jet[...,1]+lz*jet[...,2],jet[...,4]-lz*jet[...,1]-lx*jet[...,2],
            jet[...,5]+lx*jet[...,1]-lz*jet[...,2])

def equation(f,X,Z,B=None):
    g,lx,lz=chart(X,Z);a,b,c=cov(f,lx,lz)
    residual=a*c-b*b-(g*g-g*(f[:,1]**2+f[:,2]**2))/R**2
    if B is None:return residual
    a1,b1,c1=cov(B.transpose(0,2,1),lx[:,None],lz[:,None])
    J=c[:,None]*a1+a[:,None]*c1-2*b[:,None]*b1
    J+=(2*g/R**2)[:,None]*(f[:,1,None]*B[:,1]+f[:,2,None]*B[:,2])
    return residual,J

def samples(nr,na,shift=.5):
    v,ww=leggauss(nr);r=disk*np.sqrt((v+1)/2)
    u=(np.arange(na)+shift)*np.pi/(2*na)
    return (r[:,None]*np.cos(u)).ravel(),(r[:,None]*np.sin(u)).ravel(),np.repeat(np.sqrt(ww),na)

def compose(F,X,Z):
    V=np.empty_like(F);V[:,0]=F[:,0]
    for a in [1,2]:
        V[:,a]=F[:,1]*X[:,a,None]+F[:,2]*Z[:,a,None]
    for a,b,j in [(1,1,3),(1,2,4),(2,2,5)]:
        V[:,j]=F[:,1]*X[:,j,None]+F[:,2]*Z[:,j,None]+F[:,3]*(X[:,a]*X[:,b])[:,None]+F[:,5]*(Z[:,a]*Z[:,b])[:,None]
        V[:,j]+=F[:,4]*(X[:,a]*Z[:,b]+X[:,b]*Z[:,a])[:,None]
    return V

def material_map(L,TH):
    ca=cosine(L);d=2*R*reciprocal(one(L)+mul(ca,cosine(TH)))
    X=mul(d,mul(ca,sine(TH)));Z=mul(d,sine(L))
    rr=mul(X,X)+mul(Z,Z)
    ii=rr[:,0]>.66**2
    sm=rr[ii];a=sm[:,0];r=unary(sm,np.sqrt(a),.5/np.sqrt(a),-.25/(a*np.sqrt(a)))
    v=np.clip((r[:,0]-.66)/.22,0.,1.)
    q=.66+.22*(v-2.5*v**4+3*v**5-v**6)
    d=1-(10*v**3-15*v**4+6*v**5);dd=-30*v*v*(1-v)**2/.22
    scale=one(rr);scale[ii]=mul(unary(r,q,d,dd),reciprocal(r))
    return mul(X,scale),mul(Z,scale)


def cross_second(H,Z,x,z,weights):
    """Sum of signed residual weights times the four-by-four spatial jet Hessian."""
    g,lx,lz=chart(x,z)
    a,b,c=cov(H.transpose(0,2,1),lx[:,None],lz[:,None])
    d,e,f=cov(Z.transpose(0,2,1),lx[:,None],lz[:,None])
    v=weights[:,None]
    return a.T@(v*f)+c.T@(v*d)-2*b.T@(v*e)+(2/R**2)*(
        H[:,1].T@(v*g[:,None]*Z[:,1])+H[:,2].T@(v*g[:,None]*Z[:,2]))

def true_spindle(x,z,h):
    xx=scalar(x);zz=scalar(z);xx[:,1]=1.;zz[:,2]=1.
    l,p=sphere_angles(xx,zz)
    cache=dict(all_station_count=len(x),spindle_station_ids=np.arange(len(x)),material_latitude_six=l,material_longitude_six=p,
               true_rho_cutoff_six=one(xx),physical_y_reflection_sign=np.ones(len(x)),spindle_R=R,reference_aspect=h,reference_height_shift=0.)
    obj=mod.ReleasedSpindleCaps(cache)
    return obj._field(h,np.arange(len(x)))

class DiskOperator:
    """The same material collocation operator for all parameter values and calls."""
    def __init__(self,order=32):
        self.order=int(order);self.indices=modes(self.order)
        self.x,self.z,self.w=samples(order+5,order+4)
        self.B=basis(self.x,self.z,self.indices)
        self.bc=basis(self.x,self.z,[(4,-1),(6,-1)])

    def solve(self,h,amplitudes,tolerance):
        x,z,w,B=self.x,self.z,self.w,self.B
        f0=reference_height(x,z,h)+self.bc@amplitudes
        coef=np.zeros(B.shape[-1])
        for i in range(15):
            f=f0+B@coef
            r,J=equation(f,x,z,B);norm=np.linalg.norm(w*r)
            if norm<4e-14:break
            A=J*w[:,None];sc=np.linalg.norm(A,axis=0)
            step=lstsq(A/sc,-w*r,lapack_driver="gelsy")[0]/sc
            for j in range(17):
                trial=f+B@(2.**-j*step)
                _,lx,lz=chart(x,z);p,q,t=cov(trial,lx,lz)
                if np.all(p<0) and np.all(p*t>q*q) and np.linalg.norm(w*equation(trial,x,z))<norm*(1-1e-12):
                    coef+=2.**-j*step
                    break
            else:break
        f=f0+B@coef;r,J=equation(f,x,z,B)
        # All terms in the derivative of J^T W^2 r are included even when
        # the finite Darboux residual at the least-squares solution is nonzero.
        fh=reference_height(x,z,h+1.e-22j).imag/1.e-22
        H=np.concatenate([fh[:,:,None],self.bc],axis=2)
        _,K=equation(f,x,z,H)
        w2=w*w
        left=J.T@(w2[:,None]*J)+cross_second(B,B,x,z,w2*r)
        right=J.T@(w2[:,None]*K)+cross_second(B,H,x,z,w2*r)
        ss=np.sqrt(np.diag(left))
        if np.any(~np.isfinite(ss)) or np.any(ss<=0):
            raise ValueError("The cap Dirichlet normal matrix is outside the retained branch")
        dcoef=-solve(left/ss[:,None]/ss[None,:],right/ss[:,None],assume_a="sym")/ss[:,None]
        xx,zz,_=samples(2*self.order+7,2*self.order+3,.23)
        theta=np.linspace(0,np.pi/2,503)
        xx=np.r_[xx,0.,disk*np.cos(theta)];zz=np.r_[zz,0.,disk*np.sin(theta)]
        FF=reference_height(xx,zz,h)+basis(xx,zz,[(4,-1),(6,-1)])@amplitudes+basis(xx,zz,self.indices)@coef
        err=float(np.max(abs(equation(FF,xx,zz))))
        g,lx,lz=chart(xx,zz);p,q,t=cov(FF,lx,lz)
        max_hess=float(np.max((p+t+np.sqrt((p-t)**2+4*q*q))/2))
        slope=float(np.max((FF[:,1]**2+FF[:,2]**2)/g))
        if err>tolerance or max_hess>=0 or slope>=1:
            raise ValueError(f"Cap boundary solve beyond the verified numerical accuracy or ellipticity: {err}, {max_hess}, {slope}")
        report=dict(independent_Darboux_error=err,maximum_height_Hessian_eigenvalue=max_hess,
                    maximum_gradient_norm_squared=slope,collocation_gradient=float(np.linalg.norm(J.T@(w2*r))))
        return coef,dcoef,report

def coframe(x,z,f):
    g,lx,lz=chart(x,z)
    fx,fz=f[:,1],f[:,2];xx,xz,zz=f[:,3],f[:,4],f[:,5]
    A=np.sqrt(g-fx*fx);B=-fx*fz/A;C=np.sqrt(g-fz*fz-B*B)
    Ax=(g*lx-fx*xx)/A;Az=(g*lz-fx*xz)/A
    Bx=-(xx*fz+fx*xz+B*Ax)/A;Bz=-(xz*fz+fx*zz+B*Az)/A
    Cx=(g*lx-fz*xz-B*Bx)/C;Cz=(g*lz-fz*zz-B*Bz)/C
    gx=(Bx-Az)/C;gz=(Cx+B*gx)/A
    return np.stack([A,B,C,Ax,Az,Bx,Bz,Cx,Cz,gx,gz],axis=1)

def ray_rule(n):
    xx=np.r_[-1,Legendre.basis(n-1).deriv().roots(),1.]
    V=legvander(xx,n-1)
    M=np.stack([Legendre.basis(i).integ()(xx)-Legendre.basis(i).integ()(-1) for i in range(n)],axis=1)/2
    return (xx+1)/2,np.linalg.solve(V.T,M.T).T

def integrate_rays(X,Z,nodes,P,g,f):
    n=len(nodes)
    A,B,C,Ax,Az,Bx,Bz,Cx,Cz,gx,gz=g.reshape(len(X),n,11).transpose(2,0,1)
    ga=(gx*X[:,None]+gz*Z[:,None])@P.T
    e=np.stack([np.cos(ga),np.sin(ga)],axis=-1)
    v=np.stack([-np.sin(ga),np.cos(ga)],axis=-1)
    radial=(A*X[:,None]+B*Z[:,None])[:,:,None]*e+(C*Z[:,None])[:,:,None]*v
    U=np.einsum("n,bnj->bj",P[-1],radial)
    e=e[:,-1];v=v[:,-1]
    sc=lambda t:t[:,-1,None]
    Ua=sc(A)*e;Ub=sc(B)*e+sc(C)*v
    Uaa=sc(Ax)*e+sc(A*gx)*v
    Uab=sc(Az)*e+sc(A*gz)*v
    Ubb=sc(Bz-C*gz)*e+sc(Cz+B*gz)*v
    U=np.stack([U,Ua,Ub,Uaa,Uab,Ubb],axis=1)
    return np.stack([U[:,:,0],f.reshape(len(X),n,6)[:,-1],U[:,:,1]],axis=-1)

def develop_complete(x,z,h,amplitude,coef,dcoef,operator,n):
    nodes,P=ray_rule(n);results=[[] for j in range(4)]
    boundary=[(4,-1),(6,-1)]
    for first in range(0,len(x),48):
        X=x[first:first+48];Z=z[first:first+48]
        xx=(X[:,None]*nodes).ravel();zz=(Z[:,None]*nodes).ravel()
        B=basis(xx,zz,operator.indices);BC=basis(xx,zz,boundary)
        f0=reference_height(xx,zz,h);fh=reference_height(xx,zz,h+1.e-22j).imag/1.e-22
        f=f0+BC@amplitude+B@coef
        df=np.concatenate([fh[:,:,None],BC],axis=2)+np.einsum("nij,jp->nip",B,dcoef)
        results[0].append(integrate_rays(X,Z,nodes,P,coframe(xx,zz,f),f))
        for j in range(3):
            # The coframe and ray function are analytic in the six height fields;
            # a purely imaginary tangent propagates their exact first variation.
            fc=f+1.e-22j*df[:,:,j]
            results[1+j].append(integrate_rays(X,Z,nodes,P,coframe(xx,zz,fc),fc).imag/1.e-22)
    vals=[np.concatenate(a) for a in results]
    xx=np.array([0.]);B=basis(xx,xx,operator.indices)[0,0];BC=basis(xx,xx,boundary)[0,0]
    vals[0][:,0,1]-=B@coef+BC@amplitude
    for j in range(3):vals[1+j][:,0,1]-=B@dcoef[:,j]+(BC[j-1] if j>=1 else 0)
    return vals

class ReleasedDarbouxSpindleCaps:
    def __init__(self,cache,order=32,ray_nodes=17,dirichlet_tolerance=1e-8):
        src=np.load(cache) if isinstance(cache,(str,bytes,os.PathLike)) else cache
        self.spindle=mod.ReleasedSpindleCaps(src)
        for k in ["stations","active","lookup","R","h0","reference_height","maximum_regular_aspect"]:
            setattr(self,k,getattr(self.spindle,k))
        self.disk=DiskOperator(order)
        self.ray_nodes=int(ray_nodes);self.tol=float(dirichlet_tolerance)
        self.X,self.Z=material_map(self.spindle.latitude,self.spindle.longitude)
        xy=np.stack([self.X[:,0],self.Z[:,0]],axis=1)
        _,idx,iv=np.unique(np.round(abs(xy),14),return_index=True,return_inverse=True,axis=0)
        self.xy=abs(xy[idx]);self.inverse=iv
        S=np.where(xy>=0,1.,-1.)
        self.sg=np.stack([S[:,0],np.ones(len(S)),S[:,1]],axis=1)
        self.sj=np.stack([np.ones(len(S)),S[:,0],S[:,1],np.ones(len(S)),S[:,0]*S[:,1],np.ones(len(S))],axis=1)
        self._key=None;self._full=None;self.last_report=None
    def _active_fields(self,h,a4,a6):
        key=(float(h),float(a4),float(a6))
        if key==self._key:return self._full
        amp=np.array([a4,a6]);co,dco,report=self.disk.solve(h,amp,self.tol)
        x,z=self.xy.T;vals=develop_complete(x,z,h,amp,co,dco,self.disk,self.ray_nodes)
        old,dh=true_spindle(x,z,h)
        vals[0]-=old;vals[1]-=dh
        if not np.any(amp):
            # Both analytically identical developments have the same fixed gauge.
            vals[0][:]=0.;vals[1][:]=0.
        corrections=[]
        for v in vals:
            f=v[self.inverse]*self.sg[:,None,:]*self.sj[:,:,None]
            f=compose(f,self.X,self.Z)
            for axis in range(3):f[:,:,axis]=mul(self.spindle.cutoff,f[:,:,axis])
            f[:,:,1]*=self.spindle.sign[:,None]
            corrections.append(f)
        base,k,hcol=self.spindle.evaluate(h,0.,stations=self.active)
        D=base+corrections[0];Kh=k+corrections[1]
        self._full=(D,Kh,hcol,corrections[2],corrections[3])
        self.last_report=report;self._key=key
        return self._full
    def evaluate(self,aspect,height_delta=0.,a4=0.,a6=0.,stations=None):
        idx=np.arange(self.stations) if stations is None else np.asarray(stations,dtype=int).reshape(-1)
        if idx.size and (idx.min()<0 or idx.max()>=self.stations):raise IndexError("invalid sphere station")
        active=self.lookup[idx];ok=active>=0
        fields=[np.zeros((len(idx),6,3)) for i in range(5)]
        if ok.any():
            values=self._active_fields(float(aspect),float(a4),float(a6))
            for outfield,raw in zip(fields,values):outfield[ok]=raw[active[ok]]
            fields[0]+=float(height_delta)*fields[2]
        return tuple(fields)
    def jvp(self,parameters,direction,stations=None):
        values=self.evaluate(*parameters,stations=stations)
        return sum(float(d)*v for d,v in zip(direction,values[1:]))
