"""R859 periodic finite angular transport, all q directions and literal two-end repair."""
from functools import lru_cache
import numpy as np
from r859_material_two_jets_with_variations import Jet,lift,bernstein,positive_inverse,variable


def fit(values,block):
    """Real Fourier coefficients of both the original nodal data and their true variations."""
    base=np.asarray(values,float);d=np.asarray(block,float)
    if base.ndim!=1 or len(base)%2!=1 or d.ndim!=2 or d.shape[0]!=len(base):
        raise ValueError('need a complete odd equispaced circle and all direction rows')
    c=np.fft.rfft(base)/len(base);q=np.fft.rfft(d,axis=0)/len(base)
    return [(Jet(coefficients={(0,0,0):float(z.real),(0,0,1):dq.real}),
             Jet(coefficients={(0,0,0):float(z.imag),(0,0,1):dq.imag}))
            for z,dq in zip(c,q,strict=True)]


def wave(coeff,s,order=0):
    s=lift(s)
    out=coeff[0][0] if not order else Jet(0.)
    for k,(c,d) in enumerate(coeff[1:],1):
        sn,cs=(s*k).sincos()
        real,imag=((cs,sn),(-sn,cs),(-cs,-sn),(sn,-cs))[order%4]
        out=out+2*k**order*(c*real-d*imag)
    return out


def controls(channels,h):
    if len(channels)==4:
        v,w,z,u=channels
        return [v,v+h*w/3,z-h*u/3,z]
    v,w,b,z,u,c=channels
    return [v,v+h*w/5,v+2*h*w/5+h*h*b/20,z-2*h*u/5+h*h*c/20,z-h*u/5,z]


class TimeFourier:
    """A single periodic angle field; radial derivative traces at all knots are shared."""
    def __init__(self,t,table,derivatives):
        self.t=np.asarray(t,float)
        if len(t)<2 or self.t[0]!=0 or self.t[-1]!=1 or min(np.diff(self.t))<=0:
            raise ValueError('incomplete material interval')
        self.radial_order=len(table)-1
        if self.radial_order not in (1,2):raise ValueError('need true velocity or displacement traces')
        self.rows=[]
        for (a,b) in zip(table,derivatives,strict=True):
            self.rows.append([fit(row,block) for row,block in zip(a,b,strict=True)])

    @lru_cache(maxsize=490)
    def frozen_slice(self,v,order,side):
        return self._slice(Jet(v),order,side)

    def slice(self,v,order,side='right'):
        if not isinstance(v,Jet):return self.frozen_slice(float(v),order,side)
        return self._slice(v,order,side)

    def _slice(self,v,order,side):
        vv=float(np.asarray(lift(v).value).item())
        if not -4*np.finfo(float).eps<=vv<=1+4*np.finfo(float).eps:raise ValueError('angular flow outside physical interval')
        if vv<0 or vv>1:v=lift(v)+(np.clip(vv,0,1)-vv);vv=float(np.clip(vv,0,1))
        i=min(len(self.t)-2,max(0,int(np.searchsorted(self.t,vv,side=side)-1)))
        lo,hi=self.t[i:i+2];h=hi-lo;s=(lift(v)-lo)/h
        ans=[]
        for k in range(len(self.rows[0][i])):
            pair=[]
            for part in (0,1):
                cs=controls([jets[it][k][part] for it in (i,i+1) for jets in self.rows],h)
                for _ in range(order):cs=[(len(cs)-1)*(b-a)/h for a,b in zip(cs,cs[1:])]
                pair.append(bernstein(cs,s))
            ans.append(pair)
        return ans

    def read(self,v,s,radial=0,angular=0,side='right'):
        return wave(self.slice(v,radial,side),s,angular)


def geometric_speed(y,dy):
    """k,k_v,k_q,k_vq from one actual array of six ordered raw Cartesian jets."""
    yt,ys,ytt,yts=y[1:5];dyt,dys,dytt,dyts=dy[1:5]
    dot=lambda a,b:np.sum(a*b,axis=-1)
    cross=lambda a,b:np.einsum('...i,...ip->...p',a,b)
    den=dot(ys,ys);N=dot(yt,ys)
    if np.min(den)<=0:raise ValueError('raw angular tangent vanishes')
    denv=2*dot(ys,yts);Nv=dot(ytt,ys)+dot(yt,yts)
    dk_den=2*cross(ys,dys);dk_N=cross(ys,dyt)+cross(yt,dys)
    k=-N/den;kv=-(Nv+k*denv)/den
    dk=-(dk_N+k[...,None]*dk_den)/den[...,None]
    denvq=2*(cross(yts,dys)+cross(ys,dyts))
    Nvq=cross(ys,dytt)+cross(ytt,dys)+cross(yts,dyt)+cross(yt,dyts)
    dkv=-(Nvq+dk*denv[...,None]+k[...,None]*denvq+kv[...,None]*dk_den)/den[...,None]
    return k,kv,dk,dkv


