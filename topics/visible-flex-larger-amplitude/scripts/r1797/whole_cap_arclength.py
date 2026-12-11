"""Full upper cap of the four-turn belt, with a single initial metric.
Finite diagnostic. Both physical ports and their second jets are prescribed.
The lower cap is the fixed quarter-turn reflection of the upper cap.
Arclength/pose equations and their JVP are adapted from R1779.
"""
import os, json, hashlib
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.sparse.linalg import lsmr
from scipy.spatial.transform import Rotation
from functools import lru_cache
TAU=2*np.pi
L=5.9
DEPTH=.0001
RPOLE=.02
np.seterr(invalid='raise',divide='raise',over='raise')
def dot(a,b):return np.sum(a*b,axis=-1)
def norm(a):return np.sqrt(dot(a,a))
def cardinal(x):
    x=np.asarray(x)
    b=np.stack([(1-x)**3,3*x**3-6*x*x+4,-3*x**3+3*x*x+3*x+1,x**3],axis=-1)/6
    d=np.stack([-3*(1-x)**2,9*x*x-12*x,-9*x*x+6*x+3,3*x*x],axis=-1)/6
    return b,d

@lru_cache(None)
def constants(t,j):
    gamma=-np.arcsin(.7)+(np.pi/2+np.arcsin(.7))*t
    k=np.sin(gamma)*(-1)**j;h=np.cos(gamma);c=1/np.sqrt(1+k*k);s=k*c
    B=np.arccos(h/np.sqrt(2));eps=.0002;S=B+eps/2;u0=B-eps/2
    def chi(v):
        if v<=0:return 0.
        if v>=1:return 1.
        a=-1/v;b=-1/(1-v)
        if b-a>700:return 0.
        if a-b>700:return 1.
        return 1/(1+np.exp(b-a))
    def phi(v):return u0+eps*(v-quad(chi,0.,v,epsabs=2e-14,epsrel=2e-14)[0])
    Ic=quad(lambda v:np.cos(phi(v)),0.,1.,epsabs=2e-14,epsrel=2e-14)[0]
    Is=quad(lambda v:np.sin(phi(v)),0.,1.,epsabs=2e-14,epsrel=2e-14)[0]
    M=np.sin(u0)+eps*Ic
    b=6.54/2-S/c
    A=b+2*s*k*S+np.sqrt(2)*M*c*h
    Z=-s*h*S+np.sqrt(2)*M*s
    return k,h,c,s,B,S,u0,b,A,Z,M,Is,phi

def rim(t,n):
    q=np.arange(n)*TAU/n;X=q*(4*6.54)/TAU;Y=1.04;out=[]
    for xx in X:
        j=int(np.floor(xx/6.54));x=xx-j*6.54
        k,h,c,s,B,S,u0,b,A,Z,M,Is,ph=constants(float(t),j)
        a=j*np.pi/2;e=np.array([np.cos(a),np.sin(a),0.]);f=np.array([-np.sin(a),np.cos(a),0.]);z=np.array([0.,0.,1.])
        if x<=b+k*Y:
            F=x*e-A*f+Z*z+Y*(k*f+h*z);T=e;E=k*f+h*z;N=h*f-k*z;NN=np.zeros(3);MY=np.zeros(3)
        elif x>=6.54-b+k*Y:
            x-=6.54;e,f=f,-e;k=-k;Z=-Z
            F=x*e-A*f+Z*z+Y*(k*f+h*z);T=e;E=k*f+h*z;N=h*f-k*z;NN=np.zeros(3);MY=np.zeros(3)
        else:
            p=(e-f)/np.sqrt(2);qq=(e+f)/np.sqrt(2);R=np.sqrt(2)*s*qq+c*h*z;D=c*h*qq-np.sqrt(2)*s*z
            u=c*(x-6.54/2)-s*Y;v=s*(x-6.54/2)+c*Y
            au=abs(u)
            if au<=u0:
                angle=u;mm=np.sin(u);aa=np.cos(u)-np.cos(u0)+.0002*Is;curv=1.
            else:
                w=np.clip((au-u0)/.0002,0.,1.);angle=np.sign(u)*ph(w)
                mm=np.sign(u)*(np.sin(u0)+.0002*quad(lambda zz:np.cos(ph(zz)),0.,w,epsabs=3e-14,epsrel=3e-14)[0])
                aa=.0002*quad(lambda zz:np.sin(ph(zz)),w,1.,epsabs=3e-14,epsrel=3e-14)[0]
                if w<=0:curv=1.
                elif w>=1:curv=0.
                else:
                    a0=-1/w;b0=-1/(1-w)
                    curv=0. if a0-b0>700 else 1. if b0-a0>700 else 1/(1+np.exp(a0-b0))
            F=((b+A)/np.sqrt(2)+aa)*p+v*R+mm*D
            W=-np.sin(angle)*p+np.cos(angle)*D
            T=c*W+s*R;E=-s*W+c*R;N=-np.cos(angle)*p-np.sin(angle)*D
            NN=s*s*curv*N;MY=-c*s*curv*N
        out.append([F,E,T,NN,MY])
    return np.asarray(out).transpose(1,0,2)

