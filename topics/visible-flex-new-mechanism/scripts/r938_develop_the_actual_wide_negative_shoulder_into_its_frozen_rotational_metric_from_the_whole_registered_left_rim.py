"""Continue only the negative-curvature side of the repaired wide metric from its complete finite left frame."""
import numpy as np
from fractions import Fraction
from scipy.interpolate import BPoly
from scipy.optimize import brentq
import r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants as bound


def dot(a,b):return np.sum(a*b,axis=-1)
def unit(a):return a/np.linalg.norm(a,axis=-1)[...,None]

def spectrum(row,nm):
    n=len(row);Z=np.fft.rfft(row,axis=0)/n
    Z[1:(-1 if not n%2 else None)]*=2
    if nm>len(Z):raise ValueError('Insufficient original angular grid')
    # Project onto the same two Cartesian mirror planes used by the actual hard rims.
    k=np.arange(nm);out=np.zeros_like(Z[:nm])
    out[k%2==1,0]=Z[:nm][k%2==1,0].real;out[k%2==1,1]=1j*Z[:nm][k%2==1,1].imag
    out[k%2==0,2]=Z[:nm][k%2==0,2].real
    return out


class Clock:
    def __init__(self,metric):
        self.A=metric.A;self.Q=metric.Q;self.L=metric.L
    def read(self,x):
        A=float(self.A(x));q=float(self.Q(x));ax=float(self.A(x,nu=1))/self.L
        qx=float(self.Q(x,nu=1))/self.L;qxx=float(self.Q(x,nu=2))/self.L**2
        lam=np.sqrt(A);p=np.sqrt(q);v=qx/(2*lam*p)
        K=-(2*A*q*qxx-A*qx*qx-q*qx*ax)/(4*A*A*q*q)
        return lam,p,v,K,ax/(2*lam)
    def negative_extent(self,limit,marg):
        # This is a numerical stopping rule on the finite evaluation clock.
        points=np.linspace(0,limit,1201)
        if self.read(0)[3]>=-marg:return 0.
        for l,r in zip(points[:-1],points[1:]):
            if self.read(r)[3]>=-marg:
                return brentq(lambda x:self.read(x)[3]+marg,l,r)
        return limit


