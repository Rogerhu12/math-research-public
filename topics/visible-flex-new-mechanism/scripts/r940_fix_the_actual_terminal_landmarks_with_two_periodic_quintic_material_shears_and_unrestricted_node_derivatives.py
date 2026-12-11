"""Two globally invertible, area-preserving material shears with a C2 quintic periodic parametrization."""
import numpy as np

H=np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
            [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]])


def basis(coords,knots,order=0):
    x=np.asarray(coords)%1;edges=np.r_[knots,1.];n=len(knots)
    i=np.searchsorted(edges,x,side='right')-1
    h=edges[i+1]-edges[i];z=(x-edges[i])/h
    pol=H.copy()
    for j in range(order):
        pol=pol[:,1:]*np.arange(1,pol.shape[1])[None,:]
    vals=np.stack([np.polynomial.polynomial.polyval(z,row) for row in pol],axis=-1)
    vals*=np.stack((np.ones_like(h),n*h,(n*h)**2,np.ones_like(h),n*h,(n*h)**2),axis=-1)/(h**order)[...,None]
    ids=np.concatenate((3*i[...,None]+np.arange(3),3*((i+1)%n)[...,None]+np.arange(3)),axis=-1)
    return ids,vals


def dense_basis(x,knots,order):
    ids,v=basis(np.asarray(x).ravel(),knots,order);a=np.zeros((len(ids),3*len(knots)))
    np.put_along_axis(a,ids,v,axis=-1)
    return a


def evaluate(x,knots,c,order):
    i,v=basis(x,knots,order)
    return np.sum(c[i]*v,axis=-1)


def chart(q,c,xknots,yknots):
    n=3*len(yknots);fx=c[:n];fy=c[n:];q=np.asarray(q)
    x=q[:,0]+evaluate(q[:,1],yknots,fx,0)
    f=evaluate(q[:,1],yknots,fx,1)
    y=q[:,1]+evaluate(x,xknots,fy,0)
    u=evaluate(x,xknots,fy,1)
    # J rows differentiate in the two incoming material directions; F tangents are row vectors.
    J=np.empty((len(q),2,2));J[:,0,0]=1;J[:,0,1]=u;J[:,1,0]=f;J[:,1,1]=1+u*f
    return np.stack((x%1,y%1),axis=-1),J


def knots_and_end_indices(material_points,labels):
    material_points=np.asarray(material_points);kx=np.unique(material_points[:,0]);ky=np.unique(material_points[:,1])
    n=len(kx);m=len(ky)
    if n*m!=len(material_points) or kx[0]!=0 or ky[0]!=0:raise ArithmeticError('protected product mesh')
    marks=material_points[np.asarray(labels,int)]
    ix=np.searchsorted(kx,marks[:,0]);iy=np.searchsorted(ky,marks[:,1])
    if not (np.array_equal(kx[ix],marks[:,0]) and np.array_equal(ky[iy],marks[:,1])):raise ArithmeticError('different actual material labels')
    terminal=np.unique(np.r_[3*iy,3*m+3*ix])
    return kx,ky,terminal
