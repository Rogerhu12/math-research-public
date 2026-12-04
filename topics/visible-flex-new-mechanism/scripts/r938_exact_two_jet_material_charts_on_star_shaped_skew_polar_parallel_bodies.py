"""A true two-jet material chart on a star-shaped implicit core and its physical normal parallel.
The hard planar annuli have the original round material radius, not a spherical-coordinate approximation.
"""
import numpy as np
from scipy.interpolate import BPoly
from scipy.special import logsumexp

class Jet2:
    def __init__(self,v,g=None,h=None):
        self.v=np.asarray(v,dtype=float)
        self.g=np.zeros(self.v.shape+(2,)) if g is None else np.asarray(g)
        self.h=np.zeros(self.v.shape+(2,2)) if h is None else np.asarray(h)
    def lift(self,x):
        if isinstance(x,Jet2):return x
        return Jet2(np.zeros_like(self.v)+x)
    def __add__(self,x):
        x=self.lift(x);return Jet2(self.v+x.v,self.g+x.g,self.h+x.h)
    __radd__=__add__
    def __neg__(self):return Jet2(-self.v,-self.g,-self.h)
    def __sub__(self,x):return self+-self.lift(x)
    def __rsub__(self,x):return self.lift(x)+-self
    def __mul__(self,x):
        x=self.lift(x);outer=self.g[..., :,None]*x.g[...,None,:]
        return Jet2(self.v*x.v,self.g*x.v[...,None]+x.g*self.v[...,None],
            self.h*x.v[...,None,None]+x.h*self.v[...,None,None]+outer+np.swapaxes(outer,-1,-2))
    __rmul__=__mul__
    def unary(self,value,first,second):
        return Jet2(value,first[...,None]*self.g,
            first[...,None,None]*self.h+second[...,None,None]*self.g[..., :,None]*self.g[...,None,:])
    def __pow__(self,p):return self.unary(self.v**p,p*self.v**(p-1),p*(p-1)*self.v**(p-2))
    def __truediv__(self,x):return self*self.lift(x)**(-1)
    def __rtruediv__(self,x):return self.lift(x)*self**(-1)
    def sin(self):return self.unary(np.sin(self.v),np.cos(self.v),-np.sin(self.v))
    def cos(self):return self.unary(np.cos(self.v),-np.sin(self.v),-np.cos(self.v))
    def smooth_abs(self,eta):
        x=np.clip(self.v/eta,-1,1);inside=abs(self.v)<eta
        val=eta*(63/256+(315/128)*(x*x/2-x**4/3+x**6/5-x**8/14+x**10/90))
        d=(315/128)*(x-4*x**3/3+6*x**5/5-4*x**7/7+x**9/9)
        dd=(315/(128*eta))*(1-x*x)**4
        return self.unary(np.where(inside,val,abs(self.v)),np.where(inside,d,np.sign(self.v)),np.where(inside,dd,0.))

