"""Finite new planar geodesic waist, its root-defined perimeter correction, and its full Gauss two-jet."""
import numpy as np
from fractions import Fraction as Q
from scipy.optimize import brentq

def raw_constants(ref,nu):
    u=2*np.pi*np.arange(nu)/nu;get=lambda a,b:ref.at([0.],u,a,b)[:,0]
    S,V,SV,Vtt=get(1,0),get(0,1),get(1,1),get(2,1);w=np.linalg.norm(V,axis=0)
    dot=lambda a,b:np.sum(a*b,axis=0)
    r=w.mean();Et=(dot(S,S)*w).mean()/r
    rtt=((dot(SV,SV)+dot(V,Vtt))/w-dot(V,SV)**2/w**3).mean()
    return float(r),float(np.sqrt(Et)/ref.l),float(-rtt/(r*Et))

def coefficients(R,lamb,K=26,N=20,m=2048):
    # Fejer20 is used only to form an actual finite positional curve. It receives its own curvature test.
    u=2*np.pi*np.arange(m)/m;n=np.arange(1,N+1)
    a,b=3.78*R,.6109583333333333*R;f=(1-b)/(a-b)
    ak=(a-b)*np.sin(np.pi*n*f)/(np.pi*n*n)*(1-n/(N+1))
    phi=u+lamb*(ak@np.sin(2*n[:,None]*u))
    k=np.arange(1,K+1,2);cy=-2*np.mean(np.cos(phi)*np.cos(k[:,None]*u),axis=1)/k
    cz=2*np.mean(np.sin(phi)*np.sin(k[:,None]*u),axis=1)/k
    yp=(k*cy)@np.cos(k[:,None]*u);zp=-(k*cz)@np.sin(k[:,None]*u)
    scale=R/np.hypot(yp,zp).mean()
    return scale*cy,scale*cz

def determinant_bound(cy,cz):
    # t=tan(u/2) in [0,1] covers one symmetry quadrant. Each determinant value is rational.
    n=256
    def normbound(d):
        return sum((2*j+1)**d*max(abs(y),abs(z)) for j,(y,z) in enumerate(zip(cy,cz)))
    Dmin=None
    for i in range(n+1):
        t=Q(i,n);C=(1-t*t)/(1+t*t);S=2*t/(1+t*t);a,b=C,S;c2=C*C-S*S;s2=2*C*S
        yp=zp=ypp=zpp=Q(0)
        for j,(y,z) in enumerate(zip(cy,cz)):
            k=2*j+1;yp+=k*y*a;zp-=k*z*b;ypp-=k*k*y*b;zpp-=k*k*z*a
            a,b=a*c2-b*s2,b*c2+a*s2
        D=yp*zpp-zp*ypp;Dmin=D if Dmin is None else min(Dmin,D)
    # |D0'|<=A1*A3 and nearest-angle distance <=1/n. The correction contributes c*cross+c*c.
    return Dmin-normbound(1)*normbound(3)/n-(normbound(1)+normbound(2))/40

def make_recipe(ref,sha):
    R,v,K0=raw_constants(ref,2048);modes=np.arange(1,27,2)
    def gap(lamb):
        y,z=coefficients(R,lamb);return z.sum()+y@np.sin(modes*np.pi/2)
    lam=brentq(lambda x:gap(x)-.52,.75,1.,xtol=1.e-14)
    y,z=coefficients(R,lam);roundq=lambda x:Q(round(x*2**46),2**46)
    y,z=[list(map(roundq,V)) for V in (y,z)]
    axis=sum(z)+sum(a*(1 if j%2==0 else -1) for j,a in enumerate(y));factor=Q(13,25)/axis
    cy=[a*factor for a in y];cz=[a*factor for a in z]
    monotone=min(-cy[0],cz[0])-sum((2*j+1)*max(abs(cy[j]),abs(cz[j])) for j in range(1,len(cy)))
    if monotone<=Q(1,25):raise ValueError('failed exact monotonicity bound')
    detlower=determinant_bound(cy,cz)
    if detlower<=0:raise ValueError('failed all-angle rational convexity check')
    recipe=dict(reference_sha256=sha,axis_target='13/25',fejer_order=20,phase_gain=lam,monotone_radius_dot_lower=str(monotone),determinant_lower=str(detlower),
                gamma_y=list(map(str,[q*factor for q in y])),gamma_z=list(map(str,[q*factor for q in z])),
                speed_polynomial=str(roundq(v)),lift_end='1/5')
    w=Waist(ref,recipe,2048,projection=False);u=np.arange(2048)*2*np.pi/2048
    true=w.world(u)[1][0]
    fc=np.fft.rfft(true,axis=1)/len(u)
    recipe['acc_y']=[str(roundq(-2*fc[0,k].imag)) for k in modes]
    recipe['acc_z']=[str(roundq(2*fc[1,k].real)) for k in modes]
    return recipe

