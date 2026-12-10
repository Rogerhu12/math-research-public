"""One position on both caps and the reflected waist. All metric and focal prices differentiate this same filling."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import ellipe,ellipeinc
from scipy.optimize import brentq

class Jet:
    def __init__(self,v,s=0,t=0,ss=0,st=0,tt=0):self.a=(v,s,t,ss,st,tt)
    def __add__(self,b):
        if not isinstance(b,Jet):return Jet(self.a[0]+b,*self.a[1:])
        return Jet(*(x+y for x,y in zip(self.a,b.a)))
    __radd__=__add__
    def __neg__(self):return Jet(*(-x for x in self.a))
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        if not isinstance(b,Jet):return Jet(*(x*b for x in self.a))
        x,xs,xt,xss,xst,xtt=self.a;y,ys,yt,yss,yst,ytt=b.a
        return Jet(x*y,xs*y+x*ys,xt*y+x*yt,xss*y+2*xs*ys+x*yss,xst*y+xs*yt+xt*ys+x*yst,xtt*y+2*xt*yt+x*ytt)
    __rmul__=__mul__
    def __pow__(self,n):
        if n==0:return Jet(1.)
        y=self
        for _ in range(n-1):y=y*self
        return y
    def comp(self,v,d,dd):
        _,s,t,ss,st,tt=self.a
        return Jet(v,d*s,d*t,d*ss+dd*s*s,d*st+dd*s*t,d*tt+dd*t*t)
    def cs(self):return self.comp(np.cos(self.a[0]),-np.sin(self.a[0]),-np.cos(self.a[0]))
    def sn(self):return self.comp(np.sin(self.a[0]),np.cos(self.a[0]),-np.sin(self.a[0]))
def S(t):return t**3*(10-15*t+6*t**2)
def cap_weights(s,width):
    q=np.minimum(s.a[0]/width,1.);z=Jet(q,(s.a[0]<width)/width)
    return 1-S(z),width*(z-6*z**3+8*z**4-3*z**5),width**2*.5*(z**2-3*z**3+3*z**4-z**5)
def spec(v,th):
    n=len(v);k=np.fft.rfftfreq(n,1/n);co=np.fft.rfft(v,axis=0)/n;co[1:-1]*=2
    D=np.exp(1j*th[:,None]*k[None,:]);return [np.real(D@((1j*k[:,None])**j*co)) for j in range(3)]
def jets_t(vec3):
    return [Jet(v[None,:],t=d[None,:],tt=h[None,:]) for v,d,h in zip(*(x.T for x in vec3))]
def sym(v):
    n=len(v);i=np.arange(n);return (v+v[-i%n]*[1,-1,1]+v[(n//2-i)%n]*[-1,1,1]+v[(i+n//2)%n]*[-1,-1,1])/4
class Meridian:
    def __init__(self,q,radii,A,z,beta):
        self.q=q;self.R=radii;self.angle=np.pi/2+beta;self.origin=np.array([A,z,0.]);self.start=np.pi/2-beta
        self.g,self.w=leggauss(16);self.G=np.array([self.part(i,q[i+1]) for i in range(len(q)-1)])
        self.table=self.origin+np.vstack((np.zeros(3),np.cumsum(self.G,axis=0)))
        self.length=self.table[-1,2]
    def rad(self,i,x):
        v=(x-self.q[i])/(self.q[i+1]-self.q[i]);return self.R[i]+(self.R[i+1]-self.R[i])*S(v)
    def part(self,i,b):
        a=self.q[i];w=self.w/2*(b-a)*self.angle;s=a+(self.g+1)/2*(b-a)
        th=self.start+self.angle*s;r=self.rad(i,s)
        return np.array([w@(r*np.cos(th)),w@(r*np.sin(th)),w@r])
    def eval(self,s):
        ans=[]
        for f in s:
            a=f*self.length;i=min(np.searchsorted(self.table[:,2],a,side='right')-1,len(self.q)-2);i=max(i,0)
            qi,qj=self.q[i:i+2]
            if f<=0:q0=qi
            elif f>=1:q0=qj
            else:q0=brentq(lambda v:self.table[i,2]+self.part(i,v)[2]-a,qi,qj,xtol=6e-15)
            q=self.table[i]+self.part(i,q0);th=self.start+self.angle*q0;v=self.length*np.array([np.cos(th),np.sin(th)])
            acc=self.length**2*np.array([-np.sin(th),np.cos(th)])/self.rad(i,q0);ans.append(np.stack((q[:2],v,acc)))
        arr=np.array(ans);return [Jet(arr[:,0,k,None],s=arr[:,1,k,None],ss=arr[:,2,k,None]) for k in [0,1]]
class Whole:
    def __init__(self,data):
        W=data['world'];self.par=data['parameters'];self.J=data['J'];self.l=self.par[0]*self.par[2];self.B=self.par[-1];self.period=None
        F=W[:,2:5];V=W[:,8:11];K=self.par[1]*(self.par[2]**self.par[3]-1)
        acc=-((K+W[:,1]**2)/W[:,0])[:,None]*W[:,11:14];self.fields=[sym(v) for v in (F,V,acc)]
        self.symerr=max(float(np.max(abs(v-w))) for v,w in zip(self.fields,(F,V,acc)))
        self.axes=[]
        for i,idx in enumerate([0,len(W)//4]):
            x=self.fields[0][idx];v=self.fields[1][idx];beta=np.arctan2(v[i],v[2]);self.axes.append(Meridian(data['q'],data['R'+str(i)],x[i],x[2],beta))
        self.H,self.L=data['HL']
    def angular(self,n,off):
        th=(np.arange(n)+off)*2*np.pi/n;co=np.cos(th);si=np.sin(th);a=.29*3.65;b=.29*.6;c=.29*1.04;v=np.hypot(a*si,b*co)
        sp=v+c*a*b/v**2;vs=(a*a-b*b)*co*si/v;P=4*a*ellipe(1-(b/a)**2)+2*np.pi*c;self.period=P
        S0=a*(ellipeinc(th+np.pi/2,1-(b/a)**2)-ellipe(1-(b/a)**2))+c*np.unwrap(np.arctan2(a*si,b*co))
        U=Jet((2*np.pi*S0/P)[None,:],t=(2*np.pi*sp/P)[None,:],tt=(2*np.pi*vs*(1-2*c*a*b/v**3)/P)[None,:])
        Xj,Vj,Aj=[spec(v,th) for v in self.fields]
        xA,yA=(self.fields[0][0,0],self.fields[0][len(self.fields[0])//4,1])
        z,z1,z2=[r[:,0]/xA+1j*r[:,1]/yA for r in Xj];et=np.unwrap(np.angle(z));et-=2*np.pi*np.round((et[0]-th[0])/(2*np.pi))
        eta=Jet(et[None,:],t=np.imag(z1/z)[None,:],tt=np.imag(z2/z-(z1/z)**2)[None,:])
        self.n=n;self.off=off;self.U=U;self.eta=eta;self.X,self.V,self.A=map(jets_t,(Xj,Vj,Aj))
        # Exact geometric waist and acceleration of the new polynomial bridge.
        tj=Jet(th[None,:],t=1);cs=tj.cs();ss=tj.sn();v0=b*b*cs**2+a*a*ss**2
        inv=v0.comp(1/np.sqrt(v0.a[0]),-.5*v0.a[0]**-1.5,.75*v0.a[0]**-2.5)
        N=[b*cs*inv,a*ss*inv,Jet(0.)];kapinv=(v0*inv*v0)*(1/(a*b))+c
        self.W=[a*cs+c*N[0],b*ss+c*N[1],Jet(0.)];self.A0=[self.par[1]*kapinv*x for x in N]
    def base(self,s,angleblend):
        sj=Jet(s[:,None],s=1);mix=S(sj)
        at=self.eta+(self.U-self.eta)*mix if angleblend else self.U
        C,Q=at.cs(),at.sn();corrected=[]
        for a in self.axes:
            R,Z=a.eval(s);rr,zz=a.table[-1,:2];blend=S(sj)
            corrected.append((R-blend*rr,Z-blend*(zz-self.H)))
        (rx,zx),(ry,zy)=corrected
        return [rx*C,ry*Q,zx*C**2+zy*Q**2]
    def cap(self,s,mode,width):
        sj=Jet(s[:,None],s=1);B=self.base(s,mode)
        h0,h1,h2=cap_weights(sj,width)
        oe=self.eta if mode else self.U;cs,si=oe.cs(),oe.sn()
        ax=[axis.eval(np.array([0.])) for axis in self.axes]
        basejets=[]
        for d in [0,1,3]:
            (rx,zx),(ry,zy)=ax
            basejets.append([cs*rx.a[d],si*ry.a[d],cs**2*zx.a[d]+si**2*zy.a[d]])
        ans=[b+h0*(x-b0)+h1*(self.L*v-b1)+h2*(self.L**2*a-b2) for b,x,v,a,b0,b1,b2 in zip(B,self.X,self.V,self.A,*basejets)]
        return self.pack(ans,len(s))
    def belt(self,s):
        sj=Jet(s[:,None],s=1);p=int(self.par[3]);l=self.l
        h=S(sj);w=1-sj;hd=-(w-6*w**3+8*w**4-3*w**5)
        out=[]
        for i,(w0,a0,x,v,a) in enumerate(zip(self.W,self.A0,self.X,self.V,self.A)):
            V0=float(i==2);bin0=w0+l*V0+(.5*l*l)*a0+l*l/((p+1)*(p+2))*(a-a0)
            bin1=l*V0+l*l*a0+l*l/(p+1)*(a-a0)
            out.append(w0+(l*V0)*sj+.5*l*l*sj**2*a0+l*l/((p+1)*(p+2))*sj**(p+2)*(a-a0)+h*(x-bin0)+hd*(l*v-bin1))
        return self.pack(out,len(s))
    def pack(self,ans,nr):
        return np.stack([np.stack([np.broadcast_to(v.a[j],(nr,self.n)) for v in ans],axis=-1) for j in range(6)])
def price(J,ut,r):
    X,Fs,Ft,Fss,Fst,Ftt=J;V=np.cross(Ft,Fs);sq=np.linalg.norm(V,axis=2);N=V/sq[:,:,None]
    dot=lambda a,b:np.einsum('...i,...i->...',a,b)
    e=dot(Fs,Fs);b=dot(Ft,Fs);c=dot(Ft,Ft);det=sq**2
    ii=-dot(Fss,N);ij=-dot(Fst,N);jj=-dot(Ftt,N)
    trace=(ii*c+jj*e-2*ij*b)/det;K=(ii*jj-ij**2)/det
    fc=.5*r*(abs(trace)+np.sqrt(np.maximum(0,trace**2-4*K)))
    b=b/ut;c=c/ut**2
    def avg(v):return np.mean(ut*v,axis=1,keepdims=True)/np.mean(ut)
    E,B,C=map(avg,(e,b,c));D=E*C-B**2
    tr=(C*e+E*c-2*B*b)/D;dp=(det/ut**2)/D
    up=.5*(tr+np.sqrt(np.maximum(0,tr*tr-4*dp)));low=dp/up
    return dict(diameter=2*float(np.linalg.norm(X,axis=2).max()),focal=float(fc.max()),minimum_support=float(dot(X,N).min()),K=[float(K.min()),float(K.max())],spectrum=[float(low.min()),float(up.max())],peak=list(map(int,np.unravel_index(np.argmax(fc),fc.shape))))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);rows=[]
    for sha in cfg['members']:
        less=next(f for f in inp.rglob('*.npz') if hashlib.sha256(f.read_bytes()).hexdigest()==sha)
        W=Whole(np.load(less));r=W.B/5
        for n,nr,off in cfg['grids']:
            W.angular(n,off);ut=W.U.a[2]
            samples=np.unique(np.r_[np.linspace(0,.9999,nr),*(a.table[:-1,2]/a.length for a in W.axes),*(.5*(a.table[:-1,2]+a.table[1:,2])/a.length for a in W.axes)])
            belt=price(W.belt(np.linspace(0,1,65)),ut,r)
            for mode,width in cfg['contacts']:
                cap=price(W.cap(samples,mode,width),ut,r)
                row=dict(input=sha,params=W.par.tolist(),symmetrization_error=W.symerr,grid=[n,len(samples),off],mode=mode,width=width,belt=belt,cap=cap,true_axis_lengths=[a.length for a in W.axes],axis_poles=[a.table[-1,:2].tolist() for a in W.axes])
                rows.append(row);print(json.dumps(row),flush=True)
    (out/'complete-two-axis-caps-on-the-stronger-elliptic-waists.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