class PolarMaterialChart:
    def __init__(self,core_module,c):
        self.module=core_module;self.c=c;self.body=core_module.Body(c['tip'],c.get('wings',[]))
        self.rho=core_module.RHO;self.O=core_module.O.copy();self.hard=c['hard_radius']
        self.Hc=core_module.H-self.rho/np.sqrt(2);self.xc=-self.rho/np.sqrt(2)
        self.d=self.xc-self.O[0];self.p0=self.d/self.Hc;w=c['hard_coordinate_width'];L=c['end_radial_rate']
        end=c['chart_radius_station'];peak=c['chart_middle_radius'];a=self.hard
        if not (self.Hc>a/np.sqrt(2) and self.Hc+self.d>0 and peak<np.sqrt(2)*self.Hc):raise ValueError('Invalid hard-cap chart geometry')
        self.radius=BPoly.from_derivatives([0,w,end,.5],[[a,L,0,0],[a+L*w,L,0,0],[peak,0,0,0],[peak,0,0,0]])
        # The seven-degree Bernstein controls are monotone on the only transition interval.
        if 3*L*(end-w)/7>peak-(a+L*w):raise ValueError('Chart radial profile lacks its proved monotonicity')
        if core_module.field if hasattr(core_module,'field') else False:pass
        f0=self.body.field(self.O[None],0)[0]
        if f0>=0:raise ValueError('The declared ray origin is outside the core')
        self.origin_field=float(f0)
        cc=a/np.sqrt(2);K=a*(1+self.p0)/np.sqrt(2)
        minimum=min(K,a)/(self.Hc+cc);maximum=max(K,a)/(self.Hc-cc);eta=c['chart_abs_width'];c0=63/256
        ratio=abs(self.p0)*(self.Hc+cc)/K
        self.chart_proof=dict(minimum_radial_loop_lower=minimum,maximum_radial_loop_upper=maximum,
            smoothed_jacobian_relative_lower=1-c0*eta*ratio,
            equatorial_image_exterior_margin=minimum-eta*(maximum+c0*abs(self.p0)),
            hard_open_radius_end=a+L*w,core_flat_radius=core_module.B)
        if min(self.chart_proof['smoothed_jacobian_relative_lower'],self.chart_proof['equatorial_image_exterior_margin'])<=0:
            raise ValueError('The explicit global material chart inequalities failed')
        if a+L*w>=core_module.B:raise ValueError('The claimed open hard annulus exceeds the actual flat face')
    def directions(self,q,u):
        q,u=np.broadcast_arrays(np.asarray(q),np.asarray(u));sg=np.where(q<=.5,1.,-1.);s=np.minimum(q,1-q)
        r=self.radius(s);rd=sg*self.radius(s,nu=1);rdd=self.radius(s,nu=2)
        rj=Jet2(r,np.stack((rd,np.zeros_like(rd)),axis=-1),
            np.stack((rdd,np.zeros_like(rd),np.zeros_like(rd),np.zeros_like(rd)),axis=-1).reshape(q.shape+(2,2)))
        w=self.c['hard_coordinate_width'];span=.5-w;t=np.clip((s-w)/span,0,1);active=s>w
        f=1-6*t**3+8*t**4-3*t**5
        fd=np.where(active,(-18*t*t+32*t**3-15*t**4)/span,0.)
        fdd=np.where(active,(-36*t+96*t*t-60*t**3)/span**2,0.)
        fj=Jet2(sg*f,np.stack((fd,np.zeros_like(fd)),axis=-1),
            np.stack((sg*fdd,np.zeros_like(fd),np.zeros_like(fd),np.zeros_like(fd)),axis=-1).reshape(q.shape+(2,2)))
        span=1-2*w;t=np.clip((q-w)/span,0,1);active=(q>w)&(q<1-w);turn=self.c['south_phase']
        ph=turn*(35*t**4-84*t**5+70*t**6-20*t**7)
        dph=np.where(active,turn*(140*t**3-420*t**4+420*t**5-140*t**6)/span,0.)
        ddph=np.where(active,turn*(420*t*t-1680*t**3+2100*t**4-840*t**5)/span**2,0.)
        v=Jet2(u+ph,np.stack((dph,np.ones_like(dph)),axis=-1),
            np.stack((ddph,np.zeros_like(dph),np.zeros_like(dph),np.zeros_like(dph)),axis=-1).reshape(q.shape+(2,2)))
        co=v.cos();si=v.sin();a=self.hard;H=self.Hc;c=1/np.sqrt(2)
        denominator=H-a*c*co
        Z=fj*a*(H-rj*c*co)/(rj*denominator)
        x=self.p0*Z.smooth_abs(self.c['chart_abs_width'])+a*c*(1+self.p0)*co/denominator
        y=a*si/denominator
        values=np.stack((x.v,y.v,Z.v),axis=-1)
        first=np.stack((x.g,y.g,Z.g),axis=-1)
        second=np.stack((x.h,y.h,Z.h),axis=-1)
        return values,first,second
    def batch(self,q,u):
        V,Vi,Vij=self.directions(q,u);body=self.body;mod=self.module
        proj=V@body.nu.T
        hi=np.min(np.divide(-body.offset,proj,out=np.full_like(proj,np.inf),where=proj>0),axis=1)+1e-6
        lo=np.zeros(len(V));end=body.offset+proj*hi[:,None]
        keep=np.where(np.max(np.maximum(end,body.offset),axis=0)>-100*mod.TAU)[0]
        pr=proj[:,keep];off=body.offset[keep]
        for unused in range(self.c['ray_bisections']):
            t=(lo+hi)/2;Y=self.O+t[:,None]*V
            cage=mod.TAU*logsumexp((off+t[:,None]*pr)/mod.TAU,axis=1)
            f=mod.maximum(cage,mod.maximum(mod.wedge(Y,1,0),mod.wedge(Y,-1,0),0),0)
            inside=f<0;lo=np.where(inside,t,lo);hi=np.where(inside,hi,t)
        t=(lo+hi)/2
        # Final Newton corrections use the entire fixed support set, not its numerical tail truncation.
        for unused in range(2):
            Y=self.O+t[:,None]*V;f,g=body.field(Y,1);den=np.einsum('ni,ni->n',g,V);t-=f/den
        Y=self.O+t[:,None]*V;f,g,H,T=body.field(Y,3)
        den=np.einsum('ni,ni->n',g,V)
        if np.any(den<=0):raise ArithmeticError('A real core ray loses positive transversality')
        ti=-t[:,None]*np.einsum('ni,nai->na',g,Vi)/den[:,None]
        Yi=ti[:,:,None]*V[:,None,:]+t[:,None,None]*Vi
        mixed=ti[:,:,None,None]*Vi[:,None,:,:]+ti[:,None,:,None]*Vi[:,:,None,:]+t[:,None,None,None]*Vij
        tij=-(np.einsum('ni,nabi->nab',g,mixed)+np.einsum('nai,nij,nbj->nab',Yi,H,Yi))/den[:,None,None]
        Yij=tij[:,:,:,None]*V[:,None,None,:]+mixed
        gn=np.linalg.norm(g,axis=1);N=g/gn[:,None]
        def dN(A):
            HH=np.einsum('nij,n...j->n...i',H,A)
            comp=np.einsum('ni,n...i->n...',N,HH)
            return (HH-comp[...,None]*N.reshape((len(N),)+(1,)*(A.ndim-2)+(3,)))/gn.reshape((len(gn),)+(1,)*(A.ndim-1))
        Hi=np.einsum('nij,naj->nai',H,Yi)
        ni=np.einsum('ni,nai->na',N,Hi)
        PH=Hi-ni[:,:,None]*N[:,None,:]
        TV=np.einsum('nijk,naj,nbk->nabi',T,Yi,Yi)
        PT=TV-np.einsum('ni,nabi->nab',N,TV)[:,:,:,None]*N[:,None,None,:]
        contraction=np.einsum('nai,nbi->nab',PH,PH)
        NN=(ni[:,:,None,None]*PH[:,None,:,:]+ni[:,None,:,None]*PH[:,:,None,:]+contraction[:,:,:,None]*N[:,None,None,:])
        D2N=PT/gn[:,None,None,None]-NN/gn[:,None,None,None]**2
        X=Y+self.rho*N;Xi=Yi+self.rho*dN(Yi);Xij=Yij+self.rho*(dN(Yij)+D2N)
        W=np.stack((X,Xi[:,0],Xi[:,1],Xij[:,0,0],Xij[:,0,1],Xij[:,1,1]))
        cross=np.cross(W[1],W[2]);area=np.linalg.norm(cross,axis=1);normal=cross/area[:,None]
        triple=np.einsum('ni,ni->n',np.cross(V,Vi[:,0]),Vi[:,1])
        return W,dict(core=Y,normal=N,source_gradient=g,core_residual=f,
            ray_slope=den/np.linalg.norm(V,axis=1),normal_agreement=np.einsum('ni,ni->n',normal,N),
            direction_jacobian=triple,third_symmetry=np.maximum(np.max(abs(T-T.swapaxes(1,2)),axis=(1,2,3)),
                                                              np.max(abs(T-T.swapaxes(1,3)),axis=(1,2,3))))
    def evaluate(self,q,u):
        q,u=np.broadcast_arrays(np.asarray(q),np.asarray(u));flatq=q.ravel();flatu=u.ravel()
        chunks=[];records=[]
        for start in range(0,len(flatq),self.c['ray_batch']):
            W,d=self.batch(flatq[start:start+self.c['ray_batch']],flatu[start:start+self.c['ray_batch']])
            chunks.append(W);records.append(d)
        return np.concatenate(chunks,axis=1),{k:np.concatenate([d[k] for d in records]) for k in records[0]}
    def grid(self,q,u):
        a,b=np.meshgrid(q,u,indexing='ij');return self.evaluate(a,b)
