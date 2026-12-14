"""Evaluate the meridional curvature required by the seventh metric.
Recompute all turning profiles while leaving the central curve unchanged."""
import r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion as physical
from r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion import (
  np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,memory,
  normop,err,whiten,basis,symmetric,pack,actual,whole,restore,
  dot,cross,contact,focal,limits,factor)
from itertools import chain

def loadfield(path):
    with np.load(path,allow_pickle=False) as p:
        return dict(knots=p["knots"].tolist(),angular=int(p["angular"])),p['y']

from scipy.interpolate import BSpline,CubicSpline
from scipy.integrate import cumulative_simpson
L=1.534398

class Map:
    def __init__(self,D,ref):
        self.phi=D.N.phi;self.radial=np.asarray(D.N.v)*D.N.L
        self.C=D.N.C
        self.scale=np.broadcast_to(D.lam,(len(self.radial),len(self.phi)))
        self.ref=ref
        v=ref[2,:2,0,:]
        a=ref[5,:2,0,:]
        speed=np.sqrt(np.sum(v*v,axis=0))
        arc=cumulative_simpson(speed*self.C,x=self.phi,initial=0.)
        f=L/arc[-1]
        self.s=arc*f
        self.u=speed*f
        self.du=f*np.sum(v*a,axis=0)/speed
        self.pairs=D.N.pairs
        self.n=960
        self.knots=(np.arange(self.n+7)-3)*L/self.n
        u,w=np.polynomial.legendre.leggauss(10)
        self.w=w/2
        self.dx=np.diff(self.s)
        self.ts=self.s[:-1,None]+self.dx[:,None]*(1+u[None,:])/2

    def changes(self,X,a):
        coeff=np.r_[-a[1],a,np.pi-a[-2]]
        h=BSpline(self.knots,coeff,3)
        alpha=h(self.s)
        k=h(self.s,1)
        angle=h(self.ts)
        x=np.r_[np.cumsum(((np.sin(angle)@self.w)*self.dx)[::-1])[::-1],0.]
        y=np.r_[0.,np.cumsum((np.cos(angle)@self.w)*self.dx)]
        tangent=np.stack([-np.sin(alpha),np.cos(alpha)])
        normal=np.stack([-np.cos(alpha),-np.sin(alpha)])
        P=[np.stack([x,y]),tangent*self.u,normal*(self.u**2*k)+tangent*self.du]
        alpha0=[P[i]-X[j,:2,0] for i,j in enumerate((0,2,5))]
        W=self.ref[1,2,0]-X[1,2,0]
        W1=self.ref[4,2,0]-X[4,2,0]
        W2=CubicSpline(self.phi,W1)(self.phi,1)/self.C
        return alpha0,[W,W1,W2],(x[0],y[-1])

    def update(self,X,change,r):
        P,W,end=change
        v=self.radial
        b=v/r
        u=np.maximum(0.,1.-b*b)
        c=[u**3,-6*b*u**2/r,(-6*u**2+24*b*b*u)/r**2]
        d=[v*c[0],c[0]+v*c[1],2*c[1]+v*c[2]]
        Y=X.copy()
        for j,(l,m) in enumerate(self.pairs):
            S=(self.C/self.scale)**m
            Y[j,:2]+=P[m][:,None,:]*c[l][None,:,None]*S
            Y[j,2]+=W[m][None,:]*d[l][:,None]*S
        return Y


saved_grid,parents=loadfield("fixed-seed.npz")
joint_grid,delta=loadfield("joint-caps.npz")
assert joint_grid==saved_grid and parents.shape==(6,36343)
assert delta.shape==(7,36343)
assert hashlib.sha256(delta.astype('<f8').tobytes()).hexdigest()=='9cacde20704050af847f6e90645f915dc656fb296ded10c3454888fe18ce1c2e'

