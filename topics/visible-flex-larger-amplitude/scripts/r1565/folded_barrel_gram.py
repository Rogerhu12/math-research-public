"""Joint finite physical Gram continuation between two exact separable caps.
The joined initial barrel is a folded, embedded surface of revolution with two
flat inner shelves and three rounded quarters per half. The small quartic
ambient deformation also acts on both hard disks.
"""
import hashlib,json,os,time
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline,BSpline
from scipy.linalg import lstsq
from scipy.optimize import least_squares
from scipy.spatial import cKDTree

RHO=.32
ETA=.0005
NECK=.39
EPS=1e-5
SQ2=np.sqrt(2.)
DELTA=EPS/SQ2
GL,GW=np.polynomial.legendre.leggauss(10)
def st(*v):return np.stack(v,axis=-1)
def dot(v,w):return np.sum(v*w,axis=-1)
def smooth(x):
    v=np.clip(x,0,1);return v**3*(10-15*v+6*v*v)
def smoothp(x):
    v=np.clip(x,0,1);return 30*v*v*(1-v)**2
class Profile:
    def __init__(self):
        u=np.linspace(0,1,4001);th=np.pi/4*(1-np.cos(np.pi*u))
        ds=RHO*np.pi**2/4*np.sin(np.pi*u)+ETA*np.pi
        ar=RHO*th+ETA*np.pi*u
        co=cumulative_simpson(ds*np.cos(th),x=u,initial=0.)
        si=cumulative_simpson(ds*np.sin(th),x=u,initial=0.)
        self.arc=CubicSpline(ar,np.column_stack((th,co,si)))
        self.Q=ar[-1];self.A=float((co[-1]+si[-1])/2)
        self.S=1-NECK-self.A;self.N=1-3*self.A
        self.L=3*self.Q+self.S+self.N
        self.edges=np.array([0,self.Q,2*self.Q,2*self.Q+self.S,3*self.Q+self.S,self.L])
    def eval(self,s):
        q=self.Q;a=self.A;r=np.zeros_like(s);z=np.zeros_like(s)
        dr=np.zeros_like(s);dz=np.zeros_like(s)
        for j,(lo,hi) in enumerate(zip(self.edges[:-1],self.edges[1:])):
            mask=(s>=lo)&((s<hi) if j<4 else (s<=hi+1e-12))
            u=s[mask]-lo
            if j in (0,1,3):
                th,co,si=self.arc(np.minimum(q,u)).T
                if j==0:r[mask]=1+co;z[mask]=1-si;dr[mask]=np.cos(th);dz[mask]=-np.sin(th)
                if j==1:r[mask]=1+a-si;z[mask]=1-a-co;dr[mask]=-np.sin(th);dz[mask]=-np.cos(th)
                if j==3:r[mask]=NECK+a-co;z[mask]=1-2*a-si;dr[mask]=-np.cos(th);dz[mask]=-np.sin(th)
            if j==2:r[mask]=1-u;z[mask]=1-2*a;dr[mask]=-1
            if j==4:r[mask]=NECK;z[mask]=self.N-u;dz[mask]=-1
        return r,z,dr,dz
def cap(xi,eta,p):
    x=xi/SQ2;y=eta
    f=x+4*EPS*x**4;g=-EPS*y**4
    fx=1+16*EPS*x**3;gy=-4*EPS*y**3
    t=(GL+1)/2;weights=GW/2
    up=np.sqrt(1+(1-p*p)*fx**2);vp=np.sqrt(1+(1-p**-2)*gy**2)
    U=x*(np.sqrt(1+(1-p*p)*(1+16*EPS*(x[:,None]*t)**3)**2)@weights)
    V=y*(np.sqrt(1+(1-p**-2)*(4*EPS*(y[:,None]*t)**3)**2)@weights)
    zero=0*x
    val=st((U+p*f+g/p)/SQ2,V,1+(-U+p*f+g/p)/SQ2)
    dx=st((up+p*fx)/2,zero,(-up+p*fx)/2)
    dy=st(gy/(p*SQ2),vp,gy/(p*SQ2))
    return val,dx,dy