class Waist:
    def __init__(self,ref,recipe,nu,projection=True):
        self.recipe=recipe;self.L=ref.l;self.r,self.v,self.K=raw_constants(ref,nu)
        self.modes=np.arange(1,27,2);self.base=np.array([[float(Q(a)) for a in recipe[n]] for n in ('gamma_y','gamma_z')])
        self.vq=float(Q(recipe['speed_polynomial']));self.end=float(Q(recipe['lift_end']))
        u=2*np.pi*np.arange(nu)/nu;g=self.trig(self.base,u,1)
        tangent=np.stack((-np.cos(u),-np.sin(u)))
        def error(c):return np.linalg.norm(g+c*tangent,axis=0).mean()-self.r
        if not np.all(np.sum(g*tangent,axis=0)>.04):raise ValueError('radius correction lost its monotone bracket')
        self.c=brentq(error,-.025,.025,xtol=5e-15)
        self.curve=self.base.copy();self.curve[0,0]-=self.c;self.curve[1,0]+=self.c
        if projection:self.acc=np.array([[float(Q(a)) for a in recipe[n]] for n in ('acc_y','acc_z')])
    def trig(self,co,u,d):
        k=self.modes;phase=k[:,None]*np.asarray(u)+d*np.pi/2
        return np.stack(((co[0]*k**d)@np.sin(phase),(co[1]*k**d)@np.cos(phase)))
    def world(self,u):
        g=[self.trig(self.curve,u,d) for d in range(5)];v,a,b,c=g[1:]
        dot=lambda x,y:np.sum(x*y,axis=0);det=lambda x,y:x[0]*y[1]-x[1]*y[0]
        rot=lambda x:np.stack((-x[1],x[0]))
        A=dot(v,v);Ap=2*dot(v,a);App=2*(dot(a,a)+dot(v,b))
        D=det(v,a);Dp=det(v,b);Dpp=det(a,b)+det(v,c)
        if np.min(D)<=0:raise ValueError('the actual truncated curve is not positively curved')
        f=A/D;fp=(Ap-f*Dp)/D;fpp=(App-f*Dpp-2*fp*Dp)/D
        C=self.v**2*self.K;W=[C*f*rot(v),C*(fp*rot(v)+f*rot(a)),C*(fpp*rot(v)+2*fp*rot(a)+f*rot(b))]
        return g,W,D/A**1.5
    def lift(self,t,u):
        t=np.atleast_1d(t);u=np.asarray(u);s=self.L*t;T=self.L*self.end
        q=np.clip((s-T/4)/(.75*T),0,1);chi=1-q**3*(10-15*q+6*q*q)
        chi1=-30*q*q*(1-q)**2/(.75*T);chi2=-60*q*(1-q)*(1-2*q)/(.75*T)**2
        g,W,_=self.world(u);C=[g[i]-self.trig(self.base,u,i) for i in range(3)]
        H=[W[i]-self.trig(self.acc,u,i) for i in range(3)]
        # Separate reference-defined transcendental quantities from the saved finite rational polynomial.
        out=[]
        for d,e in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
            C0=np.zeros((3,len(t),len(u)));C1=C0.copy();C2=C0.copy()
            C0[1:]=C[e][:,None,:]+.5*s[None,:,None]**2*H[e][:,None,:]
            C1[1:]=s[None,:,None]*H[e][:,None,:];C2[1:]=H[e][:,None,:]
            if e==0:C0[0]=(self.v-self.vq)*s[:,None];C1[0]=self.v-self.vq
            if d==0:out.append(chi[None,:,None]*C0)
            elif d==1:out.append(chi1[None,:,None]*C0+chi[None,:,None]*C1)
            else:out.append(chi2[None,:,None]*C0+2*chi1[None,:,None]*C1+chi[None,:,None]*C2)
        return np.array(out)
