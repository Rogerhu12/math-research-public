"""True endpoint two-jets on both hard pieces, actual annular metrics and both principal curvatures."""
from pathlib import Path
import sys,json
import numpy as np
from scipy.optimize import differential_evolution,minimize
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import pdist
from numpy.polynomial import Polynomial
import tube
import spherical as sphere
import old_bridge as old
I=np.eye(3)
def hermite(x):
    polys=[(1,0,0,-10,15,-6),(0,1,0,-6,8,-3),(0,0,.5,-1.5,1.5,-.5),
           (0,0,0,10,-15,6),(0,0,0,-4,7,-3),(0,0,0,.5,-1,.5),(0,0,0,64,-192,192,-64)]
    return np.array([[Polynomial(p).deriv(i)(x) for p in polys] for i in (0,1,2)])
def rigid(t):
    c,s=np.cos(t),np.sin(t)
    return np.array([[c,s,0.],[-s,c,0.],[0.,0.,1.]])
def array3(p,a,b):return np.stack((p,a,b))
def periodic(u,n,v,t):
    freq=n*u+t;cos=np.cos(freq);sin=np.sin(freq)
    return np.stack((cos[:,None]*v,-n*sin[:,None]*v,-n*n*cos[:,None]*v))
class Bridge:
    def __init__(self,data,rec,small,t,x,nu):
        tube.S,tube.H=(1.22,6.42) if small else (1.55,6.08)
        par=rec['controls'];T=rec['lower_yaw_rate']*t
        z0=np.array([0.,tube.DY,0.]);m=len(data['u']);base=np.rint(np.arange(nu)*m/nu).astype(int)
        shift=int(round(t*m/(2*np.pi)));actual=2*np.pi*shift/m
        assert abs(actual-t)<1.e-12
        ids=(base+shift)%m
        u,F,Fs,Fss,N=old.load_upper(data,ids,dict(scale=tube.L,height=tube.H))
        rot=rigid(-t)
        self.upper=[F@rot,-Fs@rot,Fss@rot]
        simple=rec.get('equator_only',False)
        if simple:
            u=2*np.pi*base/m;dr=np.c_[np.cos(u),np.sin(u),np.zeros(nu)];du=np.c_[-np.sin(u),np.cos(u),np.zeros(nu)]
            zero=np.zeros_like(dr)
            tip=dict(position=z0+tube.S*dr,angular=tube.S*du,second_angular=-tube.S*dr,
                     unit_meridian=zero+I[2],mixed=zero)
        else:
            _,_,_,_,_,_,tip,_=tube.tube(*par,4,nu)
        B=rigid(T)
        low=(tip['position']-z0)@B+z0
        self.lower=[array3(low,tip['angular']@B,tip['second_angular']@B),
                    array3(tip['unit_meridian']@B,tip['mixed']@B,tip['mixed']@B),np.zeros_like(self.upper[0])]
        if simple:self.lower[2]=array3(-dr/tube.S,-du/tube.S,dr/tube.S)@B
        u=2*np.pi*base/m
        self.u=u;self.x=x;self.H=hermite(x)
        shape=[periodic(u,0,v,0.) for v in I]
        radial=periodic(u,1,I[0],0.)+periodic(u,1,I[1],-np.pi/2)
        ortho=periodic(u,1,I[0],np.pi/2)+periodic(u,1,I[1],0.)
        shape.extend([radial,ortho,periodic(u,2,I[2],0.),periodic(u,2,I[2],-np.pi/2),
                      periodic(u,1,I[0],0.)-periodic(u,1,I[1],-np.pi/2)])
        self.shape=np.array(shape)
    def field(self,v):
        a,b,p,q=v[:4]
        L,T,U=self.lower;P,V,W=self.upper
        vals=np.stack((L,a*T,a*a*U+p*T,P,b*V,b*b*W+q*V,np.einsum('i,ibuc->buc',v[4:],self.shape)))
        F=[]
        for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            F.append(np.einsum('ks,kuc->suc',self.H[a],vals[:,b]))
        return np.array(F)