class Grid:
    def __init__(self,profile,sub,nq,kind,kmax,refine_basis):
        self.pr=profile;parts=[]
        counts=np.array([sub,sub,max(3,(sub+1)//2),sub,max(2,sub//4)])
        for n,(lo,hi) in zip(counts,zip(profile.edges[:-1],profile.edges[1:])):
            if kind=='middle':u=(np.arange(n)+.5)/n
            elif kind=='uniform':u=np.linspace(0,1,n+1)
            else:u=(1-np.cos(np.linspace(0,np.pi,n+1)))/2
            parts.extend(lo+(hi-lo)*u)
        rs=np.clip(np.unique(np.round(parts,14)),0.,profile.L);self.rs=rs;self.qs=np.arange(nq)*2*np.pi/nq+(np.pi/nq if kind=='middle' else 0)
        ss,qq=np.meshgrid(rs,self.qs,indexing='ij');s=ss.ravel();q=qq.ravel()
        self.s=s;self.q=q;self.n=len(s);self.dims=ss.shape
        r,z,dr,dz=profile.eval(s)
        cos=np.cos(q);sin=np.sin(q);zero=0*q
        self.er=st(cos,sin,zero);self.et=st(-sin,cos,zero);self.ez=st(zero,zero,1+zero)
        x=r*cos;y=r*sin;H=x**4-y**4;self.x=x;self.y=y
        self.val=st(x+DELTA*H,y,z*(1+DELTA*H))
        def deriv(dx,dy,dz):
            dh=4*(x**3*dx-y**3*dy)
            return st(dx+DELTA*dh,dy,(1+DELTA*H)*dz+z*DELTA*dh)
        self.xs=dr*cos;self.ys=dr*sin;self.xq=-r*sin;self.yq=r*cos
        self.ds=deriv(self.xs,self.ys,dz)
        self.dq=deriv(self.xq,self.yq,zero)
        self.g1=dot(self.ds,self.ds);self.g3=dot(self.dq,self.dq);self.g2=np.sqrt(self.g1*self.g3)
        width=.88*profile.L
        u=s/width;self.cut=1-smooth(u);self.cutp=-smoothp(u)/width
        # The full real arclength knots include every geometric join.
        half=[0.]
        for j,(lo,hi) in enumerate(zip(profile.edges[:-1],profile.edges[1:])):
            n=2 if refine_basis and j in (0,1,3) else 1
            half.extend(np.linspace(lo,hi,n+1)[1:])
        full=np.r_[half,2*profile.L-np.array(half[-2::-1])]
        knots=np.r_[np.repeat(0.,3),full,np.repeat(2*profile.L,3)]
        nb=len(knots)-4;spl=BSpline(knots,np.eye(nb),3)
        rv=spl(s);rd=spl.derivative()(s)
        cols=[];cs=[];cq=[];ids=[]
        for i in range(3,(nb+1)//2):
            k2=nb-1-i
            for k in range(kmax+1):
                for d in range(3):
                    if d==1 and k==0:continue
                    parity= -1 if d==2 else 1
                    if i==k2 and parity==-1:continue
                    b=rv[:,i]+(parity*rv[:,k2] if i!=k2 else 0.)
                    b1=rd[:,i]+(parity*rd[:,k2] if i!=k2 else 0.)
                    v=np.sin(k*q) if d==1 else np.cos(k*q)
                    vq=k*np.cos(k*q) if d==1 else -k*np.sin(k*q)
                    unit=(self.er,self.et,self.ez)[d];unitq=(self.et,-self.er,0*self.ez)[d]
                    cols.append((b*v)[:,None]*unit);cs.append((b1*v)[:,None]*unit)
                    cq.append(b[:,None]*(vq[:,None]*unit+v[:,None]*unitq));ids.append([i,k,d])
        self.B=np.stack(cols,axis=-1);self.E=np.stack(cs,axis=-1);self.Q=np.stack(cq,axis=-1)
        self.ids=ids;self.K=len(ids);self.hcache={}
    def hard(self,h):
        if h not in self.hcache:
            w,wx,wy=cap(self.x,self.y,1-.9*h);g,gx,gy=cap(self.x,self.y,1.)
            w-=g;wx-=gx;wy-=gy
            self.hcache[h]=(self.cut[:,None]*w,self.cutp[:,None]*w+self.cut[:,None]*(wx*self.xs[:,None]+wy*self.ys[:,None]),self.cut[:,None]*(wx*self.xq[:,None]+wy*self.yq[:,None]))
        return self.hcache[h]
    def corr(self,a,op):return (op.reshape(-1,self.K)@a).reshape(self.n,3)
def times(h,n):
    return np.array([h]+([h*(1-h)] if n>1 else [])+([h*(1-h)*(2*h-1)] if n>2 else []))
def apply_metric(g,a,b,c,d):
    return np.r_[(2*dot(a,c)+dot(c,c))/g.g1,(dot(a,d)+dot(b,c)+dot(c,d))/g.g2,(2*dot(b,d)+dot(d,d))/g.g3]
def jmat(g,a,b):
    E=g.E;Q=g.Q
    def mul(v,o):return np.einsum('ij,ijk->ik',v,o,optimize=False)
    return np.vstack((2*mul(a,E)/g.g1[:,None],(mul(b,E)+mul(a,Q))/g.g2[:,None],2*mul(b,Q)/g.g3[:,None]))
def solve(grid,nt,mode):
    K=grid.K;weights=np.zeros((nt,K));initial=np.zeros(K);history=[]
    # Extend the actual moving core's leading rotation across the first lip.
    basez=grid.val[:,2]-1;rot=[]
    for h in [.25,.55,1.]:
        p=1-.9*h;a=(np.sqrt(2-p*p)+p)/2;b=(p-np.sqrt(2-p*p))/2
        target=grid.cut[:,None]*st(-b*basez,0*basez,(a-1)*basez)
        rot.append(lstsq(grid.B.reshape(-1,K),target.ravel(),cond=1e-10)[0])
    weights=lstsq(np.array([times(h,nt) for h in (.25,.55,1.)]),np.array(rot),cond=1e-9)[0]
    stages=[(.18,1),(.58,1),(1.,2)]
    data_grid=np.array([.1,.32,.55,.78,1.])
    for horizon,reps in stages:
        phases=list(horizon*data_grid)
        def parts(h,w):
            v=times(h,nt)@w;_,hs,hq=grid.hard(h)
            return hs+grid.corr(v,grid.E),hq+grid.corr(v,grid.Q)
        def common(w):
            if mode==0:return np.zeros(K)
            aa=[];bb=[]
            for h in phases:
                c,d=parts(h,w)
                aa.append(jmat(grid,c,d));bb.append(apply_metric(grid,grid.ds,grid.dq,c,d))
            A=np.vstack(aa);b=np.hstack(bb);ridge=mode*np.sqrt(len(b))
            return lstsq(np.vstack((A,ridge*np.eye(K))),np.r_[-b,np.zeros(K)],cond=2e-11)[0]
        for step in range(reps):
            initial=common(weights)
            a=grid.ds+grid.corr(initial,grid.E);b=grid.dq+grid.corr(initial,grid.Q)
            def res(v):
                w=v.reshape(nt,K);return np.hstack([apply_metric(grid,a,b,*parts(h,w)) for h in phases])
            def jac(v):
                w=v.reshape(nt,K);rows=[]
                for h in phases:
                    c,d=parts(h,w);J=jmat(grid,a+c,b+d)
                    rows.append(np.hstack([x*J for x in times(h,nt)]))
                return np.vstack(rows)
            fit=least_squares(res,weights.ravel(),jac=jac,tr_solver='lsmr',method='trf',
                max_nfev=20,ftol=2e-8,xtol=2e-8,gtol=3e-8,
                tr_options={'atol':3e-7,'btol':3e-7,'maxiter':100})
            weights=fit.x.reshape(nt,K)
            history.append(dict(h=horizon,step=step,nfev=int(fit.nfev),status=int(fit.status),
                cost=float(fit.cost),max=float(np.max(abs(fit.fun))),initial=float(np.linalg.norm(initial))))
            print('JOINT_STEP',history[-1],flush=True)
    return common(weights),weights,history
def state(g,h,initial,weights):
    tu=times(h,len(weights))@weights
    hv,hs,hq=g.hard(h)
    b0=g.val+g.corr(initial,g.B);s0=g.ds+g.corr(initial,g.E);q0=g.dq+g.corr(initial,g.Q)
    a=hs+g.corr(tu,g.E);b=hq+g.corr(tu,g.Q)
    val=b0+hv+g.corr(tu,g.B);ss=s0+a;qq=q0+b
    e1=dot(s0,s0);f1=dot(s0,q0);g1=dot(q0,q0)
    err=st((2*dot(s0,a)+dot(a,a))/e1,(dot(s0,b)+dot(q0,a)+dot(a,b))/np.sqrt(e1*g1),
        (2*dot(q0,b)+dot(b,b))/g1)
    cr=np.cross(ss,qq);area=np.linalg.norm(cr,axis=1);N=cr/np.maximum(area[:,None],1e-14)
    vals=np.abs(err)
    ix=np.unravel_index(np.argmax(vals),vals.shape)
    shape=g.dims+(3,)
    s2=np.gradient(ss.reshape(shape),g.rs,axis=0,edge_order=2).reshape(-1,3)
    dq=2*np.pi/len(g.qs)
    def angular(v):
        t=v.reshape(shape);return ((np.roll(t,-1,axis=1)-np.roll(t,1,axis=1))/(2*dq)).reshape(-1,3)
    mix=angular(ss);q2=angular(qq)
    L=dot(N,s2);M1=dot(N,mix);P=dot(N,q2);den=np.maximum(area**2,1e-25)
    tr=(L*dot(qq,qq)-2*M1*dot(ss,qq)+P*dot(ss,ss))/den
    det=(L*P-M1*M1)/den
    C=(abs(tr)+np.sqrt(np.maximum(0.,tr*tr-4*det)))/2
    nr=float(area.min());nu=np.array([float(g.s[ix[0]]),float(g.q[ix[0]]),int(ix[1])])
    info=dict(G=vals.max(axis=0).tolist(),max_at=nu.tolist(),min_area=nr,
             Csample=float(np.max(C)),crossing_length_grid=float(2*np.trapezoid((area/np.sqrt(dot(qq,qq))).reshape(g.dims).min(axis=1),g.rs)),initial_area=float(np.sqrt(np.maximum(0,e1*g1-f1*f1)).min()))
    return val,N,info
def hardcloud(q,p):
    rr,qq=np.meshgrid(np.linspace(0,1,14),q,indexing='ij');r=rr.ravel();qq=qq.ravel()
    val,ax,ay=cap(r*np.cos(qq),r*np.sin(qq),p)
    n=np.cross(ax,ay);n/=np.linalg.norm(n,axis=1)[:,None]
    return val,n,r-1
def fullcloud(g,h,initial,weights):
    val,n,rep=state(g,h,initial,weights);cv,cn,cs=hardcloud(g.qs,1-.9*h)
    half=np.vstack((val,cv));norm=np.vstack((n,cn));mat=np.r_[g.s,cs]
    mult=np.array([1.,1.,-1.]);L=g.pr.L
    allx=np.vstack((half,half*mult));alln=np.vstack((norm,norm*mult));allm=np.r_[mat,2*L-mat]
    return allx,alln,allm,rep
def chords(x,n,m):
    tree=cKDTree(x);count=len(x);best=[1e8,None];far=[1e8,None]
    probes=np.unique(np.r_[np.arange(0,count,max(1,count//1200)),count-1])
    for i,items in zip(probes,tree.query_ball_point(x[probes],.81)):
        ids=np.asarray(items,int);v=x[ids]-x[i];d2=dot(v,v)
        div=2*abs(v@n[i]);score=np.divide(d2,div,out=np.full_like(d2,1e9),where=(div>1e-13)&(d2>.035**2))
        j=int(np.argmin(score))
        if score[j]<best[0]:best=[float(score[j]),[float(m[i]),float(m[ids[j]]),float(np.sqrt(d2[j]))]]
        nonlocal_score=np.where(abs(m[ids]-m[i])>.65,score,1e9);j=int(np.argmin(nonlocal_score))
        if nonlocal_score[j]<far[0]:far=[float(nonlocal_score[j]),[float(m[i]),float(m[ids[j]]),float(np.sqrt(d2[j]))]]
    return best,far
def main():
    label=os.environ['SCIENCE_INPUT'];mode,k,nt,sub,nq,fine={
      'fixed':(0.,3,2,8,20,False),'joint':(.20,3,2,9,22,True),'joint-time':(.26,4,3,10,24,True)}[label]
    profile=Profile();train=Grid(profile,sub,nq,'middle',k,fine)
    initial,weights,history=solve(train,nt,mode)
    report=dict(name=label,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),epsilon=EPS,rho=RHO,eta=ETA,
       neck=NECK,L=profile.L,A=profile.A,mode=mode,k=k,nt=nt,history=history,ids=train.ids,
       initial=initial.tolist(),weights=weights.tolist(),held=[])
    for kind,n,m in [('uniform',15,40),('cosine',18,48)]:
        g=Grid(profile,n,m,kind,k,fine);gridrows=[]
        for h in (0.,.0625,.175,.3,.4375,.5625,.7,.85,1.):
            x,norm,arc,row=fullcloud(g,h,initial,weights)
            if h in (0.,.4375,.7,1.):
                row['normal_chord'],row['separated_chord']=chords(x,norm,arc)
            row['h']=h;gridrows.append(row)
        report['held'].append(dict(kind=kind,rows=gridrows))
        print('FOLDED_HELD',label,kind,[(row['h'],max(row['G']),row['min_area'],row.get('separated_chord',[None])[0]) for row in gridrows],flush=True)
    Path('folded-return.json').write_text(json.dumps(report,separators=(',',':'),allow_nan=False)+'\n')
if __name__=='__main__':main()
