"""C3 noncircular inner return sleeve with two exact isometric shape parameters."""
import numpy as np

B=0.45
ORDER=20


def coefficients(p,q,dp=0,dq=0):
    """Laurent coefficients of exp(i p sin 3u+i q sin 6u) and shape derivatives."""
    if not abs(p)<=0.14 or not abs(q)<=0.02 or int(dp)!=dp or int(dq)!=dq or min(dp,dq)<0 or dp+dq>2:
        raise ValueError("Use the proved parameter box and derivative order at most two")
    # Coefficients range from n=-2 to +2 in w=exp(3iu).
    kernel=np.array([-q/2,-p/2,0.,p/2,q/2])
    c=np.zeros(4*ORDER+1)
    center=2*ORDER
    term=np.ones(1)
    c[center]=1.
    for m in range(1,ORDER+1):
        term=np.convolve(term,kernel)/m
        c[center-2*m:center+2*m+1]+=term
    for m,count in ((1,int(dp)),(2,int(dq))):
        factor=np.zeros(2*m+1)
        factor[0],factor[-1]=-.5,.5
        for _ in range(count):
            c=np.convolve(c,factor)
    n=np.arange(-(len(c)//2),len(c)//2+1)
    return n,c


def physical_jets(height,u,p,q,dp=0,dq=0):
    """Physical d_s^a d_u^b jets or their indicated shape derivative, in the rotating frame."""
    if not 0<=height<=1.4:
        raise ValueError("Inner cylinder height must be between 0 and 1.4")
    u=np.asarray(u,dtype=float)
    if u.ndim!=1:
        raise ValueError("Material angles must be a flat array")
    n,c=coefficients(p,q,dp,dq);freq=1+3*n
    # Each global Fourier harmonic has the primitive multiplier 1/(1+3n).
    # After dividing by e^(iu), it is w^n in the rotating physical frame.
    basis=np.exp(3j*u[:,None]*n)
    ans=np.zeros((3,3,len(u),3))
    for j in range(3):
        a=basis@(B*c*(1j*freq)**j/freq)
        ans[0,j,:,0]=a.real
        ans[0,j,:,1]=a.imag
    if dp+dq==0:
        ans[0,0,:,2]=height
        ans[1,0,:,2]=-1.
    return ans


class RightPort:
    def __init__(self,p,q):
        coefficients(p,q)
        self.p,self.q=p,q

    def right(self,end,scale,shift,u):
        if scale!=1. or shift!=0.:
            raise ValueError("Use the certified physical registration")
        return physical_jets(end,u,self.p,self.q)

    def parameter_jets(self,height,u,dp,dq):
        return physical_jets(height,u,self.p,self.q,dp,dq)


def self_test():
    u=np.linspace(0.,2*np.pi/3,41,endpoint=False)
    p,q,eps=.113,-.014,2.**-16
    jets=physical_jets(.94,u,p,q)
    V,U=jets[1,0],jets[0,1]
    target_error=max(np.max(np.abs(np.sum(V*V,axis=1)-1)),np.max(np.abs(np.sum(V*U,axis=1))),
                     np.max(np.abs(np.sum(U*U,axis=1)-B*B)))
    error=0.
    for dp,dq in ((1,0),(0,1)):
        hi=physical_jets(.94,u,p+eps*dp,q+eps*dq)
        lo=physical_jets(.94,u,p-eps*dp,q-eps*dq)
        error=max(error,float(np.max(np.abs((hi-lo)/(2*eps)-physical_jets(.94,u,p,q,dp,dq)))))
    if max(error,target_error)>2e-8:
        raise ArithmeticError((error,target_error))
    return {"two_independent_shape_columns_error":error,"common_material_metric_error":float(target_error)}


if __name__=="__main__":
    import json
    print(json.dumps(self_test(),allow_nan=False))
