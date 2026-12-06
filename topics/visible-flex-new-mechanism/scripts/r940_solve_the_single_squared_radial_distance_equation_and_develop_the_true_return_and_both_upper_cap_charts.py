"""Solve the squared-distance Darboux equation on one complete cut cap and its fixed-metric return.

A scalar field uses native derivatives at the hard boundary and ambient
reference functions everywhere else, including the true compact pole chart.
Each actual reference differential is retained for a separate SO(3) development.
"""
import json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from scipy.signal import resample
from scipy.spatial import cKDTree
from scipy.linalg import solve
from scipy.spatial.transform import Rotation
import cap
def dot(a,b):
    return np.sum(a*b,axis=-1)

def covariant(J,N,V):
    T=J[:,1:3];A=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    E=A@T
    A[:,1,:]*=np.sign(dot(np.cross(E[:,0],E[:,1]),N))[:,None]
    E=A@T
    d=J[:,[3,4,4,5]].reshape(-1,2,2,3)
    C=np.einsum('nia,njb,nabc->nijc',A,A,d,optimize=True)
    C=C[:,[0,0,1],[0,1,1]];b=dot(C,N[:,None]);grad=(A@V[:,1:3,None])[:,:,0]
    H=V[:,[3,4,4,5]].reshape(-1,2,2);H=A@H@A.swapaxes(1,2)
    H=H[:,[0,0,1],[0,1,1]]-np.einsum('nic,njc,nj->ni',C,E,grad,optimize=True)
    return E,b,np.column_stack((V[:,0],grad,H))

def scalar_product(X):
    x,v,s,vv,vs,ss=X.transpose(1,0,2)
    return np.stack((dot(x,x)/2,dot(x,v),dot(x,s),dot(x,vv)+dot(v,v),
                        dot(x,vs)+dot(v,s),dot(x,ss)+dot(s,s)),axis=1)

