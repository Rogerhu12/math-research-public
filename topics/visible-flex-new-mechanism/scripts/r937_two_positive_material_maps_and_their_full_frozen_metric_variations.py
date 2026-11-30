"""Hard-collar-preserving two-dimensional material coordinates on the original R937 world."""
from fractions import Fraction
import numpy as np
from scipy.interpolate import BSpline, PchipInterpolator
from r937_two_real_hard_rim_chords_on_the_original_eight_angle_metric import LEFT,RIGHT,mesh
from r937_actual_fixed_target_and_whole_shell_principal_steps import target

LEFT=float(LEFT)
RIGHT=float(RIGHT)
SPAN=RIGHT-LEFT


class Basis:
    def __init__(self,panels,modes):
        self.k=3
        self.modes=modes
        self.freq=np.r_[0,np.repeat(np.arange(1,modes+1),2)]
        self.sine=np.r_[False,np.tile([False,True],modes)]
        knots=np.unique(np.r_[0.,1./2048,np.linspace(0.,1.,panels+1),1.-1./2048,1.])
        self.x=np.r_[[0.]*3,knots,[1.]*3]
        self.count=len(self.x)-4
        self.cols=BSpline(self.x,np.eye(self.count)[:,4:-4],self.k,extrapolate=False)
        self.shape=(self.count-8,len(self.freq))
        self.size=int(np.prod(self.shape))

    def columns(self,y,p,dy=0,dp=0):
        y,p=np.broadcast_arrays(y,p)
        a=p[:,None]*self.freq+dp*np.pi/2
        trig=np.where(self.sine,np.sin(a),np.cos(a))*self.freq**dp
        r=self.cols(np.clip(y,0.,1.),nu=dy)
        return (r[:,:,None]*trig[:,None,:]).reshape(len(y),self.size)

    def monotonic(self,radial,angle):
        # Cubic Bernstein derivative controls, and a partition of unity for the angle.
        # Treat every float coefficient/knot as its actual exact binary rational.
        q=Fraction.from_float
        pad=lambda c:np.pad(c.reshape(self.shape),((4,4),(0,0)))
        r=[[q(float(v)) for v in row] for row in pad(radial)]
        a=[[q(float(v)) for v in row] for row in pad(angle)]
        radial_floor=Fraction(1);angle_floor=Fraction(1)
        for i in range(len(r)-1):
            w=q(float(self.x[i+4]))-q(float(self.x[i+1]))
            if w<=0:raise ValueError('repeated derivative-control knot')
            d=[3*(v-u)/w for u,v in zip(r[i],r[i+1],strict=True)]
            radial_floor=min(radial_floor,1+d[0]-sum(abs(v) for v in d[1:]))
        for row in a:
            angle_floor=min(angle_floor,1-sum(int(k)*abs(v) for k,v in zip(self.freq,row,strict=True)))
        return radial_floor,angle_floor


def original_slope(t):
    from r937_actual_fixed_target_and_whole_shell_principal_steps import read,PORTS,END,WIDTH,TRIM,START,SPAN as RAW_SPAN,TOP,variable,cutoff,meridian
    angles=np.arange(8)*2*np.pi/8
    Y,_=read(list(PORTS),np.zeros(3),np.zeros(3),t[:,None],angles[None,:])
    u,v,uu,uv=Y[:,:,1],Y[:,:,2],Y[:,:,3],Y[:,:,4]
    dot=lambda a,b:(a*b).sum(axis=-1)
    first=np.stack((2*dot(u,uu),dot(uu,v)+dot(u,uv),2*dot(v,uv)),axis=-1).mean(axis=1)
    choose=t>=END-3*WIDTH*TRIM
    if np.any(choose):
        g=variable(t[choose],(1,0,0));rho,z,w=meridian(g)
        H=TOP+cutoff((w-WIDTH)/WIDTH)*(z-TOP);blend=cutoff((w-2*WIDTH)/WIDTH)
        rt,ht=rho.at(1,0,0),H.at(1,0,0)
        flat=np.column_stack((rt*rt+ht*ht,np.zeros_like(rt),rho.value**2))
        dflat=np.column_stack((2*(rt*rho.at(2,0,0)+ht*H.at(2,0,0)),np.zeros_like(rt),2*rho.value*rt))
        raw=np.stack((dot(u,u),dot(u,v),dot(v,v)),axis=-1).mean(axis=1)[choose]
        first[choose]=dflat+blend.value[:,None]*(first[choose]-dflat)+blend.at(1,0,0)[:,None]*(raw-flat)
    first[t<=START+RAW_SPAN*WIDTH]=0
    ret=np.empty((len(t),2,2));ret[:,0,0]=first[:,0];ret[:,1,0]=ret[:,0,1]=first[:,1];ret[:,1,1]=first[:,2]
    return ret


