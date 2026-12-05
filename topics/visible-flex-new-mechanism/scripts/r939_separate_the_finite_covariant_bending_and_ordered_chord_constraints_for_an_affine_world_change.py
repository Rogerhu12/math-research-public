"""Separate the finite bending and ordered-chord cones of an affine surface change.

Only NumPy is required.  Each block is (A,D,L,dL,kind).  At a physical
coefficient step x the corresponding inequality is |A+D x| <= L+dL x.
For curvature, store three base-orthonormal rays (0, pi/4, pi/2) at each
site, in that order.  For chords, store one row per ordered pair.  Additional
material-only columns receive zero entries in the returned cuts.

finite_supports uses up to maximum_rows supporting planes per block for the
proposed solve.  With return_groups=True its fourth return value identifies
the source block and station or chord index for every returned row group.
For actual amplitudes, evaluate again at amplitude*x.  The gaps compare the
right side and norm at the determinant extrema, minimum right side and
fallback angles.  Their magnitude is a diagnostic at those candidates.
The extrema give an all-angle feasibility test in exact arithmetic.  This
implementation locates the roots numerically and the sites are finite.
"""
import numpy as np


def separate_binary_forms(A,D,L,dL,x):
    """Separate every tangent ray at each selected site using its degree-two trigonometric determinant."""
    cols=D.shape[-1]
    A=A.reshape(-1,3,3);D=D.reshape(-1,3,3,cols)
    L=L.reshape(-1,3);dL=dL.reshape(-1,3,cols)
    vec=A+np.einsum('nijk,k->nij',D,x)
    rhs=L+dL@x
    V=np.concatenate((rhs[:,:,None],vec),axis=2)
    mean=(V[:,0]+V[:,2])/2
    cos=(V[:,0]-V[:,2])/2
    sin=V[:,1]-mean
    signature=np.array([1.,-1.,-1.,-1.])
    product=lambda a,b:np.einsum('ni,i,ni->n',a,signature,b)
    p=product(mean,cos);q=product(mean,sin)
    d=product(sin,sin)-product(cos,cos);e=product(cos,sin)
    poly=np.column_stack((e-q,-2*(p+d),-6*e,2*(d-p),q+e))
    selected=[]
    for i,pol in enumerate(poly):
        # Include pi, the missing tangent-half-angle endpoint, and the minimum of the affine right side.
        theta=np.r_[np.arange(12)*np.pi/6,np.arctan2(sin[i,0],cos[i,0])+np.pi]
        mx=np.max(abs(pol))
        if mx>0:
            roots=np.roots(pol/mx)
            real=roots.real[abs(roots.imag)<=2e-8*(1+abs(roots.real))]
            theta=np.r_[theta,2*np.arctan(real)]
        s=np.sin(theta);c=np.cos(theta)
        coeff=np.column_stack(((1+c-s)/2,s,(1-c-s)/2))
        v=coeff@V[i]
        excess=np.linalg.norm(v[:,1:],axis=1)-v[:,0]
        selected.append(coeff[int(np.argmax(excess))])
    sel=np.asarray(selected)
    return (np.einsum('ni,nij->nj',sel,A),np.einsum('ni,nijm->njm',sel,D),
            np.einsum('ni,ni->n',sel,L),np.einsum('ni,nim->nm',sel,dL))


def finite_supports(blocks,step,n,threshold=2e-7,return_groups=False,maximum_rows=24):
    """Separate the finite SOC at a trial step in physical coefficient units."""
    row=[];rhs=[];gaps={};groups=[]
    for block_id,(A,D,L,dL,name) in enumerate(blocks):
        nb=D.shape[-1];x=step[:nb]
        if name=='curvature':A,D,L,dL=separate_binary_forms(A,D,L,dL,x)
        V=A+np.einsum('nij,j->ni',D,x);size=np.linalg.norm(V,axis=1)
        gap=size-L-dL@x;gaps[name]=max(gaps.get(name,0.),float(np.max(gap,initial=0.)))
        bad=np.flatnonzero(gap>threshold)
        if not len(bad):continue
        use=bad[np.argsort(gap[bad])[-maximum_rows:]] if maximum_rows else bad
        unit=V[use]/np.maximum(size[use,None],1e-100)
        C=np.einsum('ni,nij->nj',unit,D[use])-dL[use]
        row.append(np.pad(C,((0,0),(0,n-nb))))
        rhs.append(L[use]-np.einsum('ni,ni->n',unit,A[use]))
        if return_groups:groups.append(dict(block=block_id,kind=name,indices=use.copy()))
    return (row,rhs,gaps,groups) if return_groups else (row,rhs,gaps)


