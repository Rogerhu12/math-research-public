"""Prescribe meridian speed in the current two material coordinates and close each actual world endpoint."""
import numpy as np
import r938_pull_the_physical_wide_cartesian_variations_back_to_the_actual_harmonic_latitudes as angular
from r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants import Position

dot=lambda a,b:np.einsum('...i,...i->...',a,b)
norm=lambda a:np.linalg.norm(a,axis=-1)


def smooth(x):
    x=np.clip(x,0.,1.)
    return x**3*(10+x*(-15+6*x)),30*x*x*(1-x)**2


def collar(x,a,b,c,d):
    l,lp=smooth((x-a)/(b-a));r,rp=smooth((d-x)/(d-c))
    return l*r,lp*r/(b-a)-l*rp/(d-c)


class Data:
    def __init__(self,Y,reg,labels,metric,x,u,window):
        self.x=x;self.u=u;sh=(len(x),len(u))
        X=Y.field(x,u);T,U,TT,TU=X[1:5];h=norm(T);hu=norm(U)
        if min(h.min(),hu.min())<1e-7:raise ArithmeticError('Collapsed input tangent')
        t=T/h[...,None];e=U/hu[...,None];ht=dot(t,TT)
        tt=(TT-t*ht[...,None])/h[...,None];et=(TU-e*dot(e,TU)[...,None])/hu[...,None]
        c=dot(t,e);ct=dot(tt,e)+dot(t,et)
        if np.max(abs(c))>=1-1e-9:raise ArithmeticError('Collapsed angular tangent plane')
        b=np.sqrt(1-c*c);bt=-c*ct/b
        n=(t-c[...,None]*e)/b[...,None]
        nt=(tt-ct[...,None]*e-c[...,None]*et-bt[...,None]*n)/b[...,None]
        xx,uu=np.meshgrid(x,u,indexing='ij');p,q=reg.jets(xx,uu,labels)
        A,Q,At,Qt=metric.read(p[0]/reg.L);a=np.sqrt(A);g=np.sqrt(Q)
        at=At*p[1]/(2*a);gt=Qt*p[1]/(2*g)
        q1=np.stack((a*p[1],g*q[1]),axis=-1);q2=np.stack((a*p[2],g*q[2]),axis=-1)
        v=norm(q1);vv=norm(q2)
        q1t=np.stack((at*p[1]+a*p[3],gt*q[1]+g*q[3]),axis=-1)
        q2t=np.stack((at*p[2]+a*p[4],gt*q[2]+g*q[4]),axis=-1)
        vt=dot(q1,q1t)/v;vvt=dot(q2,q2t)/vv
        cr=dot(q1,q2)/(v*vv);crt=(dot(q1t,q2)+dot(q1,q2t))/(v*vv)-cr*(vt/v+vvt/vv)
        w,wx=collar(x,*window);self.w=w[:,None];self.wt=wx[:,None]/reg.L
        self.X=X;self.t=t;self.h=h;self.ht=ht
        self.e,self.et,self.n,self.nt,self.c,self.ct=e,et,n,nt,c,ct
        self.v,self.vt,self.cr,self.crt=v,vt,cr,crt
    def preference(self,amplitude,align):
        k=amplitude*self.w;kt=amplitude*self.wt
        speed=self.h+k*(self.v-self.h);st=self.ht+kt*(self.v-self.h)+k*(self.vt-self.ht)
        cs=self.c+k*align*(self.cr-self.c)
        cs_t=self.ct+align*(kt*(self.cr-self.c)+k*(self.crt-self.ct))
        if np.min(speed)<=0 or max(abs(cs).ravel())>=1:raise ArithmeticError('Unattainable preferred tangent')
        sn=np.sqrt(1-cs*cs);sn_t=-cs*cs_t/sn
        v=cs[...,None]*self.e+sn[...,None]*self.n
        vt=cs_t[...,None]*self.e+cs[...,None]*self.et+sn_t[...,None]*self.n+sn[...,None]*self.nt
        return speed,st,v,vt


