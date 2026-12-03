"""One physical log-radius on the actual (azimuth, invariant-height) annulus."""
import numpy as np
from scipy.interpolate import BSpline

import r938_build_a_hard_ended_bridge_as_a_single_graph_of_the_actual_thickness_flow as g


def ratio(a,b):
    return g.product(a,g.chain(b,1/b[0],-1/b[0]**2,2/b[0]**3))


def positive_gap(q,eps):
    """C2 identity above eps, strictly positive below it."""
    y=np.maximum(0.,1.-q[0]/eps)
    den=1.+y+y*y
    v=np.where(q[0]>=eps,q[0],eps/den)
    d=np.where(q[0]>=eps,1.,(1+2*y)/den**2)
    dd=np.where(q[0]>=eps,0.,(2*(1+2*y)**2-2*den)/(eps*den**3))
    return g.chain(q,v,d,dd)


def hermite(x,l,r):
    one=g.given(np.ones_like(x[0]));v=one-x
    # The quintic Bernstein coefficients determined by the six endpoint traces.
    c=(l[0],l[0]+l[1]/5,l[0]+2*l[1]/5+l[2]/20,
       r[0]-2*r[1]/5+r[2]/20,r[0]-r[1]/5,r[0])
    row=list(c)
    for _ in range(5):
        row=[g.product(v,a)+g.product(x,b) for a,b in zip(row,row[1:])]
    return row[0]


def physical_trace(rim,angle,L,lam,nkeep):
    # First work in the parent's fixed-azimuth meridian clock x.
    e=rim.eta.at(angle);f=rim.field.at(angle)
    ej=g.given(e[0]);ej[1]=e[1];ej[3]=e[2]
    fj=g.given(f[0]);fj[1]=f[1];fj[3]=f[2]
    rho=g.radial_limit(ej,L,lam)-g.exp(fj)
    if np.min(e[1])<=.01:raise ValueError('Nonpositive fixed-azimuth rim speed')
    re=rho[1]/e[1];ree=(rho[3]-re*e[2])/e[1]**2
    J=np.stack((rho[0],re,ree))
    F=g.Fourier(J,modes=nkeep)
    return F,np.max(abs(F.at(angle)-J),axis=1)


class Modes:
    """Open cubic splines with zero end two-jets, times the correct mirror modes."""
    def __init__(self,n,frequencies,sine=False):
        sz=n+6
        knots=np.r_[np.zeros(4),np.linspace(0.,1.,sz-2)[1:-1],np.ones(4)]
        self.B=BSpline(knots,np.eye(sz)[:,3:-3],3,extrapolate=False)
        self.n=n;self.freq=np.asarray(frequencies);self.sine=sine
        self.size=n*len(self.freq)

    def value(self,s,ph,z):
        co=np.asarray(z).reshape(self.n,len(self.freq))
        active=(s[0]>=0)&(s[0]<=1)
        clipped=np.clip(s[0],0.,1.)
        a=ph[0][...,None]*self.freq
        v=np.sin(a) if self.sine else np.cos(a)
        d=(np.cos(a) if self.sine else -np.sin(a))*self.freq
        dd=-v*self.freq**2
        A,A1,A2=(self.B(clipped,nu=i)@co for i in range(3))
        def val(x,y):return np.sum(x*y,axis=-1)*active
        rv=val(A,v);rs=val(A1,v);ru=val(A,d)
        rss=val(A2,v);rsu=val(A1,d);ruu=val(A,dd)
        out=g.given(rv)
        for i in (1,2):out[i]=rs*s[i]+ru*ph[i]
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
            out[k]=rs*s[k]+ru*ph[k]+rss*s[i]*s[j]+ruu*ph[i]*ph[j]+rsu*(s[i]*ph[j]+s[j]*ph[i])
        return out

    def design(self,s,ph):
        q=np.clip(s,0.,1.)
        a=ph[...,None]*self.freq
        v=np.sin(a) if self.sine else np.cos(a)
        return (self.B(q)[...,None]*v[...,None,:]).reshape(s.shape+(self.size,))


