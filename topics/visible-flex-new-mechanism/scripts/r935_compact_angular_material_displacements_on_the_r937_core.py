"""Local zero-marginal density variations in the actual R937 core coordinate."""
import numpy as np
from numpy.polynomial import Chebyshev,Polynomial
from r933_positive_fourier_density_and_both_marginals import free_density,plus
from r933_whole_area_world_and_shared_frozen_metric import controls as global_controls


def controls(rule):
    ordinary=global_controls(rule['degrees']);free=[z for z in ordinary if z[0]=='redistribution']
    for i,window in enumerate(rule.get('area_windows',[])):
        a,b,degree,modes=window
        if not 0<=a<b<=1 or int(degree)!=degree or degree<0:raise ValueError('invalid local primitive support')
        for mode in modes:
            if int(mode)!=mode or not mode:raise ValueError('nonzero angular harmonic needed')
            free.append(('local_density',i,int(mode)))
    return free+[z for z in ordinary if z[0]=='anchor']


def settings(labels,rule):
    result=[]
    for typ,j,mode in labels:
        if typ=='redistribution':result.append((mode,j))
        elif typ=='local_density':
            a,b,degree,_=rule['area_windows'][j]
            result.append((mode,(float(a),float(b),int(degree))))
        elif typ!='anchor':raise ValueError('unknown density parameter')
    return result


def free_piece(family,amplitude,lo,hi):
    n=max([abs(int(k)) for k,j in family]+[0])
    z=np.zeros((1,2*n+1),complex)
    usual=[(i,k,j) for i,(k,j) in enumerate(family) if isinstance(j,int)]
    z=plus(z,free_density([(k,j) for i,k,j in usual],[amplitude[i] for i,k,j in usual],lo,hi))
    for (k,shape),value in zip(family,amplitude,strict=True):
        if not value or isinstance(shape,int):continue
        a,b,degree=shape
        if hi<=a or lo>=b:continue
        if lo<a or hi>b:raise ArithmeticError('a true radial support boundary is missing from the density partition')
        # The primitive is (b-a)256[v(1-v)]^4 T_degree(2v-1). Its derivative
        # vanishes through second order at both ends, has integral zero, and
        # carries a single nonconstant sine/cosine, so its angular mean is zero.
        v=Polynomial([(lo-a)/(b-a),(hi-lo)/(b-a)])
        T=Chebyshev.basis(degree).convert(kind=Polynomial)
        poly=(256*(b-a)*(v*(1.-v))**4*T(2*v-1.)).deriv()/(hi-lo)
        c=np.zeros((len(poly.coef),2*n+1),complex)
        c[:,n+abs(k)]=value*poly.coef*(.5 if k>0 else -.5j)
        c[:,n-abs(k)]=np.conj(c[:,n+abs(k)])
        z=plus(z,c)
    return z
