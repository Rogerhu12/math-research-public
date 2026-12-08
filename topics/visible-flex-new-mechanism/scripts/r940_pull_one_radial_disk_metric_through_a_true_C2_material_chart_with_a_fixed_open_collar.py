"""A genuine C2 disk chart and the complete pullback of one radial metric.

The chart is the identity on the entire fixed cylindrical open collar.
It changes no physical point, normal, curvature, waist marker or rolling
ball. It supplies construction coordinates for a rotational metric, not
an arbitrary angular target tensor. All finite chart checks still require
a separate continuous-domain certificate before completion is claimed.
"""
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from regular_disk_caps import CardinalDiskField


def flat_mix_six(z,sigma,extension,transition):
    z=np.asarray(z,complex).reshape(-1);mix=np.zeros((len(z),6));mix[:,0]=1.
    active=abs(z)>np.exp(-sigma*(extension+transition))
    if not np.any(active):return mix
    v=z[active];length=-np.log(abs(v))/sigma;inv=1/v
    dlog=np.column_stack((inv,1j*inv,-inv**2,-1j*inv**2,inv**2))
    lj=-dlog.real/sigma
    u=np.clip((length-extension)/transition,0.,1.)
    mix[active,0]=u**3*(10-15*u+6*u*u)
    hp=30*u*u*(1-u)**2/transition
    hpp=60*u*(1-u)*(1-2*u)/transition**2
    for j in range(2):mix[active,1+j]=hp*lj[:,j]
    for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        mix[active,3+k]=hpp*lj[:,a]*lj[:,b]+hp*lj[:,k+2]
    return mix


class C2DiskMaterialChart:
    def __init__(self,model,cells=32,coefficients=None):
        self.model=model;self.cells=int(cells);self.field=CardinalDiskField(self.cells)
        n=self.field.side
        self.field.coefficients=np.zeros((n*n,2)) if coefficients is None else np.asarray(coefficients,float).copy()
        if self.field.coefficients.shape!=(n*n,2):
            raise ArithmeticError("Wrong actual Cartesian disk-chart coefficient shape")
        ids=np.full((n,n,2),-1,dtype=int);sign=np.zeros((n,n,2));keys={}
        reflections=np.array([[-1.,1.],[1.,-1.]])
        for i in range(n):
            for j in range(n):
                a,b=min(i,n-1-i),min(j,n-1-j)
                for c in range(2):
                    if (i==n-1-i and reflections[0,c]<0) or (j==n-1-j and reflections[1,c]<0):
                        continue
                    key=(a,b,c)
                    if key not in keys:keys[key]=len(keys)
                    ids[i,j,c]=keys[key]
                    sign[i,j,c]=(reflections[0,c] if i>a else 1.)*(reflections[1,c] if j>b else 1.)
        self.ids=ids.reshape(-1,2);self.signs=sign.reshape(-1,2);self.size=len(keys)
        current=np.zeros(self.size);seen=np.zeros(self.size,dtype=bool)
        for row in range(n*n):
            for c in range(2):
                k=self.ids[row,c]
                if k>=0 and not seen[k]:
                    current[k]=self.field.coefficients[row,c]*self.signs[row,c];seen[k]=True
        rebuilt=self.coefficient_increment(current)
        if np.max(abs(rebuilt-self.field.coefficients),initial=0)>2e-13:
            raise ArithmeticError("The saved chart does not obey its actual material mirrors")
        self._full_basis=None
        self._work_points=None;self._work_basis=None

    @property
    def coefficients(self):return self.field.coefficients

    @coefficients.setter
    def coefficients(self,value):
        value=np.asarray(value,float)
        if value.shape!=self.field.coefficients.shape:raise ArithmeticError("Wrong chart coefficients")
        self.field.coefficients=value.copy()

    def coefficient_increment(self,vector):
        vector=np.asarray(vector,float)
        if vector.shape!=(self.size,):raise ArithmeticError("Wrong disk-chart parameter count")
        values=vector[np.maximum(self.ids,0)]*self.signs
        return np.where(self.ids>=0,values,0.)

    def basis(self,z):
        z=np.asarray(z,complex).reshape(-1)
        full=(len(z)==len(self.model.z) and np.array_equal(z,self.model.z))
        if full and self._full_basis is not None:return self._full_basis
        if self._work_points is not None and np.array_equal(z,self._work_points):return self._work_basis
        columns,raw=self.field.rows(z)
        H=flat_mix_six(z,self.model.carrier.sigma,self.model.carrier.extension,
            self.model.carrier.transition)
        v=np.stack(raw,axis=1);w=H[:,:1,None]*v
        for j in range(2):w[:,1+j]+=H[:,1+j,None]*v[:,0]
        for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
            w[:,3+k]+=H[:,3+k,None]*v[:,0]+H[:,1+a,None]*v[:,1+b]+H[:,1+b,None]*v[:,1+a]
        result=(columns,w)
        if full:self._full_basis=result
        else:self._work_points=z.copy();self._work_basis=result
        return result

    def six(self,z):
        z=np.asarray(z,complex).reshape(-1);ids,w=self.basis(z)
        value=np.einsum("njs,nsc->njc",w,self.coefficients[ids])
        value[:,0,0]+=z.real;value[:,0,1]+=z.imag
        value[:,1,0]+=1.;value[:,2,1]+=1.
        # Exact odd mirror symmetries make the pole value zero. This removes
        # only its floating summation residue, not a change of the function.
        value[z==0,0]=0.
        return value

    def direction_six(self,z,vector):
        ids,w=self.basis(z);coeff=self.coefficient_increment(vector)
        return np.einsum("njs,nsc->njc",w,coeff[ids])

    def finite_report(self,z,Q=None):
        if Q is None:Q=self.six(z)
        jac=Q[:,1:3];det=np.linalg.det(jac)
        return dict(minimum_material_jacobian_determinant=float(det.min()),
            maximum_material_image_radius=float(np.linalg.norm(Q[:,0],axis=1).max()),
            maximum_material_displacement=float(np.linalg.norm(
                Q[:,0]-np.column_stack((np.asarray(z).real,np.asarray(z).imag)),axis=1).max()),
            exactly_identity_on_the_open_cylindrical_collar=True,
            complete_physical_field_unchanged_by_this_chart=True,
            continuous_disk_diffeomorphism_claimed=False)


