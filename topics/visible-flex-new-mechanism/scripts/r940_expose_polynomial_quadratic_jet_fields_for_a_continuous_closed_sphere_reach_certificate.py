"""Polynomial expressions for the continuum linear-flow reach certificate, without normal divisions."""
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def cross(x,y):
    return (x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0])


def matvec(A,v):
    return tuple(dot(row,v) for row in A)


def positive_matrix_minors(A):
    """A must be symmetric. Each of these three fields must be strictly positive."""
    return (A[0][0],A[0][0]*A[1][1]-A[0][1]**2,dot(A[0],cross(A[1],A[2])))


def continuous_reach_polynomials(jets,normal_sign,radius,A,center,diameter=None,diameter_center=None):
    """Tuples hold true scalars, polynomial objects or interval enclosures per patch.

    The caller verifies rank strictly positive; all remaining margins are nonnegative.
    Pass the outward sign for this chart. Transition maps determine it on overlaps.
    """
    if normal_sign not in (-1,1):
        raise ValueError('the chart requires a fixed compatible orientation')
    F,U,V,Fuu,Fuv,Fvv=jets
    n=cross(U,V);h=dot(n,n)
    guu,guv,gvv=dot(U,U),dot(U,V),dot(V,V)
    Buu,Buv,Bvv=dot(n,Fuu),dot(n,Fuv),dot(n,Fvv)
    T=gvv*Buu-2*guv*Buv+guu*Bvv
    center_det=h*h+radius**2*(Buu*Bvv-Buv**2)
    L=normal_sign*dot(n,matvec(A,tuple(x-y for x,y in zip(F,center))))
    q=dot(n,matvec(A,n))
    fields=dict(rank=h,focal_trace=4*h**3-radius**2*T*T,
                focal_determinant_center=center_det,focal_determinants=center_det**2-radius**2*h*T*T,
                signed_support=L,inner_support=h*L*L-radius**2*q*q)
    if diameter is not None:
        if diameter_center is None:diameter_center=center
        x=tuple(v-w for v,w in zip(F,diameter_center))
        fields['diameter']=diameter**2-4*dot(x,x)
    return fields
