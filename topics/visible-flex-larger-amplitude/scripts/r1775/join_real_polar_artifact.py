"""Join a developed outer polar disk and a true material waist with complete C2 jets."""
import hashlib
import json
import os
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.integrate import cumulative_simpson
from scipy.interpolate import PchipInterpolator
from scipy.spatial.transform import Rotation
from scipy.sparse.linalg import lsmr
from balanced_nonplanar_waist import Model,dot,norm
from broken_mirror_chords import cardinal

PH=.785921669176776
YEND=2.


def get_polar(case,t):
    path=Path(os.environ['CAP_ARCHIVE'])
    file=next(path.rglob('full-polar-harmonics.npz'))
    assert hashlib.sha256(file.read_bytes()).hexdigest()=='2c3e378acca4b8f02a06ae4cbc8de69ddde7c678ba103d4c48477cca33696851'
    src=next(path.rglob('source.py')).read_text()
    prefix=src.split('\nN=np.unique(')[0]
    assert len(prefix)<len(src) and prefix.count('return data,vec(hor[0],z[0])')==1
    prefix=prefix.replace('return data,vec(hor[0],z[0])',
        'return np.stack([vec(hor[0],z[0]),U[0],vec(rot*(ay+1j*a*fy),b)[0]])')
    ns={};os.environ['HIGHER_POWER']='2'
    exec(compile(prefix,'polar_return.py','exec'),ns)
    dev=ns['Development'](11,176)
    data=np.load(file,allow_pickle=False)
    k=[0,8,4,2,6,1,3,5,7].index(round(8*t))
    result=dev.assess(t,data['states'][k])
    rim_id=k if k<2 else 2*k-1
    error=np.max(np.abs(result[0]-data['rims'][rim_id]))
    assert error<2e-11,error
    return result,error


