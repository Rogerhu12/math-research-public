"""Periodic signed Gauss--Codazzi development on the original strictly convex rounding.

The tabulated geometry follows one side of the literal smooth maximum. Its
derivatives are analytic two-jets in the original (s,t) material coordinates,
where t=1-(f_A-f_B)/epsilon. Each snapshot saves the independently differentiated
Cartesian displacement as well as the developed frame and target second form.
"""
import json,sys
from pathlib import Path
from functools import lru_cache
import numpy as np
import side
import belt

class J:
    def __init__(self,x,d=0,e=0,dd=0,de=0,ee=0):
        self.z=np.broadcast_arrays(*[np.asarray(v) for v in (x,d,e,dd,de,ee)])
    def __add__(self,b):return J(*(x+y for x,y in zip(self.z,wrap(b).z)))
    __radd__=__add__
    def __neg__(self):return J(*[-x for x in self.z])
    def __sub__(self,b):return self+-wrap(b)
    def __rsub__(self,b):return wrap(b)+-self
    def __mul__(self,b):
        x,s,t,ss,st,tt=self.z;y,u,v,uu,uv,vv=wrap(b).z
        return J(x*y,s*y+x*u,t*y+x*v,ss*y+2*s*u+x*uu,st*y+s*v+t*u+x*uv,tt*y+2*t*v+x*vv)
    __rmul__=__mul__
    def __pow__(self,p):
        x,s,t,ss,st,tt=self.z
        a=p*x**(p-1);b=p*(p-1)*x**(p-2)
        return J(x**p,a*s,a*t,a*ss+b*s*s,a*st+b*s*t,a*tt+b*t*t)
    def __truediv__(self,b):return self*(wrap(b)**-1.)
    def __rtruediv__(self,b):return wrap(b)*(self**-1.)
def wrap(b):return b if isinstance(b,J) else J(b)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def per(x,y):return np.einsum('...i,...i->...',x,y)
def mat(R,x):return np.einsum('...ij,...j->...i',R,x)
def sk(w):
    D=np.zeros(w.shape[:-1]+(3,3))
    for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
        D[...,i,j]=-w[...,k];D[...,j,i]=w[...,k]
    return D

