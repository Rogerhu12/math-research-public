"""One C2 wide cap from Cartesian radial Cauchy data; whole-ball Bernstein read.

Only the three position traces are interpolated. The other three material
second derivatives are obtained by differentiating those same coefficients.
"""
from math import comb
import numpy as np
from scipy.interpolate import PchipInterpolator
import r938_solve_the_sparse_full_Cartesian_metric_and_polar_shape_of_the_actual_wide_sphere as gn

A=gn.A
T=gn.TMAX
R=.72
CUT=A+.042
NORM=gn.NORM
JETS=gn.JETS

def real_coeff(x,axis):
    return np.fft.rfft(x,axis=axis)/x.shape[axis]
def freq_weight(n,b):
    x=(1j*np.arange(n//2+1))**b
    return x
def angular(c,n,b=0):
    """Real grid values; half-amplitude at the defining even Nyquist."""
    modes=c.shape[-2];nh=2*(modes-1)
    c=c*freq_weight(nh,b).reshape((1,)*(c.ndim-2)+(modes,1))
    y=np.zeros(c.shape[:-2]+(n//2+1,c.shape[-1]),complex)
    if n>=nh:
        y[...,:modes,:]=c
        if n>nh:y[...,modes-1,:]*=.5
        return np.fft.irfft(n*y,n=n,axis=-2)
    # Fold both complex partners at a coarser grid, including exact aliases.
    for k in range(modes):
        a=c[...,k,:]*(.5 if k==modes-1 else 1.)
        j=k%n
        if not k:y[...,0,:]+=a.real
        elif j==0:y[...,0,:]+=2*a.real
        elif 2*j==n:y[...,j,:]+=2*a.real
        elif 2*j<n:y[...,j,:]+=a
        else:y[...,n-j,:]+=a.conj()
    return np.fft.irfft(n*y,n=n,axis=-2)
def bval(degree,x):
    return np.stack([comb(degree,k)*x**k*(1-x)**(degree-k) for k in range(degree+1)],axis=-1)
def restrict(b,l,r):
    """de Casteljau restriction for leading control axis."""
    if l==0 and r==1:return b
    def split(c,x):
        p=[c[0]];q=[c[-1]]
        while len(c)>1:
            c=(1-x)*c[:-1]+x*c[1:];p.append(c[0]);q.append(c[-1])
        return np.stack(p),np.stack(q[::-1])
    q=b if l==0 else split(b,l)[1]
    return q if r==1 else split(q,(r-l)/(1-l))[0]
def elevate(c,m):
    n=len(c)-1
    if m<n:raise ValueError('invalid elevation')
    for k in range(n,m):
        j=np.arange(1,k+1,dtype=float)/(k+1);j=j.reshape((-1,)+(1,)*(c.ndim-1))
        c=np.concatenate((c[:1],j*c[:-1]+(1-j)*c[1:],c[-1:]))
    return c
def product(a,b):
    n=len(a)-1;m=len(b)-1
    return np.array([sum(comb(n,i)*comb(m,k-i)*a[i]*b[k-i] for i in range(max(0,k-m),min(k,n)+1))/comb(n+m,k)
                     for k in range(n+m+1)])
def polarc(a,b,k,j):
    """Bernstein coefficients of x^(k+2j) (1-x^2)^3(1+3x^2+6x^4)."""
    if b<=T-R:return np.zeros(1)
    if a<T-R-1e-12:raise ValueError('split at polar support')
    x=np.clip((T-np.array([a,b]))/R,0.,1.)
    xx=product(x,x);gate=elevate(np.ones(1),4)+3*elevate(xx,4)+6*product(xx,xx)
    f=np.ones(1)
    for _ in range(k+2*j):f=product(f,x)
    for _ in range(3):f=product(product(f,1-x),1+x)
    return product(f,gate)
def polart(t,k,j):
    x=(T-t)/R;mask=(x>=0)&(x<1.);p=k+2*j
    def d(a):
        out=np.zeros_like(t)
        for dz,w in ((0,1.),(6,-10.),(8,15.),(10,-6.)):
            h=p+dz
            if h>=a:out+=w*(1. if a==0 else h if a==1 else h*(h-1))*x**(h-a)
        return out*mask*(-1./R)**a
    return np.stack([d(i) for i in range(3)])
def frm(x,v,a,h):
    return (x,x+h*v/5,x+2*h*v/5+h*h*a/20)
def frow(tr,x,side=1):
    return np.stack(frm(tr[0],side*tr[1],tr[2],x))

class Canonical:
    def __init__(self,d,pre,slope,pk):
        tt=np.r_[d['t'],T]
        if tt[0]!=A or min(np.diff(tt))<=0:raise ValueError('wrong physical radial stations')
        self.t=tt;self.slope=np.asarray(slope,float);self.pk=np.asarray(pk,float);self.pole=d['pole']
        n=len(d['u']);u=2*np.pi*np.arange(n)/n
        if np.max(abs(u-d['u']))>2e-12 or n%2:raise ValueError('need the true periodic angle')
        self.n=n; e=np.stack((self.slope[0]*np.cos(u),self.slope[1]*np.sin(u),np.zeros(n)),axis=-1)
        acc=np.zeros_like(e);acc[:,2]=self.pk[0]*e[:,0]**2+self.pk[1]*e[:,1]**2
        end=np.stack([np.broadcast_to(self.pole,e.shape),-e,acc])
        tr=np.concatenate((d['j'][[0,1,3]],end[:,None]),axis=1)
        h=np.diff(tt)[:,None,None]
        left=frm(*tr[:,:-1],h);right=frm(tr[0,1:],-tr[1,1:],tr[2,1:],h)
        self.coef=real_coeff(np.stack(left+right[::-1],axis=1),2)
        self.p=PchipInterpolator(tt,np.r_[d['p'],0.],extrapolate=False)
        # A separate, single high-resolution Fourier definition of the seam
        # fixes all three radial traces. Its six jets derive from those traces.
        npre=len(pre['u']);self.npre=npre
        hi=pre['j'][[0,1,3],68]
        small=real_coeff(d['j'][[0,1,3],0],1)
        self.tail=real_coeff(hi-angular(small,npre),1)
        self.tail_b=np.concatenate((frow(self.tail,CUT-A),np.zeros((3,)+self.tail.shape[1:],complex)))
        poleerr=d['j'][0,-1]-self.pole-(T-tt[-2])*e
        self.pole_diagnostic=float(NORM(poleerr).max())
    def free_data(self,ts,n):
        u=2*np.pi*np.arange(n)/n;ts=np.asarray(ts)
        ind=np.searchsorted(self.t,ts,side='right')-1;ind=np.clip(ind,0,len(self.t)-2)
        h=self.t[ind+1]-self.t[ind];x=(ts-self.t[ind])/h
        ht=CUT-A;ty=np.clip((ts-A)/ht,0.,1.);tailmask=(ts<CUT)
        jets=[]
        for a,b in JETS:
            bb=np.diff(self.coef,n=a,axis=1) if a else self.coef
            mult=(1 if a==0 else 5 if a==1 else 20)/h**a
            cs=np.einsum('ij,ijkh->ikh',bval(5-a,x),bb[ind])*mult[:,None,None]
            q=angular(cs,n,b)
            tb=np.diff(self.tail_b,n=a,axis=0) if a else self.tail_b
            amt=np.einsum('tj,jkc->tkc',bval(5-a,ty[tailmask]),tb)*(1 if a==0 else 5 if a==1 else 20)/ht**a
            q[tailmask]+=angular(amt,n,b)
            jets.append(q)
        p=self.p(ts)
        if np.min(p)<=0:raise ValueError('regular cap rings required; pole is handled separately')
        return dict(t=ts,u=u,p=p,j=np.stack(jets),pole=self.pole.copy(),clock=np.ones_like(ts),radius=p*p)

class Basis(gn.Basis):
    def __init__(self,t,u,mmax,matrices):
        self.t=np.asarray(t);self.u=np.asarray(u);self.mmax=mmax
        k0=gn.levels(mmax)[0]
        self.knots=np.sort(np.r_[k0,[.309,.323,.343,.365,.389,.42,.45,.49,.57,.675,.83,1.28,1.46,1.53,1.64]])
        self.use=np.arange(3,len(self.knots)-7);self.modes=gn.levels(mmax)[2]
        self.rb=gn.radials(t,self.knots,self.use)
        self.pol=[[polart(t,k,j) for k,j in gn.polar_modes(ax)] for ax in range(3)]
        self.count=[len(self.use)*len(m)+len(gn.polar_modes(ax)) for ax,m in enumerate(self.modes)]
        self.edges=np.r_[0,np.cumsum(self.count)];self.n=int(self.edges[-1]);self.M=None
        if not matrices:return
        sp=gn.sp;self.M=[]
        for a,b in JETS:
            row=[]
            for ax,m in enumerate(self.modes):
                bulk=sp.kron(sp.csr_matrix(self.rb[a]),sp.csr_matrix(gn.trig(m,u,ax,b).T),format='csr')
                p=np.stack([f[a][:,None]*gn.trig(np.array([k]),u,ax,b) for f,(k,j) in zip(self.pol[ax],gn.polar_modes(ax),strict=True)],axis=-1)
                nr=bulk.shape[0]
                row.append(sp.hstack((sp.csr_matrix((nr,self.edges[ax])),bulk,sp.csr_matrix(p.reshape(nr,-1)),
                                      sp.csr_matrix((nr,self.n-self.edges[ax+1]))),format='csr'))
            self.M.append(row)
    def pole_with_base(self,c,base):
        ss=base.slope.copy();h=base.pk*ss**2;z=base.pole[2]
        for ax,m in enumerate(self.modes):
            start=self.edges[ax]+len(self.use)*len(m)
            v=dict(zip(gn.polar_modes(ax),c[start:self.edges[ax+1]],strict=True))
            if ax<2:ss[ax]+=v[1,0]/R
            else:
                z+=v[0,0];h+=2*np.array([v[0,1]+v[2,0],v[0,1]-v[2,0]])/R**2
        if ss.min()<.4:raise ValueError('reversed or very small polar Cartesian tangent')
        return np.array([0.,0.,z]),h/ss**2,ss

def put_mode(coeff,ax,k,value):
    g=(1. if k==0 else -.5j if ax==1 else .5)
    coeff[:,k,ax]+=g*value

class Ball:
    """Bernstein convex-hull + angular chord interpolation on the entire free cap."""
    def __init__(self,base,basis):
        self.base=base;self.basis=basis;self.pieces=[]
        knots=np.unique(np.r_[base.t,basis.knots,CUT,T-R]);knots=knots[(knots>=A)&(knots<=T)]
        bs=gn.BSpline(basis.knots,np.eye(len(basis.knots)-4),3,extrapolate=False)
        for a,b in zip(knots[:-1],knots[1:]):
            h=b-a
            if h<=0:continue
            i=int(np.clip(np.searchsorted(base.t,(a+b)/2)-1,0,len(base.t)-2));le=base.t[i];he=base.t[i+1]-le
            bc=restrict(base.coef[i],np.clip((a-le)/he,0,1),np.clip((b-le)/he,0,1))
            pco={v:polarc(a,b,*v) for ax in range(3) for v in gn.polar_modes(ax)}
            deg=max(5,max(len(p)-1 for p in pco.values()));pco={k:elevate(v,deg) for k,v in pco.items()}
            a0=elevate(bc,deg)
            if a<CUT:
                new=np.zeros((deg+1,base.npre//2+1,3),complex);new[:,:a0.shape[1]]=a0
                if base.npre!=base.n:new[:,a0.shape[1]-1]*=.5
                new+=elevate(restrict(base.tail_b,(a-A)/(CUT-A),min(1.,(b-A)/(CUT-A))),deg)
                a0=new
            if a<gn.E:
                l=bs(a)[basis.use];rr=bs(min(gn.E,b))[basis.use]
                dl=bs(a,1)[basis.use];dr=bs(min(gn.E,b),1)[basis.use]
                bc=elevate(np.stack((l,l+h*dl/3,rr-h*dr/3,rr)),deg)
            else:bc=np.zeros((deg+1,len(basis.use)))
            self.pieces.append((a,b,a0,bc,pco))
    def read(self,c,ng=384,all_rows=False,gradient=False):
        upper=-np.inf;lowercontrol=-np.inf;worst=None;by=[];jac=[]
        for a,b,a0,bc,pco in self.pieces:
            co=a0.copy()
            for ax,m in enumerate(self.basis.modes):
                ar=c[self.basis.edges[ax]:self.basis.edges[ax+1]]
                d=len(self.basis.use)*len(m);bulk=bc@ar[:d].reshape(len(self.basis.use),len(m))
                for j,k in enumerate(m):put_mode(co,ax,k,bulk[:,j])
                for v,(k,j) in zip(ar[d:],gn.polar_modes(ax),strict=True):put_mode(co,ax,k,pco[k,j]*v)
            # Bilinear interpolation of full physical X uses the convex hull
            # of radial controls. The whole angular chord error of each such
            # vector is bounded in Euclidean norm by sup|Xuu| du²/8.
            n=2*(co.shape[1]-1);w=2*np.arange(co.shape[1],dtype=float)**2;w[-1]*=.5
            second=np.sqrt(np.sum(abs(co)**2,axis=2))@w
            z=angular(co,ng);sz=NORM(z);nmax=sz.argmax(axis=1)
            obs=sz[np.arange(len(co)),nmax];hi=obs+(2*np.pi/ng)**2*second/8
            j=int(hi.argmax());val=float(hi[j]);lowercontrol=max(lowercontrol,float(obs.max()))
            if val>upper:
                upper=val;worst=[float(a),float(b),j,int(nmax[j]),float(obs[j]),float(second[j])]
            if gradient and val>1.47:
                ang=2*np.pi*nmax[j]/ng;unit=z[j,nmax[j]]/max(obs[j],1e-12)
                cm=co[j];den=np.sqrt(np.sum(abs(cm)**2,axis=1));factor=(2*np.pi/ng)**2/8
                def weight(ax,k):
                    g=1. if k==0 else -.5j if ax==1 else .5
                    trig=np.sin(k*ang) if ax==1 else np.cos(k*ang)
                    return unit[ax]*trig+factor*w[k]*np.real(cm[k,ax].conjugate()*g)/max(den[k],1e-18)
                row=np.zeros(self.basis.n)
                for ax,m in enumerate(self.basis.modes):
                    start=self.basis.edges[ax];d=len(self.basis.use)*len(m)
                    row[start:start+d]=(bc[j,:,None]*np.array([weight(ax,k) for k in m])).ravel()
                    row[start+d:self.basis.edges[ax+1]]=[pco[k,l][j]*weight(ax,k) for k,l in gn.polar_modes(ax)]
                jac.append((val,row))
            if all_rows:by.append([float(a),float(b),float(obs.max()),val])
        result=dict(free_radius_upper_formula=upper,control_node_max=lowercontrol,worst=worst,angular_count=ng,
            radial_pieces=len(self.pieces),piece_bounds=by,
            directed_rounding_verified=False,continuous_unresolved_true_trace_tail=True)
        return (result,jac) if gradient else result
def optimum(g):
    """Sharp mirror-compatible finite common metric with a free radial and angular scale."""
    E,F,G=np.moveaxis(g,-1,0);det=E*G-F*F
    if det.min()<=0:raise ValueError('nonpositive geometry in common metric')
    axial=.5*np.log(E/G);lo=axial.min(axis=1);hi=axial.max(axis=1)
    def at(z):
        a=E*np.exp(-z[:,None]);b=G*np.exp(z[:,None]);gap=np.hypot(a-b,2*F)
        l=.5*(a+b+gap);km=np.argmax(l,axis=1);kn=np.argmax(l/det,axis=1)
        derivative=np.divide(b-a,gap,out=np.zeros_like(gap),where=gap>1e-14*np.maximum(a,b))
        row=np.arange(len(z));d=derivative[row,km]+derivative[row,kn]
        return l[row,km],det[row,kn]/l[row,kn],d,km,kn
    for _ in range(48):
        mid=(lo+hi)/2;d=at(mid)[2];lo=np.where(d<0,mid,lo);hi=np.where(d>=0,mid,hi)
    z=(lo+hi)/2;v,w,_,i,j=at(z)
    scale=(v+w)/2
    return dict(a=scale*np.exp(z),b=scale*np.exp(-z),error=(v-w)/(v+w),aspect=z,
                max_direction_index=i,min_direction_index=j,bracket_width=hi-lo)
