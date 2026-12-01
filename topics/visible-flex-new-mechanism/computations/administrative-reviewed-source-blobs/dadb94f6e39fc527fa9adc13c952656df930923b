"""Whole-parameter bounds for one positive area rule and both metric spectra on the same implicit chord-axis path."""
from math import comb

import numpy as np

from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,down,up,stack,total


def add_terms(terms):
    """Balanced summation for outward intervals. Handles the complete positive area rule."""
    x=terms
    while len(x.lo)>1:
        even=len(x.lo)//2*2
        a=x[:even:2]+x[1:even:2]
        if even<len(x.lo):
            a=Box(np.concatenate((a.lo,x.lo[-1:])),np.concatenate((a.hi,x.hi[-1:])))
        x=a
    return x[0]


def cross(a,b):
    return stack([a[...,(j+1)%3]*b[...,(j+2)%3]-a[...,(j+2)%3]*b[...,(j+1)%3]
                  for j in range(3)])


def dot(a,b):
    return total(a*b,axis=-1)


def root(a):
    if np.any(a.hi<0):raise ArithmeticError('negative enclosed squared quantity')
    return Box(np.maximum(0.,down(np.sqrt(np.maximum(0.,a.lo)))),up(np.sqrt(np.maximum(0.,a.hi))))


def length(a):
    return root(total(a.sq(),axis=-1))


def bisect_poly(data):
    x=data;left=[x[0]];right=[x[-1]]
    while len(x.lo)>1:
        x=(x[:-1]+x[1:])*.5
        left.append(x[0]);right.append(x[-1])
    return stack(left,axis=0),stack(right[::-1],axis=0)


def control_range(x):
    return Box(x.lo.min(axis=0),x.hi.max(axis=0))


def product_coeff(a,b,operation):
    m=len(a.lo)-1;n=len(b.lo)-1
    out=[]
    for k in range(m+n+1):
        pairs=[operation(a[i],b[k-i])*(Box(comb(m,i)*comb(n,k-i))/comb(m+n,k))
               for i in range(max(0,k-n),min(m,k)+1)]
        out.append(sum(pairs,Box(0.)))
    return stack(out,axis=0)


def normal_controls(t):
    return product_coeff(t[:,:,0],t[:,:,1],cross)


def transformed_gram_controls(t,d,d2):
    # Each arc is whitened in the fixed material metric, independently of the area rule.
    a=dot(t,d);b=cross(t,d)
    par=[];ortho=[]
    for i,j in ((0,0),(0,1),(1,1)):
        par.append(product_coeff(a[:,:,i],a[:,:,j],lambda v,w:v*w)/d2)
        ortho.append(product_coeff(b[:,:,i],b[:,:,j],dot)/d2)
    return stack(par),stack(ortho)


def eigenvalues(M):
    a,b,d=(M[...,i] for i in range(3))
    mid=(a+d)*.5
    rad=root(((a-d)*.5).sq()+b.sq())
    return mid-rad,mid+rad