class Reference:
    def __init__(self,n,mode):
        self.n=n;self.s=np.arange(n)*belt.PERIOD/n
        X,N,_,_,_=side.Side(0).field(self.s,0.)
        rho=1/np.linalg.norm(X[:,3],axis=1);theta=np.arctan2(X[:,1,2],X[:,1,0])
        h=X[:,1];e=-N;rs=-22*64*np.cos(theta)**63*np.sin(theta)/rho
        core=X[:,0]-.996*N
        self.xi=[];self.norm=[]
        for j in (0,2):
            self.xi.append(J(core[:,j],(1-.996/rho)*h[:,j],0,.996*rs/rho**2*h[:,j]+(1-.996/rho)*e[:,j]/rho))
            self.norm.append(J(N[:,j],h[:,j]/rho,0,e[:,j]/rho**2-h[:,j]*rs/rho**2))
        self.sup=dot(self.xi,self.norm)
        self.wfreq=2j*np.pi*np.fft.fftfreq(n,d=belt.PERIOD/n)
        modes=np.arange(n//2+1)
        self.filt=np.exp(-(modes/mode)**10)
    def ds(self,z,p=1):
        f=self.wfreq[:self.n//2+1]**p;f[-1]=0
        shape=(len(f),)+(1,)*(z.ndim-1)
        return np.fft.irfft(np.fft.rfft(z,axis=0)*f.reshape(shape),n=self.n,axis=0)
    def db(self,z):
        return np.fft.irfft(np.fft.rfft(z)*self.wfreq[:self.n//2+1]*self.filt,n=self.n)
    @lru_cache(maxsize=600)
    def at(self,t):
        # Evaluate integrated weights as products, including t=0, so that no
        # derivative uses a negative power of a vanishing coordinate.
        U=J(t,0,1);t2=U*U;t4=t2*t2;t5=t4*U;t6=t5*U;t7=t6*U;t8=t7*U
        wb=(35/32)*(2*t4-(12/5)*t5+t6-t7/7)
        iw=(35/32)*((2/5)*t5-(2/5)*t6+t7/7-t8/56)
        fa=1-1e-5*iw;fb=fa-1e-5*(1-U)
        x,z=[q*(fa**.5) for q in self.xi];y=(3.61**2*fb-x*x)**.5
        base=[x,y,z];nx,nz=self.norm;wa=(1-wb)*(fa**.5)/self.sup
        raw=[wa*nx+wb*x/(3.61**2),wb*y/(3.61**2),wa*nz]
        size=dot(raw,raw)**-.5
        X=[b+.996*r*size for b,r in zip(base,raw)]
        X,P,Q,PP,PQ,QQ=[np.stack([u.z[j] for u in X],axis=-1) for j in range(6)]
        cross=np.cross(P,Q);area=np.linalg.norm(cross,axis=1);N=cross/area[:,None]
        # Dual tangent frame avoids subtracting nearly equal metric products.
        p=np.cross(Q,N)/area[:,None];q=np.cross(N,P)/area[:,None]
        D=[per(b,N) for b in (PP,PQ,QQ)]
        conn=np.stack([[per(v,b) for v in (p,q)] for b in (PP,PQ,QQ)],axis=0)
        return X,P,Q,N,p,q,D,conn,PP,PQ,QQ,area

def initial(A,phase):
    W,Ws,Wss=side.Side(0).width(A.s)
    f=side.Side(phase);Y,n,_,_,_=f.field(A.s,W)
    old=side.Side(0).field(A.s,W)[0]
    X,P,Q,N,p,q,D,conn,*_=A.at(0.)
    alpha=Q[:,1];T=Y[:,1];B=Y[:,2]
    N1=-n
    frame_new=np.stack([T,B,N1],axis=-1);frame_old=np.stack([old[:,1],old[:,2],N],axis=-1)
    R=frame_new@np.swapaxes(frame_old,-1,-2)
    X1=Y[:,1]+Ws[:,None]*Y[:,2]
    X2=Y[:,3]+2*Ws[:,None]*Y[:,4]+Ws[:,None]**2*Y[:,5]+Wss[:,None]*Y[:,2]
    L=per(X2,N1);M=alpha*per(Y[:,4]+Ws[:,None]*Y[:,5],N1)
    alpha_s=-alpha*Ws/(W+1.10)
    v0=alpha[:,None]*B
    vs0=alpha_s[:,None]*B+alpha[:,None]*(Y[:,4]+Ws[:,None]*Y[:,5])
    return np.column_stack((L-D[0],M-D[1],R.reshape(-1,9),np.zeros_like(X))),[Y[:,0],X1,X2,v0,vs0]

def rhs(A,t,state,just=False):
    X,P,Q,N,p,q,D,conn,PP,PQ,QQ,area=A.at(float(t))
    dl,dm=state[:,:2].T;l0,m0,n0=D;L=l0+dl
    if np.min(L)<1e-7 or np.max(abs(dl))>1.e3:raise ArithmeticError('lost tangential curvature/field size')
    dn=(-n0*dl+2*m0*dm+dm*dm)/L
    z=dm[:,None]*p+dn[:,None]*q;omega=np.cross(z,N)
    rs=state[:,2:11].reshape(-1,3,3)
    if just:return rs,mat(rs,Q),mat(rs,np.cross(omega,Q)+QQ),dl,dm,dn
    ss,st,tt=conn
    ldot=A.db(dm)+st[0]*dl+(st[1]-ss[0])*dm-ss[1]*dn
    mdot=A.db(dn)+tt[0]*dl+(tt[1]-st[0])*dm-st[1]*dn
    return np.column_stack((ldot,mdot,(rs@sk(omega)).reshape(-1,9),mat(rs,Q)))

def snapshot(A,t,state,cut):
    rs,V,VV,dl,dm,dn=rhs(A,t,state,True)
    X0,P,Q,N,p,q,D,conn,PP,PQ,QQ,area=A.at(float(t))
    U=state[:,11:14];Y=cut[0]+U
    xb,pb,qb,_,_,_,_,_,ppb,pqb,_,_=A.at(0.)
    inc=U-(X0-xb)
    Ys=cut[1]+P-pb+A.ds(inc);Yss=cut[2]+PP-ppb+A.ds(inc,2)
    Yst=cut[4]+PQ-pqb+A.ds(V-cut[3]-(Q-qb))
    C=np.cross(Ys,V);a=np.linalg.norm(C,axis=1);n=C/np.maximum(a[:,None],1e-25)
    g11=per(Ys,Ys);g12=per(Ys,V);g22=per(V,V)
    # True-strain whitening in the reference orthonormal frame.
    u=Ys/np.linalg.norm(P,axis=1)[:,None];punit=P/np.linalg.norm(P,axis=1)[:,None]
    b=per(Q,punit);height=area/np.linalg.norm(P,axis=1)
    vv=(V-b[:,None]*u)/height[:,None]
    gm=np.stack((per(u,u)-1,per(u,vv),per(vv,vv)-1),axis=1)
    spec=np.abs((gm[:,0]+gm[:,2])/2)+np.hypot((gm[:,0]-gm[:,2])/2,gm[:,1])
    ed=per(Yss,n);ff=per(Yst,n);gg=per(VV,n)
    mean=(ed*g22+gg*g11-2*ff*g12)/(2*a*a)
    gaussian=(ed*gg-ff**2)/(a*a)
    kc=abs(mean)+np.sqrt(np.maximum(0,mean*mean-gaussian))
    return dict(t=t,gram=float(np.max(spec)),k=float(np.max(kc)),min_tangent_bend=float(np.min(D[0]+dl)),
                compatibility=float(np.max(np.linalg.norm(Ys-mat(rs,P),axis=1))),
                frame_error=float(np.max(abs(rs@np.swapaxes(rs,-1,-2)-np.eye(3)))),area_ratio=float(min(a/area))),np.stack([Y,Ys,V,Yss,Yst,VV],axis=1)

def run(phase,n,mode,steps,out):
    phase=float(phase);n=int(n);mode=int(mode);steps=int(steps);out=Path(out);out.mkdir(parents=True,exist_ok=True)
    A=Reference(n,mode);state,cut=initial(A,phase)
    rows=[];data={};stop='end';saves=np.unique(np.r_[0,1,2,4,8,16,32,np.linspace(0,steps,41).round().astype(int)])
    for i in range(steps+1):
        t=1.95*i/steps
        try:
            if i in saves:
                report,j=snapshot(A,t,state,cut);rows.append(report)
                key=str(i);data['jets_'+key]=j;data['connection_'+key]=state[:,:11].copy()
                if not np.isfinite(report['k']):raise ArithmeticError('singular Cartesian chart')
            if i==steps:break
            h=1.95/steps;b=t+h/2;c=t+h
            k1=rhs(A,t,state)
            k2=rhs(A,b,state+h*k1/2);k3=rhs(A,b,state+h*k2/2);k4=rhs(A,c,state+h*k3)
            state=state+h/6*(k1+2*k2+2*k3+k4)
            if not np.all(np.isfinite(state)):raise ArithmeticError('nonfinite developed field')
        except ArithmeticError as err:
            stop=str(err);break
    np.savez_compressed(out/'developed-frames-and-cartesian-jet-readback.npz',s=A.s,**data)
    summary=dict(phase=phase,n=n,mode=mode,steps=steps,last_station=i,stop=stop,
        diagnostics=rows)
    (out/'positive-cap-material-compatibility.json').write_text(json.dumps(summary,indent=2))
    print('ROUNDING_READBACK',json.dumps(dict(phase=phase,grid=n,last_station=i,reason=stop,first=rows[:3],
           middle=rows[len(rows)//2:len(rows)//2+1],last=rows[-1:])),flush=True)
if __name__=='__main__':run(*sys.argv[1:])