def tensor(J):
    X,T,U,TT,TU,UU=J
    def dot(a,b):return np.sum(a*b,axis=-1)
    w=np.cross(U,T);area=np.linalg.norm(w,axis=-1)
    if not np.all(np.isfinite(area)) or np.min(area)<1e-10:
        raise ValueError('Singular physical immersion')
    N=w/area[...,None]
    I=np.stack([dot(T,T),dot(T,U),dot(U,U)],axis=-1)
    II=np.stack([dot(TT,N),dot(TU,N),dot(UU,N)],axis=-1)
    H=(I[...,2]*II[...,0]-2*I[...,1]*II[...,1]+I[...,0]*II[...,2])/(2*area**2)
    K=(II[...,0]*II[...,2]-II[...,1]**2)/area**2
    D=np.sqrt(np.maximum(0.,H*H-K))
    return N,I,II,np.stack((H-D,H+D),axis=-1)


def xyz(phi,eta,rho,lam):
    R=g.exp(rho)
    a=phi[0];C=g.chain(phi,np.cos(a),-np.sin(a),-np.cos(a))
    S=g.chain(phi,np.sin(a),np.cos(a),-np.sin(a))
    return np.stack([g.product(R,C),g.product(R,S),g.product(eta,g.exp(lam*rho))],axis=-1)


class PhysicalSurface:
    def __init__(self,b,paid,opt):
        self.original=b;self.paid=np.asarray(paid)
        self.t0=b.t0;self.t1=b.t1;self.L=b.L;self.lam=b.lam;self.gap=opt['room_identity']
        theta=np.arange(opt['physical_rim_nodes'])*2*np.pi/opt['physical_rim_nodes']
        self.rims=[];self.trace_errors=[]
        for rim in (b.l,b.r):
            f,er=physical_trace(rim,theta,b.L,b.lam,opt['physical_rim_modes'])
            self.rims.append(f);self.trace_errors.append(er.tolist())
        self.rad=Modes(opt['radius_knots'],opt['radius_modes'])
        self.ang=Modes(opt['chart_knots'],opt['chart_modes'][1:],True)
        self.height=Modes(opt['chart_knots'],opt['chart_modes'])
        self.dim=self.rad.size+self.ang.size+self.height.size
        self.cache={}

    def split(self,z):
        return np.split(z,[self.rad.size,self.rad.size+self.ang.size])

    def fixed_coordinates(self,ph,eta):
        el=g.value(self.original.l.eta,ph)[0];er=g.value(self.original.r.eta,ph)[0]
        if (er[0]-el[0]).min()<=0:raise ValueError('The physical height boundaries cross')
        return ratio(eta-el,er-el)

    def in_chart(self,phi,xi,zr):
        el=g.value(self.original.l.eta,phi)[0];er=g.value(self.original.r.eta,phi)[0];d=er-el
        e=el+g.product(xi,d);ends=[]
        for f in self.rims:
            j=g.value(f,phi)
            ends.append((j[0],g.product(j[1],d),g.product(j[2],g.product(d,d))))
        rho=hermite(xi,*ends)+self.rad.value(xi,phi,zr)
        M=g.radial_limit(e,self.L,self.lam);raw=M-rho
        r=M-positive_gap(raw,self.gap)
        X=xyz(phi,e,r,self.lam)
        return X,dict(min_log_gap=float(raw[0].min()),saturation_sites=int(np.sum(raw[0]<self.gap)),
                     maximum_log_radius_change=float(np.max(abs(r[0]-rho[0]))))

    def chart_mesh(self,s,phi,z):
        sx,ph=np.broadcast_arrays(np.asarray(s)[:,None],np.asarray(phi)[None,:])
        xi=g.given(sx);xi[1]=1.;P=g.given(ph);P[2]=1.
        return self.in_chart(P,xi,self.split(z)[0])

    def jets(self,t,u,z):
        # The old physical geometry is never refitted. Only its paid material map
        # phi,eta is used to locate the new, independently defined physical surface.
        key=(np.asarray(t).tobytes(),np.asarray(u).tobytes())
        if key not in self.cache:
            ph,e,_=self.original.jets(t,u,self.paid,coordinates=True)
            x,U,_,_=self.original.prepare(t,u)
            xi=self.fixed_coordinates(ph,e)
            self.cache[key]=(ph,xi,x,U)
        ph,xi,x,U=self.cache[key]
        zr,za,zh=self.split(z)
        P=ph+self.ang.value(x,U,za);q=xi+self.height.value(x,U,zh)
        X,d=self.in_chart(P,q,zr)
        err=P[2]*q[1]-P[1]*q[2]
        d.update(min_phi_u=float(P[2].min()),min_quotient_jac=float(err.min()),
                 min_material_xi=float(q[0].min()),max_material_xi=float(q[0].max()))
        return X,d


