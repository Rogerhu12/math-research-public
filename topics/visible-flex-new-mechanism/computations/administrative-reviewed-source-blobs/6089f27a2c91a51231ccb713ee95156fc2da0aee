"""Integrable material differentials with several distinct moving pairs of complex time poles on a sphere."""
import numpy as np
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import FullWeights,clock


class MaterialPoleFields:
    def __init__(self,axes,midpoint,width,degree=2,rate=1.7):
        self.axes=np.asarray(axes,float);self.mid=np.asarray(midpoint,float);self.width=np.asarray(width,float)
        self.degree=int(degree);self.rate=float(rate)
        if self.axes.shape!=(len(self.mid),3) or self.width.shape!=self.mid.shape:
            raise ValueError('one material covector and one interval per pole')
        if np.any(abs(np.linalg.norm(self.axes,axis=1)-1.)>2.e-12) or np.linalg.matrix_rank(self.axes)!=3:
            raise ValueError('the global material coordinate covectors must span physical three-space')
        if np.any(self.width<=0.) or np.min(self.mid-self.width)<=0. or self.degree not in (0,1,2) or not self.rate>0.:
            raise ValueError('positive pole intervals, positive clock rate, and degree at most two are required')
        if np.any((self.mid+self.width)[:-1]>=(self.mid-self.width)[1:]):
            raise ValueError('different material pole intervals must be disjoint')
        self.count=2*len(self.mid)*(degree+1)
    def spec(self):
        return dict(axes=self.axes,midpoint=self.mid,width=self.width,degree=self.degree,rate=self.rate)
    def field(self,S):
        val=np.array(S@self.axes.T,copy=True)*self.width
        val[:,0]+=self.mid
        return val
    def at_parameter(self,rho,s):
        if s==0.:return np.zeros(rho.shape[:2]+(self.count,))
        result=[]
        for j,(m,h) in enumerate(zip(self.mid,self.width,strict=True)):
            x=rho[:,:,j];u=x[:,0]
            if np.any(u<=0.):raise ArithmeticError('positive material pole coordinate lost')
            F=np.log1p((u-m)/(m+1j*s));F0=np.log1p((u-m)/m)
            k=s/(u*(u+1j*s));dk=-s*(2*u+1j*s)/(u*u*(u+1j*s)**2)
            J0=1j*(F-F0)
            integrals=[J0]
            if self.degree>=1:integrals.append((s*F-m*J0)/h)
            if self.degree>=2:integrals.append((s*(u-m)-(1j*s*s+2*m*s)*F+m*m*J0)/h**2)
            v=(u-m)/h
            for degree,I in enumerate(integrals):
                amp=v**degree
                slope=np.zeros_like(v) if not degree else degree/h*v**(degree-1)
                # The displayed position and its derivatives refer to the same logarithmic primitive.
                d=k*amp;dd=dk*amp+k*slope
                jets=np.column_stack((I,d*x[:,1],d*x[:,2],
                    d*x[:,3]+dd*x[:,1]**2,d*x[:,4]+dd*x[:,1]*x[:,2],d*x[:,5]+dd*x[:,2]**2))
                result.extend((2.*jets.real,-2.*jets.imag))
        return np.stack(result,axis=2)
    def at_time(self,rho,t):return self.at_parameter(rho,self.rate*clock(t))


class SharedFields:
    def __init__(self,original,poles):
        self.original=original;self.poles=poles;self.count=original.count+poles.count;self.D=original.D
    def spec(self):return dict(cartesian=self.original.spec(),integrated_material_poles=self.poles.spec(),total=self.count,D=self.D)
    def field(self,S):return self.original.field(S),self.poles.field(S)
    def at_time(self,F,t):
        return np.concatenate((self.original.at_time(F[0],t),self.D*self.poles.at_time(F[1],t)),axis=2)
    def apply(self,X,F,t,c):
        q=np.asarray(c).reshape(self.count,3);cut=self.original.count
        return self.original.apply(X,F[0],t,q[:cut])+self.D*(self.poles.at_time(F[1],t)@q[cut:])


def full_model(axes,D):
    first=FullWeights(axes,1.6,3,3,D)
    # The four dot products recover the material point on the sphere. All pairs of imaginary-time
    # poles occupy disjoint compact intervals, even at an extremum of a material coordinate.
    mid=np.array((.53,.96,1.46,2.05));width=np.array((.18,.20,.25,.28))
    return SharedFields(first,MaterialPoleFields(axes,mid,width))
