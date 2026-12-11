"""Finite physical Hu disks from bounded material variations of the high-excess reference."""
import importlib.util
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.interpolate import BSpline, CubicHermiteSpline
from scipy.linalg import eigh
from scipy.spatial import cKDTree

def obtain(path):
    s=importlib.util.spec_from_file_location('large_excess_mode_inputs',path)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


class Radial:
    def __init__(self,P):
        self.P=P
        self.stepmass=quad(lambda v:math.exp(-1/(v*(1-v))),0.,1.,epsabs=1e-15)[0]
        self.weak=np.array([[3.5508454217779115,2.5161022793650125,0.9250377093261664,1.343153863416174,0.5290625952487311,2.9326483882683263],[-3.8209166889760735,6.408359086069024,-1.3006887525525623,5.535197859441605,5.692006546842705,4.762950414922978]])
        self.g=P.geometry();self.a=float(self.g[0][0][0]);self.b=float(self.g[1][0][0])
        self.l=P.SL
        x=np.linspace(-P.T,P.T,2001)
        fun=lambda y,s:[s[1],2*P.AC*s[1]+(y*y-1.4)*s[0],P.LAMBDA*np.exp(-2*P.AC*y)*s[1]**2]
        sol=solve_ivp(fun,(-P.T,P.T),[P.SL,P.VL,0.],t_eval=x,rtol=4e-14,atol=3e-16,method='DOP853')
        rr,v,z=sol.y;rr[-1]=1.
        w=P.LAMBDA*np.exp(-2*P.AC*x)*v
        wp=P.LAMBDA*np.exp(-2*P.AC*x)*(x*x-1.4)*rr/v
        self.central=CubicHermiteSpline(rr,w,wp)
        self.height=CubicHermiteSpline(rr,z,w)
        self.breaks=sorted(set([self.a,self.b,P.SL,1.,*self.g[0][0]]))
        self.hbase={}
        # Both omitted absolute vertical integration constants have magnitude below 1e-50.
        # They are rigid datum shifts on their flat components and enter no differentiated jet.
        h=0.
        for lo,hi in reversed(list(zip(self.breaks[:-1],self.breaks[1:]))):
            self.hbase[hi]=h
            if lo==P.SL:h-=float(self.height(hi)-self.height(lo))
            else:h-=quad(lambda r:self.slope(r)[0],lo,hi,epsabs=2e-15)[0]
        self.hbase[self.a]=h
        self.h0=h
    def slope(self,r):
        if self.l<=r<=1.:return float(self.central(r)),float(self.central(r,1))
        side=0 if r<self.l else 1
        starts,width,shape=self.g[side]
        i=max(0,min(len(width)-1,np.searchsorted(starts,r,side='right')-1)) if side==0 else 0
        t=float(np.clip((r-starts[i])/width[i],0,1))
        q,qs=shape(i,t)
        return q/math.sqrt(1-q*q),qs/(1-q*q)**1.5
    def weak_slope(self,r,side):
        P=self.P;cut=P.LEFT if side==0 else P.RIGHT
        if not P.A<r<P.R:return 0.,0.
        end=self.a if side==0 else self.b
        loglength=math.log(end/cut);dist=math.log(r/cut);q=dist/loglength
        if q>=0:
            vals=np.r_[0.,self.weak[side],0.]
            i=min(len(vals)-1,int(q*len(vals)))
            span=loglength/len(vals);delta=math.copysign(2**-42,loglength)
            t=(dist-(i+1)*span+delta)/delta
            if i+1<len(vals) and t>0:
                t=min(t,1.);dl=vals[i+1]-vals[i];ww=P.BASE*math.exp(vals[i]+dl*P.smooth(t))
                return ww,ww*dl*(30*t*t*(1-t)**2)/(r*delta)
            return P.BASE*math.exp(vals[i]),0.
        y=abs(dist);sig=-1 if side==0 else 1
        for n in range(60):
            h=P.HSTEP*2.**-n;H=h**16*math.exp(-n*n/10);L=H*h**5;dt=h**13
            if y<=h:return H,0.
            y-=h
            Hn=(h/2)**16*math.exp(-(n+1)**2/10)
            for x0,x1 in ((H,L),(L,Hn)):
                if y<=dt:
                    t=y/dt
                    def bump(v):return math.exp(-1/(v*(1-v))) if 0<v<1 else 0.
                    S=quad(bump,0,t,epsabs=1e-14)[0]/self.stepmass
                    ww=x0+(x1-x0)*S
                    return ww,(x1-x0)*bump(t)/(self.stepmass*sig*r*dt)
                y-=dt
                if x0==H:
                    if y<h:return L,0.
                    y-=h
        return 0.,0.
    def wh(self,r):
        if r<=self.a:return (*self.weak_slope(r,0),self.h0)
        if r>=self.b:return (*self.weak_slope(r,1),0.)
        j=np.searchsorted(self.breaks,r,side='right')
        hi=self.breaks[j]
        h=self.hbase[hi]
        if self.l<=r<1.:h-=float(self.height(hi)-self.height(r))
        else:h-=quad(lambda x:self.slope(x)[0],r,hi,epsabs=2e-15)[0]
        return (*self.slope(r),h)