def as_radial_rings(t):
    a=np.load('reference/d180-phase0-whole-upper.npz')
    keep=np.r_[True,np.diff(a['y'])>1.e-7]&(a['y']>=.30-1.e-9)&(a['y']<=1.34+1.e-9)
    y=a['y'][keep].copy();y[0]=.30;y[-1]=1.34
    js=np.arange(384)*(len(a['s'])//384)
    raw=a['jets'][keep][:,js];return y,a['s'][js],raw

class Hard:
    def __init__(self,t,original):
        if Path('actual-hard.npz').exists():
            z=np.load('actual-hard.npz');j=z['jets'][-1];n=len(j)
            om=2j*np.pi*np.fft.fftfreq(n,d=cap.PERIOD/n)
            j=np.fft.ifft(np.fft.fft(j,axis=0)*np.exp(om*.32*t/.95)[:,None,None],axis=0).real
        else:
            j=np.load('prior-height.npz')['six'][0]
        self.j=j;n=len(j);op=resample(original,n,axis=0)
        delta=scalar_product(j)-scalar_product(op)
        om=2j*np.pi*np.fft.fftfreq(n,d=cap.PERIOD/n);om[n//2]=0.
        def ds(x,d):
            return np.fft.ifft(np.fft.fft(x)*om**d).real
        self.func=[]
        for val,g,h in ((delta[:,0],delta[:,2],delta[:,5]),(delta[:,1],delta[:,4],ds(delta[:,4],1)),
                          (delta[:,3],ds(delta[:,3],1),ds(delta[:,3],2))):
            jets=np.stack((val,g,h),axis=1)
            self.func.append(BPoly.from_derivatives(np.linspace(0,cap.PERIOD,n+1),np.vstack((jets,jets[:1]))))
    def correction(self,y,s):
        x=y-.30;vals=np.zeros((len(s),6));args=s%cap.PERIOD
        # The initial taper is one on a genuine neighborhood of the true hard boundary.
        a=(y-.35)/.64
        clip=np.clip(a,0,1);inside=(a>0)&(a<1)
        h=1-clip**3*(10-15*clip+6*clip**2)
        hp=-30*clip**2*(1-clip)**2/.64*inside
        hpp=-60*clip*(1-clip)*(1-2*clip)/.64**2*inside
        for i,p in enumerate(self.func):
            from math import factorial
            m=x**i/factorial(i)
            d=0*x if i==0 else x**(i-1)/factorial(i-1)
            e=0*x if i<=1 else x**(i-2)/factorial(i-2)
            b=h*m;bp=hp*m+h*d;bpp=hpp*m+2*hp*d+h*e
            V=p(args);S=p(args,nu=1);SS=p(args,nu=2)
            vals+=np.stack((b*V,bp*V,b*S,bpp*V,bp*S,b*SS),axis=1)
        return vals

def encode(J,N,y,s,ret,hard):
    n=len(J);V=scalar_product(J)
    w=np.zeros((n,6));w[:,0]=1
    if ret:
        V+=hard.correction(y,s)
        # Both radial derivatives of all free perturbations vanish at the true edge.
        z=np.clip((y-.30)/.66,0,1);w[:,0]=z**3*(10-15*z+6*z*z)
        w[:,1]=30*z*z*(1-z)**2/.66;w[:,3]=60*z*(1-z)*(1-2*z)/.66**2
    E,b,F=covariant(J,N,V);_,_,g=covariant(J,N,w)
    return np.concatenate((J[:,0],E.reshape(n,6),N,b,F,g),axis=1)

def make_centers(physical,count):
    scale=np.array([1.35,1.20,.90]);cloud=physical/scale
    chosen=[int(np.argmax(cloud[:,1]))];dist=np.sum((cloud-cloud[chosen[0]])**2,axis=1)
    for j in range(1,count):
        i=int(np.argmax(dist));chosen.append(i);dist=np.minimum(dist,np.sum((cloud-cloud[i])**2,axis=1))
    spacing=cKDTree(cloud[chosen]).query(cloud[chosen],k=8)[0][:,-1]
    return physical[chosen],scale*np.maximum(spacing, .48)[:,None]*1.45

class Chunk:
    def __init__(self,table,centers,scales):
        X=table[:,:3];E=table[:,3:9].reshape(-1,2,3);N=table[:,9:12];b=self.b=table[:,12:15]
        self.x=X;self.E=E;self.N=N;self.K=b[:,0]*b[:,2]-b[:,1]**2
        self.IC=table[:,15:21];w=table[:,21:27];m=len(centers)
        op=self.ops=np.empty((6,len(X),m+4))
        def times(j,vals):
            f,g,h,p,q,v=vals
            op[0,:,j]=w[:,0]*f
            op[1,:,j]=w[:,0]*g+w[:,1]*f;op[2,:,j]=w[:,0]*h+w[:,2]*f
            op[3,:,j]=w[:,0]*p+2*w[:,1]*g+w[:,3]*f
            op[4,:,j]=w[:,0]*q+w[:,1]*h+w[:,2]*g+w[:,4]*f
            op[5,:,j]=w[:,0]*v+2*w[:,2]*h+w[:,5]*f
        for j,(center,scale) in enumerate(zip(centers,scales)):
            z=(X-center)/scale;u=np.maximum(1-dot(z,z),0)
            g0=2*z/scale;d=dot(E,g0[:,None,:]);inner=(E/scale)@(E/scale).swapaxes(1,2)
            grad=-5*u[:,None]**4*d
            nder=-5*u**4*dot(g0,N)
            A=20*u[:,None,None]**3*d[:,:,None]*d[:,None,:]-10*u[:,None,None]**4*inner
            d2=A[:,[0,0,1],[0,1,1]]+nder[:,None]*b
            times(j,(u**5,grad[:,0],grad[:,1],d2[:,0],d2[:,1],d2[:,2]))
        times(m,(1,0,0,0,0,0))
        for k in range(3):
            times(m+1+k,(X[:,k],E[:,0,k],E[:,1,k],b[:,0]*N[:,k],b[:,1]*N[:,k],b[:,2]*N[:,k]))
    def solve(self,coeff,jac=False):
        f,p,q,xx,xy,yy=(self.IC.T+self.ops@coeff)
        w2=2*f-p*p-q*q
        if np.min(w2)<=0 or np.min(f)<=0:raise ValueError(('support square',float(min(w2))))
        w=np.sqrt(w2);r=np.sqrt(2*f);A=xx-1;B=xy;C=yy-1
        det=(A*C-B*B)/w2;defect=det-self.K;weighted=r/w*defect
        half=(A+C)/(2*w);gap=np.hypot((A-C)/2,B)/w;curv=np.stack((half-gap,half+gap),axis=1)
        excess=np.sign(curv)*np.maximum(abs(curv)-1.047,0.)
        res=np.concatenate((weighted,.30*excess[:,0],.30*excess[:,1]))
        Ii=np.array([A/w,B/w,C/w]).T
        V=self.E[:,0]*p[:,None]+self.E[:,1]*q[:,None]+self.N*w[:,None]
        if not jac:return res,dict(f=f,w=w,curv=curv,V=V,h=Ii,gauss=defect,weight=weighted)
        dF,dp,dq,dxx,dxy,dyy=self.ops
        dW=(dF-p[:,None]*dp-q[:,None]*dq)/w[:,None]
        h11=(dxx-(A/w)[:,None]*dW)/w[:,None]
        h12=(dxy-(B/w)[:,None]*dW)/w[:,None]
        h22=(dyy-(C/w)[:,None]*dW)/w[:,None]
        ddet=(C/w)[:,None]*h11+(A/w)[:,None]*h22-2*(B/w)[:,None]*h12
        row=(r/w)[:,None]*ddet+defect[:,None]*(dF/(r*w)[:,None]-(r/w**2)[:,None]*dW)
        mean=(h11+h22)/2;gg=np.maximum(gap,1.e-13)
        diff=(((A-C)/(2*w))[:,None]*(h11-h22)/2+(B/w)[:,None]*h12)/gg[:,None]
        return res,np.concatenate((row,.30*(mean-diff)*(excess[:,0]!=0)[:,None],.30*(mean+diff)*(excess[:,1]!=0)[:,None]))

def stats(vals):
    return dict(count=len(vals['f']),fmin=float(np.min(vals['f'])),support=float(np.min(vals['w'])),
                K_error=float(np.max(abs(vals['gauss']))),frame_source=float(np.max(abs(vals['weight']))),
                peak=float(np.max(abs(vals['curv']))),source_rms=float(np.sqrt(np.mean(vals['weight']**2))))

def unpack(natural):
    x=natural[:,0];T=natural[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    # All reference strata have positive outward radial support.
    return N*np.sign(dot(N,x))[:,None]

class Reference:
    def __init__(self,t):
        y,s,J=as_radial_rings(t);self.y=y;self.s=s;self.hard=Hard(t,J[0]);self.raw=J
        self.rings=[];tables=[];labels=[];fit=[];ny,n=J.shape[:2];ii,jj=np.indices((ny,n))
        def add(table,tag,mask):
            labels.extend([tag]*len(table));tables.append(table);fit.extend(mask.ravel())
        self.ring_rows=[(0,J,unpack(J.reshape(-1,6,3)).reshape(ny,n,3))]
        p=J.reshape(-1,6,3)
        add(encode(p,unpack(p),y[ii].ravel(),s[jj].ravel(),True,self.hard),0,(ii%5==0)&(jj%4==0))
        for k,name in enumerate(('rectangular','actual-transitions','pole'),1):
            a=np.load('cap/cut-cap-0-'+name+'.npz');j=a['jets'];sh=j.shape[:-2]
            p=j.reshape(-1,6,3);N=a['N'].reshape(-1,3)
            if k==1:
                self.alpha=a['alpha'];self.caps=a['s'];self.capjet=j
                self.ring_rows.append((k,j,N.reshape(*sh,3)));i,u=np.indices(sh);mask=(i%4==0)&(u%3==0)
            elif k==2:mask=(np.arange(len(p))%6==0)
            else:i,u=np.indices(sh);mask=(i%3==0)&(u%3==0)
            add(encode(p,N,None,None,False,self.hard),k,mask)
        self.table=np.concatenate(tables);self.labels=np.asarray(labels);self.mask=np.array(fit)

from scipy.interpolate import CubicSpline

def rows_precompute(J,N,radius,arc,ret,model):
    sh=J.shape[:-2];mat=encode(J.reshape(-1,6,3),N.reshape(-1,3),None if not ret else radius.ravel(),
                              None if not ret else arc.ravel(),ret,model.ref.hard)
    V=[];Om=[];Second=[]
    for sl in np.array_split(np.arange(len(mat)),max(1,(len(mat)+4095)//4096)):
        ch=Chunk(mat[sl],model.centers,model.scales);res,data=ch.solve(model.coef)
        V.append(data['V']);b=data['h']-ch.b
        T=J.reshape(-1,6,3)[sl,1]
        uv=dot(ch.E,T[:,None]);a=uv[:,0]*b[:,0]+uv[:,1]*b[:,1];c=uv[:,0]*b[:,1]+uv[:,1]*b[:,2]
        om=np.cross(a[:,None]*ch.E[:,0]+c[:,None]*ch.E[:,1],ch.N)
        Om.append(om);Second.append(J.reshape(-1,6,3)[sl,3]+np.cross(om,T))
    return [np.concatenate(v).reshape(*sh,3) for v in (V,Om,Second)]

def frame(J):
    N=unpack(J);e=J[:,1]/np.linalg.norm(J[:,1],axis=1)[:,None]
    return np.stack((e,np.cross(N,e),N),axis=2)

def dev_path(param,J,N,s,ret,R,model,indices):
    arc=np.broadcast_to(s,param.shape)
    V,Om,Sec=rows_precompute(J,N,param,arc,ret,model)
    order=sorted(set(indices.ravel().tolist()));record={}
    def take(i):
        if i in order:
            calc=lambda a:(R@a[i,:,:,None])[:,:,0]
            record[i]=(calc(V),calc(J[:,:,1]),calc(Sec),R.copy())
    take(0)
    for i in range(0,len(param)-2,2):
        dt=param[i+2]-param[i]
        # Right-multiplicative fourth-order Magnus for the linearly varying
        # rotation rate, Simpson quadrature for its mean.
        w=dt[:,None]*(Om[i]+4*Om[i+1]+Om[i+2])/6+dt[:,None]**2*np.cross(Om[i],Om[i+2])/12
        R=R@Rotation.from_rotvec(w).as_matrix()
        take(i+2)
    def assemble(k):
        data=np.array([record[i][k] for i in order])
        return data[np.searchsorted(order,indices),np.arange(len(s))[None]]
    return R,[assemble(k) for k in range(4)]

def strip_metrics(j,r,angles):
    X,Q,QQ,R=r
    n=X.shape[1];om=2j*np.pi*np.fft.fftfreq(n,d=cap.PERIOD/n);om[n//2]=0.
    def ds(x,d):return np.fft.ifft(np.fft.fft(x,axis=1)*om[None,:,None]**d,axis=1).real
    # The finite map is the exact reference plus the trigonometric interpolant
    # of the displacement. This differentiates its physical angular change.
    P=j[:,:,2]+ds(X-j[:,:,0],1);PP=j[:,:,5]+ds(X-j[:,:,0],2)
    PQ=j[:,:,4]+ds(Q-j[:,:,1],1)
    T=np.stack((Q,P),axis=2);g=T@T.swapaxes(-1,-2);t0=j[:,:,1:3];g0=t0@t0.swapaxes(-1,-2)
    L=np.linalg.inv(np.linalg.cholesky(g0));e=L@(g-g0)@L.swapaxes(-1,-2)
    N=np.cross(Q,P);N/=np.linalg.norm(N,axis=2)[...,None]
    N0=unpack(j.reshape(-1,6,3)).reshape(*N.shape)
    sign=np.sign(dot(np.cross(t0[:,:,0],t0[:,:,1]),N0));N*=sign[...,None]
    H=np.stack((dot(QQ,N),dot(PQ,N),dot(PQ,N),dot(PP,N)),axis=2).reshape(*g.shape)
    W=np.linalg.inv(np.linalg.cholesky(g));k=np.linalg.eigvalsh(W@H@W.swapaxes(-1,-2))
    op=P-(R@j[:,:,2,:,None])[:,:,:,0]
    return dict(gram=float(np.max(abs(np.linalg.eigvalsh(e)))),entries=np.max(abs(e),axis=(0,1)).tolist(),
        peak=float(np.max(abs(k))),support=float(np.min(dot(X,N))),frame_slip=float(np.max(np.linalg.norm(op,axis=-1))),
        min_area=float(np.min(np.sqrt(np.linalg.det(g))))),np.stack((X,Q,P,QQ,PQ,PP),axis=2),N

def return_eval(ref,ids):
    y=ref.y;raw=ref.raw[:,ids]
    points=np.empty(2*len(y)-1);points[::2]=y;points[1::2]=(y[:-1]+y[1:])/2
    J=np.empty((len(points),len(ids),6,3))
    for a,b in zip((.30,.34,.94,.98,1.22),(.34,.94,.98,1.22,1.34)):
        yes=(y>=a-1.e-10)&(y<=b+1.e-10);at=(points>=a-1.e-10)&(points<=b+1.e-10)
        J[at]=CubicSpline(y[yes],raw[yes],axis=0)(points[at])
    return np.broadcast_to(points[:,None],J.shape[:2]),J,unpack(J.reshape(-1,6,3)).reshape(*J.shape[:2],3)

def cap_eval(ref,s,order):
    n=len(s);regular=ref.alpha
    # Supply additional material stations on both sides of every actual narrow
    # smoothing region. Different material rays have different station locations.
    az,ss,_,_=cap.transition_nodes(s,0.);all_alpha=[];markers=[]
    for v in s:
        original=np.unique(np.r_[regular,az[abs(ss-v)<1.e-10]])
        pieces=np.concatenate([np.linspace(x,y,order+1)[:-1] for x,y in zip(original[:-1],original[1:])]+[original[-1:]])
        positions=np.searchsorted(pieces,regular)
        markers.append(2*positions);all_alpha.append(pieces)
    length=max(map(len,all_alpha));nodes=np.column_stack([np.pad(z,(0,length-len(z)),mode='edge') for z in all_alpha])
    q=np.empty((2*length-1,n));q[::2]=nodes;q[1::2]=(nodes[:-1]+nodes[1:])/2
    vals=cap.evaluate_in_chunks(q,np.broadcast_to(s,q.shape),0.)
    return q,vals['jets'],vals['N'],np.array(markers).T

def poles(ref,s,qj,RR,model):
    n=len(s);base=qj[-1,:,0][:,[0,2]];t=np.linspace(0,1,9)
    def shoots(start,goal,R):
        dx=goal-start;xy=start[None]+t[:,None,None]*dx[None]
        raw,N=cap.pole_graph(xy[:,:,0],xy[:,:,1])
        sh=raw.shape[:2];table=encode(raw.reshape(-1,6,3),N.reshape(-1,3),None,None,False,ref.hard)
        ch=Chunk(table,model.centers,model.scales);_,d=ch.solve(model.coef)
        tangent=raw[:,:,1]*dx[None,:,0,None]+raw[:,:,2]*dx[None,:,1,None]
        uv=dot(ch.E,tangent.reshape(-1,1,3));b=d['h']-ch.b
        x=uv[:,0]*b[:,0]+uv[:,1]*b[:,1];y=uv[:,0]*b[:,1]+uv[:,1]*b[:,2]
        om=np.cross(ch.E[:,0]*x[:,None]+ch.E[:,1]*y[:,None],ch.N).reshape(*sh,3)
        for i in range(0,len(t)-2,2):
            dt=t[i+2]-t[i];v=dt*(om[i]+4*om[i+1]+om[i+2])/6+dt**2*np.cross(om[i],om[i+2])/12
            R=R@Rotation.from_rotvec(v).as_matrix()
        V=d['V'].reshape(*sh,3)[-1];return (R@V[:,:,None])[:,:,0],R
    common,Rp=shoots(base,base*0,RR.copy());rad=int(np.argmax(np.linalg.norm(common-common[0],axis=1)))
    # A separate Cartesian chart is anchored once and independently developed
    # at its center and around the overlap on the true regular polar graph.
    def world(x,z):
        tar=np.column_stack((x.ravel(),z.ravel()))
        return shoots(0*tar,tar,np.broadcast_to(Rp[0],(len(tar),3,3)).copy())[0].reshape(*x.shape,3)
    xx,zz=np.meshgrid(np.linspace(-.026,.026,13),np.linspace(-.026,.026,13),indexing='ij');h=2.e-5
    C=world(xx,zz);cxp=world(xx+h,zz);cxm=world(xx-h,zz);czp=world(xx,zz+h);czm=world(xx,zz-h)
    d1=(cxp-cxm)/(2*h);d2=(czp-czm)/(2*h);d11=(cxp-2*C+cxm)/h**2;d22=(czp-2*C+czm)/h**2
    d12=(world(xx+h,zz+h)-world(xx+h,zz-h)-world(xx-h,zz+h)+world(xx-h,zz-h))/(4*h*h)
    jr,_=cap.pole_graph(xx,zz);F=np.stack((d1,d2),axis=2);g=F@F.swapaxes(-1,-2);g0=jr[:,:,1:3]@jr[:,:,1:3].swapaxes(-1,-2)
    L=np.linalg.inv(np.linalg.cholesky(g0));err=L@(g-g0)@L.swapaxes(-1,-2)
    N=np.cross(d2,d1);N/=np.linalg.norm(N,axis=-1)[...,None];b=np.stack((dot(d11,N),dot(d12,N),dot(d12,N),dot(d22,N)),axis=2).reshape(*g.shape)
    M=np.linalg.inv(np.linalg.cholesky(g));k=np.linalg.eigvalsh(M@b@M.swapaxes(-1,-2))
    xcap=(RR@rows_precompute(qj[-1:],unpack(qj[-1]),np.zeros((1,n)),np.zeros((1,n)),False,model)[0][0,:,:,None])[:,:,0]
    overlap=np.linalg.norm(world(base[:,0],base[:,1])-xcap,axis=1)
    return dict(pole_spread=float(np.linalg.norm(common[rad]-common[0])),overlap=float(np.max(overlap)),
        frame_spread=float(np.max(Rotation.from_matrix(Rp@Rp[0].T).magnitude())),
        gram=float(np.max(abs(np.linalg.eigvalsh(err)))),peak=float(np.max(abs(k)))),C,N

def pair_gates(X,N,r):
    allx=np.vstack((X,-X));alln=np.vstack((N,-N))
    centers_plus=allx+r*alln;centers_minus=allx-r*alln
    nearest=cKDTree(allx)
    return dict(count=len(allx),outer=float(np.min(nearest.query(centers_plus)[0])-r),
         inner=float(np.min(nearest.query(centers_minus)[0])-r),
         opposite=float(np.min(cKDTree(centers_plus).query(centers_minus)[0])-2*r))

def develop(model,t,tag,order):
    ref=model.ref;n=192 if order==1 else 384;ids=np.arange(n)*(len(ref.s)//n);s=ref.s[ids]
    capids=np.arange(n)*(len(ref.caps)//n) if len(ref.caps)%n==0 else None
    raw=resample(ref.hard.j,n,axis=0);init=frame(ref.raw[0,ids]);R=frame(raw)@init.swapaxes(-1,-2)
    v,j,N=return_eval(ref,ids);a=np.broadcast_to(np.arange(0,len(v),2)[:,None],(len(ref.y),n))
    R,data=dev_path(v,j,N,s,True,R,model,a);ret,Jr,Nr=strip_metrics(ref.raw[:,ids],data,s)
    q,j,N,idx=cap_eval(ref,s,order);R,data=dev_path(q,j,N,s,False,R,model,idx)
    jc=ref.capjet[:,capids] if capids is not None and max(abs(ref.caps[capids]-s))<1.e-11 else cap.evaluate_in_chunks(ref.alpha[:,None],s[None,:],0.)['jets'];head,Jc,Nc=strip_metrics(jc,data,s);pole,C,Np=poles(ref,s,jc,R,model)
    hard=np.load('actual-hard.npz');J=hard['jets'];full=resample(J[::max(1,len(J)//12)],n,axis=1)
    om=2j*np.pi*np.fft.fftfreq(n,d=cap.PERIOD/n)
    full=np.fft.ifft(np.fft.fft(full,axis=1)*np.exp(om*.32*t/.95)[None,:,None,None],axis=1).real
    HN=unpack(full.reshape(-1,6,3)).reshape(*full.shape[:2],3)
    X=np.vstack((Jr[::3,::3,0].reshape(-1,3),Jc[::2,::3,0].reshape(-1,3),C.reshape(-1,3),full[:,:,0].reshape(-1,3)))
    NN=np.vstack((Nr[::3,::3].reshape(-1,3),Nc[::2,::3].reshape(-1,3),Np.reshape(-1,3),HN.reshape(-1,3)))
    balls=pair_gates(X,NN,.946346)
    output=dict(returning=ret,upper=head,pole=pole,ordered_balls=balls,initial_hard_six=np.max(abs(Jr[0]-raw),axis=(0,2)).tolist(),
       seams=[float(np.max(np.linalg.norm(Jr[-1,:,0]-Jc[0,:,0],axis=-1)))],
       outlet_chords=[float(np.linalg.norm(Jr[-1,i,0]-Jr[-1,i+n//2,0])) for i in (0,n//4)])
    np.savez_compressed('out/'+tag+'.npz',s=s,y=ref.y,alpha=ref.alpha,return_six=Jr,return_N=Nr,cap_six=Jc,
       cap_N=Nc,pole=C,pole_N=Np,coeff=model.coef,centers=model.centers,scales=model.scales,rotation_end=R)
    return output

class Fit:
    def __init__(self,ref,m):
        self.ref=ref;ix=np.flatnonzero(ref.mask);self.centers,self.scales=make_centers(ref.table[ix,:3],m)
        self.coef=np.zeros(len(self.centers)+4)
        self.work=Chunk(ref.table[ix],self.centers,self.scales)
        self.held=[(ids,Chunk(ref.table[ids],self.centers,self.scales)) for ids in np.array_split(np.arange(len(ref.table)),32)]
        tags=ref.labels[ix]
        # Equal total weight for the actual return, cap chart, newly evaluated
        # narrow transition roots and the regular pole.
        self.weights=np.concatenate([np.sqrt(len(ix)/(4*np.bincount(tags)[tags]))]*3)
    def check(self,c):
        views={}
        for ix,ch in self.held:
            _,u=ch.solve(c)
            for k in np.unique(self.ref.labels[ix]):
                select=self.ref.labels[ix]==k
                info=stats({k0:v[select] for k0,v in u.items()})
                j=str(k)
                if j not in views:views[j]=info;continue
                old=views[j]
                for name in ('K_error','frame_source','peak','source_rms'):old[name]=max(old[name],info[name])
                for name in ('fmin','support'):old[name]=min(old[name],info[name])
                old['count']+=info['count']
        return dict(parts=views,max_source=max(v['frame_source'] for v in views.values()),
            max_shape=max(v['peak'] for v in views.values()),min_support=min(v['support'] for v in views.values()))
    def optimize(self):
        history=[]
        for it in range(8):
            c=self.coef.copy();res,J=self.work.solve(c,True);w=self.weights;force=w*res
            C=w[:,None]*J
            # Keep unresolved exact-zero far-field constraints and free rigid
            # translations well-scaled in the mixed-type reference.
            diag=np.maximum(1.e-4,1.e-5*np.sum(C*C,axis=0))
            d=solve(C.T@C+np.diag(diag),-C.T@force,assume_a='pos')
            current=self.check(c);steps=[];accepted=False
            for a in (1.,.5,.25,.125,.0625,.03125,.015625):
                v=c+a*d
                try:
                    rr,_=self.work.solve(v)
                    if np.linalg.norm(w*rr)>=np.linalg.norm(force):continue
                    st=self.check(v);steps.append([a,st['max_source'],st['max_shape']])
                except (ValueError,np.linalg.LinAlgError):continue
                if st['max_source']<=1.00001*current['max_source'] and st['max_shape']<=max(1.0472,current['max_shape']+.0005):
                    self.coef=v;accepted=True;break
            history.append(dict(iteration=it,starting=current,rms=float(np.linalg.norm(force)/np.sqrt(len(force))),accepted=accepted,trials=steps))
            np.savez_compressed('out/scalar-step-'+str(it)+'.npz',coeff=self.coef,centers=self.centers,scales=self.scales)
            if not accepted:break
        return history
def main():
    p=Path('out');p.mkdir(exist_ok=True)
    t=float(sys.argv[1]);ref=Reference(t);m=Fit(ref,90)
    # Independent reference consistency on every native component before fitting.
    bare=[]
    for ix,ch in m.held:
        X=ch.x;N=ch.N;w0=dot(X,N);gp=dot(ch.E,X[:,None])
        original=ch.IC.copy();ch.IC=np.column_stack((dot(X,X)/2,gp,1+w0*ch.b[:,0],w0*ch.b[:,1],1+w0*ch.b[:,2]))
        _,z=ch.solve(m.coef);ch.IC=original
        bare.append([float(max(abs(z['weight']))),float(np.max(abs(z['V']-X)))])
    init=m.check(m.coef);hist=m.optimize();end=m.check(m.coef)
    rec=dict(phase=t,zero_reference_max=np.max(bare,axis=0).tolist(),reference_sites=len(ref.table),fit_sites=int(ref.mask.sum()),initial=init,history=hist,final=end)
    (p/'whole-scalar.json').write_text(json.dumps(rec,indent=2))
    print('FULL_SQUARED_DISTANCE_FIELD',json.dumps(dict(phase=t,initial=init,final=end,accepted=sum(x['accepted'] for x in hist))),flush=True)
    for order in (1,2):
        v=develop(m,t,'full-developed-sphere-'+str(order),order)
        rec['development'+str(order)]=v
        (p/'whole-scalar.json').write_text(json.dumps(rec,indent=2))
        print('TRUE_SPHERICAL_DEVELOPMENT',json.dumps(dict(phase=t,order=order,physical=v)),flush=True)
if __name__=='__main__':main()
