"""One global Cartesian surface for the complete Fourier coframe of a material rotation word.

The coordinates used for a stored Taylor coefficient here are x=tan(theta/2).
The same spatial six-jet of each global scalar is used for every physical read.
"""
from math import comb
import numpy as np
from scipy.linalg import lstsq
from r940b_high_order_material_rotation_words_for_one_measured_spatial_germ import fit_word,rotated


def harmonic_jets(k,degree):
    """Positive-order real coefficients in cos(m theta)-1 and sin(m theta)."""
    out=np.zeros((k,2*degree))
    for m in range(1,degree+1):
        for j in range(1,k+1):
            c=sum(comb(2*m,j-2*r)*(1j)**(j-2*r)*(-1)**r*comb(m+r-1,r)
                  for r in range(j//2+1) if j-2*r<=2*m)
            out[j-1,2*m-2:2*m]=[c.real,c.imag]
    return out


def temporal_factors(theta,k,degree):
    """Separate the genuinely retained low Taylor coefficients, the full Fourier fit, and endpoint release."""
    m=np.arange(1,degree+1)
    u=np.empty(2*degree)
    u[0::2]=np.cos(m*theta)-1;u[1::2]=np.sin(m*theta)
    indices=np.arange(1,k+1)
    # psi_j=(sin(theta)/2)^j=x^j/(1+x^2)^j.
    B=np.zeros((k,k))
    for j in indices:
        for r in range((k-j)//2+1):
            B[j+2*r-1,j-1]=(-1)**r*comb(j+r-1,r)
    f=(np.linalg.solve(B.T,(np.sin(theta)/2)**indices) if k else np.empty(0))
    d=u-f@harmonic_jets(k,degree)
    # This is 1 at pi, with zero derivatives through order k at the common middle.
    gate=np.sin(theta/2)**(2*(k//2+1))
    return f,d,gate


def spatial_basis(chart):
    return np.concatenate((chart.P,chart.X,chart.V),axis=2)


def complete_projection(sources,scale,rounds=7):
    """sources are (chart,[actual six_i]); every grid and both legs may enter one fit.

    The least-squares recovery constrains both spatial tangent rows of the entire
    rotation product. Each output coefficient multiplies a global scalar field.
    Geometry is still measured from the returned Cartesian positions.
    """
    k=len(sources[0][1])-1;degree=4*k
    phases=2*np.pi*np.arange(2*degree+1)/(2*degree+1)
    designs=[];targets=[];records=[]
    for chart,sequence in sources:
        if len(sequence)!=k+1 or not np.array_equal(sequence[0],chart.X):
            raise ValueError('physical Taylor data must use the same frozen middle')
        tangents=[w[:,1:3] for w in sequence]
        axes,r=fit_word(tangents,scale,rounds);records.append(r)
        n=len(chart.X);w=np.sqrt(chart.weights/np.sum(chart.weights))[:,None,None]*chart.L
        designs.append((w@spatial_basis(chart)[:,1:3]).reshape(2*n,-1))
        values=np.stack([rotated(axes,t,tangents[0]) for t in phases])
        # The rotation word has degree <=4k, so 8k+1 samples resolve its full time spectrum.
        fourier=np.fft.rfft(values,axis=0)[1:]/len(values)
        real=np.empty((2*degree,n,2,3))
        real[0::2]=2*fourier.real;real[1::2]=-2*fourier.imag
        targets.append(np.einsum('nij,hnjc->nihc',w,real,optimize=True).reshape(2*n,-1))
    A,b=np.vstack(designs),np.vstack(targets)
    sol,_,rank,s=lstsq(A,b,lapack_driver='gelsd')
    residual=(A@sol-b).reshape(-1,2*degree,3)
    coef=sol.reshape(sol.shape[0],2*degree,3).transpose(1,0,2)
    diagnostics=dict(order=k,maximum_temporal_frequency=degree,rank=int(rank),dictionary_count=A.shape[1],
        singular_value_range=[float(s[-1]),float(s[0])],coframe_residual_l2_by_frequency=
        np.linalg.norm(residual.reshape(-1,degree,2,3).transpose(1,0,2,3).reshape(degree,-1),axis=1).tolist(),
        rotation_words=records)
    return coef,diagnostics


class ProjectedWord:
    """A real global surface, fixing the original material and allowing all intermediate positions to change."""
    def __init__(self,chart,physical_power,scale,coefficients,endpoint=None):
        self.chart=chart
        self.B=spatial_basis(chart)
        self.coefficients=np.asarray(coefficients)
        self.k=len(physical_power)-1;self.degree=len(coefficients)//2
        self.low=(np.stack([physical_power[j]*scale**j for j in range(1,self.k+1)]) if self.k else
                  np.empty((0,)+chart.X.shape,dtype=chart.X.dtype))
        if self.coefficients.shape!=(2*self.degree,self.B.shape[2],3):
            raise ValueError('incompatible restored whole-sphere fields')
        p=np.zeros(2*self.degree);p[::2]=(-1.)**np.arange(1,self.degree+1)-1
        self._terminal=chart.X+self.B@np.einsum('i,ijk->jk',p,self.coefficients)
        self.endpoint_gap=None
        if endpoint is not None:
            if endpoint.shape!=chart.X.shape:
                raise ValueError('a prescribed endpoint must contain the actual global position and both spatial derivatives')
            # At pi all low f_j vanish and sin(m*pi)=0, exactly.
            self.endpoint_gap=endpoint-self._terminal
            self._terminal=endpoint

    def six(self,theta):
        if theta==0.:return self.chart.X.copy()
        if theta==np.pi:return self._terminal.copy()
        f,d,gate=temporal_factors(theta,self.k,self.degree)
        field=np.einsum('h,hjc->jc',d,self.coefficients)
        y=self.chart.X+np.einsum('j,jnqc->nqc',f,self.low)+self.B@field
        if self.endpoint_gap is not None:y+=gate*self.endpoint_gap
        return y
