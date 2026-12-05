"""Invert the center offset by physical height and the angle of the actual horizontal position."""
import numpy as np
import r939_close_each_spatial_normal_of_the_inner_center_bridge_by_integrating_a_one_sided_signed_turn_between_its_two_actual_donors as turn
cm=turn.cm
hard=cm.center.hard
PER=2*np.pi

def angle(x):return np.angle(np.exp(1j*x))

def physical_edge(W):
    X=W[0];T=W[1];U=W[2];R2=X[:,0]**2+X[:,1]**2
    ang=np.arctan2(X[:,1],X[:,0]);d=lambda v:(X[:,0]*v[:,1]-X[:,1]*v[:,0])/R2
    return np.stack((np.array([X[:,2],T[:,2],U[:,2]]),np.array([ang,d(T),d(U)])))

def hard_chart(pair,x,u):
    L=1.18;a,ap,_=hard.stopped(x,.011);b,bp,_=hard.stopped(1-x,.011)
    A=physical_edge(pair.raw.left.raw(pair.lower_material+L*a,u));B=physical_edge(pair.raw.right.intrinsic(-L*b,u))
    A[1,0]=u+angle(A[1,0]-u);B[1,0]=u+angle(B[1,0]-u)
    D=1-b-a;w=(x-a)/D;wp=(1-ap-w*(bp-ap))/D
    return np.stack(((1-w)*A[:,0]+w*B[:,0],(1-w)*L*ap*A[:,1]+w*L*bp*B[:,1]+wp*(B[:,0]-A[:,0]),
                     (1-w)*A[:,2]+w*B[:,2]),axis=1)

class Outer:
    def __init__(self,world):
        self.w=world;self.p=world.p;self.r=self.p.r
    def normal(self,z,phi):
        w=self.w;p=self.p;r=self.r;ns=len(z);out=np.empty((6,ns))
        Zlo=np.full(ns,p.lo);Zhi=np.full(ns,p.hi)
        lo=p.left.section(Zlo,phi);hi=p.right.section(Zhi,phi)
        z0=Zlo-r*lo[1]/np.hypot(1,lo[1]);z1=Zhi-r*hi[1]/np.hypot(1,hi[1])
        low=z<=z0;high=z>=z1;mid=~(low|high)
        if low.any():out[:,low]=p.raw.left.section(z[low],phi[low])
        if high.any():out[:,high]=p.raw.right.section(z[high],phi[high])
        if mid.any():
            zz=z[mid];uu=phi[mid];aa=Zlo[mid].copy();bb=Zhi[mid].copy()
            Z=aa+(bb-aa)*(zz-z0[mid])/(z1[mid]-z0[mid]);ids=np.arange(len(zz));dst=np.flatnonzero(mid)
            for _ in range(53):
                H=w.support(Z,uu[ids]);h=H[1];a=np.hypot(1,h);res=Z-r*h/a-zz[ids];E=1-r*H[2]/a**3
                done=abs(res)<1.5e-11
                if done.any():
                    if E[done].min()<=0:raise ArithmeticError('An outer-height root is folded')
                    out[:,dst[ids[done]]]=cm.center.offset.offset_data(H[:,done],r)[0]
                if done.all():break
                keep=~done;ids=ids[keep];res=res[keep];E=E[keep];Z=Z[keep]
                oldlo=aa[ids];oldhi=bb[ids]
                aa[ids]=np.where(res<0,Z,oldlo);bb[ids]=np.where(res>0,Z,oldhi)
                proposal=Z-res/np.maximum(E,1e-5)
                Z=np.where((proposal>aa[ids])&(proposal<bb[ids]),proposal,(aa[ids]+bb[ids])/2)
            else:raise ArithmeticError('Outer fixed-height offset failed to close')
        return out
    def batch(self,x,u):
        u=u+self.p.t*np.pi/2
        C=hard_chart(self.p,x,u);z,beta=C[:,0];J=C[:,1:].transpose(2,1,0)
        if np.linalg.det(J).min()<=0:raise ArithmeticError('Original material chart loses physical height/bearing order')
        # For a convex section with positive support, the position bearing differs from the normal
        # angle by strictly less than pi/2. This bracket includes every true inverse.
        lo=beta-np.pi/2;hi=beta+np.pi/2;ph=beta.copy();H=np.empty((6,len(x)));angle_out=np.empty(len(x));ids=np.arange(len(x))
        for _ in range(48):
            tab=self.normal(z[ids],ph);h=tab[0];hp=tab[3];rho=tab[5]
            if np.min(h)<=0 or np.min(rho)<=0:raise ArithmeticError('Outer fixed-height section loses a positive support or positive curvature radius')
            resid=ph-beta[ids]+np.arctan2(hp,h);done=abs(resid)<1.5e-10
            if done.any():H[:,ids[done]]=tab[:,done];angle_out[ids[done]]=ph[done]
            if done.all():break
            der=h*rho/(h*h+hp*hp)
            keep=~done;ids=ids[keep];resid=resid[keep];ph=ph[keep];der=der[keep]
            lo[ids]=np.where(resid<0,ph,lo[ids]);hi[ids]=np.where(resid>0,ph,hi[ids])
            prop=ph-resid/der;ph=np.where((prop>lo[ids])&(prop<hi[ids]),prop,(lo[ids]+hi[ids])/2)
        else:raise ArithmeticError('Outer actual position-bearing inverse failed to close')
        X,N,T,_,_,K=hard.geometry(H,z,angle_out)
        h,p,_,hp,m,rho=H;R2=h*h+hp*hp
        eta_z=(h*m-hp*p)/R2;eta_u=h*rho/R2
        M=np.stack((np.stack((1+0*x,-eta_z/eta_u),axis=1),np.stack((0*x,1/eta_u),axis=1)),axis=1)
        P=J@M@T;I=P@P.transpose(0,2,1)
        return np.concatenate((X,N,P[:,0],P[:,1],I.reshape(-1,4),K,z[:,None],angle_out[:,None]),axis=1)
    def field(self,x,u,batch=4096):
        return np.vstack([self.batch(x[i:i+batch],u[i:i+batch]) for i in range(0,len(x),batch)])
