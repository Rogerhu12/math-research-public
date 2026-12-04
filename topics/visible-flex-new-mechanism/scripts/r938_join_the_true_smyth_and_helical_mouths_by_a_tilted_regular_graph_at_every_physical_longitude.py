"""An ordered logarithmic-radius/height graph with two complete registered physical rim jets."""
import numpy as np
from scipy.interpolate import CubicSpline, BPoly
from scipy.ndimage import gaussian_filter1d
from numpy.polynomial.legendre import leggauss
from r938_construct_the_four_quadrant_smoothed_space_helix_and_its_true_flat_material_strip import dot,mag
from r938_connect_the_actual_translated_smyth_rim_to_a_nonplanar_flat_helical_waist_and_measure_the_full_world import quintic

PER=2*np.pi
def sc(a,x):return a[...,None]*x
def per(u,x):
    a=np.unwrap(u)
    if np.min(np.diff(a))<=0 or a[-1]-a[0]>=PER:raise ValueError('An end is not a real polar graph')
    # Use periodic evaluation with a possibly nonzero floating seam azimuth.
    return CubicSpline(np.r_[a,a[0]+PER],np.concatenate([x,x[:1]]),axis=0,bc_type='periodic')

class EndFunction:
    def __init__(self,u,q,v,a):
        self.first=float(u[0])
        knots=np.r_[u,self.first+PER]
        full=np.stack([np.concatenate((w,w[:1])) for w in (q,v,a)],axis=1)
        self.poly=BPoly.from_derivatives(knots,full)
    def __call__(self,u,nu=0):
        return self.poly((u-self.first)%PER+self.first,nu=nu)

def tables(jets):
    X,T,U,A,TU,UU=jets
    R=mag(X[:,:2]);er=X[:,:2]/R[:,None]
    et=np.column_stack((-er[:,1],er[:,0]))
    vu=dot(U[:,:2],et)/R;vs=dot(T[:,:2],et)/R
    ru=dot(U[:,:2],er)/R;rs=dot(T[:,:2],er)/R
    phiss=dot(A[:,:2],et)/R-2*rs*vs
    q=np.stack((np.log(R),X[:,2]),axis=-1);qs=np.stack((rs,T[:,2]),axis=-1)
    qss=np.stack((dot(A[:,:2],er)/R+vs*vs-rs*rs,A[:,2]),axis=-1)
    qu=np.stack((ru,U[:,2]),axis=-1);qphi=qu/vu[:,None]
    u=np.unwrap(np.arctan2(X[:,1],X[:,0]))
    w=qs-sc(vs,qphi)
    phiuu=dot(UU[:,:2],et)/R-2*ru*vu
    phisu=dot(TU[:,:2],et)/R-rs*vu-ru*vs
    quu=np.stack((dot(UU[:,:2],er)/R+vu*vu-ru*ru,UU[:,2]),axis=-1)
    qsu=np.stack((dot(TU[:,:2],er)/R+vu*vs-ru*rs,TU[:,2]),axis=-1)
    qpp=(quu-sc(phiuu,qphi))/vu[:,None]**2
    wp=(qsu-sc(phisu,qphi))/vu[:,None]-sc(vs,qpp)
    sf=EndFunction(u,w,wp,per(u,w)(u,2));qf=EndFunction(u,q,qphi,qpp)
    acc=qss-2*sc(vs,wp)-sc(vs*vs,qpp)-sc(phiss,qphi)
    return dict(q=qf,w=sf,acc=per(u,acc),material_u=u,minimum_physical_angle_speed=float(vu.min()))

def ramp(x,width):
    y=np.clip(x/width,0,1);v=1-y
    return x*v**4*(1+4*y),v**4*(1+4*y)-20*x*y*v**3/width
def modeshape(x):
    a=x*(1-x)
    return 16*a*a,32*a*(1-2*x)
def bfun(x,width):
    w,wp,_=quintic(x);h,dh=ramp(x,width);g,dg=ramp(1-x,width);e,de=modeshape(x);s=np.cos(np.pi*x)
    vals=[1-w,w,h,-g,e,e*s]
    ders=[-wp,wp,dh,dg,de,de*s-e*np.pi*np.sin(np.pi*x)]
    return vals,ders

