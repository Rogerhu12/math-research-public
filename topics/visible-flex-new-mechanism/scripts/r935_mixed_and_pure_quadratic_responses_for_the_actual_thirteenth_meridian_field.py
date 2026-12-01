"""Solve the new mixed threefold/thirteenfold and pure thirteenfold quadratic spatial equations."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_jacobi

from r935_threefold_ground_and_fifth_meridian_equations_on_a_new_even_sextic import (
    Jacobi, first, meridian, parts, targets,
)


def forcing(model,axis,field,z,p):
    P=((axis[0]**-2+axis[1]**-2)/2,(axis[0]**-2-axis[1]**-2)/2,axis[2]**-2)
    primary=first(model,z,p)
    secondary=parts(field,z,p,3)
    return targets([primary,secondary],p,P),targets([secondary],p,P)


def harmonic_system(k,z,s,r,rz,degree):
    exps=[k+1,k-1,k] if k else [1,0]
    speed=np.sqrt(1+rz*rz)
    labels=[];columns=[]
    for i,e in enumerate(exps):
        vert=i==len(exps)-1
        a=max(0,e-1)
        for j in range(int(vert),degree+1,2):
            f=eval_jacobi(j,a,a,z)
            df=((j+2*a+1)/2)*eval_jacobi(j-1,a+1,a+1,z) if j else np.zeros_like(z)
            val=s**e*f
            deriv=s**e*df-e*z*s**(e-2)*f if e else df
            if vert:
                E,D,G=2*deriv,-k*val,np.zeros_like(z)
            else:
                sign=1-2*i if k else 0
                E,D,G=2*rz*deriv,r*sign*deriv-rz*(k+sign)*val,2*r*(k*sign+1)*val
            columns.append(np.r_[E/speed**2,np.sqrt(2)*D/(speed*r),G/r**2]);labels.append((i,j))
    return np.stack(columns,axis=1),labels,exps


def row_vector(rows,k,p,r,speed):
    e,d,g=rows
    c=(2 if k else 1)*np.cos(k*p)/len(p)
    s=2*np.sin(k*p)/len(p)
    return np.r_[(e@c)/speed**2,np.sqrt(2)*(d@s)/(speed*r),(g@c)/r**2]


def fit(model,axis,secondary,options):
    if set(secondary)!={13}:raise ValueError('the actual single thirteenfold position is required')
    gl,gw=leggauss(options['quadrature'])
    ga=np.cos(np.pi*(np.arange(len(gl))+.5)/len(gl))
    z=np.r_[gl,ga]
    wt=np.sqrt(np.tile(np.r_[gw/2,np.full(len(gl),1/len(gl))],3))
    check,_=leggauss(options['check'])
    p=np.arange(101)*2*np.pi/101
    s,_,_,_,r,rz,*_=meridian(model,z)
    sc,_,_,_,rc,rzc,*_=meridian(model,check)
    rr=forcing(model,axis,secondary,z,p)
    cc=forcing(model,axis,secondary,check,p)
    fields=[];report=[]
    for kind,harmonics in enumerate(((8,10,12,14,16,18),(0,2,24,26,28))):
        field={};stats=[]
        for k in harmonics:
            A,labels,exps=harmonic_system(k,z,s,r,rz,options['degree'])
            y=row_vector(rr[kind],k,p,r,np.sqrt(1+rz**2))
            M=wt[:,None]*A
            scales=np.maximum(np.linalg.norm(M,axis=0),1e-25)
            U,sv,Vh=np.linalg.svd(M/scales,full_matrices=False)
            ok=sv>options['singular_cut']*sv[0]
            co=Vh[ok].T@((U[:,ok].T@(wt*y))/sv[ok])/scales
            values=np.zeros((len(exps),options['degree']+1))
            for (i,j),x in zip(labels,co):values[i,j]=x
            field[k]=[Jacobi(max(e-1,0),x) for e,x in zip(exps,values)]
            B,_,_=harmonic_system(k,check,sc,rc,rzc,options['degree'])
            yc=row_vector(cc[kind],k,p,rc,np.sqrt(1+rzc**2))
            stats.append(dict(harmonic=k,rank=int(ok.sum()),columns=len(co),
                              three_maxima_fit=np.max(abs((A@co-y).reshape(3,-1)),axis=1).tolist(),
                              three_maxima_check=np.max(abs((B@co-yc).reshape(3,-1)),axis=1).tolist()))
        fields.append(field);report.append(stats)
    return fields,report
