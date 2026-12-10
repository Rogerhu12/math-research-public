"""Re-shape the second saddle, keeping the three incoming metric jets exact."""
import numpy as np
from pathlib import Path
import math,sys,json,hashlib
from scipy.optimize import least_squares
pi=np.pi

def norm(a):return np.linalg.norm(a,axis=-1)
def wedge(a,b):return a[...,0]*b[...,1]-a[...,1]*b[...,0]
def positive(x,eps=.002):return eps*np.logaddexp(x/eps,0.)

# Positive sign means the loop maps positive projected area. For the smoothed
# kernel, the curl of (-Y,X)/(R^2+delta^2) is 2*delta^2/(R^2+delta^2)^2.
def price(L,centers):
    if not len(centers):return np.empty(0)
    centers=np.asarray(centers)
    U=L[:,None,:]-centers[None,:,:2];d=L[1:]-L[:-1]
    V=U[:-1];D=d[:,None,:]
    A=np.sum(D*D,axis=2);B=np.sum(V*D,axis=2)
    R=wedge(V,D)
    h=np.sqrt(R*R+A*centers[None,:,2]**2+1e-40)
    z=np.arctan2(B+A,h)-np.arctan2(B,h)
    return (z*R/h).sum(axis=0)/(2*pi)

def power():
    # Exact integer coefficients of the degree-seven Bernstein functions
    # for interior controls; the independent incoming jet is added separately.
    M=np.zeros((8,6))
    for i in range(1,7):
        for k in range(i,8):
            M[k,i-1]=math.comb(7,i)*math.comb(7-i,k-i)*(-1)**(k-i)
    return M

import subprocess,ctypes,tempfile
cpp=r"""
#include <cmath>
#include <vector>
#include <algorithm>
#include <array>
using namespace std;
using row=array<double,14>;
extern "C" int belt(int n,int m,double e,double C,double slope,const double *coeff,const double *t,row *w,row *out){
    // row=Jc,J^2 b,X,T,V,N ; time in true meridian units
    vector<row> b(n),k1(n),k2(n),k3(n),k4(n);
    vector<double> a(n+6),q(n+6);
    double h=2*acos(-1.)/n,dtmax=.158/n;
    auto R=[&](row *u,row *v,double s)->bool{
        double x=clamp(s/e,0.,1.);
        double z=0.,first=0.,v0=0.;
        for(int p=7;p>=0;p--){
            z=coeff[p]+x*z;
            first=coeff[p]/(p+1)+x*first;
            v0=coeff[p]/((p+1)*(p+2))+x*v0;
        }
        double j=slope+s*first,J=C+s*(slope+s*v0),d2=max(z,0.)/J;
        for(int i=0;i<n;i++){
            if(!(u[i][0]>.009))return false;
            double l=u[i][1]/(J*J),g=(l*l-d2)*J/u[i][0];
            if(!(abs(g)<22.)||(abs(l)+sqrt(d2))*dtmax>1.16*h*u[i][0])return false;
            q[i+3]=l;a[i+3]=J*g;
            for(int r=0;r<3;r++){
                v[i][2+r]=u[i][8+r];v[i][5+r]=l*u[i][11+r];
                v[i][8+r]=g*u[i][11+r];
                v[i][11+r]=-g*u[i][8+r]-l*u[i][5+r];
            }
        }
        for(int i=0;i<3;i++){
            a[i]=a[n+i];a[n+3+i]=a[i+3];
            q[i]=q[n+i];q[n+3+i]=q[i+3];
        }
        auto grad=[&](double *p){return (8*(p[1]-p[-1])+p[-2]-p[2])/(12*h);};
        for(int i=0;i<n;i++){
            v[i][0]=grad(&q[i+3])+j*a[i+3]/J;
            v[i][1]=grad(&a[i+3]);
            for(int j0=0;j0<2;j0++){
                auto V=[&](int d){int j=i+d;return u[j<0?j+n:j>=n?j-n:j][j0];};
                v[i][j0]+=.0012*(V(3)+V(-3)-6*(V(2)+V(-2))+15*(V(1)+V(-1))-20*V(0))/(.82/n);
            }
        }
        return true;
    };
    auto trial=[&](const vector<row>&f,double dt){
        for(int i=0;i<n;i++)for(int j=0;j<14;j++)b[i][j]=w[i][j]+dt*f[i][j];
    };
    double s=0;
    for(int h0=0;h0<m;h0++){
        // Count determined by normalized times only, independent of design.
        int count=max(1,int(ceil(.24*(t[h0]-(h0?t[h0-1]:0.))/dtmax)));
        double dt=(e*t[h0]-s)/count;
        for(int j0=0;j0<count;j0++){
            if(!R(w,k1.data(),s))return 100+h0;
            trial(k1,dt/2);
            if(!R(b.data(),k2.data(),s+dt/2))return 2;
            trial(k2,dt/2);
            if(!R(b.data(),k3.data(),s+dt/2))return 3;
            trial(k3,dt);
            if(!R(b.data(),k4.data(),s+dt))return 4;
            for(int i=0;i<n;i++)for(int j=0;j<14;j++)
                w[i][j]+=dt*(k1[i][j]+2*(k2[i][j]+k3[i][j])+k4[i][j])/6;
            s+=dt;
        }
        copy(w,w+n,out+h0*n);
    }
    return 0;
}
"""
def compile_wave():
    global wave
    with tempfile.TemporaryDirectory() as root:
        path=Path(root)
        (path/'belt.cpp').write_text(cpp)
        subprocess.run(['g++','-std=c++17','-O3','-march=x86-64-v2','-shared','-fPIC',str(path/'belt.cpp'),'-o',str(path/'belt.so')],check=True)
        wave=ctypes.CDLL(str(path/'belt.so')).belt
        ptr=np.ctypeslib.ndpointer(dtype=np.float64,flags="C_CONTIGUOUS")
        wave.argtypes=[ctypes.c_int]*2+[ctypes.c_double]*3+[ptr]*4
        wave.restype=ctypes.c_int