class ReturnBridge(Bridge):
    rings=[(110.,25.,6.317192879847008,-1.7609486760314572,2.154696127456324,1.2984745917572533,-.5405765836858816),
           (55.,25.,5.9610801129245266,2.9005647785342736,2.487670024778115,1.2417535829474982,-.4965548816155539)]
    def __init__(self,*args):
        super().__init__(*args)
        _,rec,small,t,x,_=args
        az,el,h,side,z,rad,ga=self.rings[rec['receiver']%2]
        az,el=np.deg2rad([az,el]);ee=np.array([np.cos(az)*np.cos(el),np.sin(az)*np.cos(el),np.sin(el)])
        f=np.array([-np.sin(az),np.cos(az),0.]);g=np.cross(ee,f);ce=h*ee+side*f+z*g
        R=rigid(-.45*t);self.ee=ee@R;self.f=f@R;self.g=g@R;self.ce=ce@R
        self.rad=rad;self.ga=ga;self.eps=1 if rec['receiver']==0 else -1
        self.mask=x<=.5;self.Ha=hermite(2*x[self.mask]);self.Hb=hermite(2*x[~self.mask]-1)
    def field(self,v):
        low,high,cl,ch,mid,curv,phase,d1,d2,z1,z2,stretch=v
        t=self.eps*self.u+phase
        U=np.cos(t)[:,None]*self.f+np.sin(t)[:,None]*self.g
        V=-np.sin(t)[:,None]*self.f+np.cos(t)[:,None]*self.g
        us=array3(U,self.eps*V,-U);e=np.zeros_like(us);e[0]=self.ee
        P=self.rad*us;P[0]+=self.ce
        T=self.eps*(np.cos(self.ga)*e-np.sin(self.ga)*us)
        N=np.cos(self.ga)*us+np.sin(self.ga)*e
        M=np.stack((P,mid*T,mid*mid*curv*N))
        A,B,C=self.lower;F,H,K=self.upper
        left=np.stack((A,low*B,low*low*C+cl*B));right=np.stack((F,high*H,high*high*K+ch*H))
        first=np.concatenate((left,M,(d1*us+z1*self.shape[2]+stretch*self.shape[5])[None]),axis=0)
        last=np.concatenate((M,right,(d2*us+z2*self.shape[2]+stretch*self.shape[5])[None]),axis=0)
        value=[]
        for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            p=np.einsum('ks,kuc->suc',self.Ha[a],first[:,b])
            q=np.einsum('ks,kuc->suc',self.Hb[a],last[:,b])
            value.append(2**a*np.concatenate((p,q),axis=0))
        return np.array(value)
def read(J):
    Y,A,B,U,V,W=J
    C=np.cross(B,A);area=np.linalg.norm(C,axis=-1);safe=np.maximum(area,1.e-12)
    N=C/safe[...,None]
    dot=lambda x,y:np.einsum('...i,...i->...',x,y)
    e=dot(A,A);f=dot(A,B);g=dot(B,B)
    l=dot(U,N);m=dot(V,N);n=dot(W,N)
    mean=(e*n-2*f*m+g*l)/(2*safe**2);K=(l*n-m*m)/safe**2
    k=abs(mean)+np.sqrt(np.maximum(0,mean**2-K))
    return area,N,k,np.stack((e,f,g),axis=-1)
def strain(g0,g):
    E,F,G=np.moveaxis(g0,-1,0);e,f,h=np.moveaxis(g,-1,0)
    det=np.maximum(E*G-F*F,1.e-16)
    md=.5*(E*h+G*e-2*F*f)/det
    return abs(md-1)+np.sqrt(np.maximum(0,md*md-(e*h-f*f)/det))
def balls(J,N,d):
    X=J[0].reshape(-1,3);n=N.reshape(-1,3)
    X0=np.r_[X-d*n,X+d*n];tree=cKDTree(X)
    lower=float(tree.query(X0)[0].min()-d)
    opp=float(cKDTree(X-d*n).query(X+d*n)[0].min()-2*d)
    return lower,opp
def complete_gates(J,N,upper,static_lower,rate,t):
    o=np.array([0.,tube.DY,0.]);rot=rigid(-rate*t)
    B=(J[0].reshape(-1,3)-o)@rot+o;BN=N.reshape(-1,3)@rot
    U,UN=upper;V,VN=static_lower
    gaps=[]
    for i,j,k in tube.pairs:
        y=B+i*BN;z=U+j*UN;v=V+j*VN
        ds=sphere.nearest(np.linalg.norm((y-o)[:,:2],axis=1),y[:,2],tube.S+j,1.,0.)
        a=min(float(np.min(ds)),float(cKDTree(z).query(y)[0].min()),float(cKDTree(v).query(y)[0].min()))
        gaps.append(a-k)
    C=np.concatenate((B-BN,U-UN,V-VN));C=C[ConvexHull(C).vertices]
    basin=sphere.far(np.linalg.norm((C-o)[:,:2],axis=1),C[:,2],tube.S-1,1.,0.)
    bound=2+max(float(pdist(C).max()),float(basin.max()),2*(tube.S-1))
    return gaps,bound