def signed_end(el,rim,lam):
    """At the given azimuths use (eta, rho, rho_eta, rho_etaeta)."""
    r,re,ree=rim;R=np.exp(r);A=np.exp(lam*r)
    x=np.stack((R,el*A),axis=-1)
    t=np.stack((R*re,A*(1.+lam*el*re)),axis=-1)
    tt=np.stack((R*(ree+re**2),A*(2*lam*re+el*(lam*ree+lam**2*re**2))),axis=-1)
    h=np.linalg.norm(t,axis=-1)
    k=(t[...,0]*tt[...,1]-t[...,1]*tt[...,0])/h**3
    return x,t/h[...,None],k


def extremal_displacement(a,b,h,K,cap,upper):
    sg=1 if upper else -1
    lines=[(sg*cap,0.),(a,sg*K),(b+sg*K*h,-sg*K)]
    pts=[0.,h]
    for j,(o,m) in enumerate(lines):
        for oo,mm in lines[:j]:
            if m!=mm:
                x=(oo-o)/(m-mm)
                if 0<x<h:pts.append(x)
    pts=np.unique(pts);res=0.
    for x,y in zip(pts,pts[1:]):
        f=np.array([o+m*(x+y)/2 for o,m in lines])
        o,m=lines[np.argmin(f) if upper else np.argmax(f)]
        q0,q1=np.clip(o+m*np.array([x,y]),-cap,cap)
        if abs(m)<1e-14:
            if abs(q0)>=1:return np.copysign(np.inf,q0)
            res+=(y-x)*q0/np.sqrt(1-q0*q0)
        else:
            # Stable rationalization of the primitive of q/sqrt(1-q^2).
            den=np.sqrt(max(0.,1-q0*q0))+np.sqrt(max(0.,1-q1*q1))
            if den==0:return np.copysign(np.inf,q0)
            res+=(y-x)*(q0+q1)/den
    return float(res)


def minimum_section_bend(a,b,h,cap):
    def ok(K):
        return abs(a-b)<=K*h and extremal_displacement(a,b,h,K,cap,False)<=0<=extremal_displacement(a,b,h,K,cap,True)
    lo=0.;hi=max(1.,abs(a-b)/h)
    for _ in range(16):
        if ok(hi):break
        hi*=2.
    else:return None
    for _ in range(40):
        m=(lo+hi)/2
        if ok(m):hi=m
        else:lo=m
    return [float(lo),float(hi)]