def rk_step(field,v,h,P):
    def rhs(t,s):return wave(field.slice(t,0),s)
    a=rhs(v,P);b=rhs(v+h/2,P+h*a/2);c=rhs(v+h/2,P+h*b/2);d=rhs(v+h,P+h*c)
    return P+h*(a+2*b+2*c+d)/6


def build_flow(knots,angles,k,kv,dk,dkv,substeps=2):
    """Quintic map interpolating the same finite forward integration at every original label."""
    v=np.asarray(knots);x=np.asarray(angles);M=len(x);B=dk.shape[-1]
    if np.max(abs(x-2*np.pi*np.arange(M)/M))>4e-15 or substeps<1:
        raise ValueError('invalid material Fourier angles or RK partition')
    endpoint_error=max(float(np.max(abs(z[[0,-1]]))) for z in (k,kv,dk,dkv) if z.size)
    # Exact physical hard curves have k=k_v=0 for every q. Pin the coordinate
    # map only here and publish the independently observed pre-pin discrepancies.
    k,kv,dk,dkv=(np.array(z,copy=True) for z in (k,kv,dk,dkv))
    for z in (k,kv,dk,dkv):z[[0,-1]]=0.
    f=TimeFourier(v,(k,kv),(dk,dkv))
    phi=Jet(x[:,None]);P=phi
    values=[[],[],[]];dirs=[[],[],[]]
    for i,t in enumerate(v):
        # The global degree-one lift is separated from the periodic displacement.
        c0=f.slice(float(t),0)
        vel=wave(c0,P)
        acc=wave(f.slice(float(t),1),P)+wave(c0,P,1)*vel
        for j,item in enumerate((P-phi,vel,acc)):
            values[j].append(np.broadcast_to(item.value,(M,1))[:,0].copy())
            dirs[j].append(np.broadcast_to(item.at(0,0,1),(M,B)).copy())
        if i+1==len(v):continue
        h=(v[i+1]-v[i])/substeps
        for a in range(substeps):P=rk_step(f,float(t+a*h),float(h),P)
    return TimeFourier(v,tuple(map(np.asarray,values)),tuple(map(np.asarray,dirs))),endpoint_error


def outer_angle(s,order=0):
    """Enneper boundary azimuth, with the continuous lift and actual derivative."""
    a=.75**2/3;s=lift(s);sn,cs=(4*s).sincos()
    re=1-a*cs;im=a*sn
    if order==1:return (1+2*a*cs-3*a*a)/(re*re+im*im)
    if order!=0:raise ValueError('outer azimuth order')
    y=im/re;v=y.value;D=1+v*v
    coeff=[1/D]
    for i in range(1,5):coeff.append(-(2*v*coeff[-1]+(coeff[-2] if i>=2 else 0))/D)
    arg=y.series(np.arctan(v),*[z/(i+1) for i,z in enumerate(coeff)])
    return s+arg


def lift_map(flow,t,x,rt=0,sx=0,side='right'):
    disp=flow.read(t,x,rt,sx,side)
    if rt:return disp
    if sx==0:return x+disp
    if sx==1:return 1.+disp
    return disp


def boundary_label(flow,x):
    x=lift(x);vals=flow.slice(1.,0)
    def p(s):return s+wave(vals,s)
    def vp(s):return 1+wave(vals,s,1)
    def g(s):return outer_angle(p(s))
    def dg(s):return outer_angle(p(s),1)*vp(s)
    # Choose a degree-one lift of the inverse even if the computed zero ray
    # drifted. Its own constant term therefore contributes to the actual row.
    g0=float(np.asarray(g(Jet(0.)).value).item())
    n=int(np.floor((float(np.asarray(x.value).item())-g0)/(2*np.pi)))
    cc=np.array([float(p.value)+1j*float(q.value) for p,q in vals])
    kk=np.arange(1,len(cc));a=.75**2/3
    def point(t):
        y=t+cc[0].real+2*np.real(np.sum(cc[1:]*np.exp(1j*kk*t)))
        return y+np.arctan2(a*np.sin(4*y),1-a*np.cos(4*y))
    return positive_inverse(x,2*np.pi*n,2*np.pi*(n+1),g,dg,scalar_primitive=point)


def corrected_label(flow,t,x,h,side='right'):
    t=lift(t);x=lift(x);b=t*t*t*(10+t*(-15+6*t));w=x+b*(h-x)
    return lift_map(flow,t,w,side=side)


def total_mark_defect(flow,x):
    return outer_angle(lift_map(flow,1.,lift(x)))-x


def rescaled_flow(flow,scale):
    """Fix one declared fractional characteristic displacement for the entire stage.

    Scaling acts on the periodic displacement only. Its measured physical
    orthogonality defect remains a real row at every observation.
    """
    if not 0<scale<=1:raise ValueError('positive declared transport fraction needed')
    if scale==1:return flow
    out=object.__new__(TimeFourier);out.t=flow.t;out.radial_order=flow.radial_order
    out.rows=[[[[z*scale for z in p] for p in az] for az in row] for row in flow.rows]
    return out
