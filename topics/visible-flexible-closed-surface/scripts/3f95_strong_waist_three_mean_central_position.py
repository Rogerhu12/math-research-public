"""Actual latitude rescaling, angular shift and center motion on a fixed b11c inner return.

Every jet comes from the finite position function. The optional closed-center
mode integrates a revolving unit direction at normalized speed, so the two
center endpoints are unchanged when the fixed chord budget is feasible.
"""
import argparse
from functools import lru_cache
import importlib.util
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline,BPoly


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod


D=load('3f95_strong_waist_constrained_return_direct')
K,R,S,W,C=D.K,D.R,D.S,D.W,D.C


def smooth(t):
    return np.stack((t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2,60*t*(1-t)*(1-2*t)))


def window(s,L,frac):
    w=L*frac
    a=np.clip(s/w,0.,1.);b=np.clip((L-s)/w,0.,1.)
    A=smooth(a);B=smooth(b)
    return np.stack((A[0]*B[0],(A[1]*B[0]-A[0]*B[1])/w,
                     (A[2]*B[0]-2*A[1]*B[1]+A[0]*B[2])/w**2))


def velocity(s,x):
    zer=np.zeros_like(x[0])
    spl=CubicSpline(s,x,bc_type=((1,zer),(1,zer)))
    return spl,spl.antiderivative()