class Frozen:
    def __init__(self):
        cuts=np.unique(np.clip(np.asarray(list(map(float,mesh()))),LEFT,RIGHT))
        self.nodes=np.unique(np.concatenate([np.linspace(a,b,19) for a,b in zip(cuts[:-1],cuts[1:],strict=True)]))
        # Closely adjacent binary cuts stay in the original exact replay. Thin surrogate
        # intervals can round to the same conformal abscissa, so coalesce proposals only.
        self.nodes=np.r_[self.nodes[0],self.nodes[1:-1][(np.diff(self.nodes)[:-1]>1e-12)&(self.nodes[-1]-self.nodes[1:-1]>1e-12)],self.nodes[-1]]
        c,m,d=target(self.nodes,np.zeros(3))
        self.curves=[PchipInterpolator(self.nodes,v,extrapolate=False) for v in (np.log(m),np.log(d),c)]
        # The primitive here selects a starting chart. All accepted readings use the original target.
        x,w=np.polynomial.legendre.leggauss(8)
        u=self.nodes[:-1,None];v=self.nodes[1:,None]
        points=(u+v+(v-u)*x[None,:])/2
        _,m,d=target(points.ravel(),np.zeros(3))
        ds=(v-u).ravel()/2*((m/d).reshape(points.shape)@w)
        self.mean_area_density=float(np.sum((v-u).ravel()/2*((m*d).reshape(points.shape)@w))/SPAN)
        z=np.r_[0.,np.cumsum(ds)]
        if np.any(ds<=0) or not np.isfinite(z).all():raise ValueError('conformal coordinate is singular')
        self.from_harmonic=PchipInterpolator(z/z[-1],self.nodes,extrapolate=False)

    def matrix(self,t,actual=False,true_slope=False):
        if np.any(t<LEFT-1e-13) or np.any(t>RIGHT+1e-13):raise ArithmeticError('material chart left its annulus')
        t=np.clip(t,LEFT,RIGHT)
        u,v,c=[f(t) for f in self.curves];m=np.exp(u);d=np.exp(v)
        if actual:
            labels,idx=np.unique(t,return_inverse=True)
            blocks=[target(labels[i:i+192],np.zeros(3)) for i in range(0,len(labels),192)]
            c,m,d=(z[idx] for z in np.concatenate(blocks,axis=1))
        G=np.empty((len(t),2,2));G[:,1,1]=d*d;G[:,0,1]=G[:,1,0]=c*d*d
        G[:,0,0]=m*m+c*c*d*d
        up,vp,cp=[f(t,1) for f in self.curves]
        dG=np.empty_like(G);dG[:,1,1]=2*d*d*vp;dG[:,0,1]=dG[:,1,0]=(cp+2*c*vp)*d*d
        dG[:,0,0]=2*m*m*up+2*c*cp*d*d+2*(c*d)**2*vp
        if actual and true_slope:
            dG=np.concatenate([original_slope(labels[i:i+128]) for i in range(0,len(labels),128)])[idx]
        return G,dG


class Chart:
    def __init__(self,basis,q):
        self.b=basis;self.q=np.asarray(q,float).reshape(2,basis.size)
        if not np.isfinite(self.q).all():raise ArithmeticError('nonfinite chart')
        self.floors=basis.monotonic(*self.q)
        if min(self.floors)<=0:raise ArithmeticError('a triangular positive-coordinate certificate failed')

    def field(self,t,p,variation=False):
        y=(t-LEFT)/SPAN;b=self.b;u,v=self.q
        U=b.columns(y,p);Uy=b.columns(y,p,1);Up=b.columns(y,p,0,1)
        z=y+U@u;zy=1+Uy@u;zp=Up@u
        V=b.columns(z,p);Vz=b.columns(z,p,1);Vp=b.columns(z,p,0,1)
        vz=Vz@v;vp=Vp@v
        xy=np.column_stack((t+SPAN*(U@u),p+V@v))
        A=np.empty((len(t),2,2));A[:,0,0]=zy;A[:,0,1]=SPAN*zp
        A[:,1,0]=vz*zy/SPAN;A[:,1,1]=1+vp+vz*zp
        if not variation:return xy,A
        n=b.size
        dx=np.zeros((len(t),2*n));dx[:,:n]=SPAN*U
        dA=np.zeros((len(t),2,2,2*n))
        vzz=b.columns(z,p,2)@v;vzp=b.columns(z,p,1,1)@v
        dA[:,0,0,:n]=Uy;dA[:,0,1,:n]=SPAN*Up
        dA[:,1,0,:n]=(zy[:,None]*vzz[:,None]*U+vz[:,None]*Uy)/SPAN
        dA[:,1,0,n:]=zy[:,None]*Vz/SPAN
        dA[:,1,1,:n]=(vzp+vzz*zp)[:,None]*U+vz[:,None]*Up
        dA[:,1,1,n:]=Vp+zp[:,None]*Vz
        return xy,A,dx,dA

    def inverse(self,where,angle):
        # Both scalar inverses are strictly increasing on their own fibres.
        z=(where-LEFT)/SPAN
        radius=float(np.max(np.sum(np.abs(self.q[1].reshape(self.b.shape)),axis=1)))+1.e-12
        lo=angle-radius;hi=angle+radius
        for _ in range(47):
            mid=(lo+hi)/2;f=mid+self.b.columns(z,mid)@self.q[1]
            lo=np.where(f<angle,mid,lo);hi=np.where(f>=angle,mid,hi)
        p=(lo+hi)/2;lo=np.zeros_like(z);hi=np.ones_like(z)
        for _ in range(48):
            mid=(lo+hi)/2;f=mid+self.b.columns(mid,p)@self.q[0]
            lo=np.where(f<z,mid,lo);hi=np.where(f>=z,mid,hi)
        return LEFT+SPAN*(lo+hi)/2,p


