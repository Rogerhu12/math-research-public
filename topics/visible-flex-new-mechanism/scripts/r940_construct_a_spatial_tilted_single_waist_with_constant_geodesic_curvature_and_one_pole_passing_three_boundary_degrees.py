"""A doubly mirrored spatial collar with constant intrinsic geodesic curvature and one common north pole."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from scipy.integrate import quad,cumulative_simpson
from scipy.interpolate import CubicSpline
Q=np.pi/2
TAU=2*np.pi

def smooth5(v):
    t=np.clip(v,0.,1.)
    return t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2,60*t*(1-t)*(1-2*t)

def parameter(v,eps):
    t=np.clip(v,0.,1.);x=np.minimum(t,1-t);z=np.clip(x/eps,0.,1.)
    S=(eps*z**4*(2.5-3*z+z*z)+np.maximum(0.,x-eps))/(1-eps)
    return np.where(t>.5,1-S,S),smooth5(z)[0]/(1-eps)

class Source:
    def __init__(self,count=32768):
        self.rb=.345;self.w=.27;self.width=.335;self.lam=2.2
        self.beta=.115;self.incline=.115;self.vend=Q-self.w-.015
        self.r=.2948;self.a1=Q-self.w-self.width
        points=[self.a1,self.a1+.13*self.width,self.a1+.5*self.width,self.a1+.87*self.width,Q-self.w,self.vend]
        def integrate(fun):
            return quad(fun,0,Q,points=sorted(points),epsrel=2e-13,epsabs=2e-13,limit=150)[0]
        I=integrate(lambda x:self.shape(x)[0]*np.sin(x));J=integrate(lambda x:self.shape(x)[0]*np.cos(x))
        self.M=.8845/(I-J);self.major=self.rb+self.M*I;self.minor=self.rb+self.M*J
        a=np.unique(np.r_[np.linspace(0,Q,count+1),points])
        rho=self.rb+self.M*self.shape(a)[0];p=self.slope(a)[0]
        rows=np.stack((-rho*np.sin(a),rho*np.cos(a),rho*p,rho*np.hypot(1,p)),axis=1)
        D=cumulative_simpson(rows,x=a,axis=0,initial=0)
        D[:,0]+=self.major;D[:,2]-=D[-1,2]
        D[0,:2]=self.major,0;D[-1,:2]=0,self.minor
        self.P4=D[-1,-1];self.C=self.P4/Q;self.q=self.beta*self.C
        self.xi=CubicSpline(a,D,axis=0);self.angle=CubicSpline(D[:,-1],a)
    def shape(self,a):
        u,du=parameter((a-self.a1)/self.width,.13)
        return np.expm1(self.lam*u)/np.expm1(self.lam),self.lam*np.exp(self.lam*u)*du/(self.width*np.expm1(self.lam))
    def slope(self,a):
        f,df,ddf=smooth5(a/self.vend);df/=self.vend;ddf/=self.vend**2
        co=np.cos(a);si=np.sin(a);h=self.incline
        return -h*si*(1-f),-h*(co*(1-f)-si*df),h*(si*(1-f)+2*co*df+si*ddf)
    def at(self,theta,K=0.):
        """Return actual positive-azimuth outer X,T,V,N,k,m,n and a=Ck at uniform material theta."""
        theta=np.asarray(theta,float).reshape(-1)%TAU
        quadrant=(theta/Q).astype(int)%4;sign=np.where(quadrant%2==0,1.,-1.)
        t=theta-quadrant*Q;t=np.where(sign>0,t,Q-t)
        v=self.angle(np.clip(t*self.C,0,self.P4))
        f,df=self.shape(v);rho=self.rb+self.M*f;dlogrho=self.M*df/rho
        p,p1,p2=self.slope(v)
        G=1+p*p;A=G+p1*p1
        kappa=np.sqrt(A)/(rho*G**1.5)
        dk=(p*p1+p1*p2)/A-dlogrho-3*p*p1/G
        sb=-self.beta/kappa;cb=np.sqrt(1-sb*sb)
        k=kappa*cb;m=sign*(-sb*dk/(rho*np.sqrt(G)*cb)-(p+p2)/(rho*A))
        u=(m*m+K)/k
        cv=np.cos(v);sv=np.sin(v);tt=np.c_[-sv,cv,0*v];nh=np.c_[cv,sv,0*v];ez=np.c_[0*v,0*v,1+0*v]
        T=(tt+p[:,None]*ez)/np.sqrt(G)[:,None]
        nF=(-nh-(p*p1/G)[:,None]*tt+(p1/G)[:,None]*ez)*(np.sqrt(G/A)[:,None])
        B=np.cross(T,nF);N=-cb[:,None]*nF+sb[:,None]*B;V=sb[:,None]*nF+cb[:,None]*B
        refl=np.c_[np.where((quadrant==1)|(quadrant==2),-1.,1.),np.where(quadrant<2,1.,-1.),1+0*v]
        return dict(X=self.xi(v)[:,:3]*refl,T=T*refl*sign[:,None],V=V*refl,N=N*refl,k=k,m=m,n=u,a=self.C*k,
                    initial_normal_angle=quadrant*Q+np.where(sign>0,v,Q-v))
    def uniform(self,n,K=0.):
        theta=TAU*np.arange(n)/n
        return dict(theta=theta,C=self.C,q=self.q,**self.at(theta,K))
def dot(a,b):return np.einsum('ij,ij->i',a,b)
def crossc(a):
    b=np.roll(a,-1,axis=0)
    ed=b-a;d=dot(ed,ed);f=np.clip(-dot(a,ed)/np.maximum(d,1e-300),0,1)
    s=a[:,0]*b[:,1]-a[:,1]*b[:,0];n=np.count_nonzero((a[:,1]<=0)&(b[:,1]>0)&(s>0))-np.count_nonzero((b[:,1]<=0)&(a[:,1]>0)&(s<0))
    return dict(winding=int(n),area=float(s.sum()/2),min_polygon_distance=float(np.linalg.norm(a+f[:,None]*ed,axis=1).min()))
def test(src,R,H):
    e=np.sign(H);clock=1 if e>0 else -1
    X,T,V,N=[R[k][::clock] for k in ('X','T','V','N')];T=T*e;V=V*e;k=R['k'][::clock];m=R['m'][::clock]
    C=src.C;q=e*src.q;P=np.array([0.,0.,H]);p=X-P
    om=C*(k[:,None]*V-m[:,None]*T)-q*N;t=C*T-np.cross(om,X);tp=t+np.cross(om,P);d=-e*p[:,2];sig=dot(p,N)
    a=dot(p,T);b=dot(p,V);v=-C*a/d;U=-(C*e*V[:,2]+q*d)/sig
    G=crossc(tp[:,:2]*[1,e]);F=crossc(np.c_[e*om[:,2]-1,e*tp[:,2]]);conj=crossc(np.c_[v,U+1])
    Z=np.c_[om,t];B=Z.T@np.roll(Z,-1,axis=0);A=(B-B.T)/2
    W=np.array([-A[1,2],A[0,2],-A[0,1]]);S=np.trace(A[:3,3:])/2;AA=-e*A[3,4];ell=abs(H)*W+e*A[2,3:]-np.array([0.,0.,e*S])
    Y=X-src.r*N
    # At all v=0 crossings determine index changes for every regular horizontal level.
    ax=R['a'][::clock]
    ids=np.flatnonzero((a>0)!=(np.roll(a,-1)>0));events=[]
    ap=C-q*b-C*k*sig
    for i in ids:
        j=(i+1)%len(a);w=abs(a[i])/(abs(a[i])+abs(a[j]))
        events.append([float(-((1-w)*U[i]+w*U[j])),int(np.sign((1-w)*ap[i]+w*ap[j]))])
    events.sort()
    M=A[2,5];tc=(C*T-np.cross(om,X))[:,2]*e;order=np.argsort(tc)
    # An oriented closed level of t_z can be tested directly with the complete saved boundary arrays.
    tg=np.linalg.norm(np.diff(np.vstack((X,X[0])),axis=0),axis=1)
    return dict(H=H,rotation=F,translation=G,conjugate=conj,positive_crossing_events=events,
                S=float(S),A=float(AA),min_ball_height_room=float(abs(H)*S-AA-np.max(Y@ell)-src.r*np.linalg.norm(ell)),
                least_ball_S=float(S-np.max(Y@W)-src.r*np.linalg.norm(W)),
                collar_pole_support=float(np.min(sig-src.r*(1-e*N[:,2]))),
                two_ball_diameter=float(2*src.r+np.max(np.linalg.norm(Y-(P-np.array([0.,0.,e*src.r])),axis=1))),
                pole_chord_min=float(np.max(np.linalg.norm(p,axis=1))),positive_horizontal_support=float(dot(N[:,:2],p[:,:2]).min()))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True);src=Source()
    rows=[]
    for n in cfg['angles']:
        R=src.uniform(n);k,m=R['k'],R['m'];r=src.r
        lo=np.max(-k/r-m*m/(1+r*k));hi=np.min(k/r-m*m/(1-r*k))
        rows.append(dict(n=n,allowed_K=[float(lo),float(hi)],parabolic_focal=float(r*np.max(k+m*m/k)),
                         poles=[test(src,R,H) for H in cfg['heights']]))
    R=src.uniform(cfg['angles'][-1]);ff=out/'the-true-spatial-tilted-waist-with-constant-geodesic-curvature-and-its-Darboux-frame.npz'
    np.savez_compressed(ff,**R,quarter=src.P4,weak_arc=2*src.w*(src.rb+src.M),r=src.r)
    ans=dict(major=src.major,minor=src.minor,C=src.C,q=src.q,quarter=src.P4,seat=2*src.w*(src.rb+src.M),rows=rows,member=hashlib.sha256(ff.read_bytes()).hexdigest())
    (out/'all-poles-and-the-full-boundary-on-both-sides-of-the-spatial-waist.json').write_text(json.dumps(ans))
    print(json.dumps(dict(**{k:v for k,v in ans.items() if k!='rows'},fine=rows[-1])),flush=True)
if __name__=='__main__':main()
