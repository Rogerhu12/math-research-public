"""Change the actual circumference and angle registration of each complete spindle latitude."""
import numpy as np
from fractions import Fraction
from scipy.spatial import cKDTree
import r938_exchange_the_actual_metric_curvature_and_moving_normal_ball_extrema_of_the_frozen_spindle_world as exchange

sp=exchange.sp
dot=sp.dot
orders=sp.ORD
zaxis=np.array([0.,0.,1.])


class Surface:
    def __init__(self,t,v,W,P,lam,prime,basis,freq,fixed):
        self.t,self.v,self.W,self.p,self.lam,self.prime=t,v,W,P,lam,prime
        tt,self.inv=np.unique(t,return_inverse=True)
        self.R=[basis.spline(tt,nu=i) for i in range(3)]
        self.freq=np.asarray(freq);self.nr=basis.nr;self.nm=len(freq)
        self.ang=[self.freq[None,:]**k*np.sin(v[:,None]*self.freq+k*np.pi/2) for k in range(3)]
        self.fixed=fixed

    def evaluate(self,x):
        nr=self.nr;A=x[:nr];H=x[nr:2*nr];C=x[2*nr:].reshape(nr,self.nm)
        aa,hh=[[(r@c)[self.inv] for r in self.R] for c in (A,H)]
        aa[0]+=1
        theta=[np.sum(((self.R[i]@C)[self.inv])*self.ang[j],axis=1) for i,j in orders]
        theta[0]+=self.v;theta[2]+=1
        Y=np.empty_like(self.W)
        for k,(i,j) in enumerate(orders):
            Y[k]=aa[0][:,None]*self.W[k]
            if i:Y[k]+=i*aa[1][:,None]*self.W[orders.index((i-1,j))]
            if i==2:Y[k]+=aa[2][:,None]*self.W[0]
            if j==0:Y[k,:,2]+=hh[i]
        _,f,g,h,q,b=theta
        if g.min()<=0 or aa[0].min()<=0:raise ValueError('A sampled orientation changed')
        vt=-f/g;vu=1/g
        vtt=-(h+2*q*vt+b*vt**2)/g;vtu=-(q+b*vt)/g**2;vuu=-b/g**3
        W=Y.copy()
        W[1]=Y[1]+vt[:,None]*Y[2];W[2]=vu[:,None]*Y[2]
        W[3]=Y[3]+2*vt[:,None]*Y[4]+vt[:,None]**2*Y[5]+vtt[:,None]*Y[2]
        W[4]=vu[:,None]*Y[4]+(vt*vu)[:,None]*Y[5]+vtu[:,None]*Y[2]
        W[5]=vu[:,None]**2*Y[5]+vuu[:,None]*Y[2]
        return Y,theta,W

    def size(self):return self.nr*(self.nm+2)

    def shape(self,I,vec):
        # Contract six raw Cartesian variation jets against arbitrary world covectors.
        m=len(I);D=np.zeros((m,self.size()));nr=self.nr;ri=self.inv[I]
        for k,field in enumerate(vec):
            if field is None:continue
            i,j=orders[k]
            D[:,:nr]+=dot(field,self.W[k,I])[:,None]*self.R[0][ri]
            if i:D[:,:nr]+=i*dot(field,self.W[orders.index((i-1,j)),I])[:,None]*self.R[1][ri]
            if i==2:D[:,:nr]+=dot(field,self.W[0,I])[:,None]*self.R[2][ri]
            if j==0:D[:,nr:2*nr]+=field[:,2,None]*self.R[i][ri]
        return D

    def label(self,I,i,j):
        return (self.R[i][self.inv[I],:,None]*self.ang[j][I,None,:]).reshape(len(I),-1)

    def rows(self,x,B,opt):
        Y,th,W=self.evaluate(x);I=np.arange(len(self.t));p=self.p;lam=self.lam
        yt,yv=Y[1],Y[2];vt,vu=th[1:3];nr=self.nr
        size=self.size();rows=[];loss=[];family=[]
        def put(D,v,f):
            rows.append(D);loss.append(v);family.extend([f]*len(v))
        et=(dot(yt,yt)-lam**2-p**2*vt**2)/lam**2
        ff=(dot(yt,yv)-p**2*vt*vu)/(lam*p)
        # The third residual is exactly affine for this physical radial scaling.
        speed=np.linalg.norm(yv,axis=1)/p
        eg=speed-vu
        D=self.shape(I,[None,2*yt/lam[:,None]**2,None,None,None,None])
        lt=self.label(I,1,0);lu=self.label(I,0,1)
        D[:,2*nr:]-=(2*p**2*vt/lam**2)[:,None]*lt;put(D,et,0)
        D=self.shape(I,[None,yv/(lam*p)[:,None],yt/(lam*p)[:,None],None,None,None])
        D[:,2*nr:]-=(p/lam)[:,None]*(vu[:,None]*lt+vt[:,None]*lu);put(D,ff,1)
        D=np.zeros((len(I),size));D[:,:nr]=(np.linalg.norm(self.W[2],axis=1)/p)[:,None]*self.R[0][self.inv]
        D[:,2*nr:]=-lu;put(D,eg,2)
        # Principal values and ball support depend only on the world image.
        T,U,N,area,_,_,cur,axes=exchange.features(Y,p,lam)
        for mode,sg in ((0,-1),(1,1)):
            excess=sg*cur[:,mode]/B-1
            ids=np.argsort(-excess)[:opt['curvature_sites']]
            a,b=axes[ids,:,mode].T;a=a/lam[ids];b=b/p[ids]
            tang=a[:,None]*yt[ids]+b[:,None]*yv[ids]
            sec=a[:,None]**2*Y[3,ids]+(2*a*b)[:,None]*Y[4,ids]+b[:,None]**2*Y[5,ids]
            n=N[ids];cov=(sec-dot(sec,n)[:,None]*n)/(area[ids]*p[ids]*lam[ids])[:,None]
            first=-2*cur[ids,mode,None]*tang
            D=self.shape(ids,[None,np.cross(cov,yv[ids])+a[:,None]*first,
                      np.cross(yt[ids],cov)+b[:,None]*first,a[:,None]**2*n,(2*a*b)[:,None]*n,b[:,None]**2*n])
            active=excess[ids]>-opt['curvature_buffer']
            put(sg*D[active]/B,np.maximum(excess[ids][active],0.),3)
        sx,sn=sp.half_cloud(Y[0],N,self.fixed);half=len(sx)//2;r=1/B;tree=cKDTree(sx)
        mirror=np.array([1.,1.,-1.])
        for sg in (-1,1):
            dist,jj=tree.query(sx+sg*r*sn,k=6)
            distinct=np.sum((sx[jj]-sx[:,None])**2,axis=-1)>1e-19
            dynamic=((I.size>np.arange(len(sx))%half)[:,None]|(jj%half<I.size))
            gaps=np.where(distinct&dynamic,dist-r,np.inf);cc=np.argmin(gaps,axis=1)
            ww=gaps[np.arange(len(sx)),cc];seen=set();br=[];bl=[]
            for src in np.argsort(ww):
                if ww[src]>=-opt['ball_buffer'] or len(br)>=opt['ball_sites']:break
                target=jj[src,cc[src]];si,ti=src%half,target%half
                pair=(min(src,target),max(src,target))
                if pair in seen:continue
                seen.add(pair);ch=sx[target]-sx[src]-sg*r*sn[src];norm=np.linalg.norm(ch)
                if norm<1e-12:continue
                d=ch/norm;D=np.zeros(size)
                if ti<len(I):
                    nv=-d*(mirror if target>=half else 1.)
                    D+=self.shape(np.array([ti]),[nv[None],None,None,None,None,None])[0]
                if si<len(I):
                    nv=d*(mirror if src>=half else 1.)
                    cv=sg*r*(nv-N[si]*(N[si]@nv))/(area[si]*p[si]*lam[si])
                    D+=self.shape(np.array([si]),[nv[None],np.cross(cv,yv[si])[None],np.cross(yt[si],cv)[None],None,None,None])[0]
                br.append(B*D);bl.append(-B*ww[src])
            if br:put(np.stack(br),np.asarray(bl),4 if sg<0 else 5)
        return np.vstack(rows),np.concatenate(loss),np.array(family,dtype=int)

    def read(self,x,B,H):
        Y,th,W=self.evaluate(x);lam=self.lam;p=self.p
        g,k,n,area,r=sp.geometry(W,lam,p)
        balls,pairs=sp.balls(Y[0],n,self.fixed,1/B)
        T,U=W[1]/lam[:,None],W[2]/p[:,None]
        fields=[dot(T,T)-1,dot(T,U),dot(U,U)-1]
        ix=[int(np.argmax(f)) for f in (g,k,r)]+[int(np.argmax(abs(f))) for f in fields]
        oldgeo=sp.geometry(Y,lam,p)
        return dict(gram=float(max(g)),curvature=float(max(k)),curvature_times_pole_distance=float(2*H*max(k)),
            penetration=balls,radius=max(H,float(max(r))),min_area=float(min(area)),
            column_errors=[float(max(abs(w))) for w in fields],
            curvature_relabel_roundoff=float(max(abs(k-oldgeo[1]))),normal_relabel_roundoff=float(max(np.linalg.norm(n-oldgeo[2],axis=1))),
            sample_min_angular_derivative=float(min(th[2])),world_pairs=pairs,
            sites=[[float(self.t[j]),float(self.v[j]),float(th[0][j])] for j in ix])


def guard(x,nr,freq):
    C=x[2*nr:].reshape(nr,len(freq))
    A=min([Fraction(1)]+[1+Fraction(float(a)) for a in x[:nr]])
    G=1-max([Fraction(0)]+[sum(int(k)*abs(Fraction(float(c))) for c,k in zip(row,freq,strict=True)) for row in C])
    return A,G