def balance(data,weights,delta,amplitude,align):
    speed,_,T,_=data.preference(amplitude,align);omega=data.w[...,None]
    D=np.sum(weights[:,None,None]*data.X[1],axis=0)+delta
    mass=weights[:,None]*speed;c=np.zeros((len(data.u),3));I=np.eye(3)
    def evaluate(c,hessian):
        V=T+omega*c;den=norm(V);least=np.min(den,axis=0)
        if np.any(least<1e-9):raise ArithmeticError('Zero in the normalized-direction denominator')
        H=V/den[...,None];res=np.einsum('xu,xui->ui',mass,H)-D
        if not hessian:return res,least
        J=np.einsum('xu,xuij->uij',mass*data.w/den,I-H[:,:,:,None]*H[:,:,None,:])
        return res,least,J
    res,_,M=evaluate(c,True);e0=norm(res);mu=np.linalg.eigvalsh(M)[:,0]
    J=np.sum(mass*data.w**3,axis=0)
    r=np.minimum(.95/np.max(data.w),.92*np.sqrt(np.maximum(0.,mu)/np.maximum(J,1e-16)))
    ar=np.max(data.w)*r;suff=mu*r*(2+ar)/(2*(1+ar)**2)-e0
    for iteration in range(32):
        res,least,M=evaluate(c,True);err=norm(res)
        if np.max(err)<9e-13:break
        if np.min(np.linalg.eigvalsh(M)[:,0])<1e-10:break
        dc=np.linalg.solve(M,-res[:,:,None])[:,:,0]
        accepted=err<9e-13
        for power in range(15):
            take=~accepted
            if not np.any(take):break
            test=c.copy();test[take]+=dc[take]/2**power
            rnew,lower=evaluate(test,False);ok=take&(norm(rnew)<err)&(lower>.025)
            c[ok]=test[ok];accepted[ok]=True
        if not np.all(accepted):break
    res,den,M=evaluate(c,True);err=float(np.max(norm(res)));positive=float(np.min(np.linalg.eigvalsh(M)[:,0]))
    info=dict(initial_residual=float(np.max(e0)),residual=err,minimum_denominator=float(den.min()),minimum_hessian=positive,
        maximum_parameter=float(np.max(norm(c))),root_iterations=iteration+1,
        minimum_sampled_ball_criterion=float(suff.min()),angular_sites_passing_ball_criterion=int(np.sum(suff>0)),angles=len(c))
    return (c if err<2e-9 and positive>1e-9 and min(den)>.025 else None),info


def residual_columns(data,c,amplitude,align):
    v,vt,T,Tt=data.preference(amplitude,align)
    V=T+data.w[...,None]*c;Vt=Tt+data.wt[...,None]*c
    den=norm(V)
    if min(den.ravel())<.01:raise ArithmeticError('Independent integral passes close to zero')
    h=V/den[...,None];ht=(Vt-h*dot(h,Vt)[...,None])/den[...,None]
    dv=v[...,None]*h-data.X[1];da=vt[...,None]*h+v[...,None]*ht-data.X[3]
    z=data.w[:,0]==0;dv[z]=0;da[z]=0
    return dv,da


class Paths:
    def __init__(self,Y,reg,c,metric,window,nangle,order):
        self.Y=Y;self.L=float(Y.L);self.win=window
        if not 0<=window[0]<window[1]<window[2]<window[3]<=1:raise ValueError('Invalid hard collars')
        self.split=np.unique(np.r_[Y.x,window]);self.u=np.arange(nangle)*2*np.pi/nangle
        def quadrature(k):
            a,w=np.polynomial.legendre.leggauss(k);dx=np.diff(self.split)
            x=(self.split[:-1,None]+dx[:,None]*(a+1)/2).ravel();ww=(self.L*dx[:,None]*w/2).ravel()
            return Data(Y,reg,c,metric,x,self.u,window),ww
        self.coarse,self.w=quadrature(order);self.fine,self.weight=quadrature(order+3)
        self.nodes=Data(Y,reg,c,metric,Y.x,self.u,window)
    def construct(self,amplitude,align,height,modes):
        delta=np.array([0.,0.,height]);c,info=balance(self.coarse,self.w,delta,amplitude,align)
        self.last_parameters=c
        if c is None:return None,info
        Y=self.Y;dv,_=residual_columns(self.fine,c,amplitude,align)
        n=len(self.split)-1
        mass=np.sum((dv*self.weight[:,None,None]).reshape(n,-1,len(c),3),axis=1)
        full=np.concatenate((np.zeros((1,len(c),3)),np.cumsum(mass,axis=0)))
        closure=full[-1]-delta;info['independent_endpoint_residual']=float(np.max(norm(closure)))
        if info['independent_endpoint_residual']>1e-5:return None,info
        P=full[np.searchsorted(self.split,Y.x)].copy()
        V,A=residual_columns(self.nodes,c,amplitude,align)
        a,_,_,d=self.win;z=np.clip((Y.x-a)/(d-a),0.,1.);s,sp=smooth(z)
        spp=60*z*(1-z)*(1-2*z)/((d-a)*self.L)**2
        P-=s[:,None,None]*closure;V-=sp[:,None,None]*closure/((d-a)*self.L);A-=spp[:,None,None]*closure
        wleft=Y.x<=a;wright=Y.x>=d
        P[wleft]=0;P[wright]=delta;V[wleft|wright]=0;A[wleft|wright]=0
        fields=np.stack((P,V,A),axis=1);h=np.fft.rfft(fields,axis=2)/len(c)
        h[:,:,1:-1]*=2
        if len(c)%2:h[:,:,-1]*=2
        hi=min(len(Y.modes)-1,modes)
        if 2*hi>=len(c):raise ValueError('Variation exceeds the resolved positive-frequency band')
        k=np.arange(hi+1);N=Y.nodes.copy()
        for j in range(3):
            take=(k%2==(0 if j==2 else 1));ii=k[take];v=h[:,:,ii,j]
            N[:,:,ii,j]+=1j*v.imag if j==1 else v.real
        if not height:N[wright]=Y.nodes[wright]
        info['angular_tail_l1']=np.sum(abs(h[:,:,hi+1:]),axis=2).max(axis=(0,2)).tolist()
        info['cutoff_normalized_interval']=[float(a),float(d)]
        return Position(Y.x,Y.L,N),info