def hp(s,order):
    coeff=[np.array([1,0,-3,2.]),np.array([0,1,-2,1.]),np.array([0,0,3,-2.]),np.array([0,0,-1,1.])]
    return np.array([np.polynomial.polynomial.polyval(s,np.polynomial.polynomial.polyder(a,order)) for a in coeff])

def raw(y,n,t):
    q=np.arange(n)*TAU/n
    F,E,T,NN,MY=rim(t,n);er=np.column_stack([np.cos(q),np.sin(q),np.zeros(n)])
    k,h,c,s,B,S,u0,b,A,Z,M,Is,ph=constants(float(t),0)
    high=1+h*(S/np.sqrt(2)+1.044)+(M-np.sin(B))+2*t
    C=RPOLE*er+np.array([0.,0.,high])
    ends=np.array([F,L*E,C,-L*er])
    bad=np.einsum('j,jqc->qc',hp(0.,2),ends)/L**2
    d=NN-bad
    dend=-np.einsum('j,jqc->qc',hp(1.,2),ends)/L**2
    pp=[];vv=[]
    for yy in y:
        u=yy/L
        p=np.einsum('j,jqc->qc',hp(u,0),ends)
        v=np.einsum('j,jqc->qc',hp(u,1),ends)/L
        if yy<DEPTH:
            x=yy/DEPTH
            # H20 has zero value and first jet, second jet one at the entrance.
            a=.5*x*x*(1-x)**3
            da=x-4.5*x*x+6*x**3-2.5*x**4
            p+=DEPTH**2*a*d;v+=DEPTH*da*d
        if L-yy<DEPTH:
            x=(L-yy)/DEPTH
            a=.5*x*x*(1-x)**3
            da=x-4.5*x*x+6*x**3-2.5*x**4
            p+=DEPTH**2*a*dend;v-=DEPTH*da*dend
        pp.append(p);vv.append(v)
    return np.asarray(pp),np.asarray(vv),T,MY

def normalized(y,n,t,material_n=768):
    pp,uu,T0,MY=raw(y,material_n,t)
    q=np.arange(material_n)*TAU/material_n;ss=np.arange(n)*TAU/n
    ans=[]
    for i,yy in enumerate(y):
        P,U=pp[i],uu[i]
        V=derivative(P);Vq=derivative(V);Vy=derivative(U)
        if yy==0:
            V=T0*(4*6.54)/TAU;Vy=MY*(4*6.54)/TAU
        if abs(yy-L)<1e-12:
            V=RPOLE*np.column_stack([-np.sin(q),np.cos(q),np.zeros(len(q))])
            Vy=-V/RPOLE
        speed=norm(V);assert speed.min()>1e-9
        T=V/speed[:,None];sv=dot(T,Vy)
        H=speed.mean();Hy=sv.mean();sig=clock(speed);qt=inverse(sig,ss)
        sy=derivative(sv/H-speed*Hy/H**2,order=-1);sy-=sy[0]
        qy=-sy*H/speed
        Z=Vy+Vq*qy[:,None]
        Ty=(Z-T*dot(T,Z)[:,None])/speed[:,None]
        P1=evaluate(P,qt);U1=evaluate(U+V*qy[:,None],qt)
        ans.append(dict(T=evaluate(T,qt),Ty=evaluate(Ty,qt),v=H,vy=Hy,
                        center=P1.mean(0),cy=U1.mean(0),rawP=P1,rawU=U1))
    return ans

def records(y,n,t,material_n):
    a=normalized(y,n,t,material_n);ref=normalized(y,n,0.,material_n)
    for d,r in zip(a,ref):
        # This is one initial input, expressed in normalized material arclength.
        z=dict(r);p,u,T,_=shape(z,np.zeros((0,n,3)),np.zeros(0),np.zeros(0),False)
        v=u+r['cy'];h=dot(T,v);E=dot(v,v);perp=E-h*h
        assert perp.min()>1e-12
        d['v']=r['v'];d['vy']=r['vy']
        d['ref']=np.stack([h,perp,E,np.zeros(n),np.full(n,r['v']),h],axis=-1)
        d['sq']=np.arange(n)*TAU/n
    return a

