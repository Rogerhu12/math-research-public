"""A true Bonnet disk with a Cartesian, reflection-closed exterior shoulder.

Run with Python, NumPy and SciPy. No external scientific inputs.
"""
import argparse
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline, BPoly
from scipy.optimize import least_squares


def dots(a, b):
    return np.einsum('ij,ij->i', a, b)


def scalar(params):
    C, H0, eps = params
    def rhs(R, v):
        h, p, H = v
        l = np.exp(h)
        d = 1 - eps**2 * R**4
        A = C / (l*l*d)
        D = l*l*(A*A-H*H)
        return [p, D-p/R if R else D/2, -4*eps*C*R/(l*l*d*d)]
    return solve_ivp(rhs, (0,1), [0,0,H0], rtol=3e-12, atol=1e-13,
                     method='DOP853', dense_output=True).sol


def pole_cut(params, u, radii=(1.,)):
    C, _, eps = params
    radial = scalar(params)
    z = np.exp(-2j*u)
    def coeff(R):
        h,p,H = radial(R)
        l=np.exp(h); t=eps*R*R; A=C/(l*l*(1-t*t))
        w=(z-t)/(1-t*z)
        wu=-2j*(1-t*t)*z/(1-t*z)**2
        wuu=-4*(1-t*t)*z*(1+t*z)/(1-t*z)**3
        return l,1+R*p,H+A*w.real,A*w.imag,H-A*w.real,A*wu,A*wuu
    def fun(R, v):
        F,E,T,N=v.reshape(4,len(u),3)
        l,_,a,b,*_=coeff(R)
        return (l*np.stack((E,a[:,None]*N,b[:,None]*N,
                            -a[:,None]*E-b[:,None]*T))).ravel()
    E=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)))
    T=np.column_stack((-np.sin(u),np.cos(u),np.zeros_like(u)))
    N=np.tile([0,0,1.],(len(u),1))
    v=solve_ivp(fun,(0,1),np.stack((np.zeros_like(E),E,T,N)).ravel(),method='DOP853',
                t_eval=radii,rtol=2e-11,atol=1e-12).y.T.reshape(-1,4,len(u),3)
    F,E,T,N=v[-1]
    r,k,a,b,c,d,dd=coeff(1.)
    def mul(a,b): return a[:,None]*b
    Eu=k*T+r*mul(b,N); Tu=-k*E+r*mul(c,N); Nu=-r*(mul(b,E)+mul(c,T))
    Nuu=-r*(mul(d.imag,E)+mul(b,Eu)-mul(d.real,T)+mul(c,Tu))
    return np.array([[F,E,mul(a,N)],[r*T,Eu,mul(d.real,N)+mul(a,Nu)],
                     [r*Tu,k*Tu+r*(mul(d.imag,N)+mul(b,Nu)),
                      mul(dd.real,N)+2*mul(d.real,Nu)+mul(a,Nuu)]]),v


