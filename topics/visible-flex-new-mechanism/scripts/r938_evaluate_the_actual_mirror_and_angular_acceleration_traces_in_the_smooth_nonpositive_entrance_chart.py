"""Nine Cartesian mirror traces from the two implicit arclengths and the continuous signed radius law."""
from math import factorial
import numpy as np
from scipy.interpolate import BSpline
from numpy.polynomial.legendre import leggauss
import r938_replace_both_excluded_wide_mirror_meridians_by_cartesian_curves_with_one_true_common_arclength as curve


def mul(a,b):
    return np.stack((a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]))


def sigmoid(j):
    t=np.clip(j[0],0.,1.);on=(j[0]>0)&(j[0]<1)
    fun=t**3*(10.-15*t+6*t*t);first=30*t*t*(1-t)**2
    second=60*t*(1-t)*(1-2*t)
    return np.stack((fun,on*first*j[1],on*(second*j[1]**2+first*j[2])))


def det(v,w):
    # With N=(T_z,-T_r) the positive signed turn is v_z*w_r-v_r*w_z.
    return v[:,1]*w[:,0]-v[:,0]*w[:,1]


def col(v,i):
    v=np.asarray(v);o=np.zeros((*v.shape[:-1],3))
    o[...,i]=v[...,0];o[...,2]=v[...,1]
    return o


class RadiusAndAxes:
    def __init__(self,controls,L,E,knots,W,Q,gate,negative_width,sign_scale,panels=192,order=12):
        self.L=float(L);self.E=np.asarray(E);self.c=np.asarray(controls)
        self.chart=curve.Arclength(panels,order)
        self.lengths=[float(sum(self.chart.panel_lengths(c))) for c in self.c]
        self.W=BSpline(knots,W,3);self.Q=BSpline(knots,Q,3)
        self.gate=np.asarray(gate);self.neg=negative_width;self.sc=sign_scale
        self.steps=np.unique(np.r_[np.linspace(0.,1.,panels+1),knots,gate])
        if min(self.steps)<0. or max(self.steps)>1.:raise ValueError('The bridge gate must use its physical unit interval')
        self.g,self.w=leggauss(order);self.g=(1+self.g)/2;self.w/=2
        self.max_inverse=0.;self.smallest_speed=np.inf
        ed=self.steps;h=self.L*np.diff(ed)
        t=ed[:-1,None]+np.diff(ed)[:,None]*self.g
        acc=self.kinematics(t.ravel())[-1][0].reshape(t.shape)
        self.v=np.r_[self.E[1],self.E[1]+np.cumsum(h*(acc@self.w))]
        self.p=np.r_[self.E[0],self.E[0]+np.cumsum(h*self.v[:-1]+h*h*(acc@(self.w*(1-self.g))))]
    def planar(self,i,x):
        C=self.c[i];Li=self.lengths[i];scale=Li/self.L
        row=self.chart.evaluate(C,Li,x);t=row['original_parameter']
        self.max_inverse=max(self.max_inverse,row['max_arc_residual']);self.smallest_speed=min(self.smallest_speed,row['min_speed'])
        n=len(C)-1
        def jet(k):
            return curve.bernstein(t,n-k)@(factorial(n)/factorial(n-k)*np.diff(C,n=k,axis=0))
        v,a,b,c=(jet(k) for k in (1,2,3,4))
        speed=curve.lengths(v);D=np.sum(v*a,axis=1);Dp=np.sum(a*a+v*b,axis=1)
        h=det(v,a);hp=det(v,b);hpp=det(a,b)+det(v,c)
        f=h/speed**3
        fs=hp/speed**4-3*h*D/speed**6
        fss=hpp/speed**5-(7*hp*D+3*h*Dp)/speed**7+18*h*D*D/speed**9
        fj=np.stack((f,scale*fs,scale*scale*fss))
        T=row['tangent'];N=row['normal']
        tj=np.stack((T,scale*f[:,None]*N,scale*scale*(fs[:,None]*N-f[:,None]**2*T)))
        nj=np.stack((N,-scale*f[:,None]*T,-scale*scale*(fs[:,None]*T+f[:,None]**2*N)))
        pj=np.stack((row['position'],scale*T,scale**2*f[:,None]*N))
        return col(pj,i),col(tj,i),col(nj,i),fj
    def kinematics(self,x):
        x=np.asarray(x);states=[self.planar(i,x) for i in range(2)]
        F=mul(states[0][3],states[1][3]);s=self.sc;den=np.hypot(F[0],s)
        sig=np.stack((F[0]/den,s*s*F[1]/den**3,s*s*(F[2]/den**3-3*F[0]*F[1]**2/den**5)))
        left,right=self.gate
        gamma=sigmoid(np.stack(((x-left)/(right-left),np.ones_like(x)/(self.L*(right-left)),np.zeros_like(x))))
        for state in states:gamma=mul(gamma,sigmoid(-state[3]/self.neg))
        W,Q=[np.stack([sp(x,nu=i)/self.L**i for i in range(3)]) for sp in (self.W,self.Q)]
        z=mul(W,sig)-mul(Q,gamma)
        return states,z,mul(F,z)
    def at(self,x):
        x=np.asarray(x);j=np.clip(np.searchsorted(self.steps,x,side='right')-1,0,len(self.steps)-2)
        a=self.steps[j];hh=x-a;d=hh*self.L
        q=a[:,None]+hh[:,None]*self.g
        ai=self.kinematics(q.ravel())[-1][0].reshape(q.shape)
        P=self.p[j]+d*self.v[j]+d*d*(ai@(self.w*(1-self.g)))
        V=self.v[j]+d*(ai@self.w)
        states,z,ac=self.kinematics(x);pj=np.stack((P,V,ac[0]));vj=np.stack((V,ac[0],ac[1]))
        traces=np.zeros((3,3,len(x),2,3));e=np.zeros(3)
        for i,(pos,t,n,f) in enumerate(states):
            e[:]=0;e[1-i]=1 if i==0 else -1
            traces[:,0,:,i]=pos;traces[:,1,:,i]=pj[...,None]*e
            aa=-mul(pj,vj);bb=-mul(mul(pj,z),states[1-i][3])
            traces[:,2,:,i]=mul(aa[...,None],t)+mul(bb[...,None],n)
        return traces,pj