def walk():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af)
    plan=[]
    for name in sys.argv[3:6]:plan.extend(json.loads(Path(name).read_text()))
    az,n,steps=map(int,sys.argv[6:9]);goal=float(sys.argv[9])*1.e-6
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    u=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(u.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    grid=dict(knots=[setup.sites[i] for i in fine],angular=40)
    base=np.load('belt-quartic.npz',allow_pickle=False)['x']
    assert base.shape==(285,5649) and hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
   
    repairs={}
    report("DATA",scale=float(setup.scale),sites=len(setup.sites),az=az,rad=n,steps=steps,
           total=sum(map(len,repairs.values())),seconds=time.monotonic()-start)
    assert len(setup.sites)==103 and az%240==0
   
   



    with np.load("positive-waist.npz",allow_pickle=False) as p:
        angles=p['p5000']
    assert steps==4 and angles.shape==(285,961)

    from scipy.optimize import isotonic_regression
    saved=None
    for count in [1920,4800,9600]:
        D=Domain(setup,setup.sites,count,1)
        V=basis(D,grid,False)
        y=V.X+V.apply(base[-1])
        coord=Map(D,y)
        p=coord.changes(y,angles[-1])
        w=basis(D,joint_grid,False).apply(delta[-1])
        H=coord.update(y,p,.14)+w
        X=H[1,:,0];Y=H[2,:,0]
        q=cross(Y,X)
        N=q/np.sqrt(dot(q,q))
        kt=dot(N,H[5,:,0])/dot(Y,Y)
        kn=dot(N,H[3,:,0])/dot(X,X)
        K=kt*kn
        assert abs(dot(X,Y)).max()<1.e-10
        assert abs(dot(N,H[4,:,0])).max()<1.e-9
        s=coord.s.copy()
        h=L/960
        R=.29866
        prefix=np.r_[-angles[:,1:2].T,angles.T,np.pi-angles[:,-2:-1].T]
        spline=BSpline(coord.knots,prefix,3)
        actual=spline(s,1)
        assert abs(abs(kt)-actual[:,-1]).max()<1.e-7
        inv=np.argsort(s)
        assert np.array_equal(inv,np.arange(count+1))
        need=R*abs(K)
        viol=need[:,None]-actual
        i,j=np.unravel_index(viol.argmax(),viol.shape)
        report('WAIST',count=count,k=[float(kt.min()),float(kt.max())],transverse=[float(kn.min()),float(kn.max())],
           K=[float(K.min()),float(K.max())],axis=[float(K[0]),float(K[-1])],
           positive=int(np.sum(K>0)),violated=int(np.sum(viol.max(axis=0)>0)),
           maximum=float(viol[i,j]),maximum_at=[float(s[i]),float(j/4.)],arc_turn=float(actual[i,j]),
           center_margin=float(-viol[:,-1].max()),first_max=float(viol[:,0].max()),total_need=float(np.trapezoid(need,s)))
        for margin in (.0,.0002,.001):
            floor=np.maximum(.005,need+margin)
            d=np.maximum(0,np.searchsorted(s,h*(np.arange(960)-1),side='left')-1)
            e=np.minimum(len(s),np.searchsorted(s,h*(np.arange(960)+2),side='right')+1)
            diff=h*np.array([floor[a:b].max() for a,b in zip(d,e)])
            assert diff.sum()<np.pi/2
            minimum=np.r_[0.,np.cumsum(diff)]
            target=angles-minimum
            fixed=np.pi/2-minimum[-1]
            modified=np.array([minimum+np.clip(isotonic_regression(a).x,0.,fixed) for a in target])
            modified[:,0]=0.;modified[:,-1]=np.pi/2
            modified[-1]=angles[-1]
            inc=np.diff(modified,axis=1)/h
            assert inc.min()>.004999 and inc.max()<3.339596
            G=BSpline(coord.knots,np.r_[-modified[:,1:2].T,modified.T,np.pi-modified[:,-2:-1].T],3)
            rest=G(s,1)-need[:,None]
            def loc(A):
                x0=np.sin(A)
                x1=np.cos(A)
                a=cumulative_simpson(x0,x=s,axis=0,initial=0.)
                b=cumulative_simpson(x1,x=s,axis=0,initial=0.)
                return a[-1]-a,b
            x,y1=loc(G(s));a,b=loc(spline(s))
            dist=np.hypot(x-a,y1-b)
            r,t=np.unravel_index(dist.argmax(),dist.shape)
            A0=np.minimum(s/R,np.pi/2-(minimum[-1]-np.interp(s,h*np.arange(961),minimum)))
            ideal=float(np.trapezoid(np.sin(A0)-np.cos(A0),s))
            report('PROFILE',count=count,margin=margin,excess=float(rest.min()),outer=float(rest[:,:-1].min()),
                turn=[float(inc.min()),float(inc.max())],need=float(diff.sum()),ideal=ideal,
                motion=float(dist[r,t]),where=[float(s[r]),float(t/4.)],
                change=float(abs(modified-angles).max()),first=float(dist[:,0].max()),
                first_chord=[float(x[0,0]),float(y1[-1,0]),float(x[0,0]-y1[-1,0])],
                minfirst=float(rest[:,0].min()),sec=time.monotonic()-start,memory=memory())
            if margin==.0002:saved=modified.copy()
            del x,y1,a,b,dist,rest
        del D,V,coord,y,H,w,X,Y,actual,viol
    path=Path('turning-budget.npz')
    np.savez(path,p5000=saved)
    report('HASH',sha=hashlib.sha256(path.read_bytes()).hexdigest(),
        digest=hashlib.sha256(saved.astype('<f8').tobytes()).hexdigest(),seconds=time.monotonic()-start)

if __name__=='__main__':walk()