class Family:
    def __init__(self,parent,choice='free',nodes=73,angles=167,clamp=.06):
        self.base=parent;self.original=parent.original;self.m=parent.m;self.rb=parent.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        self.arc=K.Arc(parent,0.);self.through=W.Through(parent,0.)
        self.L=self.arc.length
        self.nodes,self.angles,self.clamp=nodes,angles,float(clamp)
        self.choice=choice
        self.identity=dict(parent=parent.identity,physical_parent=parent.physical,
            source=C.sha(__file__),g=self.original.metric_id,center_rule=choice,
            nodes=nodes,angles=angles,clamp=self.clamp.hex(),cut=.82)
        self.physical=S.identity(self.identity)

    @lru_cache(maxsize=36)
    def field(self,h):
        s=np.linspace(0,self.L,self.nodes)
        u=2*np.pi*np.arange(self.angles)/self.angles
        z=self.arc.baseline(s,u,h/(np.pi/3))
        P,V,U,A,B,J=z
        means=np.stack((P.mean(axis=1),V.mean(axis=1),A.mean(axis=1)),axis=1)
        center=BPoly.from_derivatives(s,means)
        X=P-means[:,0,None,:];v=V-means[:,1,None,:]
        dot=lambda a,b:np.sum(a*b,axis=-1)
        f=self.arc.fv(s)
        raw_sigma=f/np.sqrt(dot(U,U).mean(axis=1))
        sigma=CubicSpline(s,raw_sigma)
        win=window(s,self.L,self.clamp)
        scale=1+win[0]*(raw_sigma-1)
        prime=win[1]*(raw_sigma-1)+win[0]*sigma(s,1)
        vs=prime[:,None,None]*X+scale[:,None,None]*v
        us=scale[:,None,None]*U
        raw_phi=-dot(vs,us).mean(axis=1)/dot(us,us).mean(axis=1)
        phiv,phipr=velocity(s,win[0]*raw_phi)
        angle_total=float(phipr(self.L)-phipr(0.))
        phi_prime=phiv(s)-angle_total*smooth(s/self.L)[1]/self.L
        radial=vs+phi_prime[:,None,None]*us
        square=1-dot(radial,radial).mean(axis=1)
        if square.min()<=0:raise ArithmeticError(('center-speed square',float(h),square.min()))
        gain,primitive=velocity(s,win[0]*np.sqrt(square))
        basev,basepr=velocity(s,win[0,:,None]*means[:,1,:])
        M=float(primitive(self.L)-primitive(0.))
        vec=basepr(self.L)-basepr(0.)
        dist=float(np.linalg.norm(vec));axis=vec/dist
        raw=np.array([1.,0.,0.]);e1=raw-axis*(raw@axis);e1/=np.linalg.norm(e1)
        e2=np.cross(axis,e1)
        if self.choice=='free':
            longitudinal=1.;lat=0.
        elif self.choice=='closed':
            # A longer chord is physically realized by axial stretching. The
            # reported speed debt keeps that case visible at the caller.
            longitudinal=dist/M;lat=np.sqrt(max(0.,(1-longitudinal)*(1+longitudinal)))
        else:raise ValueError('unknown boundary condition for the center')
        total=M*longitudinal*axis-vec
        return (center,sigma,phiv,phipr,angle_total,gain,primitive,basev,basepr,
                M,vec,axis,e1,e2,longitudinal,lat,total,float(square.min()),dist)

    def profiles(self,s,h):
        center,sigma,pv,pp,pt,av,ap,bv,bp,M,vec,axis,e1,e2,c,b,total,_,_=self.field(h)
        w,d,dd=window(s,self.L,self.clamp)
        sv=sigma(s)-1;sp=sigma(s,1)
        scale=np.stack((1+w*sv,d*sv+w*sp,dd*sv+2*d*sp+w*sigma(s,2)))
        norm=smooth(s/self.L)
        angle=np.stack((pp(s)-pp(0.)-pt*norm[0],pv(s)-pt*norm[1]/self.L,pv(s,1)-pt*norm[2]/self.L**2))
        A=ap(s)-ap(0.);rate=av(s);theta=2*np.pi*A/M
        normal=np.cos(theta)[:,None]*e1+np.sin(theta)[:,None]*e2
        dn=-np.sin(theta)[:,None]*e1+np.cos(theta)[:,None]*e2
        tangent=c*axis+b*normal
        q=np.stack((c*A[:,None]*axis+b*M/(2*np.pi)*(np.sin(theta)[:,None]*e1+(1-np.cos(theta))[:,None]*e2)
                          -(bp(s)-bp(0.))-.5*total,
                    rate[:,None]*tangent-bv(s),
                    av(s,1)[:,None]*tangent+b*(2*np.pi/M)*rate[:,None]**2*dn-bv(s,1)))
        return np.stack([center(s,j) for j in range(3)]),scale,angle,q

    def six(self,j,x,u,h=0.):
        x,u=np.asarray(x),np.asarray(u);h=float(h)
        z=self.base.six(j,x,u,h).copy()
        total=self.field(h)[16]
        if j not in (2,3):
            op=R.opening_jet(self.base,self.through,j,x)
            for i,k in ((0,0),(1,1),(3,2)):z[i]-=.5*op[k,:,None,None]*total
            return z
        v=x if j==2 else 1-x
        live=v>.82
        z[0,~live]+=(-.5 if j==2 else .5)*total
        if not np.any(live):return z
        vv=v[live];xx=x[live]
        s=np.array([K.A.arclength(float(t))-self.arc.Lcut for t in vv])
        if j==3:s=self.L-s
        s=np.clip(s,0.,self.L)
        center,scale,phi,q=self.profiles(s,h)
        g,ga,_=self.original.geometry(j,xx,np.array([.229]))
        sx=np.sqrt(g[:,0,0,0]);sxx=sx*ga[:,0,0,0]
        # Finite angular interpolation is applied only to the change due to
        # the angular shift, leaving the true incoming position exactly at phi=0.
        un=2*np.pi*np.arange(self.angles)/self.angles;k=np.arange(self.angles//2+1)
        point=self.base.six(j,xx,un,h)
        tangent=S.apply_radial(point,1/sx,-sxx/sx**3)
        row=np.fft.rfft(tangent[[0,1,3]],axis=2)/self.angles
        weights=np.where(k,2.,1.);waves=np.exp(1j*np.outer(u,k))*weights
        phase=np.exp(1j*phi[0,:,None]*k)
        def eval_wave(a,b,jump):
            fac=phase-1 if jump else phase
            return np.einsum('rkc,rk,uk->ruc',row[a],fac,waves*(1j*k)**b,optimize=True).real
        own=S.apply_radial(z[:,live],1/sx,-sxx/sx**3)
        du=eval_wave(0,1,False);duu=eval_wave(0,2,False);dsl=eval_wave(1,1,False)
        pp=phi[1,:,None,None];ppp=phi[2,:,None,None]
        change=np.stack((eval_wave(0,0,True),eval_wave(1,0,True)+pp*du,
                         eval_wave(0,1,True),eval_wave(2,0,True)+2*pp*dsl+pp**2*duu+ppp*du,
                         eval_wave(1,1,True)+pp*duu,eval_wave(0,2,True)))
        p=own+change
        a,ap,app=[b[:,None,None] for b in scale]
        raw=p.copy()
        c0,c1,c2=[v[:,None,:] for v in center]
        raw[0]=a*(p[0]-c0)+c0+q[0,:,None,:]
        raw[1]=a*(p[1]-c1)+ap*(p[0]-c0)+c1+q[1,:,None,:]
        raw[2]=a*p[2]
        raw[3]=a*(p[3]-c2)+2*ap*(p[1]-c1)+app*(p[0]-c0)+c2+q[2,:,None,:]
        raw[4]=a*p[4]+ap*p[2]
        raw[5]=a*p[5]
        z[:,live]=S.apply_radial(raw,sx,sxx)
        return z


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('exterior',type=Path)
    p.add_argument('--opening',type=Path);p.add_argument('--donor',type=Path)
    p.add_argument('--choice',choices=('free','closed'),default='free')
    p.add_argument('--nodes',type=int,default=73);p.add_argument('--angles',type=int,default=167)
    p.add_argument('--phases',type=int,default=11);o=p.parse_args()
    if (o.opening is None)!=(o.donor is None):raise ValueError('provide both input fields')
    base=R.Parent(o.exterior) if o.opening is None else D.N.load_family(o.exterior,o.opening,o.donor,1,0.,0.,True)
    fa=Family(base,o.choice,o.nodes,o.angles)
    for h in np.linspace(0,np.pi/3,o.phases):
        f=fa.field(float(h))
        D.report('three-physical-means',h=float(h),choice=o.choice,physical=fa.physical,
                 center_length=f[9],center_chord=f[-1],minimum_square=f[-2],total=f[16].tolist(),
                 relative_speed_debt=max(0.,f[14]**2-1.))
    D.report('three-mean-real-return',physical=fa.physical,g=base.original.metric_id,
             before=K.T.observe(base,(65,101),o.phases,[2,3]),after=K.T.observe(fa,(65,101),o.phases,[2,3]),
             material=W.material(*W.witnesses(fa)),seams=C.H.H.checks(fa))
