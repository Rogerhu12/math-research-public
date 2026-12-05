"""Fit physical supports on fixed-height intervals by certified positive horizontal control sections and clip their polar gauges."""
import numpy as np
from scipy.interpolate import BSpline
from flint import arb,ctx
import r939_enforce_both_finite_physical_curvature_pencils_and_release_two_independently_positive_thin_collar_material_shears_on_the_registered_outer_family as finite

physical=finite.old.physical
J=physical.J
w=physical.w

def endpoints(body):
    return .112,body.H-body.S*body.h*(1-np.cos(body.q/body.h+.030))

def choose_basis(angle_order):
    knots=np.r_[np.zeros(6),[.008,.026,.065,.125,.21,.32,.445,.565,.68,.78,.86,.925,.968,.991],np.ones(6)]
    return BSpline(knots,np.eye(len(knots)-6),5),2*np.arange(angle_order+1)

def coefficients(raw,m):
    V=np.fft.rfft(raw,axis=-1)/raw.shape[-1];D=V[...,m].copy();D[...,1:]*=2.
    return D

def sample(body,previous,m,radial,angular):
    lo,hi=endpoints(body);u=2*np.pi*np.arange(angular)/angular
    x=np.unique(np.r_[0.,(np.arange(radial)+.311)/radial,1.,.002,.007,.015,.978,.991,.996])
    X,U=np.meshgrid(x,u,indexing='ij');H=previous.section((lo+(hi-lo)*X).ravel(),U.ravel()).reshape(6,len(x),len(u))
    ends=[coefficients(Q.section(np.full(len(u),z),u)[:3],m) for Q,z in ((body.wide,lo),(body.sp,hi))]
    return x,coefficients(H[[0,1]],m),ends

def net_fit(B,m,L,input_data,strength):
    x,A,ends=input_data;free=np.arange(3,len(B.c)-3);fixed=np.r_[np.arange(3),np.arange(len(B.c)-3,len(B.c))]
    matrix=np.stack([B(s,nu=d)/L**d for s in (0.,1.) for d in range(3)])
    C=np.zeros((len(B.c),len(m)),dtype=complex);C[fixed]=np.linalg.solve(matrix[:,fixed],np.concatenate(ends))
    # Curvature-scale regularization acts on the physical support rather than
    # on its angular second derivative. All modes use the identical height basis.
    samples=(np.arange(81)+.5)/81
    M=np.vstack([B(x),.034*B(x,nu=1)/L,strength*B(samples,nu=2)/L**2])
    target=np.concatenate((A[0],.034*A[1],np.zeros((len(samples),len(m)))))
    C[free]=np.linalg.lstsq(M[:,free],target-M[:,fixed]@C[fixed],rcond=2.e-12)[0]
    return C

class Positive:
    def __init__(self,m,n=512):
        ctx.prec=88;self.m=m;self.gap=arb.pi()/n
        self.cs=[[((arb.pi()*j/n)*int(k)).cos() for k in m] for j in range(n)]
        self.ss=[[((arb.pi()*j/n)*int(k)).sin() for k in m] for j in range(n)]
    def lower(self,coef):
        A=[arb(float(v.real))*int(1-k*k) for v,k in zip(coef,self.m)]
        V=[-arb(float(v.imag))*int(1-k*k) for v,k in zip(coef,self.m)]
        d2=sum((abs(a)+abs(b))*int(k*k) for a,b,k in zip(A,V,self.m))
        low=min(sum(a*c+b*s for a,b,c,s in zip(A,V,C,S)).lower() for C,S in zip(self.cs,self.ss))
        return (low-d2*self.gap**2/8).lower()
    def certify(self,C,floor=.075):
        out=C.copy();stats=[]
        for i,row in enumerate(out):
            if row[0].real<=floor:raise ValueError('The mean support is insufficient')
            low=self.lower(row);scale=1.
            if not (low>floor):
                scale=.985*(row[0].real-floor)/(row[0].real-float(low));row[1:]*=scale
                low=self.lower(row)
                if not (low>floor):raise ArithmeticError('The repaired finite Fourier radius lacks a directed positive lower bound')
            stats.append([i,scale,float(low)])
        return out,stats

def slope_gate(x):
    q=np.clip(x,0.,1.);return q**3*(10-15*q+6*q*q),30*q*q*(1-q)**2,60*q*(1-q)*(1-2*q)

def period(B,m,C,z,t,lo,hi):
    y=(z-lo)/(hi-lo);A=[B(y,nu=k)@C/(hi-lo)**k for k in range(3)]
    phase=np.exp(1j*t[:,None]*m)
    def v(a,b):return np.sum((a*b*phase).real,axis=1)
    return np.stack((v(A[0],1),v(A[1],1),v(A[2],1),v(A[0],1j*m),v(A[1],1j*m),v(A[0],1-m*m)))

