"""Two exact spectral supporting planes in the physical variables s and y of sF+y*n."""
import numpy as np


def whiten(tangent,normal_derivative,target):
    lower=np.linalg.cholesky(target)
    return np.linalg.solve(lower,tangent),np.linalg.solve(lower,normal_derivative)


def singular_support(tangent,normal_derivative,s,y):
    current=s*tangent+y*normal_derivative
    gram=current@current.swapaxes(-1,-2)
    values,vectors=np.linalg.eigh(gram)
    if values.min()<=0:
        raise ArithmeticError('parallel slice lost material rank')
    singular=np.sqrt(values)
    V=vectors.swapaxes(-1,-2)
    unit=(V@current)/singular[...,None]
    derivative=np.stack([np.sum((V@a)*unit,axis=-1) for a in (tangent,normal_derivative)],axis=-1)
    return singular,derivative


def principal(tangent,normal_derivative):
    gram=tangent@tangent.swapaxes(-1,-2)
    lower=np.linalg.cholesky(gram)
    form=-tangent@normal_derivative.swapaxes(-1,-2)
    form=(form+form.swapaxes(-1,-2))/2
    left=np.linalg.solve(lower,form)
    return np.linalg.eigvalsh(np.linalg.solve(lower,left.swapaxes(-1,-2)))


def supporting_chords(F,normal,index,r,s,y):
    """Every returned inequality is offset + row @ [s_new,y_new] >= 0."""
    i,j=np.asarray(index,dtype=int).T
    d=F[j]-F[i];e=normal[j]-normal[i]
    center=s*d+y*e
    result=[]
    for v,radius in ((normal[i],r),(normal[j],r),(normal[i]+normal[j],2*r)):
        for sign in (-1,1):
            z=center+sign*r*v
            u=z/np.linalg.norm(z,axis=-1,keepdims=True)
            row=np.stack((np.sum(u*d,axis=-1),np.sum(u*e,axis=-1)),axis=-1)
            offset=sign*r*np.sum(u*v,axis=-1)-radius
            result.append((offset,row))
    return result