class AreaGram:
    """Every result is for all real cubic parameters and the supplied finite material traces.
    Inputs can be outward controls for an analytic field, or point boxes of frozen binary coefficients.
    Validation of reconstruction from the analytic material field is outside the latter scope.
    """
    def __init__(self,chord,weights,initial_tangents,gain):
        self.d=chord if isinstance(chord,Box) else Box(chord)
        self.d2=total(self.d.sq(),axis=-1)
        if self.d2.lo<=0:raise ArithmeticError('marked chord interval contains zero')
        if not 0<=gain<=1:raise ValueError('area gain outside [0,1]')
        self.w=weights if isinstance(weights,Box) else Box(weights)
        if np.any(self.w.lo<=0):raise ValueError('strictly positive cubature weights required')
        tang=initial_tangents if isinstance(initial_tangents,Box) else Box(initial_tangents)
        self.epsilon=Box(2.**-32)
        normal=cross(tang[:,0],tang[:,1])
        self.target=add_terms(self.w*root(total(normal.sq(),axis=-1)+self.epsilon.sq()))
        if self.target.lo<=0:raise ArithmeticError('initial surface has zero lower cubature')
        self.gain=gain

    def prepared(self,area_tangents,white_tangents):
        a=area_tangents if isinstance(area_tangents,Box) else Box(area_tangents)
        w=white_tangents if isinstance(white_tangents,Box) else Box(white_tangents)
        n=normal_controls(a);normal_axial=dot(n,self.d)
        normal_transverse=cross(n,self.d)
        par,perp=transformed_gram_controls(w,self.d,self.d2)
        return normal_axial,normal_transverse,par,perp

    def root_bracket(self,axial,transverse):
        if self.gain==0.:return Box(1.)
        x=control_range(axial);v=control_range(transverse)
        a=x.sq()/self.d2;b=total(v.sq(),axis=-1)/self.d2+self.epsilon.sq()
        def area(s):
            lam=Box(s)
            return lam*add_terms(self.w*root(b+lam.sq()*a))
        # The upper and lower envelopes need distinct bisections. A point where
        # the area box contains its target cannot narrow either side by itself.
        right=1.
        while area(right).lo<=self.target.hi and right<2.**20:right*=2.
        if area(right).lo<=self.target.hi:return None
        lo=0.;hi=right
        for _ in range(27):
            m=(lo+hi)*.5
            if area(m).hi<self.target.lo:lo=m
            else:hi=m
        lower=lo
        lo=0.;hi=right
        for _ in range(27):
            m=(lo+hi)*.5
            if area(m).lo>self.target.hi:hi=m
            else:lo=m
        used=1.+Box(self.gain)*(Box(lower,hi)-1.)
        return Box(max(0.,float(used.lo)),float(used.hi))

    def cover(self,prepared,depth):
        todo=[(prepared,0,0)];low=np.inf;high=-np.inf;bad=[];where=[None,None];roots=[]
        while todo:
            controls,level,cell=todo.pop()
            if level<depth:
                lr=[bisect_poly(c) for c in controls]
                for side in (1,0):todo.append(([z[side] for z in lr],level+1,2*cell+side))
                continue
            a,b,par,perp=controls;lam=self.root_bracket(a,b)
            if lam is None:
                bad.append(cell);continue
            # For every material tangent v the transverse square is positive.
            # The endpoints of the root bracket therefore bound the whole Gram
            # in Loewner order, including between all the native sample times.
            l,_=eigenvalues(par+Box(lam.lo).sq()*perp)
            _,u=eigenvalues(par+Box(lam.hi).sq()*perp)
            i=np.unravel_index(l.lo.argmin(),l.lo.shape);j=np.unravel_index(u.hi.argmax(),u.hi.shape)
            if l.lo[i]<low:low=float(l.lo[i]);where[0]=[cell,*map(int,i)]
            if u.hi[j]>high:high=float(u.hi[j]);where[1]=[cell,*map(int,j)]
            roots.append([cell,float(lam.lo),float(lam.hi)])
        return dict(depth=depth,unresolved_cells=bad,all_time_finite_material_covered=not bad,
                    settled_least_eigenvalue_lower=low if roots else None,
                    settled_largest_eigenvalue_upper=high if roots else None,
                    coefficient_witnesses=where,cell_area_multiplier_ranges=roots,
                    quadrature_target_bounds=[float(self.target.lo),float(self.target.hi)])

def exactly_at_terminal(op,table):
    """Bound the implicit endpoint's oscillation about its stored binary endpoint coefficients."""
    brackets=AreaGram(op.chord,op.rule.w,op.cubic[0][0],op.gain)
    u=Box(op.cubic[-1][-1])
    n=cross(u[:,0],u[:,1]);border=brackets.root_bracket(dot(n,brackets.d)[None],cross(n,brackets.d)[None])
    if border is None:raise ArithmeticError('terminal implicit root could not be bounded')
    unit_proj=Box(np.eye(3))-brackets.d[:,None]*brackets.d[None,:]/brackets.d2
    K=(border-1.)*unit_proj
    q=Box(table[-1]);v=Box(table[-1].copy())
    eye=np.zeros_like(table[-1]);eye[:3]=np.eye(3);eye[3:6]+=np.eye(3);eye[6]-=op.anchor
    # Avoid rounding the addition of the basis position and terminal coordinate inside the interval.
    v=v+Box(eye)
    correction=stack([total(v*K[:,i],axis=1) for i in range(3)])
    delta=(q+correction-Box(op.terminal())).abs()
    def size(i,j):
        return float(add_terms(Box(delta[i:j].hi.reshape(-1))).hi) if len(delta[i:j].hi) else 0.
    return dict(lambda_interval=[float(border.lo),float(border.hi)],axis_and_root_roundoff=True,
                initial_basis=size(0,3),end_minus_initial_basis=size(3,6),local_basis=size(7,None))