def pullback(chart,material,t,p,derivative=False,actual=False):
    data=chart.field(t,p,derivative);xy,A=data[:2]
    G,dG=material.matrix(xy[:,0],actual,derivative);P=A.swapaxes(1,2)@G@A
    if not derivative:return P
    dx,dA=data[2:]
    first=np.einsum('nauk,nab,nbv->nuvk',dA,G,A,optimize=True)
    C=A.swapaxes(1,2)@dG@A
    J=first+first.swapaxes(1,2)+C[:,:,:,None]*dx[:,None,None,:]
    return P,J


def pack(h,P,J=None):
    L=np.linalg.inv(np.linalg.cholesky(h));T=L@P@L.swapaxes(1,2)
    lam=np.linalg.eigvalsh(T);lo,hi=(1/lam[:,1],1/lam[:,0])
    eta=np.maximum(abs(lo-1),abs(hi-1))
    v=np.stack((T[:,0,0]-1,np.sqrt(2)*T[:,0,1],T[:,1,1]-1),axis=1)
    if np.any(lam<=0) or not np.isfinite(v).all():raise ArithmeticError('degenerate physical or pulled-back Gram')
    if J is None:return eta,v
    B=np.einsum('nia,nabk,njb->nijk',L,J,L,optimize=True)
    return eta,v,np.stack((B[:,0,0],np.sqrt(2)*B[:,0,1],B[:,1,1]),axis=1)

class Space:
    def __init__(self,base,basis,q=None):
        self.cap=base
        self.w=base.w
        self.b=basis
        self.q=np.zeros((basis.size,3)) if q is None else q.reshape(basis.size,3)

    def columns(self,t,p,kind):
        y=(t-LEFT)/SPAN
        dy,dp=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))[kind]
        out=self.b.columns(y,p,dy,dp)/SPAN**dy
        out[(y<=0)|(y>=1)]=0
        return out

    def field(self,t,p):
        t,p=np.broadcast_arrays(t,p);shape=t.shape;t=t.ravel();p=p.ravel()
        y=self.cap.field(t,p)
        if np.any(self.q):
            y=y+np.stack([self.columns(t,p,i)@self.q for i in range(6)],axis=1)
        return y.reshape(*shape,6,3)


class ExactSpace:
    def __init__(self,base,S):
        self.base=base;self.S=S
        self.knots=list(map(Fraction.from_float,S.b.x))
        self.q=[[Fraction.from_float(float(v)) for v in row] for row in S.q]
        self.left=Fraction.from_float(LEFT);self.span=Fraction.from_float(SPAN)

    def directed(self,t,p):
        from r894_certified_mass_energy_on_registered_tangent_boxes import interval,wave
        ans=[list(row) for row in self.base.directed(t,p)]
        if not np.any(self.S.q):return ans
        y=(t-self.left)/self.span
        if not 0<y<1:return ans
        knots=self.knots
        v=[(Fraction(a<=y<b),Fraction(0),Fraction(0)) for a,b in zip(knots[:-1],knots[1:],strict=True)]
        for k in (1,2,3):
            out=[]
            for i in range(len(v)-1):
                L=knots[i+k]-knots[i];R=knots[i+k+1]-knots[i+1]
                a=(y-knots[i])/L if L else 0;b=(knots[i+k+1]-y)/R if R else 0
                da=1/L if L else 0;db=-1/R if R else 0
                u,w=v[i],v[i+1]
                out.append((a*u[0]+b*w[0],a*u[1]+b*w[1]+da*u[0]+db*w[0],
                            a*u[2]+b*w[2]+2*(da*u[1]+db*w[1])))
            v=out
        angular=[(interval(1),interval(0),interval(0))]
        for n in range(1,self.S.b.modes+1):
            c,s=wave(p,p,n);angular.extend(((c,-n*s,-n*n*c),(s,n*c,-n*n*s)))
        for j,(r,ry,ryy) in enumerate(v[4:-4]):
            for k,(a,ap,app) in enumerate(angular):
                co=self.q[j*len(angular)+k]
                for l,z in enumerate((a*r,a*(ry/self.span),ap*r,a*(ryy/self.span**2),ap*(ry/self.span),app*r)):
                    for d,w in enumerate(co):
                        if w:ans[l][d]+=z*w
        return ans