def sample(src,q,order=0):
    n=src.shape[-2];k=np.fft.fftfreq(n,1/n)
    coef=np.fft.fft(src,axis=-2)/n
    if order:coef[...,n//2,:]=0
    a=np.exp(1j*q[:,None]*k)*(1j*k)**order
    return np.einsum('qj,...jc->...qc',a,coef).real


class Waist:
    def __init__(self,model,t,factor):
        self.m=model;self.c=np.cos(np.pi*t);self.s=-factor*np.sin(np.pi*t)
        self.axis=model.n;self.p=model.p
        z=np.linspace(0,2*np.pi,4097)
        V0=self.raw(z,1,0)[2];V=self.raw(z,self.c,self.s)[2]
        s0=cumulative_simpson(norm(V0),x=z,initial=0)
        s=cumulative_simpson(norm(V),x=z,initial=0)
        self.scale=s0[-1]/s[-1]
        self.clock=PchipInterpolator(z,s0)
        self.inv=PchipInterpolator(s,z)
    def raw(self,q,c,s):
        x,y=self.m.jets([0],q,PH); _,z=self.m.jets([0],q,PH+np.pi/4)
        P=x[:,0]+c*y[:,0]+s*z[:,0]
        return P-dot(P,self.axis)[...,None]*self.axis
    def jets(self,q):
        u=self.inv(self.clock(q)/self.scale)
        h=self.raw(u,self.c,self.s)
        v=self.raw(q,1,0)[2]
        up=norm(v)/(self.scale*norm(h[2]))
        x,_=self.m.jets([0],q,PH);x=x[:,0]
        F=self.scale*h[0]+dot(x[0],self.axis)[:,None]*self.axis
        V=self.scale*h[2]*up[:,None]+dot(x[2],self.axis)[:,None]*self.axis
        U=np.broadcast_to(self.p,V.shape)
        N=np.cross(V,U);N/=norm(N)[:,None]
        b=self.scale*dot(h[5],N)*up**2
        dat=self.m.data([0],q,PH)[0]
        yy=dat[:,0,None]*U+dat[:,1,None]*V+(dat[:,-1]/b)[:,None]*N
        return np.stack([F,U,yy])


def pol(y,side,derivative):
    v=(y/YEND if side==0 else 1-y/YEND)
    if derivative:
        Z=np.stack([-30*v*v+60*v**3-30*v**4,
                 1-18*v*v+32*v**3-15*v**4,v-4.5*v*v+6*v**3-2.5*v**4])
    else:
        Z=np.stack([1-10*v**3+15*v**4-6*v**5,v-6*v**3+8*v**4-3*v**5,
                    .5*(v**2-3*v**3+3*v**4-v**5)])
    return Z*(np.array([1,YEND*(-1 if side else 1),YEND**2])*
                 ((-1 if side else 1)/YEND if derivative else 1))[:,None]


class Spline:
    def __init__(self,y,q,nr,nf):
        x=y*nr/YEND
        idx=np.minimum(np.floor(x).astype(int),nr-1)
        V,D=cardinal(x-idx);D*=nr/YEND
        th=q*nf/(2*np.pi);j=np.floor(th+1e-14).astype(int)
        H,J=cardinal(th-j);J*=nf/(2*np.pi)
        g=y/YEND
        z=64*g**3*(1-g)**3
        zp=192*g*g*(1-g)**2*(1-2*g)/YEND
        ii=((idx[:,None,None,None]+np.arange(4)[None,None,:,None])*nf+
             (j[None,:,None,None]+np.arange(4)[None,None,None,:]-1)%nf)
        rows=np.arange(len(y)*len(q)).reshape(len(y),len(q),1,1)+np.zeros((1,1,4,4),int)
        self.n=(nr+3)*nf
        def mat(A,B):
            a=(A[:,None,:,None]*B[None,:,None,:]).ravel()
            return sp.coo_matrix((a,(rows.ravel(),ii.ravel())),shape=(len(y)*len(q),self.n)).tocsr()
        self.P=mat(z[:,None]*V,H)
        self.U=mat(zp[:,None]*V+z[:,None]*D,H)
        self.V=mat(z[:,None]*V,J)
    def field(self,c):
        return np.stack([h@c.T for h in [self.P,self.U,self.V]])


class Strip:
    def __init__(self,model,waist,cap,t,seed,ny,nq,prior):
        self.y=y=YEND*(1-np.cos(np.linspace(0,np.pi,ny)))/2
        self.q=q=np.arange(nq)*2*np.pi/nq
        fineq=np.arange(512)*2*np.pi/512
        def raw(z,q):
            x,b=model.jets(z,q,PH);_,s=model.jets(z,q,PH+np.pi/4)
            return x+np.cos(np.pi*t)*b-seed*np.sin(np.pi*t)*s
        r=raw(y,q)
        self.B=r[:3].reshape(3,-1,3).copy()
        if prior:
            for nr,nf,c in prior:self.B+=Spline(y,q,nr,nf).field(c)
        source=raw(np.array([0.,YEND]),fineq)[[0,1,3]]
        inner=waist.jets(fineq)
        self.h,self.hy=pol(y,1,False),pol(y,1,True)
        def evaluate(diff,side):
            z=sample(diff,q)
            zq=sample(diff,q,1)
            h=pol(y,side,0);hd=pol(y,side,1)
            return np.stack([np.einsum('jy,jqc->yqc',h,z),
                 np.einsum('jy,jqc->yqc',hd,z),np.einsum('jy,jqc->yqc',h,zq)]).reshape(3,-1,3)
        self.B+=evaluate(inner-source[:,0],0)-evaluate(source[:,1],1)
        self.cap=evaluate(cap,1)
        self.ones=np.stack([self.h[0],self.hy[0],np.zeros_like(y)])[:,:,None]+np.zeros((1,1,nq))
        self.ones=self.ones.reshape(3,-1,1)
        x,b=model.jets(y,q,PH);f=x+b
        U,V=f[1:3].reshape(2,-1,3)
        self.g=np.stack([dot(U,U),dot(U,V),dot(V,V)])
        self.den=self.g.copy();self.den[1]=np.sqrt(self.g[0]*self.g[2])
    def field(self,spl,c,R,a):
        cc=self.cap@R.T
        P=self.B+cc+self.ones*a+spl.field(c)
        _,U,V=P
        G=np.array([dot(U,U),dot(U,V),dot(V,V)])
        return P,cc,(G-self.g)/self.den
    def score(self,z):
        return np.mean(z*z)+.026*np.mean(z**4)**.5
    def solve(self,spline,c,R,a,nit):
        eye=np.eye(3);history=[];damp=.012
        for k in range(nit):
            P,cc,E=self.field(spline,c,R,a);_,U,V=P
            extra=np.zeros((2,6,len(U),3))
            for j in range(3):
                extra[:,j]=np.cross(eye[j],cc[1:])
                extra[:,j+3]=self.ones[1:]*eye[j]
            Jp=np.stack([2*dot(U[None],extra[0]).T,
                         (dot(U[None],extra[1])+dot(V[None],extra[0])).T,
                         2*dot(V[None],extra[1]).T])
            weights=(1+np.minimum(4.,abs(E)/(np.sqrt(self.score(E))+1e-10))**.58)/self.den
            rows=[[],[],[]]
            for i in range(3):
                rows[0].append(spline.U.multiply((2*U[:,i]*weights[0])[:,None]))
                rows[1].append((spline.U.multiply(V[:,i,None])+spline.V.multiply(U[:,i,None])).multiply(weights[1,:,None]))
                rows[2].append(spline.V.multiply((2*V[:,i]*weights[2])[:,None]))
            J=sp.hstack([sp.bmat(rows,format='csr'),sp.csr_matrix((Jp*weights[:,:,None]).reshape(-1,6))],format='csr')
            rhs=-(weights*self.den*E).ravel()
            scale=1/np.maximum(np.sqrt(np.asarray(J.power(2).sum(axis=0)).ravel()),.01)
            ans=lsmr(J@sp.diags(scale),rhs,damp=damp,atol=2e-7,btol=2e-7,maxiter=260+10*k)
            dx=scale*ans[0];dc=dx[:-6].reshape(c.shape);w,tr=dx[-6:-3],dx[-3:]
            best=self.score(E);take=0;save=(c,R,a)
            for step in [1.,.5,.25,.125,.0625,.03125]:
                RR=Rotation.from_rotvec(step*w).as_matrix()@R
                aa=a+step*tr;ccc=c+step*dc
                val=self.score(self.field(spline,ccc,RR,aa)[2])
                if val<best:best=val;save=ccc,RR,aa;take=step
            c,R,a=save
            damp=max(.00003,damp*.71) if take>=.25 else min(.25,damp*2.4)
            history.append([k,float(best),float(abs(E).max()),take,damp])
        return c,R,a,history


def start_pose(model,cap,t,seed):
    q=np.arange(cap.shape[1])*2*np.pi/cap.shape[1]
    x,b=model.jets([YEND],q,PH);_,z=model.jets([YEND],q,PH+np.pi/4)
    ref=(x+np.cos(np.pi*t)*b-seed*np.sin(np.pi*t)*z)[:,0]
    P=cap[0];Q=ref[0]
    H=(P-P.mean(0)).T@(Q-Q.mean(0))+.13*cap[1].T@ref[1]
    U,_,Vt=np.linalg.svd(H)
    signs=np.diag([1.,1.,np.sign(np.linalg.det(Vt.T@U.T))])
    R=Vt.T@signs@U.T
    return R,Q.mean(0)-P.mean(0)@R.T


def main():
    word=os.environ['POLAR_JOIN']
    t,seed={'linear_middle':(.5,0.),'rotating_middle':(.5,1.),
            'rotating_quarter':(.25,1.),'rotating_late':(.75,1.)}[word]
    cap,check=get_polar(2,t)
    M=Model(.001);W=Waist(M,t,seed)
    R,a=start_pose(M,cap,t,seed)
    records=[];arrays={};prior=[]
    for i,(ny,nq,nr,nf,nit) in enumerate([(31,48,8,16,16),(47,72,14,26,22),(63,96,21,38,26)]):
        mesh=Strip(M,W,cap,t,seed,ny,nq,prior)
        spc=Spline(mesh.y,mesh.q,nr,nf)
        c,R,a,hist=mesh.solve(spc,np.zeros((3,spc.n)),R,a,nit)
        fine=Strip(M,W,cap,t,seed,2*ny-1,2*nq,prior)
        real=Spline(fine.y,fine.q,nr,nf);P,_,E=fine.field(real,c,R,a)
        grid=E.reshape(3,len(fine.y),len(fine.q))
        E0,F0,G0=fine.g
        areas=norm(np.cross(P[1],P[2]))/np.sqrt(E0*G0-F0*F0)
        rec=dict(stage=i,t=t,seed=seed,previous_rim_check=float(check),
                 rows=np.max(abs(grid),axis=(1,2)).tolist(),inner=np.max(abs(grid[:,0]),axis=1).tolist(),
                 outer=np.max(abs(grid[:,-1]),axis=1).tolist(),min_area=float(areas.min()),history=hist)
        prior.append((nr,nf,c))
        records.append(rec)
        for tag,value in [('c',c),('R',R),('a',a)]:arrays[tag+str(i)]=value
        print('POLAR_JOIN_RETURN',json.dumps({k:v for k,v in rec.items() if k!='history'},
                                               allow_nan=False),flush=True)
        np.savez('polar_join.npz',**arrays)
        Path('polar_join.json').write_text(json.dumps(records,allow_nan=False)+'\n')
if __name__=='__main__':main()