def radial_value_derivative_and_design(radial,q,domain_roundoff=5e-14):
    q=np.asarray(q,float)
    s0=np.sum(q*q,axis=1)
    if np.max(s0,initial=0)>1.+domain_roundoff:
        raise ArithmeticError("The actual material chart leaves the disk")
    s=np.clip(s0,0.,1.);safe=np.maximum(s,1e-200)
    model=radial.model;sigma=model.carrier.sigma
    length=-.5*np.log(safe)/sigma
    u=np.clip((length-model.carrier.extension)/model.carrier.transition,0.,1.)
    H=u**3*(10-15*u+6*u*u)
    hp=30*u*u*(1-u)**2/model.carrier.transition
    Hs=-hp/(2*sigma*safe)
    raw=BSpline.design_matrix(s,radial.knots,3,extrapolate=False).tocsr()
    design=raw.multiply(H[:,None]).tocsr()
    spline=BSpline(radial.knots,radial.coefficients,3,extrapolate=False)
    val=spline(s);der=spline(s,nu=1)
    collar_log=2*np.log(sigma)+np.log(safe)
    h=-(1-H)*collar_log+H*val
    hs=Hs*(collar_log+val)+H*der-(1-H)/safe
    if not np.all(np.isfinite(h)) or not np.all(np.isfinite(hs)):
        raise ArithmeticError("The true radial density or its derivative is not finite")
    return h,hs,design


def target_fields(model,z,Q=None):
    if Q is None:Q=model.material_chart.six(z)
    h,hs,design=radial_value_derivative_and_design(model.radial,Q[:,0])
    rho=np.exp(h);J=Q[:,1:3]
    gram=J@J.swapaxes(1,2);H=rho[:,None,None]*gram
    if np.any(np.linalg.det(J)<=0):
        raise ArithmeticError("The actual Cartesian material chart lost orientation")
    L=np.linalg.inv(np.linalg.cholesky(H))
    return dict(Q=Q,h=h,radial_derivative=hs,radial_design=design,
        density=rho,target=H,whitener=L)


def target_jvp(target,dQ=None,density_direction=None):
    H=target["target"];Q=target["Q"];J=Q[:,1:3]
    answer=np.zeros_like(H);dh=np.zeros(len(H))
    if dQ is not None:
        dQ=np.asarray(dQ,float);dJ=dQ[:,1:3]
        dh+=2*target["radial_derivative"]*np.einsum("ni,ni->n",Q[:,0],dQ[:,0])
        first=dJ@J.swapaxes(1,2)
        answer+=target["density"][:,None,None]*(first+first.swapaxes(1,2))
    if density_direction is not None:
        dh+=target["radial_design"]@np.asarray(density_direction,float)
    return answer+dh[:,None,None]*H


def actual_relative_gram(W,target):
    tangent=W[:,1:3];G=tangent@tangent.swapaxes(1,2)
    L=target["whitener"];C=L@G@L.swapaxes(1,2)
    eig=np.linalg.eigvalsh(C)
    if np.any(eig<=0):raise ArithmeticError("The actual physical Gram lost rank")
    logarithms=np.log(eig)
    return dict(physical=G,normalized=C,eigenvalues=eig,
        pointwise_log_peak=np.max(abs(logarithms),axis=1),
        pointwise_relative_gram_peak=np.max(abs(eig-1.),axis=1))


def physical_gram_jvp(W,dW):
    half=dW[:,1:3]@W[:,1:3].swapaxes(1,2)
    return half+half.swapaxes(1,2)


def complete_loewner_slacks(W,target,log_radius):
    data=actual_relative_gram(W,target);L=target["whitener"];G=data["physical"];H=target["target"]
    factor=np.exp(float(log_radius))
    upper=L@(factor*H-G)@L.swapaxes(1,2)
    lower=L@(factor*G-H)@L.swapaxes(1,2)
    return upper,lower


def complete_loewner_jvp(W,target,log_radius,dW=None,dQ=None,density_direction=None):
    G=W[:,1:3]@W[:,1:3].swapaxes(1,2)
    H=target["target"];L=target["whitener"];factor=np.exp(float(log_radius))
    dG=np.zeros_like(G) if dW is None else physical_gram_jvp(W,dW)
    dH=target_jvp(target,dQ,density_direction)
    # Fixed local congruence for BOTH genuine inequalities:
    # e^u H-G >= 0 and e^u G-H >= 0.
    # The third return value in each tuple is the exact log-radius column.
    upper=(L@(factor*dH-dG)@L.swapaxes(1,2),L@(factor*H)@L.swapaxes(1,2))
    lower=(L@(factor*dG-dH)@L.swapaxes(1,2),L@(factor*G)@L.swapaxes(1,2))
    return upper,lower