def certified_pullback(chart,t,p):
    from r894_certified_mass_energy_on_registered_tangent_boxes import interval,hull,wave
    from r937_two_real_hard_rim_chords_on_the_original_eight_angle_metric import FROZEN,T
    from r937_directed_two_open_collars_and_frozen_target import tensor_data
    q=Fraction.from_float;b=chart.b;k=list(map(q,b.x));zero=interval(0)
    def span_value(knots,coeff,d,domain):
        pieces=[]
        for j in range(d,len(coeff)):
            left=max(domain.lo,knots[j]);right=min(domain.hi,knots[j+1])
            if left>right or knots[j]>=knots[j+1]:continue
            v=coeff[j-d:j+1].copy();x=hull(left,right)
            for r in range(1,d+1):
                for u in range(d,r-1,-1):
                    i=j-d+u;w=knots[i+d+1-r]-knots[i]
                    a=(x-knots[i])/w
                    v[u]=(1-a)*v[u-1]+a*v[u]
            pieces.append(v[-1])
        if domain.lo<0 or domain.hi>1:pieces.append(zero)
        if not pieces:raise ArithmeticError('empty real B-spline interval')
        return hull(min(v.lo for v in pieces),max(v.hi for v in pieces))
    def channels(co,domain):
        az=[(interval(1),zero)]
        for n in range(1,b.modes+1):
            c,s=wave(p,p,n);az.extend(((c,-n*s),(s,n*c)))
        rows=np.pad(co.reshape(b.shape),((4,4),(0,0)))
        val=[sum((q(float(v))*z[0] for v,z in zip(row,az,strict=True) if v),zero) for row in rows]
        der=[sum((q(float(v))*z[1] for v,z in zip(row,az,strict=True) if v),zero) for row in rows]
        dc=[(u-v)*(Fraction(3)/(k[i+4]-k[i+1])) for i,(v,u) in enumerate(zip(val[:-1],val[1:],strict=True))]
        return span_value(k,val,3,domain),span_value(k[1:-1],dc,2,domain),span_value(k,der,3,domain)
    y=interval((t-q(LEFT))/q(SPAN));u,uy,up=channels(chart.q[0],y)
    _,vz,vp=channels(chart.q[1],y+u)
    point=interval(t)+q(SPAN)*u
    A=((1+uy,q(SPAN)*up),(vz*(1+uy)/q(SPAN),1+vp+vz*up))
    edges=sorted({point.lo,point.hi}|{v for v in mesh() if point.lo<v<point.hi})
    parts=list(zip(edges[:-1],edges[1:],strict=True)) if len(edges)>1 else [(point.lo,point.hi)]
    e=[tensor_data(FROZEN,'bridge' if (lo+hi)/2<T else 'return',lo,hi)[0] for lo,hi in parts]
    G=[hull(min(x[i].lo for x in e),max(x[i].hi for x in e)) for i in range(3)]
    return A,G


def actual_strain_witness(S,field,C,M,t,p):
    from scipy.linalg import eigh
    from r894_certified_mass_energy_on_registered_tangent_boxes import interval
    point=Fraction.from_float(float(t));turn=Fraction.from_float(float(p/(2*np.pi)))%1
    t=np.asarray([float(point)]);p=np.asarray([float(turn)*2*np.pi])
    P=pullback(C,M,t,p,actual=True)[0];T=S.field(t,p)[0,1:3]
    ev,ax=eigh(T@T.T,P);at=int(np.argmax(abs(ev-1)));d=[Fraction.from_float(float(x)) for x in ax[:,at]]
    X=field.directed(point,turn);A,g=certified_pullback(C,point,turn)
    v,w=[row[0]*d[0]+row[1]*d[1] for row in A]
    nominal=g[0]*v.sq()+2*g[1]*v*w+g[2]*w.sq()
    if nominal.lo<=0:raise ArithmeticError('directional target unresolved')
    z=sum(((x*d[0]+y*d[1]).sq() for x,y in zip(X[1],X[2],strict=True)),interval(0))/nominal-1
    return dict(material_raw_t_turn=list(map(str,(point,turn))),direction_t_angle=list(map(str,d)),
                signed_relative_error=[str(z.lo),str(z.hi)],absolute_lower=str(max(Fraction(0),z.lo,-z.hi)))
