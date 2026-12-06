"""Connect the actual upper and reflected lower curved disk sides by both complete rectifying returns."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp, cumulative_simpson
from scipy.optimize import root, brentq
from scipy.spatial import ConvexHull, cKDTree
from scipy.spatial.distance import cdist
import r940_evaluate_a_whole_flat_outer_annulus_and_four_planar_open_seats_on_a_finitely_bending_mixed_curvature_translation_disk as disk

P=np.tanh(.99*3.2)
WIDTH=1.12
LIMIT=.985
FRACTION=.1
SLACK=.025
TRUE_HALF_LENGTH=7.04
YLIM=brentq(lambda y:((3.27-P*disk.planar_generator(np.array(y),.85,.3,.004/.3)[1])/3.3)**128+y**128-1,.97,1.)
GL,GW=np.polynomial.legendre.leggauss(14)
EYE=np.array([0.,1.,0.])
ZDOWN=np.array([0.,0.,-1.])
RZ=np.array([1.,1.,-1.])
RY=np.array([1.,-1.,1.])

def mul(x,V):
    return np.asarray(x)[...,None]*V

def h(v):
    v=np.clip(v,0,1)
    return v**3*(10+v*(-15+6*v))

def hp(v):
    v=np.clip(v,0,1)
    return 30*v*v*(1-v)**2

def wave(x):
    j=np.minimum(x,1-x)/FRACTION
    return h(j),hp(j)*np.where(x<.5,1.,-1.)/FRACTION

def native(y,lam):
    by,f,b,q,_,qp=disk.planar_generator(y,.85,.3,.004/(.3*lam))
    q=q*lam;qp=qp*lam;f=f*lam
    m=np.sqrt(lam**-2-P**2);p=np.sqrt(1-(P*q)**2);a,z,c,s,*_=disk.planar_generator(np.array(3.27),3.2,.99,lam)
    L=np.array([c,0,s]); n=np.array([-s,0,c]); B=np.array([a,0,z])+mul(by,EYE)+mul(m*f,n)
    T=(mul(b,EYE)+mul(m*q,n))/p[...,None]
    N=(mul(b,n)-mul(m*q,EYE))/p[...,None]
    return B,T,N,np.broadcast_to(L,B.shape),m*qp/(b*p**3),p

def integrate_frame(A,U,R0,dense):
    def ode(x,j):
        T,D,H=j.reshape(3,3);g=U*wave(x)[0]
        return A*np.stack([D,-T+g*H,-g*D]).ravel()
    y=R0.ravel();parts=[]
    for a,b in [(0,FRACTION),(FRACTION,1-FRACTION),(1-FRACTION,1)]:
        sol=solve_ivp(ode,(a,b),y,method='DOP853',rtol=3e-12,atol=1e-13,dense_output=dense)
        if not sol.success:raise ArithmeticError(sol.message)
        y=sol.y[:,-1];parts.append(sol)
    return y.reshape(3,3),parts

class Half:
    def __init__(self,lam,W,H):
        self.lam,self.W,self.H=lam,W,H
        self.start,T,N,B,_,_=native(np.array(YLIM),lam)
        self.R0=np.array([T,-N,-B])
        U=(ZDOWN@(-B))/(1-ZDOWN@T)
        A=np.arccos(np.clip((1+U**2)*(ZDOWN@T)-U**2,-1,1))/np.sqrt(1+U**2)
        def residual(v):return integrate_frame(*v,self.R0,False)[0][0,:2]
        ans=root(residual,[A,U],tol=1e-10)
        self.A,self.U=ans.x
        self.Rend,self.parts=integrate_frame(*ans.x,self.R0,True)
        self.endpoint_error=float(np.linalg.norm(self.Rend[0]-ZDOWN))
        if self.endpoint_error>2e-9:raise ArithmeticError(('terminal orientation root',ans.message,ans.x,self.Rend))
        cut=brentq(lambda t:h(t)-FRACTION,0,1)
        self.cuts=np.array([0,cut,.5,1-cut,1])
        self.displacement=np.zeros(4)
        for a,b in zip(self.cuts[:-1],self.cuts[1:]):self.displacement+=self.integral(a,b)
        L=self.displacement[3];D=self.start[2]-disk.HEIGHT
        self.first=(H-L-D-self.displacement[2])/(1+T[2])
        self.last=H-self.first-L
        if min(self.first,self.last)<0:raise ArithmeticError(('nonnegative straight lengths',self.first,self.last))
    def vector(self,v):
        v=np.asarray(v);x=h(v);Rt=np.empty((*v.shape,3,3))
        for j,cond in enumerate([x<=FRACTION,(x>FRACTION)&(x<1-FRACTION),x>=1-FRACTION]):
            if np.any(cond): Rt[cond]=self.parts[j].sol(x[cond]).T.reshape(-1,3,3)
        psi,psip=wave(x);q=self.U*psi; dq=self.U*psip*hp(v)
        lr=(1+q*q)*self.A*hp(v)/LIMIT+self.W*abs(dq)+SLACK
        return Rt,-q,-dq/lr,-self.A*hp(v)/lr,lr
    def integral(self,a,b):
        x=(a+b)/2+(b-a)*GL/2
        R,_,_,_,lr=self.vector(x)
        return (b-a)/2*np.einsum('n,ni->i',GW,np.column_stack([R[:,0],np.ones(len(x))])*lr[:,None])
    def points(self,n):
        t=np.unique(np.r_[np.linspace(0,1,n+1),self.cuts]);Npts=len(t)
        R,u,du,k,lr=self.vector(t)
        val=np.zeros((Npts,4))
        for j,(l,r) in enumerate(zip(t[:-1],t[1:])):val[j+1]=val[j]+self.integral(l,r)
        T,D,H=np.moveaxis(R,1,0)
        X=self.start+self.first*self.R0[0]+val[:,:3];l=self.first+val[:,3]
        # Directly measure the quadrature and endpoint plane before reflecting.
        gap=float(abs((X[-1]+self.last*ZDOWN)[2]-disk.HEIGHT))
        self.integral_error=float(abs(val[-1]-self.displacement).max())
        def straight(X,T,D,H,length,offset,start):
            s=np.linspace(0,length,max(2,int(np.ceil(length/.025))+1));s=s[:-1] if start else s[1:]
            unit=np.ones((len(s),1));zero=np.zeros(len(s))
            return [offset+s,X+mul(s,T),unit*T,-unit*D,-unit*H,zero,zero,zero]
        a=straight(self.start,*self.R0,self.first,0,True)
        b=straight(X[-1],ZDOWN,self.Rend[1],self.Rend[2],self.last,l[-1],False)
        mid=[l,X,T,-D,-H,k,u,du]
        return [np.concatenate([i,j,k]) for i,j,k in zip(a,mid,b)],gap

def rev(data,R,mirror_z):
    l,X,T,N,B,k,u,du=data;X=X[::-1]*R
    if mirror_z:X=X+[0,0,2*disk.HEIGHT]
    return [l[-1]-l[::-1],X,-T[::-1]*R,N[::-1]*R,B[::-1]*R,k[::-1],-u[::-1],du[::-1]]

def join(parts):
    out=[];d=0.
    for j,row in enumerate(parts):
        row=list(row);src=row[0];row[0]=src+d
        out.append([v[(1 if j else 0):] for v in row])
        d+=src[-1]
    return [np.concatenate(col) for col in zip(*out)]

def disk_obstacles(lam):
    y=np.unique(np.r_[np.linspace(-1,1,101),np.linspace(-.87,-.85,9),np.linspace(.85,.87,9),-YLIM,YLIM])
    f=disk.planar_generator(y,.85,.3,.004/.3)[1];xmax=3.3*np.maximum(1-y**128,0)**(1/128)
    x=-xmax[:,None]+(xmax+np.minimum(xmax,3.27-P*f))[:,None]*np.linspace(0,1,153)
    W,N=disk.cartesian(x,y[:,None],lam)
    X=W[...,0,:].reshape(-1,3);N=N.reshape(-1,3)
    cyl,cn=disk.cylinder(np.linspace(-.2,.2,13)[:,None],np.linspace(0,2*np.pi,159,endpoint=False)[None,:])
    return dict(upper=(X,N),lower=(X*RZ+[0,0,2*disk.HEIGHT],N*RZ),receiver=(cyl[...,0,:].reshape(-1,3),cn.reshape(-1,3)))

def ordered(source,target):
    X,N=source;Y,_=target;tr=cKDTree(Y);rows=[]
    for sig in [-1.,1.]:
        d,ids=tr.query(X+sig*N)
        j=int(np.argmin(d));i=int(ids[j])
        rows.append(dict(sign=sig,excess=float(1-d[j]**2),source_index=j,foot_index=i,chord=float(np.linalg.norm(X[j]-Y[i])),
            source=X[j].tolist(),target=Y[i].tolist(),normal=N[j].tolist()))
    return rows

def actual(lam,w,H,out):
    a=Half(lam,w,H);inter,gap=a.points(193)
    y=np.unique(np.r_[np.linspace(-YLIM,YLIM,221),np.arange(.85,.87001,.0005),-np.arange(.85,.87001,.0005)])
    X,T,N,B,k,p=native(y,lam)
    # Fixed arclength of the hard portion. Each interval is Gauss integrated in the native material chart.
    nodes=(y[:-1]+y[1:])[:,None]/2+np.diff(y)[:,None]/2*GL
    pp=native(nodes,lam)[-1]
    ell=np.r_[0,np.cumsum(np.diff(y)/2*(pp@GW))]
    zero=np.zeros(len(y));hard=[ell,X,T,N,B,k,zero,zero]
    connector=join([inter,rev(inter,RZ,True)])
    closed=join([hard,connector,rev(hard,RZ,True),rev(connector,RY,False)])
    l,X,T,N,B,k,u,du=closed
    normgap=float(np.linalg.norm(N[0]-N[-1]));pointgap=float(np.linalg.norm(X[0]-X[-1]))
    s=np.linspace(0,w,43)[:,None]
    d=1+s*du
    if np.min(d)<=0:raise ArithmeticError(('material inverse folded',float(d.min())))
    U=B+u[:,None]*T
    Y=X+s[...,None]*U
    Wjet=np.stack([Y,np.broadcast_to(B,Y.shape),np.broadcast_to(T,Y.shape),mul(k*u*u/d,N),mul(-k*u/d,N),mul(k/d,N)])
    gerr=max(float(abs(np.sum(T*B,axis=1)).max()),float(abs(np.sum(T*T,axis=1)-1).max()),float(abs(np.sum(B*B,axis=1)-1).max()))
    curvature=k*(1+u*u)/d
    Nout=np.broadcast_to(-N,Y.shape).reshape(-1,3)
    band=(Y.reshape(-1,3),Nout);obs=disk_obstacles(lam)
    pairs={'band_to_band':ordered(band,band)}
    for name,target in obs.items():
        pairs['band_to_'+name]=ordered(band,target);pairs[name+'_to_band']=ordered(target,band)
    diam=None
    if lam==1.:
        cloud=np.row_stack([j[0] for j in [band,*obs.values()]])
        hull=cloud[ConvexHull(cloud).vertices];diam=0.
        for i in range(0,len(hull),200):diam=max(diam,float(cdist(hull[i:i+200],hull).max()))
    closest=max((d['excess'],name,j) for name,vals in pairs.items() for j,d in enumerate(vals))
    # Arc registration at fixed material points. The geometric proof gives l_foot+s*u exactly.
    arc=l[None,:]+s*u
    time_order_margin=float(np.min(np.diff(arc,axis=1)))
    name=f'rectifying-bridge-{lam}-{w}-{H}.npz'
    np.savez_compressed(out/name,l=l,u=u,u_prime=du,s=s.ravel(),actual_material_arc=arc,W=Wjet,N=Nout.reshape(Y.shape),curvatures=curvature,
                        half_curve_parameter=np.array([a.A,a.U,a.first,a.last]),hard_arc=ell,soft_arc=inter[0])
    return dict(lam=lam,W=w,half_length=H,sphere_arclength=a.A,spherical_plateau=a.U,upper_straight=a.first,
                vertical_straight=a.last,reference_error=gerr,material_speed=float(d.min()),minimum_node_arc_step=time_order_margin,
                kmax=float(abs(curvature).max()),initial_diameter_lower=diam,shooting_error=a.endpoint_error,position_gap=pointgap,
                normal_gap=normgap,reflection_gap=gap,quadrature_error=a.integral_error,points=int(Y.shape[0]*Y.shape[1]),
                pairs=pairs,worst=closest,filename=name)

def main(cfg,out):
    out.mkdir(exist_ok=True);rows=[]
    for width,length in cfg['designs']:
        for lam in cfg['phases']:
            t=time.perf_counter()
            try:r=actual(lam,width,length,out)
            except ArithmeticError as exc:r=dict(lam=lam,W=width,half_length=length,stopped=str(exc))
            r['seconds']=time.perf_counter()-t;rows.append(r)
            print('RECTIFY_TRUE_MIRRORS',json.dumps({a:b for a,b in r.items() if a!='pairs'}),flush=True)
            (out/'summary.json').write_text(json.dumps(rows)+'\n')
if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
