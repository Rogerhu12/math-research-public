"""C2 labels on an anisotropic orbit annulus with the actual angular traces at both openings.

A donor returns six spatial jets in (normalized material radius, original angle).
Both donors use the same increasing material radius, including on the upper side.
"""
import numpy as np
import r939_develop_the_true_outer_two_jet_in_anisotropic_orbit_coordinates_from_a_center_support_without_inverting_outer_height as orbit

def coordinate(v,axis=None):
    zero=np.zeros_like(v)
    q=np.stack((v,zero,zero,zero,zero,zero))
    if axis is not None:q[axis]=1.
    return q

def product(a,b):
    return np.stack((a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
        a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],
        a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],
        a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]))

def unary(a,v,d,h):
    return np.stack((v,d*a[1],d*a[2],d*a[3]+h*a[1]**2,
                     d*a[4]+h*a[1]*a[2],d*a[5]+h*a[2]**2))

def pull(q,a,b):
    return orbit.compose(q[:,:,None],a,b)[:,:,0]

def phase_height(W,u,lam):
    c=W[:,:,0]+1j*W[:,:,1]
    if np.any(abs(c[0])<1e-9):raise ArithmeticError('A registered hard opening meets the orbit axis')
    log=np.empty_like(c)
    log[0]=np.log(abs(c[0]))+1j*(u+np.angle(np.exp(-1j*u)*c[0]))
    log[1:3]=c[1:3]/c[0]
    for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):log[k]=c[k]/c[0]-log[i]*log[j]
    s=-lam*log.real;exp=np.exp(s[0])
    return product(W[:,:,2],unary(s,exp,exp,exp)),log.imag

def integrated_ramp(x,width):
    t=np.clip(x/width,0.,1.)
    P=t**3*(10+t*(-15+6*t));dp=30*t*t*(1-t)**2/width
    val=width*t**4*(2.5+t*(-3.+t))+np.maximum(x-width,0.)
    return np.stack((val,P,dp))

def radial_controls(x,lock,stop,ramp):
    def radial(v):
        z=coordinate(v[0]);z[1]=v[1];z[3]=v[2]
        return z
    def arrested(v):
        a=integrated_ramp(v-lock,stop)
        a[0]=v-a[0];a[1]=1.-a[1];a[2]*=-1.
        return a
    a=arrested(x);b=arrested(1-x);b[0]=1.-b[0];b[2]*=-1.
    c=(integrated_ramp(x-lock,ramp)-integrated_ramp(x-(1.-lock-ramp),ramp))/(1.-2*lock-ramp)
    c[:,x<=lock]=np.array([0.,0.,0.])[:,None]
    c[:,x>=1-lock]=np.array([1.,0.,0.])[:,None]
    return radial(a),radial(b),radial(c)

class Material:
    def __init__(self,left,right,lam=.18,lock=.001,stop=.0015,ramp=.055):
        if not 0<lock<.02 or not 0<stop<=ramp<.40 or 2*(lock+stop)>=1:
            raise ValueError('Invalid hard-collar and angular transition widths')
        self.left,self.right,self.lam=left,right,lam
        self.lock,self.stop,self.ramp=lock,stop,ramp

    def hard(self,reader,s,u):
        return phase_height(reader(s,u),u,self.lam)

    def inverse_phase(self,reader,s,target,guess):
        u=guess.copy();lo=u-np.pi;hi=u+np.pi
        for _ in range(24):
            w,b=self.hard(reader,s[0],u);d=b[0]-target[0]
            if np.max(abs(d))<4e-12:break
            if np.any(b[2]<=0):raise ArithmeticError('The angular lift of a true opening reverses')
            lo=np.where(d<0,u,lo);hi=np.where(d>0,u,hi)
            step=u-d/b[2]
            step=np.where((step<lo)|(step>hi),.5*(lo+hi),step)
            u=step
        else:raise ArithmeticError('Unresolved true angular hard trace, max residual '+str(np.max(abs(d))))
        if b[2].min()<=0:raise ArithmeticError('A true angular hard trace is singular')
        q=coordinate(u)
        q[1]=(target[1]-b[1]*s[1])/b[2];q[2]=(target[2]-b[1]*s[2])/b[2]
        q[3:]=(target[3:]-pull(b,s,q)[3:])/b[2]
        return pull(w,s,q),float(b[2].min()),float(np.max(abs(d)))

    def labels(self,x,u):
        x=np.asarray(x).ravel();u=np.asarray(u).ravel()
        a,b,t=radial_controls(x,self.lock,self.stop,self.ramp);U=coordinate(u,2)
        wa,pa=self.hard(self.left,a[0],u);wb,pb=self.hard(self.right,b[0],u)
        ba=pull(pa,a,U);bb=pull(pb,b,U)
        beta=ba+product(t,bb-ba)
        w0,b0,e0=self.inverse_phase(self.left,a,beta,u)
        w1,b1,e1=self.inverse_phase(self.right,b,beta,u)
        w=w0+product(t,w1-w0)
        jac=w[1]*beta[2]-w[2]*beta[1]
        return w,beta,dict(minimum_material_jacobian=float(jac.min()),angular_derivative=float(beta[2].min()),
                           same_bearing_gap=float((w1[0]-w0[0]).min()),hard_phase_derivative=min(b0,b1),
                           maximum_hard_phase_residual=max(e0,e1))

    def evaluate(self,world,x,u):
        xx=np.asarray(x);shape=xx.shape;x=xx.ravel();u=np.asarray(u).ravel()
        w,b,meta=self.labels(x,u)
        if meta['minimum_material_jacobian']<=0:raise ArithmeticError('The proposed material map reverses '+str(meta))
        W,check=world.evaluate(w[0],b[0]);meta.update(check)
        return orbit.compose(W,w,b).reshape((6,)+shape+(3,)),meta
