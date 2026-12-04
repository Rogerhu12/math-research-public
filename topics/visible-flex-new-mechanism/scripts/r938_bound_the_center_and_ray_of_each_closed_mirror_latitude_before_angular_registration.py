"""Build physical quarter curves with the two paid axes and bounded hard rim extensions."""
from functools import lru_cache
from math import comb
import numpy as np
from numpy.polynomial import Polynomial
from scipy.fft import dct
import r938_lift_both_continuous_mirror_curvatures_into_one_twice_differentiable_spindle_position as lift

Q=np.pi/2
Z=np.array([0.,0.,1.])
# Cardinal quintics with three zero derivatives at the far end.
basis=[Polynomial([1,0,0,-10,15,-6]),Polynomial([0,1,0,-6,8,-3]),Polynomial([0,0,.5,-1.5,1.5,-.5])]


def card(x,width,side,k):
    sign=1-2*side
    t=(x if not side else 1-x)/width
    return np.array([np.where(t<=1,(width*sign)**(k-j)*basis[k].deriv(j)(t),0.) for j in range(3)])


def radial_card(s,L,side,width,k):
    sign=1-2*side;t=(s if not side else L-s)/width
    return np.array([(sign*width)**(k-i)*basis[k].deriv(i)(t) if t<=1 else 0. for i in range(3)])


def times(w,X):
    return np.stack([sum(comb(i,j)*w[j]*X[i-j] for j in range(i+1)) for i in range(3)])


def basis_term(A,B):
    return np.einsum('id,jt->ijtd',A,B)


def vmul(w,X):
    return np.stack([sum(comb(j,k)*w[k][None,:,None]*X[:,j-k] for k in range(j+1)) for j in range(3)],axis=1)


