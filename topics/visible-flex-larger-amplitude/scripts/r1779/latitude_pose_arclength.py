"""Normalized material arclength on the actual balanced annulus, with free latitude shapes and poses."""
import hashlib
import inspect
import json
import os
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.sparse.linalg import lsmr
from scipy.spatial.transform import Rotation
from broken_mirror_chords import cardinal
from balanced_nonplanar_waist import Model,dot,norm
import join_real_polar_artifact as previous

TAU=2*np.pi
PH=previous.PH
np.seterr(invalid='raise',over='raise',divide='raise')


def checked(directory,name,expected):
    path=next(Path(os.environ[directory]).rglob(name))
    assert hashlib.sha256(path.read_bytes()).hexdigest()==expected,path
    return np.load(path,allow_pickle=False)


def derivative(x,axis=0,order=1):
    n=x.shape[axis]
    freq=np.fft.fftfreq(n,1/n)
    freq[n//2]=0.
    k=np.where(freq==0,1.,freq)
    mult=(1j*k)**order
    mult[freq==0]=0.
    sh=[1]*x.ndim;sh[axis]=n
    return np.fft.ifft(np.fft.fft(x,axis=axis)*mult.reshape(sh),axis=axis).real


def clock(v):
    # The result is the normalized arclength angle in [0,2pi).
    n=len(v);a=np.arange(n)*(TAU/n)
    h=v.mean()
    p=derivative(v/h,order=-1)
    return a+p-p[0]


def evaluate(x,q):
    return CubicSpline(np.linspace(0,TAU,len(x)+1),np.concatenate([x,x[:1]]),
                       axis=0,bc_type='periodic')(q%TAU)


def inverse(sig,targets):
    arr=np.r_[sig,TAU]
    assert np.min(np.diff(arr))>0
    return PchipInterpolator(arr,np.linspace(0,TAU,len(arr)))(targets)


def conform(y,t,nq,material_n,init):
    model,waist,cap,R,trans,prior=init
    # The old evaluator is exact in y. Replace its built-in node selection only.
    cls=previous.Strip
    src=inspect.getsource(cls.__init__)
    import textwrap
    old='self.y=y=YEND*(1-np.cos(np.linspace(0,np.pi,ny)))/2'
    assert src.count(old)==1
    space=dict(vars(previous))
    exec(textwrap.dedent(src.replace(old,'self.y=y=np.asarray(ny)')),space)
    strip=object.__new__(cls)
    space['__init__'](strip,model,waist,cap,t,0.,y,material_n,prior)
    pos=(strip.B+strip.cap@R.T+strip.ones*trans).reshape(3,len(y),material_n,3)
    q=np.arange(material_n)*TAU/material_n
    x,b=model.jets(y,q,PH)
    X=x+b
    g1=dot(X[1],X[1]);g2=dot(X[1],X[2]);g3=dot(X[2],X[2])
    s=np.arange(nq)*TAU/nq
    records=[]
    for i in range(len(y)):
        p,u,V=pos[:,i]
        v0=norm(V);S=V/v0[:,None]
        Vq=derivative(V);Vy=derivative(u);v0y=dot(S,Vy)
        sig=clock(v0);qq=inverse(sig,s)
        h0=v0.mean();h0y=v0y.mean()
        sy=derivative(v0y/h0-v0*h0y/h0**2,order=-1);sy-=sy[0]
        qy= -sy*h0/v0
        L=Vy+Vq*qy[:,None]
        sy_t=(L-S*dot(L,S)[:,None])/v0[:,None]
        S=evaluate(S,qq);Sy=evaluate(sy_t,qq)
        # Reference center is the mean at normalized arclength.
        center=evaluate(p,qq).mean(axis=0)
        cy=evaluate(u+V*qy[:,None],qq).mean(axis=0)
        v=np.sqrt(g3[i]);vy=dot(X[2,i],X[4,i])/v
        h=v.mean();hy=vy.mean()
        gs=clock(v);qs=inverse(gs,s)
        gy=derivative(vy/h-v*hy/h**2,order=-1);gy-=gy[0]
        tangent=g2[i]/v
        E=g1[i];perp2=E-tangent**2
        ref=np.stack([tangent-h*gy,perp2,E,gy,v,tangent],axis=-1)
        records.append(dict(T=S,Ty=Sy,v=h,vy=hy,ref=evaluate(ref,qs),center=center,cy=cy,
                            sq=evaluate(gs-np.arange(material_n)*TAU/material_n,s)+s))
    return records


def median(V,Vy):
    c=np.zeros(3)
    for k in range(20):
        W=V-c;d=norm(W);T=W/d[:,None]
        A=(np.eye(3)[None]-T[:,:,None]*T[:,None,:])/d[:,None,None];M=A.mean(axis=0)
        rhs=T.mean(axis=0)
        if norm(rhs)<3e-13:break
        step=np.linalg.solve(M,rhs)
        c+=step*min(1.,.35*d.min()/(norm(step)+1e-30))
    assert norm(T.mean(axis=0))<2e-9
    w=Vy-np.linalg.solve(M,np.einsum('nij,nj->i',A,Vy)/len(V))
    Ty=np.einsum('nij,nj->ni',A,w)
    return T,Ty,A,M,w,d


def angular(n,m):
    u=np.arange(n)*TAU/n
    scalar=[np.ones(n)]
    for k in range(1,m+1):scalar.extend([np.cos(k*u),np.sin(k*u)])
    # A constant shift cancels exactly under the median.
    a=np.asarray(scalar[1:]).reshape(2*m,n)
    return (a[:,None,:,None]*np.eye(3)[None,:,None,:]).reshape(6*m,n,3)


def shape(rec,basis,p,py,jac):
    V=rec['T']+np.einsum('i,inc->nc',p,basis)
    Vy=rec['Ty']+np.einsum('i,inc->nc',py,basis)
    T,Ty,A,M,w,d=median(V,Vy)
    h,hy=rec['v'],rec['vy']
    P=h*derivative(T,order=-1)
    U=hy/h*P+h*derivative(Ty,order=-1)
    if not jac or len(p)==0:return P,U,T,None
    # Local derivatives with respect to p and p_y, before radial interpolation.
    ab=np.einsum('nij,knj->kni',A,basis)
    ci=np.linalg.solve(M,ab.mean(axis=1).T).T
    dv=basis-ci[:,None]
    Z=np.einsum('nij,knj->kni',A,dv)
    zeta=dot(T,w)
    da=-(Z*zeta[None,:,None]+T[None]*dot(Z,w[None])[:,:,None]+
         Ty[None]*dot(T[None],dv)[:,:,None])/d[None,:,None]
    cyi=np.linalg.solve(M,da.mean(axis=1).T).T
    Zy=da-np.einsum('nij,kj->kni',A,cyi)
    dP=h*derivative(Z,axis=1,order=-1)
    dU=hy/h*dP+h*derivative(Zy,axis=1,order=-1)
    return P,U,T,(dP,dU,Z)


def shift(z,theta,order=0):
    k=np.fft.fftfreq(len(z),1/len(z))
    return np.fft.ifft(np.fft.fft(z,axis=0)*(np.exp(-1j*k*theta)*(1j*k)**order)[:,None],axis=0).real


def row(rec,basis,p,py,jac):
    k=len(basis);w,b,th=p[k:k+3],p[k+3:k+6]+rec['cy'],p[-1]
    P,U,T,parts=shape(rec,basis,p[:k],py[:k],jac)
    ref=shift(rec['ref'],th)
    h,d2,E,gy,v,f=ref.T
    # Fixed positive scales simplify differentiation of the equations.
    scale=rec['ref'][:,2]
    vel=U+np.cross(w,P)+b
    tang=dot(T,vel);perp=vel-tang[:,None]*T
    z1=(tang+rec['v']*py[-1]-h)/np.sqrt(scale)
    z2=(dot(perp,perp)-d2)/scale
    z=np.r_[z1,z2]
    fullvel=vel+rec['v']*(gy+py[-1])[:,None]*T
    rows=np.array([(dot(fullvel,fullvel)-E)/E,(dot(fullvel,T)-f)/np.sqrt(E)])
    geo=(P,w,b,th,rows,T,U)
    if not jac:return z,geo
    n=len(E);a=np.zeros((2,n,k+7));ap=np.zeros_like(a)
    if k:
        dP,dU,Z=parts
        dvel=dU+np.cross(w,dP)
        dta=dot(dvel,T[None])+dot(vel[None],Z)
        a[0,:,:k]=dta.T
        a[1,:,:k]=(2*(dot(vel[None],dvel)-tang[None]*dta)).T
        dta=dot(dP,T[None])
        ap[0,:,:k]=dta.T
        ap[1,:,:k]=(2*dot(perp[None],dP)).T
    a[0,:,k:k+3]=np.cross(P,T);a[0,:,k+3:k+6]=T
    a[1,:,k:k+3]=2*np.cross(P,perp);a[1,:,k+3:k+6]=2*perp
    dr=shift(rec['ref'],th,1)
    a[0,:,-1]=dr[:,0];a[1,:,-1]=dr[:,1];ap[0,:,-1]=rec['v']
    for v_ in [a,ap]:
        v_[0]/=np.sqrt(scale)[:,None]
        v_[1]/=scale[:,None]
    return z,geo,(a,ap)


def radial(y,nr,k):
    u=y/2
    i=min(int(np.floor(u*nr)),nr-1)
    b,db=cardinal(np.array([u*nr-i]));b=b[0];db=db[0]*nr/2
    # Shape and material clock vanish to order three, pose velocities to order two.
    pp=np.full(k+7,3);pp[k:k+6]=2
    z=(4*u*(1-u))**pp
    zy=pp*(4*u*(1-u))**(pp-1)*(2-4*u)
    return i,b[:,None]*z,db[:,None]*z+b[:,None]*zy


class Problem:
    def __init__(self,data,y,nr,m):
        self.y=y;self.data=data;self.nr=nr;self.m=m
        self.nq=len(data[0]['T']);self.H=angular(self.nq,m)
        self.K=len(self.H)+7;self.rad=[radial(v,nr,self.K-7) for v in y]
    def eval(self,C,jac=False):
        rr=[];geom=[];mat=[];cols=[];ind=[0];n=self.nq
        for d,(i,B,D) in zip(self.data,self.rad):
            c=C[i:i+4];p=(B*c).sum(axis=0);py=(D*c).sum(axis=0)
            z=row(d,self.H,p,py,jac)
            rr.append(z[0]);geom.append(z[1])
            if jac:
                a,ap=z[2]
                loc=(a[:,:,None,:]*B+ap[:,:,None,:]*D).reshape(2*n,4*self.K)
                mat.append(loc.ravel())
                cols.append(np.tile(np.arange(i*self.K,(i+4)*self.K),2*n))
                ind.extend(ind[-1]+np.arange(1,2*n+1)*4*self.K)
        R=np.concatenate(rr)
        if not jac:return R,geom
        J=sparse.csr_matrix((np.concatenate(mat),np.concatenate(cols),np.asarray(ind)),
                            shape=(len(R),C.size))
        return R,geom,J
    def probe(self,C):
        i=len(self.y)//2
        _,B,D=self.rad[i]
        p=np.linspace(-.00003,.00007,self.K);py=np.linspace(.00006,-.00002,self.K)
        dp=np.cos(np.arange(self.K)+.3);dpy=np.sin(np.arange(self.K)+.7)
        eps=1.e-6
        z,_,(a,ap)=row(self.data[i],self.H,p,py,True)
        z1,_=row(self.data[i],self.H,p+eps*dp,py+eps*dpy,False)
        z2,_=row(self.data[i],self.H,p-eps*dp,py-eps*dpy,False)
        exact=np.einsum('ank,k->an',a,dp)+np.einsum('ank,k->an',ap,dpy)
        return float(max(abs((z1-z2)/(2*eps)-exact.ravel())))

    def fit(self,C,nit):
        history=[];damp=.025
        for j in range(nit):
            r,g,J=self.eval(C,True)
            scl=np.sqrt(np.mean(r*r))+1e-12
            wt=1+np.minimum(5.,abs(r)/scl)**.75
            J=J.multiply(wt[:,None]).tocsr()
            diag=1/np.maximum(.02,np.sqrt(np.asarray(J.power(2).sum(axis=0)).ravel()))
            ans=lsmr(J@sparse.diags(diag),-wt*r,damp=damp,atol=1e-7,btol=1e-7,maxiter=220+8*j)
            dc=(diag*ans[0]).reshape(C.shape)
            r0=np.max(abs(dc[:,:-7])) if self.K>7 else 0.
            dc/=max(1.,r0/.28,np.max(abs(dc[:,-1]))/.30)
            score=lambda x:np.mean(x*x)+.015*np.sqrt(np.mean(x**4))
            best=score(r);take=0.;saved=C
            for step in [1.,.5,.25,.125,.0625]:
                c=C+step*dc
                try:rr,_=self.eval(c)
                except (AssertionError,FloatingPointError,np.linalg.LinAlgError):continue
                ss=score(rr)
                if ss<best:best=ss;take=step;saved=c
            C=saved
            history.append([j,float(best),take,float(max(abs(r))),damp])
            damp=max(.00008,damp*.72) if take>=.25 else min(.5,damp*2)
        return C,history


def rebuild(problem,C):
    r,g=problem.eval(C)
    y=problem.y;n=problem.nq;q=np.arange(n)*TAU/n
    assert np.max(abs(np.diff(y)-np.diff(y)[0]))<1e-12
    dy=y[1]-y[0];O=np.eye(3);a=problem.data[0]['center'].copy()
    pos=[];metric=[]
    for i,(P,w,b,theta,rows,T,U) in enumerate(g):
        d=problem.data[i]
        qq=d['sq']+theta
        pos.append(evaluate(P,qq)@O.T+a)
        # Original target rows pulled back to the fixed q quadrature.
        ref=evaluate(d['ref'],d['sq'])
        metric.append(ref[:,[2,4,5]])
        if i+1<len(g):
            wh=(w+g[i+1][1])/2;bh=(b+g[i+1][2])/2
            a+=dy*O@Rotation.from_rotvec(dy*wh/2).apply(bh)
            O=O@Rotation.from_rotvec(dy*wh).as_matrix()
    P=np.array(pos);metric=np.array(metric)
    U=CubicSpline(y,P,axis=0)(y,1)
    Q=derivative(P,axis=1);E,v,f=metric.transpose(2,0,1)
    Gtest=np.array([(dot(U,U)-E)/E,(dot(U,Q)-v*f)/(v*np.sqrt(E)),
                    dot(Q,Q)/(v*v)-1])
    return dict(world=np.max(abs(Gtest),axis=(1,2)).tolist(),
                sampled_algebraic=np.max(abs(np.stack([o[4] for o in g])),axis=(0,2)).tolist(),
                angular_mean=max(norm(z[5].mean(axis=0)) for z in g),
                min_area=float(np.min(norm(np.cross(U,Q))/(v*np.sqrt(E-f*f)))),
                pose=O.tolist(),translation=a.tolist()),P


def main():
    word=os.environ['ARC_POSE']
    t,m={'middle_pose':(.5,0),'middle_shape':(.5,4),'early_shape':(.25,4),'late_shape':(.75,4)}[word]
    d=checked('WORLD_CAP','world-tilted-disk.npz','e1936364fef869a0ed52d713ff0c8ef7510d3520f6bf4e5828d51e4988c983ee')
    idx=[0,8,4,2,6,1,3,5,7].index(round(t*8))
    cap=d['seams'][idx,[0,1,3]]
    assert cap.shape==(3,176,3)
    M=Model(.001);W=previous.Waist(M,t,0.)
    old=checked('JOIN_SEED','polar_join.npz','d9155d32bdc74c1a905bfedda1787bcb29a2e12f7a3ca0febdd45b7d323393ba')
    prior=[]
    if t==.5:
        oldcap,_=previous.get_polar(2,t)
        target=oldcap[0]@old['R1'].T+old['a1']
        A=cap[0]-cap[0].mean(0);B=target-target.mean(0)
        uu,_,vv=np.linalg.svd(A.T@B)
        R=vv.T@np.diag([1.,1.,np.sign(np.linalg.det(vv.T@uu.T))])@uu.T
        a=target.mean(0)-cap[0].mean(0)@R.T
        prior=[(8,16,old['c0']),(14,26,old['c1'])]
    else:R,a=previous.start_pose(M,cap,t,0.)
    init=M,W,cap,R,a,prior
    logs=[];saved={};nr=9
    K=6*m+7;C=np.zeros((nr+3,K))
    for level,(ny,nq,work) in enumerate([(27,48,12),(39,72,17),(53,96,19)]):
        y=np.linspace(0.,2.,ny);f=Problem(conform(y,t,nq,384,init),y,nr,m)
        C,hist=f.fit(C,work)
        yfine=np.linspace(0.,2.,2*ny-1);ff=Problem(conform(yfine,t,2*nq,512,init),yfine,nr,m)
        data,P=rebuild(ff,C);saved['C'+str(level)]=C;saved['F'+str(level)]=P
        data.update(level=level,t=t,m=m,local_jacobian_probe=f.probe(C))
        print('ARC_POSE_RETURN',json.dumps(data,allow_nan=False),flush=True)
        data['history']=hist;logs.append(data)
        np.savez_compressed('arc_pose.npz',**saved)
        Path('arc_pose.json').write_text(json.dumps(logs,allow_nan=False)+'\n')
if __name__=='__main__':main()