def design(b,seed):
    bounds=[(1.,13.),(1.,13.),(-18.,18.),(-18.,18.),(1.,13.),(-.98,.98),(-np.pi,np.pi),
            (-2.7,2.7),(-2.7,2.7),(-2.7,2.7),(-2.7,2.7),(-2.3,2.3)]
    def fun(v):
        area,_,k,g=read(b.field(v))
        return float(k.max()+.12*np.quantile(k,.92)+.5*np.mean(np.maximum(0.,.8-area)**2))
    sol=differential_evolution(fun,bounds,maxiter=45,popsize=5,seed=seed,polish=False)
    opt=minimize(fun,sol.x,method='Powell',bounds=bounds,options=dict(maxiter=22,xtol=.0004,ftol=.0004))
    return opt.x if opt.fun<sol.fun else sol.x
def run(data,disk,rows,small,selector,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    records=[]
    for path in Path(rows).rglob('true-returning-tube-candidates.json'):
        z=json.loads(path.read_text())
        records.extend(z['held'])
    passed=sorted((r for r in records if r['score']>=-.001),key=lambda r:r['remaining_weak_length'])
    if not passed:
        passed=[max(records,key=lambda r:r['score'])]
    base=passed[0] if small else dict(controls=[0.,0.,2.65,0.],lower_yaw_rate=0.,equator_only=True)
    base=dict(base,receiver=selector)
    x=np.linspace(0,1,17);nx=np.unique(np.r_[np.linspace(0,1,43),.009,.031,.969,.991]);m=48
    tube.S,tube.H=(1.22,6.42) if small else (1.55,6.08)
    PU,PN,_=tube.upper(disk,32,96,5,base['lower_yaw_rate'])
    if small:
        ll,ln,*_=tube.tube(*base['controls'],57,96);lower=(ll.reshape(-1,3),ln.reshape(-1,3))
    else:
        ll=np.array([[0.,tube.DY,-tube.S]]);lower=(ll,np.array([[0.,0.,-1.]]))
    summary=[];g0=None;v0=None
    with np.load(data) as f:
        for j,t in enumerate([0.,np.pi/8,np.pi/4,3*np.pi/8,np.pi/2]):
            b=ReturnBridge(f,base,small,t,x,24);c=ReturnBridge(f,base,small,t,nx,m)
            if j==0:v0=design(b,6704+71*small+selector)
            if j==0:v=v0
            elif kw>3.5:
                v=v0
            else:
                # Keep the true radial clock at the two hard seams. Each returned correction is an actual new world bridge.
                def cost(a):
                    V=v0.copy();V[7:]+=a;ar,N,k,g=read(b.field(V))
                    error=strain(gwork,g)
                    return float(np.max(error)+.15*np.quantile(error,.8)+.4*np.maximum(0.,k.max()-kw)**2)
                opt=minimize(cost,np.zeros(5),method='Powell',bounds=[(-2.6,2.6)]*5,
                             options=dict(maxiter=24,xtol=.0008,ftol=.0004))
                v=v0.copy()
                if opt.fun<cost(np.zeros(5)):v[7:]+=opt.x
            jw=b.field(v);aw,nw,kw0,gw=read(jw)
            J=c.field(v);area,N,k,g=read(J);sg=balls(J,N,1.)
            cross,di=complete_gates(J,N,(PU[j],PN[j]),lower,base['lower_yaw_rate'],t)
            if not j:gwork=gw;kw=kw0.max();g0=g
            st=strain(g0,g);ii=np.unravel_index(k.argmax(),k.shape)
            rec=dict(time=float(t),coeff=v.tolist(),area_min=float(area.min()),max_bend=float(k.max()),
                     max_gram=float(st.max()),work_gram=float(strain(gwork,gw).max()),focal_at=[float(nx[ii[0]]),float(2*np.pi*ii[1]/m)],
                     self_ordinary=sg[0],self_opposite=sg[1],all_hard_signed=cross,inside_ball_diameter=di)
            summary.append(rec)
            np.savez_compressed(out/f'true-closed-bridge-frame-{j}.npz',jets=J,normal=N,metric=g,
                                curvature=k,material_error=st,time=t,x=nx,u=c.u,coeff=v)
            (out/'actual-five-phase-bridge.json').write_text(json.dumps(dict(tube=base,frames=summary),separators=(',',':')))
            print('HEMISPHERE_WHOLE_BRIDGE',small,selector,j,json.dumps(rec,separators=(',',':')),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3],bool(int(sys.argv[4])),int(sys.argv[5]),Path(sys.argv[6]))