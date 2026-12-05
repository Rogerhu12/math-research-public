"""Shift the whole hard upper spindle by an area-calibrated, smooth function of time on its true horizontal parent."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import brentq
import r939_restore_both_whole_time_spindle_corrections_in_their_true_common_material_coordinates_against_the_same_bounded_initial_metric as stored

cap=stored.motion.cap


def window(z,lo,hi):
    t=np.clip((z-lo)/(hi-lo),0.,1.);w=hi-lo
    return t**4*(35+t*(-84+t*(70-20*t))),140*t**3*(1-t)**3/w,420*t**2*(1-t)**2*(1-2*t)/w**2


class Vertical:
    def __init__(self,F,weights,target,lo,hi):
        self.F,self.weights,self.target=F,weights,target
        T=F['T'];self.G=T@T.transpose(0,2,1)
        self.den=np.sqrt(np.linalg.det(self.G))
        self.w,self.p,self.b=window(F['X'][:,2],lo,hi)
        self.slope=np.einsum('ni,nij,nj->n',T[:,:,2],np.linalg.inv(self.G),T[:,:,2])
        if self.slope.min()<-1e-12 or self.slope.max()>1+1e-10:
            raise ValueError('The actual tangential height gradient leaves its unit interval')
        self.slope=np.clip(self.slope,0,1)
        self.mass=weights*self.den

    def area(self,d):
        g=1+d*self.p
        if g.min()<=0:raise ValueError('The actual height is not increasing')
        return self.mass@np.sqrt(1+(g*g-1)*self.slope)

    def derivative(self,d):
        g=1+d*self.p
        return self.mass@((g*self.p*self.slope)/np.sqrt(1+(g*g-1)*self.slope))

    def root(self,bracket):
        a,b=bracket
        va,vb=self.area(a)-self.target,self.area(b)-self.target
        if va>0 or vb<0 or min(self.derivative(a),self.derivative(b))<=0:
            raise ValueError(f'Area root misses the positive height bracket: {va}, {vb}')
        return brentq(lambda d:self.area(d)-self.target,a,b,xtol=8e-14)

    def read(self,d):
        F=self.F;g=1+d*self.p;X=F['X'].copy();X[:,2]+=d*self.w
        T=F['T'].copy();T[:,:,2]*=g[:,None]
        N=F['N'].copy();N[:,2]/=g;n=np.linalg.norm(N,axis=1);N/=n[:,None]
        II=F['II']/n[:,None,None]-(N[:,2]*d*self.b)[:,None,None]*F['T'][:,:,2,None]*F['T'][:,None,:,2]
        G=T@T.transpose(0,2,1);L=np.linalg.inv(np.linalg.cholesky(G))
        return dict(X=X,T=T,N=N,II=II,G=G,K=np.linalg.eigvalsh(L@II@L.transpose(0,2,1)),d=np.sqrt(np.linalg.det(G)),inv=np.linalg.inv(G))


class BalancedMovie:
    """Restore the actual all-time motion. The float correction values have no dependence on the evaluation grid."""
    def __init__(self,cfg,folder):
        from pathlib import Path
        self.parent=stored.RestoredMovie(cfg,folder,'horizontal')
        self.initial=self.parent.initial
        with np.load(Path(folder)/'area-calibrated-entire-cap-translation.npz') as z:
            self.spline=BSpline(z['time_knots'],z['time_controls'],int(z['degree']),extrapolate=False)
            self.lo,self.hi=z['full_height_window']
        bound=1+min(0.,float(self.spline.c.min()))*35/(16*(self.hi-self.lo))
        if bound<=0 or abs(self.spline(0))>1e-13:raise ValueError('A saved height correction changes the anchor or loses monotonicity')

    def eval(self,time,x,u,second=True):
        Y=self.parent.eval(time,x,u,True)
        if time:
            X,Yh,Z=cap.coordinates(Y);W=cap.gate(Z,self.lo,self.hi)[0]
            Y=cap.form(cap.unpack((X,Yh,Z+float(self.spline(stored.motion.ease(time)))*W)),Y)
        Y['frame']=Y['T']
        if not second:Y.pop('acc',None)
        return Y

    def hard(self,time):
        X,N=self.parent.hard(time)
        # Motion.hard returns the positive half; its signed reflection is taken by the complete-world ball routines.
        w,wp,_=window(X[:,2],self.lo,self.hi);d=float(self.spline(stored.motion.ease(time)))
        X=X.copy();X[:,2]+=d*w
        N=N.copy();N[:,2]/=1+d*wp;N/=np.linalg.norm(N,axis=1)[:,None]
        return X,N
