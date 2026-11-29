"""Verified interpolation of the retained R925 work velocity on canonical material coordinates."""
from fractions import Fraction as Q
from math import comb
import numpy as np
from r894_certified_mass_energy_on_registered_tangent_boxes import I,PI,hull,interval,q

ZERO=interval(0);ONE=interval(1)


def center(x):
    return float((x.lo+x.hi)/2)


def bound_abs(x):
    return max(abs(x.lo),abs(x.hi))


def interval_matrix_solve(rows,rhs):
    """Enclose a strictly row-diagonally dominant tridiagonal or cyclic spline solve."""
    n=len(rows)
    if not n or len(rhs)!=n or not rhs[0]:raise ValueError('empty spline system')
    count=len(rhs[0]);matrix=np.zeros((n,n))
    margins=[]
    for i,row in enumerate(rows):
        diagonal=row[i];other=sum(abs(v) for j,v in row.items() if j!=i)
        if diagonal<=other:raise ArithmeticError('spline residual estimate lacks a positive margin')
        margins.append(diagonal-other)
        for j,v in row.items():matrix[i,j]=float(v)
    fitted=np.linalg.solve(matrix,np.asarray([[center(v) for v in row] for row in rhs],float))
    if not np.isfinite(fitted).all():raise ArithmeticError('floating spline center failed')
    mid=[[Q.from_float(float(v)) for v in row] for row in fitted]
    err=[Q(0)]*count
    for i,row in enumerate(rows):
        for j in range(count):
            residual=rhs[i][j]-sum(v*mid[k][j] for k,v in row.items())
            err[j]=max(err[j],bound_abs(residual)/margins[i])
    return [[hull(v-err[j],v+err[j]) for j,v in enumerate(row)] for row in mid]


def spline_boards(knots,values,periodic):
    """Bernstein control intervals for the unique actual cubic through the enclosed nodal data."""
    n=len(knots)-1;h=[b-a for a,b in zip(knots[:-1],knots[1:],strict=True)]
    if n<3 or min(h)<=0 or len(values)!=n+1:raise ValueError('invalid cubic spline axis')
    if periodic and values[-1]!=values[0]:raise ValueError('different values on two sides of the periodic seam')
    index=list(range(n)) if periodic else list(range(1,n))
    rows=[];rhs=[];nc=len(values[0])
    for i in index:
        # Interior equation for the actual nodal second derivative.
        j=(i-1)%n if periodic else i-1;k=(i+1)%n if periodic else i+1
        left=h[i-1];right=h[i]
        a={j:left,i:2*(left+right),k:right}
        if not periodic and i==1:
            a.pop(0);a[1]+=left*(left+right)/right;a[2]-=left*left/right
        if not periodic and i==n-1:
            a.pop(n);a[i]+=right*(left+right)/left;a[i-1]-=right*right/left
        rows.append({(pos if periodic else pos-1):v for pos,v in a.items()})
        rhs.append([6*((values[k][b]-values[i][b])/right-(values[i][b]-values[j][b])/left)
                    for b in range(nc)])
    m=interval_matrix_solve(rows,rhs)
    if periodic:m.append(m[0])
    else:
        first=[((h[0]+h[1])*a-h[0]*b)/h[1] for a,b in zip(m[0],m[1],strict=True)]
        last=[((h[-1]+h[-2])*a-h[-1]*b)/h[-2] for a,b in zip(m[-1],m[-2],strict=True)]
        m=[first]+m+[last]
    boards=[]
    for i,bw in enumerate(h):
        start,end=values[i],values[i+1]
        c1=[(2*a+b)/3-bw*bw*(2*r+s)/18 for a,b,r,s in zip(start,end,m[i],m[i+1],strict=True)]
        c2=[(a+2*b)/3-bw*bw*(r+2*s)/18 for a,b,r,s in zip(start,end,m[i],m[i+1],strict=True)]
        boards.append([start,c1,c2,end])
    return boards


def canonical_knots(t,reg):
    t=[q(x) for x in t];reg=[(q(b),Q(e)) for b,e in reg]
    if sorted(reg)!=reg or t[0]!=reg[0][0] or t[-1]!=reg[-1][0]:
        raise ValueError('canonical coordinate endpoints differ from actual grid')
    if not all(b in t for b,e in reg):raise ValueError('mandatory material cut absent')
    out=[]
    for x in t:
        i=next((i for i in range(len(reg)-1) if reg[i][0]<=x<=reg[i+1][0]),None)
        if i is None:raise ValueError('gap in canonical material knots')
        a,b=reg[i];c,d=reg[i+1];out.append(b+(d-b)*(x-a)/(c-a))
    return out


def tensor_boards(us,turn,values):
    """Both components. Coefficients interpolate retained binary node values lifted exactly."""
    nu=len(us);np_=len(turn)
    if np.shape(values)!=(nu,np_,2):raise ValueError('velocity nodes and coordinates differ')
    angular=[]
    for u in range(nu):
        node=[[interval(q(v)) for v in pair] for pair in values[u]]
        angular.append(spline_boards(turn,node,True))
    flat=[[v for cell in board for ctrl in cell for v in ctrl] for board in angular]
    radial=spline_boards(us,flat,False)
    return [[[[row[8*j+2*k:8*j+2*k+2] for k in range(4)] for row in cube]
             for j in range(np_-1)] for cube in radial]


def split_controls(a,t):
    left=[a[0]];right=[a[-1]]
    while len(a)>1:
        a=[(1-t)*x+t*y for x,y in zip(a[:-1],a[1:],strict=True)]
        left.append(a[0]);right.append(a[-1])
    return left,right[::-1]


def restrict(a,l,h):
    if not Q(0)<=l<=h<=1:raise ValueError('invalid cell restriction')
    if l==h:
        value=split_controls(a,l)[0][-1]
        return [value]*len(a)
    if l:_,a=split_controls(a,l)
    if h<1:a,_=split_controls(a,(h-l)/(1-l))
    return a


def range_on(ctrl,l,h,p,r):
    col=[restrict(row,p,r) for row in ctrl]
    col=[restrict(list(v),l,h) for v in zip(*col,strict=True)]
    return I(min(x.lo for row in col for x in row),max(x.hi for row in col for x in row))


def query(cube,cell,subcell):
    u,v,p,r=cell;a,b,c,d=subcell
    x=(a-u)/(v-u);y=(b-u)/(v-u);z=(c-p)/(r-p);w=(d-p)/(r-p)
    vals=[]
    for k in range(2):
        f=[[coef[k] for coef in row] for row in cube]
        fu=[[3*(f[i+1][j]-f[i][j])/(v-u) for j in range(4)] for i in range(3)]
        fp=[[3*(row[j+1]-row[j])/(r-p) for j in range(3)] for row in f]
        vals.append([range_on(f,x,y,z,w),range_on(fu,x,y,z,w),range_on(fp,x,y,z,w)/(2*PI)])
    return vals