def profile_kernel(n,r,a,b):
    z=np.clip((r-a)/(b-a),0,1)
    deg=5
    # Three zero boundary coefficients make the world value and two jets agree.
    knots=np.r_[np.zeros(deg+1),np.linspace(0,1,n-deg+1)[1:-1],np.ones(deg+1)]
    S=BSpline(knots,np.eye(n),deg)
    inside=((r>a)&(r<b))[:,None]
    return [inside*S(z,d)[:,3:-3]/(b-a)**d for d in (0,1,2)]


def switch(r,a,b):
    x=np.clip((r-a)/(b-a),0,1)
    v=1-x**3*(10-15*x+6*x*x)
    v1=-30*x*x*(1-x)**2/(b-a)
    v2=-60*x*(1-x)*(1-2*x)/(b-a)**2
    return v,v1,v2


class Fields:
    def __init__(self,rad,rings,angles,nraw,K):
        self.rings=np.asarray(rings);self.angles=np.asarray(angles);self.na=len(angles)
        self.rad=rad
        r,u=np.meshgrid(rings,angles,indexing='ij')
        r=r.ravel();u=u.ravel();self.r=r;self.u=u
        N=len(r);e=np.stack((np.cos(u),np.sin(u),0*u),1);t=np.stack((-np.sin(u),np.cos(u),0*u),1)
        Z=np.zeros_like(e);Z[:,2]=1
        wr=np.array([rad.wh(float(s)) for s in rings]);w,wp,h=np.repeat(wr,self.na,axis=0).T
        self.E=1+w*w
        self.base=np.array([r[:,None]*e+h[:,None]*Z,e+w[:,None]*Z,r[:,None]*t,
                           wp[:,None]*Z,t,-r[:,None]*e])
        spl=profile_kernel(nraw,self.rings,rad.a,rad.b)
        spl=[np.repeat(B,self.na,axis=0) for B in spl]
        count=spl[0].shape[1]
        self.labels=[]
        for k in range(K+1):
            for typ in range(3):
                if not(k==0 and typ==1):
                    self.labels.extend([(k,typ,j) for j in range(count)])
        self.nb=len(self.labels)
        B=np.zeros((6,N,3,self.nb+4))
        for col,(k,typ,j) in enumerate(self.labels):
            # Reflection-symmetric Cartesian world, including all cosine/sine cross terms.
            co,si=np.cos(k*u)[:,None],np.sin(k*u)[:,None]
            if typ==0:v=co*e;du=-k*si*e+co*t;duu=-(k*k+1)*co*e-2*k*si*t
            elif typ==1:v=si*t;du=k*co*t-si*e;duu=-(k*k+1)*si*t-2*k*co*e
            else:v=co*Z;du=-k*si*Z;duu=-k*k*co*Z
            b,dr,drr=[a[:,j,None] for a in spl]
            B[:,:,:,col]=[b*v,dr*v,b*du,drr*v,dr*du,b*duu]
        c,cp,cpp=switch(r,rad.a,.69)
        # Exact pose of the entire inner plateau is a y-axis rotation and an xz translation.
        for off,T in enumerate([np.diag([1.,0.,1.]),np.array([[0.,0.,1.],[0,0,0],[-1.,0.,0.]])]):
            src=self.base.copy();src[0,:,2]-=rad.h0;src=src@T.T
            B[:,:,:,self.nb+off]=[c[:,None]*src[0],cp[:,None]*src[0]+c[:,None]*src[1],
                c[:,None]*src[2],cpp[:,None]*src[0]+2*cp[:,None]*src[1]+c[:,None]*src[3],
                cp[:,None]*src[2]+c[:,None]*src[4],c[:,None]*src[5]]
        for idx,j in enumerate([0,2]):
            B[0,:,j,self.nb+2+idx]=c;B[1,:,j,self.nb+2+idx]=cp;B[3,:,j,self.nb+2+idx]=cpp
        self.B=B
    def world(self,c,der):
        sin,cos=np.sin(c[-3]),np.cos(c[-3])
        cc=np.r_[c[:-3],cos-1,sin,c[-2:]]
        X=self.base+self.B@cc
        if not der:return X
        B=np.concatenate((self.B[:,:,:,:self.nb],
                          (-sin*self.B[:,:,:,self.nb]+cos*self.B[:,:,:,self.nb+1])[:,:,:,None],
                          self.B[:,:,:,-2:]),axis=3)
        return X,B