def radial(y,nr,k):
    u=y/L;i=min(int(np.floor(u*nr)),nr-1)
    b,db=cardinal(np.array([u*nr-i]));b=b[0];db=db[0]*nr/L
    pp=np.full(k+7,3);pp[k:k+6]=2
    z=(4*u*(1-u))**pp
    zy=pp*(4*u*(1-u))**(pp-1)*4*(1-2*u)/L
    return i,b[:,None]*z,db[:,None]*z+b[:,None]*zy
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



def world(prob,C):
    y=prob.y;n=prob.nq
    r,g=prob.eval(C)
    W=CubicSpline(y,[z[1] for z in g],axis=0)
    B=CubicSpline(y,[z[2] for z in g],axis=0)
    def ode(s,x):
        R=x[:9].reshape(3,3);w=W(s);b=B(s)
        return np.r_[np.cross(R,w[None,:]).ravel(),R@b]
    initial=np.r_[np.eye(3).ravel(),prob.data[0]['center']]
    sol=solve_ivp(ode,(0.,L),initial,t_eval=y,rtol=2e-11,atol=3e-13,method='DOP853')
    assert sol.success
    pose=sol.y.T;P=[]
    for i,(p,w,b,th,rows,T,U) in enumerate(g):
        P.append(evaluate(p,prob.data[i]['sq']+th)@pose[i,:9].reshape(3,3).T+pose[i,9:])
    P=np.asarray(P);spl=CubicSpline(y,P,axis=0);U=spl(y,1);UU=spl(y,2)
    V=derivative(P,axis=1);UV=derivative(U,axis=1);VV=derivative(V,axis=1)
    nn=np.cross(U,V);J=norm(nn);N=nn/np.maximum(J,1e-30)[:,:,None]
    e,f,gg=dot(U,U),dot(U,V),dot(V,V);det=e*gg-f*f
    ll,mm,nnn=dot(UU,N),dot(UV,N),dot(VV,N)
    H=(ll*gg-2*mm*f+nnn*e)/(2*np.maximum(det,1e-30))
    K=(ll*nnn-mm*mm)/np.maximum(det,1e-30)
    curv=abs(H)+np.sqrt(np.maximum(0,H*H-K))
    E=np.stack([d['ref'][:,2] for d in prob.data]);h=np.stack([d['ref'][:,0] for d in prob.data])
    hv=np.array([d['v'] for d in prob.data])[:,None]
    rows=np.array([(e-E)/E,(f-h*hv)/(hv*np.sqrt(E)),gg/hv**2-1])
    rim0=rim(prob.t,n)[0]
    # These are finite samples. No radius or whole-tube certificate is asserted.
    info=dict(world_rows=np.max(abs(rows),axis=(1,2)).tolist(),
              algebraic=max(abs(r)),curvature=float(curv.max()),
              min_area=float((J/(hv*np.sqrt(E))).min()),
              entrance_position=float(norm(P[0]-rim0).max()),
              inner_center=pose[-1,9:].tolist(),inner_pose=pose[-1,:9].reshape(3,3).tolist(),
              radial_min=float(np.min(np.sqrt(P[:,:,0]**2+P[:,:,1]**2))),
              bbox=(P.max((0,1))-P.min((0,1))).tolist())
    return info,P

def main():
    output=[];saved={}
    ybase=np.linspace(0.,L,65)
    base=Problem(records(ybase,128,0.,768),ybase,9,6);base.t=0.
    baseinfo,baseP=world(base,np.zeros((12,43)))
    print('BASE_RETURN',json.dumps(baseinfo,allow_nan=False),flush=True)
    saved['INITIAL_CAP']=baseP
    for t in [.5,1.]:
        m=6;nr=9;C=np.zeros((nr+3,6*m+7))
        for lev,(ny,nq,nit) in enumerate([(27,64,10),(41,96,15),(57,128,18)]):
            y=np.linspace(0.,L,ny)
            prob=Problem(records(y,nq,t,768),y,nr,m);prob.t=t
            C,hist=prob.fit(C,nit)
            yf=np.linspace(0.,L,2*ny-1)
            fine=Problem(records(yf,2*nq,t,1024),yf,nr,m);fine.t=t
            info,P=world(fine,C)
            info.update(t=t,level=lev,jacobian_probe=prob.probe(C),history=hist)
            print('CAP_RETURN',json.dumps(info,allow_nan=False),flush=True)
            output.append(info);saved['C_'+str(t)+'_'+str(lev)]=C;saved['P_'+str(t)+'_'+str(lev)]=P
            np.savez_compressed('oblique_cap.npz',**saved)
            Path('oblique_cap.json').write_text(json.dumps(output,allow_nan=False)+'\n')
if __name__=='__main__':main()