class Shoulder:
    def __init__(self,Y,metric,ngrid,options):
        self.Y=Y;self.clock=Clock(metric);self.n=ngrid
        self.u=np.arange(ngrid)*2*np.pi/ngrid
        self.freq=np.arange(ngrid//2+1);self.freq[-1]=0
        self.X,self.T,self.U,self.TT,self.TU,self.UU=Y.field([0.],self.u)[:,0]
        self.floor=options['ellipticity_floor'];self.kcap=options['escape_curvature']
        self.speed_cut=options['negative_threshold']
        self.initial=self.initial_state()
    def initial_state(self):
        lam,p,v,K,lt=self.clock.read(0.)
        T=unit(self.T);e=unit(self.U-dot(T,self.U)[:,None]*T);N=unit(np.cross(e,T))
        m=dot(N,self.TU)/(lam*p);ell=dot(N,self.UU)/p**2;n_actual=dot(N,self.TT)/lam**2
        state=np.concatenate((m[:,None],ell[:,None],self.X,T,e,N),axis=1)
        self.hard=dict(radial_gram=float(np.max(abs(dot(self.T,self.T)/lam**2-1))),
            mixed_gram=float(np.max(abs(dot(self.T,self.U)/(lam*p)))),
            angular_gram=float(np.max(abs(dot(self.U,self.U)/p**2-1))),
            signed_transverse_range=[float(ell.min()),float(ell.max())],
            determinant_difference=float(np.max(abs(n_actual*ell-m*m-K))),
            physical_curvature=float(np.max(abs(np.linalg.eigvalsh(np.array([[n_actual,m],[m,ell]]).transpose(2,0,1))))),
            angular_frame_error=float(np.max(abs(self.U-p*e))))
        return state
    def angular(self,f):
        return np.fft.irfft(np.fft.rfft(f,axis=0)*(1j*self.freq).reshape((-1,)+(1,)*(f.ndim-1)),n=self.n,axis=0)
    def quantities(self,x,state):
        lam,p,v,K,lt=self.clock.read(x)
        m,ell=state[:,:2].T
        if K>=0 or np.min(abs(ell))<self.floor or np.min(ell)*np.max(ell)<=0:
            raise ArithmeticError('Reached a curvature switch or a characteristic initial latitude')
        n=(K+m*m)/ell
        T,e,N=state[:,5:8],state[:,8:11],state[:,11:14]
        return lam,p,v,K,lt,m,ell,n,T,e,N
    def rhs(self,x,state):
        lam,p,v,K,lt,m,ell,n,T,e,N=self.quantities(x,state)
        out=np.empty_like(state)
        out[:,0]=(self.angular(n)-2*v*m)/p
        out[:,1]=(self.angular(m)+v*(n-ell))/p
        out[:,2:5]=T;out[:,5:8]=n[:,None]*N;out[:,8:11]=m[:,None]*N
        out[:,11:14]=-n[:,None]*T-m[:,None]*e
        return (self.clock.L*lam)*out
    def jet(self,x,state):
        lam,p,v,K,lt,m,ell,n,T,e,N=self.quantities(x,state)
        f=np.array([state[:,2:5],lam*T,lt*T+lam**2*n[:,None]*N])
        return np.array([spectrum(a,len(self.Y.modes)) for a in f])
    def diagnostics(self,x,state):
        lam,p,v,K,lt,m,ell,n,T,e,N=self.quantities(x,state)
        xx=state[:,2:5];W=np.maximum(abs((n+ell)/2)+np.hypot((n-ell)/2,m),0)
        return dict(x=float(x),K=K,ell=[float(ell.min()),float(ell.max())],principal=float(W.max()),
            diagonal_gram=float(np.max(abs(np.sum(state[:,5:14].reshape(self.n,3,3)**2,axis=2)-1))),
            mixed_gram=float(max(np.max(abs(dot(a,b))) for a,b in ((T,e),(T,N),(e,N)))),
            latitude_position_defect=float(np.max(np.linalg.norm(self.angular(xx)-p*e,axis=1))),
            angular_T_defect=float(np.max(np.linalg.norm(self.angular(T)-v*e-p*m[:,None]*N,axis=1))),
            angular_e_defect=float(np.max(np.linalg.norm(self.angular(e)+v*T-p*ell[:,None]*N,axis=1))))
    def develop(self,target_nodes,cfl,maximum_step):
        state=self.initial.copy();x=0.;out=[];rows=[];steps=0;err=None;nm=len(self.Y.modes)
        for future in target_nodes:
            try:
                while x<future-2e-15:
                    lam,p,v,K,lt,m,ell,n,T,e,N=self.quantities(x,state)
                    # Eigenvalues of the two Codazzi flux derivatives are (m +/- sqrt(-K))/(p ell).
                    vmax=float(lam*self.clock.L*(np.max((abs(m)+np.sqrt(-K))/abs(ell)))/p)
                    h=min(maximum_step,cfl*2*np.pi/self.n/max(.01,vmax),future-x)
                    if h<=1e-12:raise ArithmeticError('Resolved time step became too small')
                    a=self.rhs(x,state);b=self.rhs(x+h/2,state+a*h/2);c=self.rhs(x+h/2,state+b*h/2);d=self.rhs(x+h,state+c*h)
                    state+=h*(a+2*b+2*c+d)/6;x+=h;steps+=1
                    if not np.isfinite(state).all():raise ArithmeticError('Nonfinite spatial frame')
                    if np.max(abs(state[:,:2]))>self.kcap:raise ArithmeticError('Shape escaped working range')
                rows.append(self.diagnostics(future,state));out.append(self.jet(future,state))
            except ArithmeticError as exc:
                err=str(exc);break
        return np.array(out),dict(ngrid=self.n,steps=steps,hard=self.hard,stations=rows,first_unresolved=err)
