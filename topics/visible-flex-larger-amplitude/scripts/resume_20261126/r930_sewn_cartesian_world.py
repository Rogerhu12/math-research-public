"""A single clamped Cartesian C2 sphere from one full R930 normal word at each phase."""
import numpy as np
from scipy.interpolate import make_interp_spline, NdBSpline
from r930_s_section_and_true_caps import L,U,EASE,B,START,phase,step
from r930_physical_normal_generator import Generator,derivative_step

DER=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def proper_axis(primary,extra,lo,hi):
    vals=np.sort(np.clip(np.r_[primary,extra,lo,hi],lo,hi))
    vals=vals[np.r_[True,np.diff(vals)>1.e-11]]
    vals[0]=lo;vals[-1]=hi
    return vals


def knots(geo,ns,nr):
    # Include both traversals, every real taper and the true start/end quarter.
    s=proper_axis(np.linspace(-geo.sh,geo.sh,ns),np.r_[geo.arcmarks,-geo.arcmarks],
                  -geo.sh,geo.sh)
    u=proper_axis(np.linspace(0.,L,nr),np.r_[np.linspace(U,U+EASE,3),
                 np.linspace(U+EASE,L-EASE,max(8,nr//2)),
                 np.linspace(L-EASE,L,3),.25,.50],0.,L)
    return s,u


def endpoint_spline(knots,values,axis):
    values=np.moveaxis(values,axis,0);zero=np.zeros_like(values[0])
    return make_interp_spline(knots,values,k=5,axis=0,
                             bc_type=([(1,zero),(2,zero)],[(1,zero),(2,zero)]))


def maxnorm(a):
    return float(np.max(np.linalg.norm(a,axis=-1)))


def frame_chunks(gen,s,u):
    s,u=np.broadcast_arrays(s,u); ss=s.ravel(); uu=u.ravel()
    nn=np.empty((len(ss),3));tt=nn.copy()
    density=[];margin=[];error=[]
    for p in range(0,len(ss),4096):
        a=slice(p,p+4096)
        nn[a],tt[a],d=gen.frames(ss[a],uu[a])
        for name,collection in (('min_density',density),('min_cos_p',margin),
                                 ('max_area_primitive_error',error)):
            if d.get(name) is not None:collection.append(d[name])
    return nn.reshape(s.shape+(3,)),tt.reshape(s.shape+(3,)),dict(
            min_density=min(density,default=None),min_cos_p=min(margin,default=None),
            max_area_primitive_error=max(error,default=None))


class World:
    def __init__(self,geo,word,t,config):
        self.g=geo; self.word=word;self.t=float(t); self.gen=Generator(geo,word,t)
        self.sf=None
        self.sn,self.un=knots(geo,int(config['world_s']),int(config['world_u']))
        self.raw={}
        if phase(t)==0.:
            self.raw=dict(raw_cap_position_error=0.,raw_mouth_position_error=0.,
                          correction_position=0.,source='actual fixed initial section')
            return
        # One radial primitive, followed by the measured cost of imposing the true cap position.
        s,u=self.sn,self.un
        xg,wg=np.polynomial.legendre.leggauss(int(config['radial_gauss']))
        uv=(u[:-1,None]+u[1:,None])/2+np.diff(u)[:,None]*xg/2
        sm,um=np.broadcast_arrays(s[:,None,None],uv[None,:,:])
        n,T,domain=frame_chunks(self.gen,sm,um)
        _,orig=self.gen.original(sm.ravel(),um.ravel())
        increment=np.sum((T-orig.reshape(T.shape))*wg[None,None,:,None],axis=2)*np.diff(u)[None,:,None]/2
        shift=np.concatenate((np.zeros((len(s),1,3)),np.cumsum(increment,axis=1)),axis=1)
        S,V=np.broadcast_arrays(s[:,None],u[None,:])
        gs=S+geo.sh
        base=geo.baseline_jets(gs,V,1,t)
        ref=geo.reference_jets(gs,V,1,0.)
        change=(base[...,0,:]-ref[...,0,:])
        unconstrained=shift+change[:,0,None,:]-change
        rim=unconstrained[:,-1].copy()
        # The raw end tangent is measured separately. The fixed Cartesian spline is
        # clamped in position and two radial derivatives at both complete rims.
        correct=unconstrained-step(V/L)[...,None]*rim[:,None,:]
        guard=np.clip((geo.sh-abs(S)-.020)/.025,0.,1.)
        correct*=step(guard)[...,None]
        correct[:,0]=0.;correct[:,-1]=0.;correct[0]=0.;correct[-1]=0.
        # Only the original easing knots in radial need not enter the fit of this
        # smooth displacement: for the two submicron layers store the direct
        # reference jets, and evaluate the actual geometric error there too.
        keep=(u<=U-1.e-5)|((u>=U+1.e-5)&(u<=L-1.e-5))|(u==U)|(u==L)
        rad=endpoint_spline(u[keep],correct[:,keep],1)
        # Avoid near-coincident angular quadrature stations in the Cartesian fit.
        # All unthinned stations are still used for the raw physical integration.
        sk=[0]
        for j in range(1,len(s)-1):
            if s[j]-s[sk[-1]]>=.001 and s[-1]-s[j]>=.001:sk.append(j)
        sk.append(len(s)-1)
        ang=endpoint_spline(s[sk],rad.c[:,sk],1)
        self.sf=NdBSpline((ang.t,rad.t),ang.c,(5,5),extrapolate=False)
        endN,endT,_=self.gen.frames(s,np.full(len(s),L))
        baseT=base[:,-1,2]
        self.raw=dict(raw_cap_position_error=maxnorm(rim),raw_mouth_position_error=maxnorm(unconstrained[:,0]),
                      raw_cap_tangent_error=maxnorm(endT-baseT),correction_position=maxnorm(correct),
                      signed_density_chart=domain,angular_raw_nodes=len(s),angular_spline_nodes=len(sk),
                      radial_raw_nodes=len(u),radial_spline_nodes=int(np.sum(keep)),
                      cap_prefix_adjustment=float(geo.half(float(t)).total[2]-geo.half(float(t)).total[4]))

    def field(self,s,u,sg):
        s,u=np.broadcast_arrays(s,u);geo=self.g
        orig=geo.reference_jets(s,u,sg,0.)
        if self.sf is None:return orig.copy(),orig
        actual=geo.baseline_jets(s,u,sg,self.t)
        v=s%geo.period;up=v<=2*geo.sh
        down=(v>=2*geo.sh+geo.side)&(v<=4*geo.sh+geo.side)
        active=up|down
        if not np.any(active):return actual,orig
        sh=np.where(up,v-geo.sh,3*geo.sh+geo.side-v)
        uv=np.stack((np.clip(sh[active],-geo.sh,geo.sh),u[active]),axis=-1)
        orient=np.where(up[active],1.,-1.)
        spatial=np.stack((np.ones_like(orient),np.full_like(orient,sg),orient),axis=-1)
        location=sh[active]
        x=np.clip((geo.sh-abs(location)-.020)/.025,0.,1.)
        gate=step(x); dgate=-np.sign(location)*30*x*x*(1-x)**2/.025
        ddgate=60*x*(1-x)*(1-2*x)/.025**2
        values={ab:self.sf(uv,nu=ab) for ab in DER}
        for j,(a,b) in enumerate(DER):
            delta=gate[:,None]*values[a,b]
            if a:
                delta+=a*dgate[:,None]*values[a-1,b]
            if a==2:
                delta+=ddgate[:,None]*values[0,b]
            actual[...,j,:][active]+=delta*spatial*orient[:,None]**a
        return actual,orig

    def normal_residual(self,s,u):
        s,u=np.broadcast_arrays(s,u);ds=np.minimum(2.e-4,np.maximum(1.e-7,(self.g.sh-abs(s))/4))
        du=np.minimum(2.e-4,np.maximum(1.e-10,np.minimum(u,L-u)/4))
        n,T,data=frame_chunks(self.gen,s,u);E=np.cross(T,n)
        nl=frame_chunks(self.gen,s-ds,u)[0];nr=frame_chunks(self.gen,s+ds,u)[0]
        lo=np.maximum(0.,u-du);hi=np.minimum(L,u+du)
        nu=(frame_chunks(self.gen,s,hi)[0]-frame_chunks(self.gen,s,lo)[0])/(hi-lo)[...,None]
        ns=(nr-nl)/(2*ds)[...,None]
        _,k,_,_,_=self.gen.branch(s)
        h=1+k*self.g.rad.get(u)[...,0]
        scalar=h*np.sum(nu*E,axis=-1)-np.sum(ns*T,axis=-1)
        jac=np.sum(np.cross(ns,nu)*n,axis=-1)
        # Original analytic signed density is evaluated independently of the finite two-form.
        from r930_s_section_and_true_caps import radial_angle
        a=radial_angle(u);v=u-U;span=L-U
        ease=step(np.minimum(v,span-v)/EASE)/1.02
        ap=.008*derivative_step(u/L)/L+(1-2*.008/np.pi)*np.where((v>0)&(v<span),ease,0.)
        return scalar,jac+k*np.cos(a)*ap,data
