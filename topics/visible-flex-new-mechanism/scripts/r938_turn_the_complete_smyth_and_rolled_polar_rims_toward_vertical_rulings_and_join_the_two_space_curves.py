"""Use the full spatial initial frames at both ends, then join two vertical ruled mouths."""
import numpy as np
from scipy.interpolate import BPoly
from scipy.special import comb,roots_legendre
from r938_construct_the_four_quadrant_smoothed_space_helix_and_its_true_flat_material_strip import mag,dot
from r938_connect_the_actual_translated_smyth_rim_to_a_nonplanar_flat_helical_waist_and_measure_the_full_world import quintic

def mul(s,v):return s[...,None]*v

def ramp(t,w):
    # Integrate a nonnegative curvature weight with two equal quintic end ramps.
    y=np.clip(t/w,0,1);z=np.clip((1-t)/w,0,1)
    def J(x):return x**4*(2.5+x*(-3+x))
    value=np.where(t<w,w*J(y),np.where(t>1-w,1-w-w*J(z),t-w/2))/(1-w)
    derivative=np.where(t<w,quintic(y)[0],np.where(t>1-w,quintic(z)[0],1.))/(1-w)
    return value,derivative

def evaluate_columns(poly,x,derivative=0):
    # One radial coordinate for every angle and every requested latitude.
    i=np.clip(np.searchsorted(poly.x,x,side='right')-1,0,len(poly.x)-2)
    h=poly.x[i+1]-poly.x[i];t=np.clip((x-poly.x[i])/h,0,1)
    c=poly.c[:,i,np.arange(x.shape[-1]),:]
    if derivative:
        for _ in range(derivative):c=(len(c)-1)*np.diff(c,axis=0)/h[None,...,None]
    n=len(c)-1
    out=np.zeros_like(c[0])
    for k,v in enumerate(c):out+=mul(comb(n,k)*t**k*(1-t)**(n-k),v)
    return out

class SpatialTurn:
    def __init__(self,X,T,A,vertical,rho,width,twist,u):
        T=T/mag(T)[:,None];A=A-mul(dot(A,T),T)
        self.rho=rho;self.vertical=vertical
        co=np.clip(vertical*T[:,2],-1,1);si=mag(T[:,:2]);theta=np.arctan2(si,co)
        if np.max(theta)>np.pi-.07:raise ValueError('Initial tangent approaches the antipode of the chosen vertical')
        with np.errstate(divide='ignore',invalid='ignore'):
            L=np.where(si>.0001,theta/si,1+theta**2/6+7*theta**4/360)
            Lp=np.where(si>.0001,(theta*co-si)/si**3,-1/3-2*theta**2/15)
        V=mul(L,T[:,:2]);Vs=mul(L,A[:,:2])+mul(Lp*vertical*A[:,2],T[:,:2])
        self.length=rho*np.hypot(theta,.025)/(1-width)
        # The rotation of the turning plane varies in the original material angle.
        # It vanishes with its first derivative at the actual hard edge.
        motion=twist*np.sin(2*u+.37)
        def tangent(t):
            h,hp=ramp(t,width)
            g,gp,_=quintic(np.clip(t/width,0,1))
            W=mul(1-h,V)+mul(self.length*t*(1-g),Vs)
            Wt=mul(-hp,V)+mul(self.length*(1-g-t*gp/width),Vs)
            blend,bp,_=quintic(t);yaw=motion*blend;yp=motion*bp
            def rot(a):
                return np.stack((np.cos(yaw)*a[...,0]-np.sin(yaw)*a[...,1],
                                 np.sin(yaw)*a[...,0]+np.cos(yaw)*a[...,1]),axis=-1)
            W=rot(W);Wt=rot(Wt)+mul(yp,np.stack((-W[...,1],W[...,0]),axis=-1))
            a=mag(W);c=np.cos(a);s=np.sinc(a/np.pi);ip=dot(W,Wt)
            with np.errstate(divide='ignore',invalid='ignore'):
                b=np.where(a>1e-4,(c-s)/a**2,-1/3+a*a/30)
            t3=np.concatenate((mul(s,W),(vertical*c)[...,None]),axis=-1)
            t3p=np.concatenate((mul(s,Wt)+mul(b*ip,W),(-vertical*s*ip)[...,None]),axis=-1)
            return t3,t3p
        knots=np.unique(np.r_[np.linspace(0,1,49),np.linspace(0,width,9),np.linspace(1-width,1,9)])
        h=np.diff(knots);g,w=roots_legendre(9)
        nodes=(knots[:-1,None]+knots[1:,None]+h[:,None]*g)/2
        t3,_=tangent(nodes[:,:,None]);inc=np.einsum('ijua,j,i,u->iua',t3,w,h/2,self.length)
        positions=np.concatenate((X[None,:,:],X[None,:,:]+np.cumsum(inc,axis=0)),axis=0)
        t3,t3p=tangent(knots[:,None]);d=mul(self.length,t3);dd=mul(self.length,t3p)
        self.curve=BPoly.from_derivatives(knots,np.stack((positions,d,dd),axis=1))
        self.terminal=positions[-1]
        self.range=[float(theta.min()),float(theta.max())]
        self.initial_tangent_error=float(np.max(mag(t3[0]-T)))
        self.initial_curvature_error=float(np.max(mag(t3p[0]/self.length[:,None]-A)))
    def at(self,t):
        return tuple(evaluate_columns(self.curve,t,j) for j in range(3))