class Second:
    def __init__(self,cfg,p,n):
        self.cfg=cfg;self.M=power();self.n=n
        self.J0=float(p['J']);self.q0=float(p['Jp'])
        stride=len(p['field'])//n
        assert stride*n==len(p['field'])
        self.initial=np.column_stack([p['field'][::stride],p['spatial'][::stride]])
        self.ts=np.linspace(.01,1.,40)
        self.calls=0
    def apply(self,x,keep=False):
        self.calls+=1
        L=x[0];coef=self.M@x[1:]+self.cfg["dd"]*np.array([1,-7,21,-35,35,-21,7,-1])
        T=self.ts;n=self.n
        packet=self.initial.copy()
        z=np.empty((len(T),n,14))
        code=wave(n,len(T),L,self.J0,self.q0,coef,T,packet,z)
        if code:raise ArithmeticError(('wave',code))
        a=np.arange(8)
        s=L*T
        J=self.J0+s*self.q0+s*s*np.polynomial.polynomial.polyval(T,coef/((1+a)*(2+a)))
        j=self.q0+s*np.polynomial.polynomial.polyval(T,coef/(1+a))
        d2=np.polynomial.polynomial.polyval(T,coef)/J
        W=z[:,:,0]/J[:,None];m=z[:,:,1]/J[:,None]**2
        A=(m*m-d2[:,None])/W
        fc=self.cfg['R']*.5*(abs(A+W)+np.hypot(A-W,2*m))
        X,E,V,N=np.split(z[:,:,2:],4,axis=2)
        axis=np.array(self.cfg['axis'])
        flow=np.sum((X+self.cfg['R']*N)*(-N)*axis,axis=2)
        rad=norm(X)
        omega=J[-1]*(W[-1,:,None]*V[-1]-m[-1,:,None]*E[-1])+j[-1]*N[-1]
        t=J[-1]*E[-1]-np.cross(omega,X[-1])
        K=n//4+1
        vertical=np.column_stack([omega[:K,2],t[:K,2]])
        h=X[-1,:,2].min()
        hor=np.column_stack([t[:K,1]-h*omega[:K,0],-t[:K,0]-h*omega[:K,1]])
        v0=price(np.vstack([vertical,vertical[0]]),self.cfg['vertical'])
        v1=-price(np.vstack([hor,[0.,0.],hor[0]]),self.cfg['horizontal'])

        # Check both real-plane support directions. One charge is on nearest
        # azimuths, one on more remote pairs. No co-rotational closure correction.
        Y=X[-1]+self.cfg['R']*N[-1]
        ids=np.arange(0,n,max(1,n//192))
        d=Y[ids][None,:,:]-Y[ids][:,None,:]
        ref=np.einsum("ik,ijk->ij",N[-1,ids],d)
        dist=np.einsum('ijk,ijk->ij',d,d)
        rolled=(ref+np.eye(len(ids)))/np.maximum(1e-12,dist)
        zn=N[-1,:,2]
        curve=np.hypot(N[-1,:,0],N[-1,:,1])
        ang=np.unwrap(np.arctan2(-N[-1,:,1],-N[-1,:,0]))
        speed=np.diff(np.r_[ang,ang[0]+2*pi])*n/(2*pi)
        cen=norm(Y)
        # These inequalities are charged on the changed rim, and do not
        # certify the unknown cap that would continue this mouth.
        j0=J[-1];q0=j[-1]
        vel=omega[:K]

        def ls(x,scale,eps=.002):
            return scale*positive(np.asarray(x),eps).ravel()/np.sqrt(np.size(x))
        def form(f,g):
            return .5*(f@np.roll(g,-1)-g@np.roll(f,-1))
        tr=t+h*np.column_stack([omega[:,1],-omega[:,0],np.zeros(n)])
        sums=np.array([form(omega[:,i],tr[:,i]) for i in range(3)])
        budget=.5*sums.sum();horizontal=budget-sums[:2]
        area=-form(tr[:,0],tr[:,1]);gap=(1.47-h)*budget-area
        moment=np.r_[gap,horizontal,budget,area]
        residual=np.hstack([ls(.006-moment,.21,.015),ls(fc-.963,36.),ls(rad-1.461,100.),ls(.025-flow,8.),
            ls(.023-rolled,8.),ls(.016-zn,10.),ls(.035-speed,3.),
            ls(cen-1.165,18.),ls(.075-W,6.),
            ls(.002-v0,1.7,.003),ls(.002-v1,1.7,.003),
            self.cfg["shape_weight"]*np.diff(x[1:]),
            self.cfg["length_weight"]*(L-self.cfg['depth']),
            self.cfg["slope_weight"]*(q0-self.cfg['rate'])])
        if keep:
            diag=dict(moment=moment.tolist(),control=x.tolist(),focus=float(fc.max()),peak_radius=float(rad.max()),
                flow=float(flow.min()),turn=float(speed.min()),latitude=float(zn.min()),maximum_center=float(cen.max()),
                min_k=float(W.min()),exposure=float(rolled.min()),v0=v0.tolist(),v1=v1.tolist(),
                J=float(j0),q=float(q0),rms=float(norm(residual)),steps=self.calls)
            fields=dict(field=z[-1,:,:2],spatial=z[-1,:,2:],s=L,angle=np.arange(n)*2*pi/n,
                    J=j0,Jp=q0,control=x,values=z)
            return diag,fields
        return residual
    def run(self,seed):
        x=np.array(seed)
        first=self.apply(x)
        def fun(v):
            try:return self.apply(v)
            except ArithmeticError:return np.full_like(first,5.)
        result=least_squares(fun,x,bounds=(np.r_[.008,np.full(6,.0005)],np.r_[.239,np.full(6,2.1)]),
                       max_nfev=self.cfg['max_nfev'],diff_step=1e-5,ftol=1e-7,xtol=1e-8)
        return result.x

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    inp=Path(cfg['input'])
    assert hashlib.sha256(inp.read_bytes()).hexdigest()==cfg['sha']
    p=np.load(inp,allow_pickle=False)
    compile_wave()
    allout=[]
    for j,seed in enumerate(cfg['seeds']):
        c=cfg if seed[0]==0 else cfg['other']
        file=Path(c['input']);assert hashlib.sha256(file.read_bytes()).hexdigest()==c['sha']
        p=np.load(file);cfg['dd']=c.get('dd',0.) if seed[0] else 0.
        mid=seed[1:];report=[]
        for n,action in cfg['plan']:
            obj=Second(cfg,p,n)
            try:
                start=obj.apply(np.array(mid),True)[0]
                if action:mid=obj.run(mid)
                final,fields=obj.apply(np.asarray(mid),True)
            except ArithmeticError as exc:
                print('NEW_PROFILE_LOST',j,n,str(exc),flush=True);break
            fn=dest/f'new-shoulder-{j}-{n}.npz'
            np.savez_compressed(fn,**fields)
            item=dict(j=j,n=n,start=start,final=final,sha=hashlib.sha256(fn.read_bytes()).hexdigest())
            report.append(item)
            print('SECOND_BAND',json.dumps(item),flush=True)
        allout.append(report)
        (dest/'trials.json').write_text(json.dumps(allout,indent=2))
if __name__=='__main__':main()