class ProjectionGate(ValueError):
    pass

class Graph:
    def __init__(self,one,two,n,lambda_shape,basewidth,rough):
        self.one=tables(one);self.two=tables(two);self.width=basewidth;self.nodes,self.weights=leggauss(14)
        phi=PER*np.arange(n)/n
        q0=self.one['q'](phi);q1=self.two['q'](phi);w0=self.one['w'](phi);w1=self.two['w'](phi)
        D=q1-q0;h0=np.arctan2(D[:,1],D[:,0])
        wrap=lambda a:(a+np.pi)%PER-np.pi
        offs=np.stack([wrap(np.arctan2(v[:,1],v[:,0])-h0) for v in (D,w0,w1)])
        psi=np.unwrap(h0+(np.max(offs,axis=0)+np.min(offs,axis=0))/2)
        psi=gaussian_filter1d(psi,rough*n/PER,mode='wrap',truncate=4.5)
        self.psi=per(phi,psi);a=np.column_stack((np.cos(psi),np.sin(psi)));b=np.column_stack((-a[:,1],a[:,0]))
        self.q0=self.one['q'];self.q1=self.two['q']
        d=dot(D,a);e=dot(D,b)
        projections=np.stack((d,dot(w0,a),dot(w1,a)))
        if projections.min()<=.00001:
            k,j=np.unravel_index(np.argmin(projections),projections.shape)
            raise ProjectionGate('No common projected velocity on the registered hard rings: column=%d phi=%.15g projections=%s D=%s w0=%s w1=%s' %
                (k,phi[j],projections[:,j].tolist(),D[j].tolist(),w0[j].tolist(),w1[j].tolist()))
        self.endpoint=[]
        fs=[];cs=[];kappa=[]
        for tab,w in [(self.one,w0),(self.two,w1)]:
            acc=tab['acc'](phi);wp=dot(w,a);wq=dot(w,b);vel=mag(w)
            kap=(w[:,0]*acc[:,1]-w[:,1]*acc[:,0])/vel**3
            f=np.arcsinh(wq/wp);df=d*kap*(vel/wp)**2
            fs.append(f);cs.append(df);kappa.append(kap)
            self.endpoint.append((per(phi,wp/d),per(phi,dot(acc,a)/d)))
        skew=sum(c*np.cos(2*i*phi) for i,c in enumerate(lambda_shape))
        coeff=np.stack([*fs,*cs,np.zeros(n),skew],axis=0)
        work=[]
        for lo,hi in [(0.,basewidth),(basewidth,1-basewidth),(1-basewidth,1.)]:
            x=(lo+hi)/2+(hi-lo)*self.nodes/2
            B,_=bfun(x,basewidth);B=np.array(B)
            root_base=B.T@coeff
            work.append((root_base,B[4],(hi-lo)*self.weights/2))
        def integ(h):
            return sum(ww@np.sinh(np.clip(f+v[:,None]*h[None,:],-40,40)) for f,v,ww in work)
        target=e/d;lo=np.full(n,-12.);hi=np.full(n,12.)
        if np.any(integ(lo)>=target) or np.any(integ(hi)<=target):raise ValueError('Insufficient monotone scalar receiver bracket')
        for i in range(50):
            mid=(lo+hi)/2;take=integ(mid)<target
            lo=np.where(take,mid,lo);hi=np.where(take,hi,mid)
        coeff[4]=(lo+hi)/2
        self.f=[per(phi,v) for v in coeff]
        self.diagnostics=dict(min_axis_projection=float(d.min()),max_axis_projection=float(d.max()),
                min_left_slope=float(dot(w0,a).min()),min_right_slope=float(dot(w1,a).min()),max_fit_h=float(np.max(abs(coeff[4]))),
                end_slope_peak=float(max(np.max(abs(c)) for c in cs)),geometric_plane_curvature_peak=float(max(np.max(abs(q)) for q in kappa)),
                scalar_moment_peak=float(np.max(abs(d*integ(coeff[4])-e))))
        self.chart_width=None

    def integrals(self,x,v):
        # Same graph potential and its first two physical-azimuth derivatives.
        # Split at both short edge supports before quadrature at every point.
        zz=[np.zeros_like(x) for _ in range(3)];fmax=0.
        for a,b in [(0.,self.width),(self.width,1-self.width),(1-self.width,1.)]:
            h=np.clip(x-a,0,b-a)/2
            if not np.any(h):continue
            for node,weight in zip(self.nodes,self.weights):
                t=a+h*(1+node);B,_=bfun(t,self.width)
                f,fp,fpp=[sum(bb*c[j] for bb,c in zip(B,v)) for j in range(3)]
                fmax=max(fmax,float(np.abs(f).max()))
                if fmax>35:raise ValueError('Motion would overflow a useful graph range')
                sh=np.sinh(f);ch=np.cosh(f);wt=h*weight
                zz[0]+=wt*sh;zz[1]+=wt*ch*fp;zz[2]+=wt*(sh*fp*fp+ch*fpp)
        return zz

    def xyz(self,x,phi):
        x,phi=np.broadcast_arrays(x,phi);q=self.psi(phi);a=np.stack((np.cos(q),np.sin(q)),axis=-1);b=np.stack((-a[...,1],a[...,0]),axis=-1)
        pq=self.psi(phi,1);pqq=self.psi(phi,2);ap=sc(pq,b);bp=-sc(pq,a)
        app=sc(pqq,b)-sc(pq**2,a);bpp=-sc(pqq,a)-sc(pq**2,b)
        q0=self.q0(phi);q0p=self.q0(phi,1);q0pp=self.q0(phi,2)
        D=self.q1(phi)-q0;Dp=self.q1(phi,1)-q0p;Dpp=self.q1(phi,2)-q0pp
        def proj(ax,ap,app):return (dot(D,ax),dot(Dp,ax)+dot(D,ap),dot(Dpp,ax)+2*dot(Dp,ap)+dot(D,app))
        d,dp,dpp=proj(a,ap,app);e,ep,epp=proj(b,bp,bpp)
        vals=[[p(phi,j) for j in range(3)] for p in self.f]
        I,Ip,Ipp=self.integrals(x,vals)
        # A correction with two zero endpoint derivatives closes the transverse
        # coordinate even between the origin grid labels of the fitted moment.
        I1,I1p,I1pp=self.integrals(np.ones_like(x),vals)
        E=e-d*I1;Ep=ep-dp*I1-d*I1p;Epp=epp-dpp*I1-2*dp*I1p-d*I1pp
        W,Wp,Wpp=quintic(x);B,Bx=bfun(x,self.width)
        f=sum(t*v[0] for t,v in zip(B,vals));fp=sum(t*v[1] for t,v in zip(B,vals));fx=sum(t*v[0] for t,v in zip(Bx,vals))
        sh=np.sinh(f);ch=np.cosh(f)
        V=d*I+W*E;Vx=d*sh+Wp*E;Vxx=d*ch*fx+Wpp*E
        Vp=dp*I+d*Ip+W*Ep;Vpp=dpp*I+2*dp*Ip+d*Ipp+W*Epp
        Vxp=dp*sh+d*ch*fp+Wp*Ep
        Y=q0+sc(x*d,a)+sc(V,b);Yx=sc(d,a)+sc(Vx,b);Yxx=sc(Vxx,b)
        Yp=q0p+sc(x*dp,a)+sc(x*d,ap)+sc(Vp,b)+sc(V,bp)
        Yxp=sc(dp,a)+sc(d,ap)+sc(Vxp,b)+sc(Vx,bp)
        Ypp=q0pp+sc(x*dpp,a)+2*sc(x*dp,ap)+sc(x*d,app)+sc(Vpp,b)+2*sc(Vp,bp)+sc(V,bpp)
        R=np.exp(Y[...,0]);er=np.stack([np.cos(phi),np.sin(phi),np.zeros_like(phi)],axis=-1)
        et=np.stack([-np.sin(phi),np.cos(phi),np.zeros_like(phi)],axis=-1);ez=np.zeros_like(et);ez[...,2]=1
        def cart(k,v,w):return sc(k,er)+sc(v,et)+sc(w,ez)
        X=cart(R,0*R,Y[...,1]);T=cart(R*Yx[...,0],0*R,Yx[...,1]);U=cart(R*Yp[...,0],R,Yp[...,1])
        TT=cart(R*(Yxx[...,0]+Yx[...,0]**2),0*R,Yxx[...,1])
        TU=cart(R*(Yxp[...,0]+Yx[...,0]*Yp[...,0]),R*Yx[...,0],Yxp[...,1])
        UU=cart(R*(Ypp[...,0]+Yp[...,0]**2-1),2*R*Yp[...,0],Ypp[...,1])
        return X,T,U,TT,TU,UU

    def choose_width(self,L):
        phi=PER*np.arange(4096)/4096
        a,ap,b,bp=[f(phi)*power for pair in self.endpoint for f,power in zip(pair,(L,L**2))]
        width=.15
        for it in range(35):
            c=(1-width*(2*(a+b)+width*(ap-bp)/4)/5)/(1-4*width/5)
            if min(np.min(a),np.min(b),np.min(a+width*ap/4),np.min(b-width*bp/4),np.min(c))>.001:break
            width*=.7
        else:raise ValueError('No positive finite radial clock in the actual boundary registration')
        self.chart_width=width
        self.diagnostics['finite_positive_chart_control_min']=float(min(a.min(),b.min(),c.min(),(a+width*ap/4).min(),(b-width*bp/4).min()))
        return width

    def transport(self,t,phi,L):
        from math import comb
        d=self.chart_width
        if d is None: d=self.choose_width(L)
        t=np.asarray(t);phi=np.asarray(phi)
        xx=np.clip(np.minimum(t,1-t)/d,0,1)
        def ber(n):return np.stack([comb(n,j)*xx**j*(1-xx)**(n-j) for j in range(n+1)],axis=-1)
        b4=ber(4);b5=ber(5);integ=np.flip(np.cumsum(np.flip(b5,axis=1),axis=1),axis=1)[:,1:]/5
        ans=[];il=t<d;ir=t>1-d
        for j in range(3):
            a,ap,b,bp=[fn(phi,j)*power for pair in self.endpoint for fn,power in zip(pair,(L,L**2))]
            v=1. if j==0 else 0.
            c=(v-d*(2*(a+b)+d*(ap-bp)/4)/5)/(1-4*d/5)
            SL=np.stack((a,a+d*ap/4,c,c,c));SR=np.stack((b,b-d*bp/4,c,c,c))
            x=(t[:,None]-d)*c+d*SL.sum(axis=0)/5
            xt=np.tile(c,(len(t),1))
            x[il]=d*integ[il]@SL;xt[il]=b4[il]@SL
            x[ir]=v-d*integ[ir]@SR;xt[ir]=b4[ir]@SR
            ans.append((x,xt))
        return ans

    def end_error(self,jets,side):
        X,T,U,A,TU,UU=jets;R=mag(X[:,:2]);er=X[:,:2]/R[:,None];et=np.column_stack((-er[:,1],er[:,0]))
        ps=dot(T[:,:2],et)/R;pu=dot(U[:,:2],et)/R;ds=dot(T[:,:2],er)/R;du=dot(U[:,:2],er)/R
        pss=dot(A[:,:2],et)/R-2*ds*ps;psu=dot(TU[:,:2],et)/R-ds*pu-du*ps;puu=dot(UU[:,:2],et)/R-2*du*pu
        phi=np.arctan2(X[:,1],X[:,0]);Y,Yx,Yp,Yxx,Yxp,Ypp=self.xyz(np.full_like(phi,float(side)),phi)
        f0,f1=self.endpoint[side];xs=f0(phi);xin=f0(phi,1)
        res=(Y,sc(xs,Yx)+sc(ps,Yp),sc(pu,Yp),
             sc(xs*xs,Yxx)+2*sc(xs*ps,Yxp)+sc(ps*ps,Ypp)+sc(f1(phi)+2*xin*ps,Yx)+sc(pss,Yp),
             sc(xs*pu,Yxp)+sc(ps*pu,Ypp)+sc(xin*pu,Yx)+sc(psu,Yp),sc(pu*pu,Ypp)+sc(puu,Yp))
        return [float(np.max(mag(a-b))) for a,b in zip(res,jets)]