class Shoulder:
    def __init__(self, params, spans, harmonics, length, nt, nq, budget, curvature):
        self.params=params; self.spans=spans; self.harmonics=harmonics
        self.budget=budget; self.curvature=curvature; self.L=length
        p=4; h=1/spans; knots=np.r_[[0]*p,np.linspace(0,1,spans+1),[1]*p]; n=len(knots)-p-1
        self.u=np.linspace(0,np.pi/2,nq); self.t=np.linspace(0,1,nt)
        self.nt=nt; self.nq=nq; self.n=n; self.ix=[]
        self.w=np.r_[.5,np.ones(nq-2),.5]/(nq-1)
        jet,self.cap_movie=pole_cut(params,self.u,np.linspace(0,1,25));self.capjet=jet
        spline=BSpline(knots,np.eye(n),p); Bs=[spline(self.t,nu=i) for i in range(3)]
        fixed=np.zeros((3,n,nq,3)); jet[:,1]*=length;jet[:,2]*=length**2
        fixed[:,0]=jet[:,0];fixed[:,1]=jet[:,0]+h/p*jet[:,1]
        fixed[:,2]=fixed[:,1]+2*h/p*jet[:,1]+2*h*h/(p*(p-1))*jet[:,2]
        arrays=[]
        for axis in range(3):
            freq=2*np.arange(harmonics)+int(axis!=2)
            phase=freq[:,None]*self.u+(0 if axis!=1 else -np.pi/2)
            trig=np.stack([freq[:,None]**k*np.cos(phase+k*np.pi/2) for k in range(3)])
            for a in range(3,n-2 if axis!=2 else n-3):
                for k in range(harmonics):
                    q=np.zeros((3,n,nq,3));q[:,a,:,axis]=trig[:,k];arrays.append(q);self.ix.append((axis,a,k))
            if axis!=2:
                for k in range(harmonics):
                    q=np.zeros((3,n,nq,3));q[:,n-2:,:,axis]=trig[:,k,None,:];arrays.append(q);self.ix.append((axis,n-1,k))
            else:
                for k in range(harmonics):
                    q=np.zeros((3,n,nq,3));q[:,n-3,:,axis]=3*trig[:,k];q[:,n-2,:,axis]=trig[:,k];arrays.append(q);self.ix.append((axis,n-2,k))
                q=np.zeros((3,n,nq,3));q[0,n-1,:,axis]=1;q[0,n-3,:,axis]=-2;arrays.append(q);self.iz=len(arrays)-1;self.ix.append((axis,n-1,0))
        derivatives=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        self.B=[];self.base=[];V=np.array(arrays)
        for i,j in derivatives:
            self.base.append(np.einsum('tn,nqd->tqd',Bs[i],fixed[j]).reshape(nt*nq,3))
            self.B.append(np.einsum('tn,pnqd->tqdp',Bs[i],V[:,j]).reshape(nt*nq,3,len(arrays)))
        self.B=np.ascontiguousarray(self.B);self.base=np.asarray(self.base)
        self.nvar=len(arrays)
        self.scalars=np.zeros(self.nvar);self.scalars[self.iz]=1
        self.Rcap=self.cap_movie[:,0].reshape(-1,3)

    def seed(self):
        cut, tangent, acceleration = self.capjet[0]
        endpoint = cut + .34 * tangent
        height = 1.08
        endpoint[:,2] = height
        vertical = np.zeros_like(cut); vertical[:,2] = self.L
        zero = np.zeros_like(cut)
        flat = BPoly.from_derivatives([0,1],[[cut,tangent,acceleration],[endpoint,vertical,zero]])
        if abs(self.params[0]) < 1e-12:
            phi0=np.arctan2(tangent[0,2],tangent[0,0]);h0=self.params[1]
            def phi(t):
                return phi0+(np.pi/2-phi0)*t*t*(3-2*t)+self.L*h0*t*(1-t)**2-1.05*np.sin(np.pi*t)**2*(1-t)
            def deriv(t, pos):return self.L*np.array([np.cos(phi(t)),np.sin(phi(t))])
            reference=solve_ivp(deriv,(0,1),[cut[0,0],cut[0,2]],dense_output=True,rtol=1e-11,atol=1e-13)
            def flat(t,order=0):
                r,z=reference.sol(t) if not order else [self.L*np.cos(phi(t)),self.L*np.sin(phi(t))]
                return np.stack((r[:,None]*np.cos(self.u),r[:,None]*np.sin(self.u),z[:,None]*np.ones(len(self.u))),axis=2)
        target0=flat(self.t).reshape(-1,3)-self.base[0]
        target1=flat(self.t,1).reshape(-1,3)-self.base[1]
        A=np.vstack((self.B[0].reshape(-1,self.nvar),.04*self.B[1].reshape(-1,self.nvar)))
        y=np.r_[target0.ravel(),.04*target1.ravel()]
        return np.linalg.lstsq(A,y,rcond=None)[0]

    def evaluation(self,v,jac=False,report=False):
        X,S,U,SS,SU,UU=self.base+np.einsum('ksdp,p->ksd',self.B,v)
        es,eu,ef=dots(S,S),dots(U,U),dots(S,U)
        def mean(q):return np.repeat(np.tensordot(q.reshape(self.nt,self.nq,*q.shape[1:]),self.w,axes=(1,0)),self.nq,axis=0)
        me,mg=mean(es),mean(eu); mix=np.sqrt(me*mg)
        area=np.cross(S,U);nlen=np.maximum(np.linalg.norm(area,axis=1),1e-12);N=area/nlen[:,None]
        res=[es/me-1,eu/mg-1,ef/mix]; J=[]
        if jac:
            Xj,Sj,Uj,SSj,SUj,UUj=self.B
            proj=lambda a,d:np.einsum('sd,sdp->sp',a,d)
            de,dg,df=2*proj(S,Sj),2*proj(U,Uj),proj(S,Uj)+proj(U,Sj)
            dm,dn=mean(de),mean(dg)
            J.extend([(de-es[:,None]/me[:,None]*dm)/me[:,None],(dg-eu[:,None]/mg[:,None]*dn)/mg[:,None],
                      (df-.5*ef[:,None]*(dm/me[:,None]+dn/mg[:,None]))/mix[:,None]])
            rawj=(np.cross(Sj,U[:,:,None],axis=1)+np.cross(S[:,:,None],Uj,axis=1));nj=(rawj-N[:,:,None]*proj(N,rawj)[:,None,:])/nlen[:,None,None]
        for angle in np.arange(8)*np.pi/8:
            ca,sa=np.cos(angle),np.sin(angle);a,b=ca/self.L,sa
            T=a*S+b*U; A=a*a*SS+2*a*b*SU+b*b*UU
            norm=np.maximum(dots(T,T),1e-10);cur=dots(N,A)/norm
            ex=np.maximum(0,abs(cur)-self.curvature);res.append(.13*ex)
            if jac:
                tj=a*Sj+b*Uj;aj=a*a*SSj+2*a*b*SUj+b*b*UUj
                dj=(proj(A,nj)+proj(N,aj)-2*cur[:,None]*proj(T,tj))/norm[:,None]
                J.append(.13*(ex>0)[:,None]*np.sign(cur)[:,None]*dj)
        points=np.vstack([X,self.Rcap]);shift=points.copy();shift[:,2]-=v[self.iz];rr=np.linalg.norm(shift,axis=1)
        over=np.maximum(0,rr-self.budget);res.append(3*over)
        above=np.maximum(0,shift[:,2]);res.append(3*above)
        if jac:
            Zj=np.zeros((len(points),3,len(v)));Zj[:len(X)]=Xj;Zj[:,2]-=self.scalars
            J.append(3*(over>0)[:,None]*proj(shift,Zj)/np.maximum(rr,1e-8)[:,None]);J.append(3*(above>0)[:,None]*Zj[:,2])
        if report:
            g11,g22,g12=res[:3];nmax=.5*(abs(g11+g22)+np.sqrt((g11-g22)**2+4*g12**2));h1,h2,h3=dots(N,SS),dots(N,SU),dots(N,UU); det=es*eu-ef**2
            tr=(eu*h1-2*ef*h2+es*h3)/det;prod=(h1*h3-h2*h2)/det;shape=.5*(np.abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*prod)))
            return dict(Gram=float(max(nmax)),R=float(max(rr)),halfspace=float(max(above)),minJac=float(min(nlen)),actual_kappa=float(max(shape)),peakGram_coord=[float(self.t[nmax.argmax()//self.nq]),float(self.u[nmax.argmax()%self.nq])],plane=float(v[self.iz]),marks=[float(self.capjet[0,0,0,0]),float(self.capjet[0,0,-1,1])])
        return np.vstack(J) if jac else np.concatenate(res)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('out');p.add_argument('--initial');p.add_argument('--params',type=float,nargs=3,default=[.875,1.525,-.12]);p.add_argument('--spans',type=int,default=6);p.add_argument('--harmonics',type=int,default=5);p.add_argument('--length',type=float,default=.8);p.add_argument('--eval',type=int,default=45);p.add_argument('--nt',type=int,default=20);p.add_argument('--nq',type=int,default=17);p.add_argument('--budget',type=float,default=1.33);p.add_argument('--curvature',type=float,default=3.55);a=p.parse_args()
    def make(nt,nq):return Shoulder(a.params,a.spans,a.harmonics,a.length,nt,nq,a.budget,a.curvature)
    m=make(a.nt,a.nq);x=m.seed() if not a.initial else np.load(a.initial)['v'];print(json.dumps(dict(start=m.evaluation(x,report=True))),flush=True)
    if a.eval:
        fit=least_squares(m.evaluation,x,jac=lambda x:m.evaluation(x,True),max_nfev=a.eval,ftol=1e-11,xtol=1e-11,gtol=1e-10,x_scale='jac');x=fit.x
        print(json.dumps(dict(cost=fit.cost,steps=fit.nfev,coarse=m.evaluation(x,report=True))),flush=True)
    np.savez(a.out,v=x,params=a.params,spans=a.spans,harmonics=a.harmonics,length=a.length)
    print(json.dumps(dict(dense=make(2*a.nt+1,2*a.nq+1).evaluation(x,report=True))),flush=True)
if __name__=='__main__':main()