def evaluate_sections(surface,opt):
    """Real planar sections (only the two mirrors must be geodesics)."""
    from scipy.optimize import brentq
    from numpy.polynomial.legendre import leggauss
    n=opt['section_angles'];phi=np.arange(n)*2*np.pi/n
    el,er=(v.eta.at(phi)[0] for v in (surface.original.l,surface.original.r))
    al,ar=(f.at(phi) for f in surface.rims)
    XL,TL,kL=signed_end(el,al,surface.lam);XR,TR,kR=signed_end(er,ar,surface.lam)
    h=np.linalg.norm(XR-XL,axis=-1);U=(XR-XL)/h[:,None];V=np.stack((-U[:,1],U[:,0]),axis=-1)
    dot=lambda a,b:np.sum(a*b,axis=-1)
    tl=dot(TL,U);tr=dot(TR,U);a=dot(TL,V);b=dot(TR,V)
    cap=opt['section_cap'];ns=opt['section_intervals']
    x=np.linspace(0.,1.,ns+1);gx,gw=leggauss(8)
    zz=(x[:-1,None]+(gx[None,:]+1)/(2*ns)).ravel()
    weights=gw/(2*ns)
    middle=np.unique(np.r_[x,zz]);rows=[];targets=[];info=[]
    for j in range(n):
        row=dict(angle=float(phi[j]),chord=float(h[j]),end_T_dot_chord=[tl[j],tr[j]],
                 q=[a[j],b[j]],signed_bends=[kL[j],kR[j]])
        info.append(row)
        if min(tl[j],tr[j])<=.01:row['status']='chord graph not regular at endpoint';continue
        row['unrestricted_chord_graph_minimum_K']=minimum_section_bend(a[j],b[j],h[j],1.)
        p0=a[j];p1=h[j]*kL[j]
        p2=3*(b[j]-a[j])-2*p1-h[j]*kR[j]
        p3=2*(a[j]-b[j])+p1+h[j]*kR[j]
        def q0(s):return p0+s*(p1+s*(p2+s*p3))
        def env(s):return s*s*(1-s)**2
        idx=(middle>0)&(middle<1);sm=middle[idx];w=env(sm);q=q0(sm)
        low=np.max((-cap-q)/w);high=np.min((cap-q)/w)
        if low>high or max(abs(a[j]),abs(b[j]))>=cap:
            row['status']='quartic slope interval empty';continue
        def increments(co):
            q1=q0(zz)+co*env(zz)
            if np.max(abs(q1))>=1:raise ValueError('Non-real section tangent')
            return h[j]*((q1/np.sqrt(1.-q1*q1)).reshape(ns,-1)@weights)
        def fun(c):return float(increments(c).sum())
        dl,dh=fun(low),fun(high)
        if dl>1e-12 or dh< -1e-12:
            row.update(status='quartic endpoint displacement infeasible',displacements=[dl,dh]);continue
        if dl>=0:co=low
        elif dh<=0:co=high
        else:co=brentq(fun,low,high,xtol=1e-13)
        offset=np.r_[0.,np.cumsum(increments(co))]
        X=XL[j]+h[j]*x[:,None]*U[j]+offset[:,None]*V[j]
        if X[:,0].min()<=0:row['status']='crosses the axis';continue
        eta=X[:,1]/X[:,0]**surface.lam;xi=(eta-el[j])/(er[j]-el[j])
        qprime=p1+2*p2*middle+3*p3*middle**2+co*2*middle*(1-middle)*(1-2*middle)
        row.update(coefficient=float(co),end_error=float(abs(offset[-1])),maximum_sampled_planar_bend=float(abs(qprime).max()/h[j]),
                   minimum_sampled_xi_increment=float(np.diff(xi).min()))
        if np.min(np.diff(xi))<=0:row['status']='not monotone in the physical height';continue
        row['status']='stored'
        xij=xi[1:-1];ang=np.full_like(xij,phi[j]);PJ=g.given(ang);SJ=g.given(xij)
        de=er[j]-el[j]
        left=[g.given(v+0*xij) for v in (al[0,j],de*al[1,j],de**2*al[2,j])]
        right=[g.given(v+0*xij) for v in (ar[0,j],de*ar[1,j],de**2*ar[2,j])]
        base=hermite(SJ,left,right)[0]
        rows.append(surface.rad.design(xij,ang));targets.append(np.log(X[1:-1,0])-base)
    c=np.zeros(surface.dim)
    if rows:
        M=np.vstack(rows);y=np.concatenate(targets);mu=opt['section_ridge']
        c[:surface.rad.size]=np.linalg.solve(M.T@M+mu*len(y)*np.eye(M.shape[1]),M.T@y)
        prediction=float(np.linalg.norm(M@c[:surface.rad.size]-y)/np.sqrt(len(y)))
    else:prediction=None
    return c,info,dict(real_planar_sections=len(rows),total=n,fit_RMS_log_radius=prediction)