def contract(x,b):return np.einsum('nc,nck->nk',x,b,optimize=True)


def witness(P,Q,weights,der=None):
    a=P-np.sum(weights[:,None]*P,axis=0);b=Q-np.sum(weights[:,None]*Q,axis=0)
    u,s,vh=np.linalg.svd((weights[:,None]*b).T@a)
    ans=[]
    for sg in [1.,-1.]:
        O=(u*np.array([1.,1.,sg*np.linalg.det(u@vh)]))@vh
        y=b@O-a;v=math.sqrt(max(0.,float(np.sum(weights[:,None]*y*y))))
        if der is None:ans.append(v);continue
        bp,bq=der
        D=(contract(y@O.T,bq)-contract(y,bp)).T@weights/max(1e-14,v)
        ans.append((v,D))
    return ans


class Fit:
    def __init__(self,rad,rings,na,nraw,K,focal_dirs):
        self.rad=rad;self.pack=Fields(rad,rings,np.arange(na)*2*np.pi/na,nraw,K)
        self.n=self.pack.nb+3
        self.nr=len(rings);self.na=na;self.dirs=focal_dirs;self.clamp=2.744
        self.R=np.diag([-1.,-1.,1.])
        rr,tt=np.meshgrid([.13,.21,.29,.38,.47,.55,.72],np.arange(12)*np.pi/6,indexing='ij')
        self.wpack=Fields(rad,rr[:,0],tt[0],nraw,K)
        fixed=[]
        for u in np.arange(8)*np.pi/4:
            for r,z in [(1.06,0.),(1.35,-.4),(1.06,-1.)]:
                fixed.append([r*np.cos(u),r*np.sin(u),z])
        # The vertical-side radius of the literal rounded shell is between R+rho and R+rho+eta.
        # Use only exact labeled flat face stations in both poses for the actual material lower bound.
        self.fixed=np.array([p for i,p in enumerate(fixed) if i%3!=1])
        self.wgroup=[]
        for r0 in [.21,.29,.40,.53]:
            w=np.exp(-((rr.ravel()-r0)/.105)**2)
            self.wgroup.append(np.r_[.65*w/w.sum(),np.full(len(self.fixed),.35/len(self.fixed))])
    def marked(self,c,der):
        a=self.wpack.world(c,der);x,b=a if der else (a,None)
        X=x[0];n=len(X);order=np.arange(n).reshape(-1,12);order=np.roll(order,-6,axis=1).ravel()
        P=np.r_[X,self.fixed];Q=np.r_[X[order]@self.R,self.fixed]
        both=None
        if der:
            z=np.zeros((len(self.fixed),3,self.n));both=(np.r_[b[0],z],np.r_[np.einsum('ij,njk->nik',self.R,b[0,order]),z])
        ws=[witness(P,Q,w,both) for w in self.wgroup]
        vals=[min(v[0] if der else v for v in row) for row in ws]
        k=int(np.argmax(vals))
        return min(ws[k],key=lambda z:z[0]) if der else vals[k]
    def eval(self,c,target,der=False,stats=False):
        p=self.pack
        raw=p.world(c,der);x,b=raw if der else (raw,None)
        X,U,V,L,M,N=x
        rr=p.r; r2=rr*rr;E=p.E
        g=np.stack((np.sum(U*U,1),np.sum(U*V,1),np.sum(V*V,1)),1)
        den=np.stack((E,np.sqrt(E)*rr,r2),1)
        gr=(g/den).reshape(self.nr,self.na,3)
        mean=gr.mean(axis=1,keepdims=True)
        residual=[];grad=[]
        def add(v,G=None):
            residual.append(np.ravel(v))
            if der:grad.append(G.reshape(-1,self.n))
        def hinge(v,G,weight):
            act=v>0;add(weight*np.maximum(v,0),None if not der else (weight*act)[:,None]*G)
        if der:
            bX,bU,bV,bL,bM,bN=b
            dg=np.stack((2*contract(U,bU),contract(U,bV)+contract(V,bU),2*contract(V,bV)),1)/den[:,:,None]
            dg=dg.reshape(self.nr,self.na,3,self.n)
        # This comparison is fixed over the whole compensated phase orbit of each actual disk.
        scale=np.array([1.,np.sqrt(2.),1.])[None,None,:]/np.sqrt(self.nr*self.na)
        add(scale*(gr-mean),None if not der else scale[:,:,:,None]*(dg-dg.mean(axis=1,keepdims=True)))
        norm=np.cross(U,V);jac=np.linalg.norm(norm,axis=1);unit=norm/np.maximum(jac,1e-15)[:,None]
        if der:
            vnorm=np.cross(bU.transpose(0,2,1),V[:,None,:])+np.cross(U[:,None,:],bV.transpose(0,2,1))
            dJ=np.einsum('nkc,nc->nk',vnorm,unit)
            dn=(vnorm-unit[:,None,:]*dJ[:,:,None])/np.maximum(1e-15,jac)[:,None,None]
        nf=np.sqrt(self.nr*self.na);fmax=0.
        for angle in np.arange(self.dirs)*np.pi/self.dirs:
            a=np.cos(angle)/np.sqrt(E);bb=np.sin(angle)/rr
            tang=a[:,None]*U+bb[:,None]*V
            acc=(a*a)[:,None]*L+(2*a*bb)[:,None]*M+(bb*bb)[:,None]*N
            nn=np.sum(unit*acc,axis=1); gg=np.sum(tang*tang,axis=1)
            cur=.29*np.abs(nn)/np.maximum(gg,1e-15)
            fmax=max(fmax,float(np.max(cur)))
            if der:
                jacN=np.einsum('nkc,nc->nk',dn,acc)+contract(unit,(a*a)[:,None,None]*bL+(2*a*bb)[:,None,None]*bM+(bb*bb)[:,None,None]*bN)
                jacG=2*contract(tang,a[:,None,None]*bU+bb[:,None,None]*bV)
                dcur=(.29*np.sign(nn)[:,None]*jacN-cur[:,None]*jacG)/np.maximum(gg,1e-15)[:,None]
            hinge(cur-.997,None if not der else dcur,7/nf)
        # A positive signed projection and the preserved shell box are constructive, revisable sufficient constraints.
        pr=jac*unit[:,2]/rr
        hinge(.035-pr,None if not der else -vnorm[:,:,2]/rr[:,None],2/nf)
        radxy=np.linalg.norm(X[:,:2],axis=1)
        hinge(radxy-1.06,None if not der else contract(np.c_[X[:,:2],np.zeros(len(X))],bX)/np.maximum(radxy,1e-14)[:,None],8/nf)
        hinge(X[:,2],None if not der else bX[:,2],8/nf)
        hinge(-.85-X[:,2],None if not der else -bX[:,2],8/nf)
        vv=self.marked(c,der); delta,dd=vv if der else (vv,None)
        hinge(np.array([target*self.clamp-delta]),None if not der else -dd[None,:],2.)
        if not stats:return np.vstack(grad) if der else np.concatenate(residual)
        # Full symmetric generalized eigenspectrum of actual G versus its own angle average.
        mu=mean[:,0];det=mu[:,0]*mu[:,2]-mu[:,1]**2
        tr=(gr[:,:,0]*mu[:,2,None]+gr[:,:,2]*mu[:,0,None]-2*gr[:,:,1]*mu[:,1,None])/det[:,None]
        prod=(gr[:,:,0]*gr[:,:,2]-gr[:,:,1]**2)/det[:,None];disc=np.sqrt(np.maximum(0.,tr*tr-4*prod))
        eig=np.stack(((tr-disc)/2,(tr+disc)/2))
        P0,Q0=np.roll(X.reshape(self.nr,self.na,3),-self.na//2,axis=1).reshape(-1,3)@self.R,X
        req=np.max(np.linalg.norm(P0-Q0,axis=1))
        return dict(spectrum=float(np.max(np.abs(eig-1))),min_eigen=float(np.min(eig)),max_eigen=float(np.max(eig)),
                    marked_lower=delta,marked_normalized_lower=delta/self.clamp,max_sampled_fixed_frame_motion=float(req),
                    focal_directions_max=fmax,positive_projection=float(pr.min()),outer_radius=float(radxy.max()),
                    z_extrema=[float(X[:,2].min()),float(X[:,2].max())],cost=float(np.sum(np.concatenate(residual)**2)))

def rotate_points(rad,angles,r,z,sn,cs):
    e=np.c_[np.cos(angles),np.sin(angles),0*angles];v=np.zeros_like(e);v[:,2]=1
    return r*e+z*v,sn*e+cs*v


def check_nonlocal(fit,c):
    rad=fit.rad;a=fit.pack.angles
    X,U,V,L,M,Q=fit.pack.world(c,False)
    Y=[X];nu=np.cross(U,V);nu/=np.linalg.norm(nu,axis=1)[:,None];norms=[nu]
    g0=np.sum(U*U,axis=1);g1=np.sum(U*V,axis=1);g2=np.sum(V*V,axis=1)
    b0=np.sum(nu*L,axis=1);b1=np.sum(nu*M,axis=1);b2=np.sum(nu*Q,axis=1)
    det=g0*g2-g1*g1;tr=(g0*b2+g2*b0-2*g1*b1)/det
    pr=(b0*b2-b1*b1)/det;disc=np.sqrt(np.maximum(0.,tr*tr-4*pr))
    foc=.29*np.maximum(abs((tr+disc)/2),abs((tr-disc)/2))
    # Fixed literal convex core and its exterior parallel, with a positive turning rate.
    H=.42;l=.0008;rho=.29;R=1.06
    kin=lambda u:math.pi/2*rad.P.smooth(u)
    def turn(t):
        b=kin(t)
        r=R+l*quad(lambda x:math.cos(kin(x)),0,t)[0]+rho*math.sin(b)
        z=-rho-l*quad(lambda x:math.sin(kin(x)),0,t)[0]+rho*math.cos(b)
        return r,z,math.sin(b),math.cos(b)
    def add(r,z,sn,cs):
        y,n=rotate_points(rad,a,r,z,sn,cs);Y.append(y);norms.append(n)
    for t in np.linspace(0,1,12):
        r,z,sn,cs=turn(t);add(r,z,sn,cs);add(r,-H-2*rho-z,sn,-cs)
    r,z,*_=turn(1)
    for v in np.linspace(0,1,8)[1:-1]:
        add(r,(1-v)*z+v*(-H-2*rho-z),1.,0.)
    centers=np.array([[.18,.11],[-.32,.21],[.14,-.46]])
    def bottom(xy):
        zz=np.zeros(len(xy))-H-2*rho;dg=np.zeros_like(xy)
        for j,center in enumerate(centers):
            d=xy-center;rs=.055;w=np.maximum(0,1-np.sum(d*d,axis=1)/rs**2)
            amp=(j+1)*1e-6;zz+=amp*w**4
            dg+=(-8*amp*w**3/rs**2)[:,None]*d
        Y.append(np.c_[xy,zz]);n=np.c_[dg,-np.ones(len(xy))];norms.append(n/np.linalg.norm(n,axis=1)[:,None])
    for r in np.linspace(0,R,15)[:-1]:bottom(r*np.c_[np.cos(a),np.sin(a)])
    for center in centers:
        for r in [.01,.025,.04]:bottom(center+r*np.c_[np.cos(a),np.sin(a)])
    rsmall=np.r_[.004,.016,.032,.04]
    p0=Fields(rad,rsmall,a,fit.nraw,fit.K).world(c,False)
    n0=np.cross(p0[1],p0[2]);n0/=np.linalg.norm(n0,axis=1)[:,None]
    Y.append(p0[0]);norms.append(n0)
    Y=np.concatenate(Y);norms=np.concatenate(norms);tree=cKDTree(Y)
    worst=0.;pair=None
    for i,inds in enumerate(tree.query_ball_point(Y,2*rho)):
        select=np.asarray(inds,dtype=int);d=Y[select]-Y[i];d2=np.sum(d*d,axis=1)
        keep=d2>1e-15
        if not keep.any():continue
        vs=2*rho*abs(d[keep]@norms[i])/d2[keep];j=int(np.argmax(vs))
        if vs[j]>worst:worst=float(vs[j]);pair=[i,int(select[keep][j])]
    fi=int(np.argmax(foc))
    # A signed sample of upper graph discrepancy at the same horizontal world sites.
    # Its integral and its numerical interpolation are diagnostic values.
    from scipy.interpolate import LinearNDInterpolator
    vi=np.unique(np.round(X[:,:2],12),axis=0,return_index=True)[1]
    inter=LinearNDInterpolator(X[vi,:2],X[vi,2]);compare=inter(-X[:,:2])-X[:,2]
    return dict(sample_common_world_height_mismatch=float(np.nanmax(np.abs(compare))),full_principal_focal_max=float(foc[fi]),focal_address=[float(fit.pack.r[fi]),float(fit.pack.u[fi])],
        ordered_chord_max=worst,focal_and_chord_sites=len(Y),worst_ordered_foot=pair)


def bounded_initial(fit):
    p=fit.pack;n=fit.n
    c0=np.zeros(n)
    J=fit.eval(c0,0,True)[:3*fit.nr*fit.na]
    out=[]
    for k in (2,3):
        cols=np.array([j for j,l in enumerate(p.labels) if l[0]==k])
        T=J[:,cols]
        bs=np.transpose(p.B[0,:,:,cols],(1,2,0)).reshape(-1,len(cols))
        dd=np.transpose(p.B[3,:,:,cols],(1,2,0)).reshape(-1,len(cols))
        A=T.T@T+1e-7*(dd.T@dd)/len(p.r)+1e-11*np.eye(len(cols))
        M=bs.T@bs/len(p.r)+1e-11*np.eye(len(cols))
        ev,u=eigh(A,M,subset_by_index=(0,1))
        d=np.zeros(n);d[cols]=u[:,0]
        dx=(bs@d[cols]).reshape(-1,3)
        d/=np.max(np.linalg.norm(dx,axis=1))
        out.append(d)
    return out


def run(out,source):
    P=obtain(source);rad=Radial(P)
    K=6;nraw=15
    small=np.unique(np.r_[np.linspace(rad.a,rad.b,25),rad.breaks,np.asarray(rad.g[0][0])+.00035,
                         np.linspace(.20,.43,6),.999,1.009,1.03])
    full=np.unique(np.r_[np.linspace(rad.a,rad.b,49),rad.breaks,np.asarray(rad.g[0][0])+.00017,
                         np.asarray(rad.g[0][0])+.00073,.9997,1.002,1.012,1.03,1.054])
    work=Fit(rad,small,36,nraw,K,8);fine=Fit(rad,full,84,nraw,K,14)
    work.nraw=fine.nraw=nraw;work.K=fine.K=K
    d2,d3=bounded_initial(work)
    # Start at a literal finite, non-axial upper disk. The fixed exterior anchors are retained.
    c=.09*d2+.12*d3
    c[-3:]=[.12,.035,0.]
    random=np.random.default_rng(2173);v=random.normal(size=len(c));v/=np.linalg.norm(v)
    hj=4e-7
    left=work.eval(c,.16);J=work.eval(c,.16,True)
    fd=(work.eval(c+hj*v,.16)-work.eval(c-hj*v,.16))/(2*hj)
    err=float(np.linalg.norm(fd-J@v)/max(1.,np.linalg.norm(fd)))
    print('FINITE PHYSICAL JACOBIAN',err,flush=True)
    if err>2e-4:raise ArithmeticError('New physical field Jacobian inconsistent')
    dtypes={'variable_labels':np.asarray(work.pack.labels),'radial_knots_count':nraw,'frequency':K,
            'strong_range':np.array([rad.a,rad.b]),'bounded_two':d2,'bounded_three':d3}
    def save(c,stage,step):
        np.savez_compressed(out/('finite-real-hu-disk-%02d-%02d.npz'%(stage,step)),c=c,**dtypes)
    previous=[]
    for stage,target in enumerate((.11,.18,.25,.305)):
        best=work.eval(c,target,stats=True)
        print('FINITE PHYSICAL STAGE',stage,target,json.dumps(best),flush=True)
        save(c,stage,0);damp=2e-3
        for step in range(1,14):
            f=work.eval(c,target);J=work.eval(c,target,True)
            A=J.T@J;scale=np.sqrt(np.maximum(np.diag(A),1e-8));grad=J.T@f
            took=False
            for attempt in range(3):
                d=np.linalg.solve(A+damp*np.diag(scale*scale),-grad)
                gross=np.max(np.linalg.norm(work.pack.world(c+d,False)[0]-work.pack.world(c,False)[0],axis=1))
                d*=min(1.,.09/max(1e-10,gross))
                for gain in (1.,.5,.25,.125,.0625,.03125):
                    trial=c+gain*d;v=work.eval(trial,target,stats=True)
                    if v['cost']<best['cost']-1e-12 and v['min_eigen']>.015:
                        c=trial;best=v;took=True;damp=max(1e-6,damp*.55);save(c,stage,step)
                        print('ACCEPTED FINITE HU WORLD',stage,step,gain,json.dumps(best),flush=True)
                        break
                if took:break
                damp*=8
            if not took:break
        independent=fine.eval(c,target,stats=True);independent.update(check_nonlocal(fine,c))
        previous.append(dict(stage=stage,goal=target,work=best,independent=independent,coefficient=c.tolist()))
        (out/'finite-physical-hu-disks.json').write_text(json.dumps(previous,indent=2))
        print('INDEPENDENT FINITE HU WORLD',stage,json.dumps(independent),flush=True)
    return previous


if __name__=='__main__':
    out=Path(sys.argv[1]);out.mkdir(exist_ok=True,parents=True)
    run(out,Path(sys.argv[2]))