def combine(raw,donor,v,p,k):
    D=donor-raw;Y=raw+v*D
    Y[1]+=p*D[0];Y[2]+=2*p*D[1]+k*D[0];Y[4]+=p*D[3]
    return Y

def gauge_max(a,b,width):
    u=(b-a)/(b+a);d=u.a[0];s=np.clip(d/width,-1.,1.)
    F=.5+15/16*(s-2*s**3/3+s**5/5)
    G=np.where(d>=width,d,np.where(d<=-width,0.,d*F+width*(5/32)*(1-s*s)**3))
    D=15/(16*width)*(1-s*s)**2
    return a+(a+b)*physical.unary(u,G,F,D)

class Section:
    def __init__(self,body,B,m,C,opt,time):
        self.body=body;self.B=B;self.m=m;self.C=C;self.o=opt;self.time=time;self.lo,self.hi=endpoints(body)
    def section(self,z,t):
        lo,hi=self.lo,self.hi;v=np.empty((6,len(z)));left=z<=lo;right=z>=hi;mid=~(left|right)
        if left.any():v[:,left]=self.body.wide.section(z[left],t[left])
        if right.any():v[:,right]=self.body.sp.section(z[right],t[right])
        if mid.any():
            Z,A=z[mid],t[mid];F=period(self.B,self.m,self.C,Z,A,lo,hi)
            for donor,width,frac,sign in [(self.body.wide,self.o['lower_collar'],Z-lo,-1),(self.body.sp,self.o['upper_collar'],hi-Z,1)]:
                sel=frac<width
                if sel.any():
                    P,Q,R=slope_gate(frac[sel]/width)
                    F[:,sel]=combine(F[:,sel],donor.section(Z[sel],A[sel]),1-P,sign*Q/width,-R/width**2)
            v[:,mid]=F
        return v
    def log_radius(self,Z,beta):
        u=beta.copy();a=beta-np.pi/2;b=beta+np.pi/2;ids=np.arange(len(Z));A=np.empty((6,len(Z)))
        for iteration in range(78):
            if not len(ids):break
            h=self.section(Z[ids],u[ids]);p,g,rho=h[0],h[3],h[5]
            if min(p.min(),rho.min())<=0:raise ArithmeticError('The true support source reversed inside its donor overlap')
            d=u[ids]-beta[ids]+np.arctan2(g,p);ok=(abs(d)<6.e-11)|((b[ids]-a[ids]<2.e-12)&(abs(d)<8.e-10))
            A[:,ids[ok]]=h[:,ok];ii=ids[~ok];gap=d[~ok];H,gr,rad=p[~ok],g[~ok],rho[~ok]
            a[ii]=np.where(gap<0,u[ii],a[ii]);b[ii]=np.where(gap>=0,u[ii],b[ii]);k=u[ii]-gap*(H*H+gr*gr)/(H*rad)
            u[ii]=np.where((iteration<16)&(k>a[ii]+.12*(b[ii]-a[ii]))&(k<b[ii]-.12*(b[ii]-a[ii])),k,(a[ii]+b[ii])/2);ids=ii
        if len(ids):raise ArithmeticError(f'Bearing residual {max(abs(gap))} on bracket {max(b[ids]-a[ids])}, Z {Z[ids[0]]}, bearing {beta[ids[0]]}')
        h,p,k,g,b,rho=A;rr=h*h+g*g;v=b/h-p*g/h**2;y=-rr/h**2;c=h/rho
        return (.5*np.log(rr),p/h,g/h,k/h-(p/h)**2-c*v*v,-c*v*y,rr/h**2-c*y*y)
    def radius(self,z,beta):
        vals=self.log_radius(z.a[0],beta.a[0]);q=(-w.pull(*vals,z,beta)).exp()
        active=float(1-slope_gate(self.time/self.o['unlock_time'])[0]);diagnostic={}
        if active>0:
            sphere=J(np.full_like(z.a[0],active))/physical.root(self.o['ball']**2-z*z)
            slab=active*physical.root((beta.sin()/self.o['width'])*(beta.sin()/self.o['width'])+(beta.cos()/self.o['major'])*(beta.cos()/self.o['major']))
            raw=q.a[0].copy();q=gauge_max(gauge_max(q,sphere,self.o['eta']),slab,self.o['eta'])
            diagnostic=dict(changed=int(np.sum(abs(q.a[0]-raw)>2e-12)),maximum_gauge_increase=float(np.max(q.a[0]-raw)))
        return J(np.ones_like(q.a[0]))/q,diagnostic
    def evaluate(self,z,beta):
        R,diag=self.radius(z,beta)
        return np.stack(((R*beta.cos()).a,(R*beta.sin()).a,z.a),axis=-1),diag
    def field(self,x,u):
        dims=x.shape;z,beta=self.body.chart(x.ravel(),u.ravel())
        W,d=self.evaluate(z,beta)
        d['chart_min']=float(np.min(z.a[1]*beta.a[2]-z.a[2]*beta.a[1]))
        return W.reshape((6,)+dims+(3,)),d
