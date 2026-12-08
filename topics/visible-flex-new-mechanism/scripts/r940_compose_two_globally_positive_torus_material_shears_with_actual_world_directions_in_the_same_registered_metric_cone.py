"""Two simultaneous smooth torus coordinate changes and their complete tangent Gram response."""
import numpy as np

FREQUENCIES=np.array([[1,0],[0,1],[1,1],[1,-1],[2,0],[0,2]],float)
FIELDS=1+2*len(FREQUENCIES)
VARIABLES=2*FIELDS


def scalar_basis(points):
    angles=2*np.pi*(points@FREQUENCIES.T)
    wavelength=2*np.pi*np.maximum(1,np.linalg.norm(FREQUENCIES,axis=1))
    values=np.ones((len(points),FIELDS))
    gradients=np.zeros((len(points),FIELDS,2))
    values[:,1::2]=np.sin(angles)/wavelength
    values[:,2::2]=np.cos(angles)/wavelength
    derivative=2*np.pi*FREQUENCIES/wavelength[:,None]
    gradients[:,1::2]=np.cos(angles)[...,None]*derivative
    gradients[:,2::2]=-np.sin(angles)[...,None]*derivative
    return values,gradients


def position_columns(W,q):
    value,_=scalar_basis(q)
    return np.concatenate([value.T[...,None]*W[None,:,axis+1] for axis in range(2)])


def normalized_gram_columns(W,q,J,Q):
    value,gradient=scalar_basis(q)
    tangent=J.swapaxes(1,2)@W[:,1:3]
    columns=[]
    for axis,hessian in enumerate(((3,4),(4,5))):
        for k in range(FIELDS):
            raw=W[:,list(hessian)]*value[:,k,None,None]+gradient[:,k,:,None]*W[:,axis+1,None,:]
            dT=J.swapaxes(1,2)@raw
            product=tangent@dT.swapaxes(1,2)
            columns.append(Q@(product+product.swapaxes(1,2))@Q.swapaxes(1,2))
    return np.asarray(columns)


def derivative_bound(controls):
    a=np.asarray(controls).reshape(-1,2,FIELDS)
    derivative=np.abs(FREQUENCIES)/np.linalg.norm(FREQUENCIES,axis=1)[:,None]
    row_bound=np.abs(a[:,:,1::2])+np.abs(a[:,:,2::2])
    return (row_bound*derivative.T[None]).sum(axis=-1).max(axis=0)


def chart(q,J,controls):
    # Output-by-input chart derivative, identical convention to the incoming J.
    controls=np.asarray(controls).reshape(2,FIELDS)
    if np.max(derivative_bound(controls))>=1:
        raise ArithmeticError('The recorded scalar coordinate is not globally increasing')
    y=np.array(q,copy=True)
    full=np.broadcast_to(np.eye(2),(len(y),2,2)).copy()
    for axis in range(2):
        value,gradient=scalar_basis(y)
        offset=value@controls[axis]
        row=np.einsum('nki,k->ni',gradient,controls[axis])
        factor=np.broadcast_to(np.eye(2),(len(y),2,2)).copy()
        factor[:,axis,:]+=row
        full=factor@full
        y[:,axis]=(y[:,axis]+offset)%1
    return y,full@J


def check(actual_jets,q,J):
    W=actual_jets(q);Q=np.broadcast_to(np.eye(2),(len(q),2,2))
    direction=np.sin(.37+np.arange(VARIABLES));direction/=np.linalg.norm(direction)
    predicted=np.einsum('d,dpij->pij',direction,normalized_gram_columns(W,q,J,Q))
    controls=direction.reshape(2,FIELDS)
    records=[]
    for step in (2e-5,1e-5):
        tensors=[]
        for sign in (-1.,1.):
            sites,transform=chart(q,J,sign*step*controls)
            tan=transform.swapaxes(1,2)@actual_jets(sites)[:,1:3]
            tensors.append(tan@tan.swapaxes(1,2))
        observed=(tensors[1]-tensors[0])/(2*step)
        records.append(float(np.max(abs(observed-predicted))/(1+np.max(abs(predicted)))))
    if min(records)>8e-6:raise ArithmeticError(('joint material and world response',records))
    return records