def localized_kernel(t,w,dw,d2w,j):
    """Six derivatives of t**j / j! times the compact even factor (1-(t/w)^4)^3."""
    t=np.asarray(t)[None,:];w=w[:,None];dw=dw[:,None];d2w=d2w[:,None]
    h=t/w;inside=abs(h)<1.;v=np.where(inside,h,0.);v4=v**4
    c=(1-v4)**3;cu=-12*v**3*(1-v4)**2;cuu=-36*v*v*(1-v4)**2+96*v**6*(1-v4)
    hs=-v*dw/w;hss=v*(2*(dw/w)**2-d2w/w);hu=1/w;hsu=-dw/w**2
    a=t**j/factorial(j);b=t**(j-1)/factorial(j-1) if j else 0.
    d=t**(j-2)/factorial(j-2) if j>=2 else 0.
    return np.stack([np.where(inside,q,0.) for q in (a*c,a*cu*hs,b*c+a*cu*hu,
        a*(cuu*hs**2+cu*hss),b*cu*hs+a*(cuu*hs*hu+cu*hsu),d*c+2*b*cu*hu+a*cuu*hu**2)])


def angular_extension(x,u,L,residual,opening):
    """Apply the mirror corrections in the moving angular neighborhoods on the first quadrant.

    residual[i,j,s,axis,xyz] contains the i-th *physical* s derivative of the
    desired j-th u derivative minus the chosen hard-rim primary at that axis.
    At both ends the residual of angular order j must vanish to radial order
    2-j. Project any finite discrepancy into an explicit corner correction first.
    """
    x=np.asarray(x);u=np.asarray(u);out=np.zeros((6,len(x),len(u),3))
    interior=(x>0)&(x<1);t=x[interior]
    w=opening*t*(1-t);dw=opening*(1-2*t)/L;d2w=np.full_like(t,-2*opening/L**2)
    if not 0<opening<np.pi:raise ValueError('Disjoint mirror angular neighborhoods required')
    where=np.flatnonzero(interior)
    for a in (0,1):
        v=u-a*np.pi/2
        for j in range(3):
            k=localized_kernel(v,w,dw,d2w,j)
            e=[residual[h,j,interior,a][:,None,:] for h in range(3)]
            for m,value in enumerate((k[0,...,None]*e[0],
                k[1,...,None]*e[0]+k[0,...,None]*e[1],k[2,...,None]*e[0],
                k[3,...,None]*e[0]+2*k[1,...,None]*e[1]+k[0,...,None]*e[2],
                k[4,...,None]*e[0]+k[2,...,None]*e[1],k[5,...,None]*e[0])):
                out[m,where]+=value
    return out