class Curves:
    def __init__(self,data,ends,op):
        self.axis=lift.MirrorLift(data);self.L=self.axis.L;self.ends=ends;self.op=op
        self.ports=self.rims(np.array([0.,1.]))
        self.delta=[]
        for h,r in enumerate(self.ports):
            p,G=self.axial(h*self.L)
            U=self.axis_speeds(p);self.delta.append((r[:,0]-G,r[:,1]-U))
        n=op['heat_modes'];st=np.linspace(0,self.L,n+1)
        # A discrete Fejer mean, followed by the positive heat kernel at positive
        # angular distance. Radial first and second derivatives never enter a hard rim lift.
        self.freq=np.pi*np.arange(n+1)/self.L
        y=np.stack([self.acceleration(t) for t in st])
        self.coef=dct(y,axis=0,type=1)/n
        self.coef[[0,-1]]*=.5
        self.coef*=np.maximum(0,1-np.arange(n+1)/(n+1))[:,None,None]
        h=np.cos(np.outer(st,self.freq))@self.coef.reshape((n+1,-1))
        self.fejer_error=float(np.max(np.linalg.norm(h.reshape(y.shape)-y,axis=-1)))
        self.acceleration_bound=float(np.max(np.linalg.norm(y,axis=-1)))

    def rims(self,v):
        # v in [0,1] corresponds to true u=pi*v/2. The stored two terminal
        # radial derivatives use physical bridge arclength at both ports.
        return [q*np.array([1.,Q,Q**2])[None,:,None,None] for q in self.ends(Q*v)]

    @lru_cache(maxsize=4096)
    def axial(self,s):
        f=self.axis;j=min(max(0,int(np.searchsorted(f.knot,s,side='right')-1)),len(f.spans)-1)
        P,G,_=f.trace(s,j);A=np.zeros((3,2,3));A[:,0,0]=G[:,0,0];A[:,1,1]=G[:,1,0];A[:,:,2]=G[:,:,1]
        return P,A

    @staticmethod
    def axis_speeds(p):
        v=np.zeros((3,2,3));v[:,0,1]=p*Q;v[:,1,0]=-p*Q
        return v

    def acceleration(self,s):
        f=self.axis;j=min(max(0,int(np.searchsorted(f.knot,s,side='right')-1)),len(f.spans)-1)
        v=f.spans[j];d=s-f.knot[j];p=v['p'](d);dp=v['p'].deriv()(d);ret=np.zeros((2,3))
        for i in range(2):
            theta=v['angles'][i](d);sin,cos=np.sin(theta),np.cos(theta)
            B=p*v['ell_numerators'][i](d)/v['b'][i](d)
            ret[i,[i,2]]=Q**2*(-p*dp*np.array([sin,cos])+B*np.array([cos,-sin]))
        return ret

    def heat(self,s,v,axis,width):
        sign=1-2*axis;t=v if not axis else 1-v;f=self.freq;scale=self.op['heat_scale']
        ux=(scale*f[:,None])**2;E=np.exp(-ux*t**2)
        K=np.stack((E,-sign*2*ux*t*E,(4*ux*ux*t**2-2*ux)*E))
        co=self.coef[:,axis]
        rate=np.stack([f**j*np.cos(f*s+j*Q) for j in range(3)])
        return np.einsum('ik,kd,jkt->ijtd',rate,co,K,optimize=True)

    @lru_cache(maxsize=512)
    def axes(self,s):
        p,G=self.axial(s);U=self.axis_speeds(p)
        G=G.copy();U=U.copy()
        for i,(d0,d1) in enumerate(self.delta):
            for j in range(3):
                w=radial_card(s,self.L,i,self.op['port_width'],j)
                G+=w[:,None,None]*d0[j]
                U+=w[:,None,None]*d1[j]
        return p,G,U

    @staticmethod
    def donor(r,offset):
        return np.stack((r[0]+offset*r[1]+.5*offset**2*r[2],r[1]+offset*r[2],r[2]))

    def elementary(self,G,case,v,bulge):
        if case=='chord':
            b=np.array([v,np.ones_like(v),np.zeros_like(v)])
            return G[:,0,None,None,:]*np.array([1-v,-np.ones_like(v),np.zeros_like(v)])[None,:,:,None]+basis_term(G[:,1],b)
        F=np.zeros((3,3,len(v),3));zero=np.array([1.,0.,0.])[:,None]
        for j in range(3):
            F[:,j,:,0]=G[:,0,0,None]*Q**j*np.cos(Q*v+j*Q)
            F[:,j,:,1]=G[:,1,1,None]*Q**j*np.sin(Q*v+j*Q)
            C=(2*Q)**j*np.cos(2*Q*v+j*Q)
            F[:,j,:,2]=.5*((G[:,0,2,None]+G[:,1,2,None])*(j==0)+(G[:,0,2,None]-G[:,1,2,None])*C)
            # sin(pi v)^4 leaves all six mirror values untouched.
            pulse=(3*(j==0)-4*(2*np.pi)**j*np.cos(2*np.pi*v+j*Q)+(4*np.pi)**j*np.cos(4*np.pi*v+j*Q))/8
            F[0,j,:,2]+=bulge*pulse
        return F

    def fields(self,s,v,width,bulge,port=None):
        p,G,U=self.axes(float(s));uv=np.array([0.,1.]);forms=[]
        for case in ('chord','ellipse'):
            B=self.elementary(G,case,v,bulge);at=self.elementary(G,case,uv,bulge)
            for i in (0,1):
                B+=basis_term(G[:,i]-at[:,0,i],card(v,width,i,0))
                B+=basis_term(U[:,i]-at[:,1,i],card(v,width,i,1))
                b2=card(v,width,i,2)
                B-=basis_term(at[:,2,i],b2)
                mask=np.any(b2!=0,axis=0)
                if mask.any():B[:,:,mask]+=vmul(b2[:,mask],self.heat(s,v[mask],i,width))
            forms.append(B)
        C,F=forms;target=np.broadcast_to((p*Q)[:,None],(3,len(v))).copy()
        target_der=np.zeros(len(v))
        for h in (0,1):
            dx=s-h*self.L;w=radial_card(s,self.L,h,self.op['port_width'],0)
            if np.all(w==0):continue
            raw=self.rims(v)[h] if port is None else port[h]
            D=self.donor(raw,dx);P=D.copy();at=self.donor(self.ports[h],dx)
            for i in (0,1):
                P+=basis_term(G[:,i]-at[:,0,i],card(v,width,i,0))
                P+=basis_term(U[:,i]-at[:,1,i],card(v,width,i,1))
            F+=times(w,P-F)
            Dv=D[:,1];vel=np.linalg.norm(Dv[0],axis=-1);e=Dv[0]/vel[:,None]
            dot=lambda a,b:np.sum(a*b,axis=-1)
            vs=dot(e,Dv[1]);vss=dot(e,Dv[2])+(dot(Dv[1],Dv[1])-vs*vs)/vel
            old=self.axial(h*self.L)[0];taylor=np.array([old[0]+dx*old[1]+.5*dx**2*old[2],old[1]+dx*old[2],old[2]])
            target+=times(w,np.stack((vel,vs,vss))-Q*taylor[:,None])
            target_der+=w[0]*dot(e,D[0,2])
        return C,F-C,target,target_der