class VerticalWorld:
    def __init__(self, left, right, angles, north_radius,south_radius,width,twist,middle_bulge):
        self.angles=angles;self.n=len(angles)
        self.north=SpatialTurn(left[0],left[1],left[3],-1,north_radius,width,twist,angles)
        self.south=SpatialTurn(right[0],-right[1],right[3],1,south_radius,width,-twist,angles)
        a=self.north.terminal;b=self.south.terminal;self.a=a;self.b=b
        self.D=b[:,:2]-a[:,:2];self.G=a[:,2]-b[:,2]
        if min(self.G)<=.015:raise ValueError('Upper and lower vertical terminal rings do not have a common order')
        self.side=middle_bulge*(a[:,:2]+b[:,:2])/np.maximum(mag(a[:,:2]+b[:,:2])[:,None],1e-9)
        self.mid_knots=np.linspace(0,1,193)
        gx,gw=roots_legendre(9);kn=self.mid_knots;h=np.diff(kn)
        t=(kn[:-1,None]+kn[1:,None]+h[:,None]*gx)/2
        s=mag(self.middle(t[:,:,None])[1])
        self.mid_arc=np.vstack((np.zeros(self.n),np.cumsum(np.einsum('iju,j,i->iu',s,gw,h/2),axis=0)))
        self.total=self.north.length+self.mid_arc[-1]+self.south.length
        self.L=float((np.min(self.total)+np.max(self.total))/2)
        if min(self.L+1.875*(self.total-self.L))<=.05:raise ValueError('The common end clock lost positivity')
    def middle(self,q):
        g,gp,gpp=quintic(q)
        v=q*(1-q);vp=1-2*q
        h=64*v**3;hp=192*v*v*vp;hpp=384*v*vp*vp-384*v*v
        A=self.a;D=self.D;G=self.G;b=self.side
        x=A[:,:2]+mul(g,D)+mul(h,b);y=mul(gp,D)+mul(hp,b);a=mul(gpp,D)+mul(hpp,b)
        return (np.concatenate((x,(A[:,2]-q*G)[...,None]),axis=-1),
                np.concatenate((y,np.broadcast_to(-G,q.shape[:-1]+(self.n,))[...,None]),axis=-1),
                np.concatenate((a,np.zeros_like(y[...,:1])),axis=-1))
    def position_nodes(self,x):
        x=np.asarray(x)[:,None];w,wp,wpp=quintic(x);diff=self.total-self.L
        arc=self.L*x+diff*w;velocity=self.L+diff*wp;acc=diff*wpp
        un=np.clip(arc/self.north.length,0,1);us=np.clip((self.total-arc)/self.south.length,0,1)
        inside=np.clip(arc-self.north.length,0,self.mid_arc[-1])
        y=np.column_stack([np.interp(inside[:,j],self.mid_arc[:,j],self.mid_knots) for j in range(self.n)])
        # Invert the actual remaining part of the one quadrature cell. The full
        # stored primitive provides the start value, with no derivative of interp.
        k=np.clip(np.searchsorted(self.mid_knots,y,side='right')-1,0,len(self.mid_knots)-2)
        q0=self.mid_knots[k];base=self.mid_arc[k,np.arange(self.n)];g,w=roots_legendre(5)
        for _ in range(3):
            h=y-q0;nodes=q0[None,...]+(1+g[:,None,None])*h[None,...]/2
            piece=h*np.einsum('i,iju->ju',w,mag(self.middle(nodes)[1]))/2
            y=np.clip(y-(base+piece-inside)/mag(self.middle(y)[1]),q0,self.mid_knots[k+1])
        qm,q1,q2=self.middle(y);sp=mag(q1);Tm=q1/sp[...,None]
        Am=(q2-mul(dot(Tm,q2),Tm))/sp[...,None]**2
        n,np1,np2=self.north.at(un);s,sp1,sp2=self.south.at(us)
        ln=self.north.length[:,None];ls=self.south.length[:,None]
        maskn=(arc<=self.north.length)[...,None];masks=(arc>=self.total-self.south.length)[...,None]
        choose=lambda N,M,S:np.where(maskn,N,np.where(masks,S,M))
        X=choose(n,qm,s);T=choose(np1/ln,Tm,-sp1/ls);A=choose(np2/ln**2,Am,sp2/ls**2)
        return X,mul(velocity,T),mul(velocity**2,A)+mul(acc,T)
    def representation(self,x,u):
        # A common finite angular trigonometric interpolant at every x. World
        # derivatives in x are obtained from exactly these position nodes.
        arrays=self.position_nodes(x);m=self.n;phase=np.exp(1j*np.outer(np.arange(m//2+1),u))
        k=np.arange(m//2+1);factor=np.full(len(k),2./m);factor[0]=1./m
        if m%2==0:factor[-1]=1./m
        def derive(A,j):
            c=np.fft.rfft(A,axis=1)
            return np.einsum('xkd,ku->xud',c,((1j*k)**j*factor)[:,None]*phase,optimize=True).real
        X,T,A=arrays
        return derive(X,0),derive(T,0),derive(X,1),derive(A,0),derive(T,1),derive(X,2)
