"""Shared space fields at the received helical junctions, with complete two-jet and raw ordered-contact derivatives."""
import numpy as np
from fractions import Fraction as Q
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,hstack
from numpy.polynomial.polynomial import polymul,polyadd
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import frames,columns
from r938_independent_bounded_rational_cartesian_fields_and_the_three_received_polynomial_tails import xyz_weights
from r938_attained_rational_time_witnesses_and_the_spatial_derivatives_of_both_gram_extrema import MarkedField,exact
from r938_two_sided_whole_time_gram_extrema_of_a_marked_rational_helical_history import extrema
from r938_exact_gram_curvature_and_ordered_ball_time_polynomials_after_material_clock_registration import polynomial_power,bcoeff,vdot


def weights(t):
    z=2*t*t/(1+t*t)
    return (1-z,4*z*(1-z),z)


class JoinedBasis:
    def __init__(self,raw,sites,radius):
        frame=frames(sites)
        self.full=columns(raw.mesh.material,frame,radius)
        self.short=[base.reduce(columns(base.raw,frame,radius)) for base,_ in raw.small]


class Joined:
    def __init__(self,raw,basis,clock,cart):
        self.raw=raw;self.mesh=raw.mesh;self.parent=raw.parent;self.edge=raw.edge
        self.clock=clock;self.cart=cart;self.basis=basis;self.base_values={};self.q=None
        self.index={tuple(l):i for i,l in enumerate(self.mesh.labels)}
        self.old_marked=MarkedField(self.parent.shell,self.edge,self.raw,self.parent.native)
        self.marked_cache={}

    def evaluate(self,h,unused_clock,unused_cart):
        if h not in self.base_values:
            w=xyz_weights(h)
            if self.edge!=len(self.parent.shell.nodes)-2:w[-1]=0.
            self.base_values[h]=self.raw.evaluate(h,self.clock,np.tensordot(w,self.cart,axes=1))
        Y,mom=self.base_values[h]
        a=np.tensordot(weights(h),self.q[2*self.edge:2*self.edge+3],axes=1)
        return Y+self.basis.full@a,[x+b@a for x,b in zip(mom,self.basis.short,strict=True)]

    @staticmethod
    def jacobian(b):
        return ((b[...,None,None]*np.eye(3)).reshape((*b.shape[:-1],3*b.shape[-1],3)),
                np.empty((*b.shape[:-1],0)))

    def grid_columns(self,ids,h,clock,cart):
        return self.jacobian(self.basis.full[ids])

    def short_columns(self,index,h,clock,cart):
        return self.jacobian(self.basis.short[-1][index])

    def marked(self,label,tolerance,splits):
        label=tuple(label);i=self.index[label]
        if label not in self.marked_cache:
            six,g=self.old_marked.data(label,self.clock,self.cart)
            self.marked_cache[label]=six,g
        (_,G,A,_),g=self.marked_cache[label]
        GG=polynomial_power(G,3)
        # The original tangent numerator has denominator G^3. The fresh coefficient
        # weights have numerator (1-h^4, 8h^2(1-h^2), 2h^2(1+h^2)) over (1+h^2)^2.
        p=[np.array(x,dtype=object) for x in ([1,0,0,0,-1],[0,0,8,0,-8],[0,0,2,0,2])]
        D=np.array([1,0,2,0,1],dtype=object)
        z=exact(self.q[2*self.edge:2*self.edge+3]);basis=exact(self.basis.full[i,1:3])
        spatial=np.stack([basis@v for v in z])
        J=[]
        for a in range(2):
            rr=[]
            for k in range(3):
                numerator=sum((w*spatial[j,a,k] for j,w in enumerate(p)),np.full(5,Q(0),dtype=object))
                rr.append(polyadd(polymul(A[a][k],D),polymul(GG,numerator)))
            J.append(rr)
        w=polymul(D,GG)
        nums=[vdot(J[a],J[b]) for a,b in ((0,0),(0,1),(1,1))]+[polymul(w,w)]
        degree=68
        table=np.stack([bcoeff(v,degree) for v in nums],axis=1)
        if min(table[:,3])<=0:raise ArithmeticError('nonpositive marked denominator control')
        x,y,z0=g[0,0],g[0,1],g[1,1]
        return extrema(table,(x,y,z0,x*z0-y*y),tolerance,splits)


def direction(rows,slots,table,peaks,trust,objective):
    # Every endpoint correction belongs to its single global node even when the row
    # came from the adjacent edge. Only shape controls supported on moved edges enter.
    width=table.shape[1]*3;lookup={v:i for i,v in enumerate(slots)}
    nr=len(rows);dim=width*len(slots)
    ii=[];jj=[];vv=[];rhs=[];kinds=[];scale=np.ones(dim)
    for n,(kind,value,e,local,h) in enumerate(rows):
        kinds.append(kind);rhs.append(-value/peaks[kind])
        coeff=local/peaks[kind]
        for node,w in zip((2*e,2*e+1,2*e+2),weights(h),strict=True):
            if node not in lookup or not w:continue
            nonzero=np.flatnonzero(coeff);ids=lookup[node]*width+nonzero
            vals=w*coeff[nonzero]
            ii.extend([n]*len(vals));jj.extend(ids);vv.extend(vals)
            scale[ids]=np.maximum(scale[ids],abs(vals))
    J=coo_matrix((vv,(ii,jj)),shape=(nr,dim)).tocsr().multiply(1./scale)
    epi=coo_matrix((-np.ones(nr),(np.arange(nr),kinds)),shape=(nr,4))
    c=np.r_[np.full(2*dim,3.e-4),np.asarray(objective)]
    opt=linprog(c,A_ub=hstack([J,-J,epi],format='csr'),b_ub=rhs,
                bounds=[(0,trust)]*(2*dim)+[(0,None)]*4,method='highs')
    rec=dict(status=int(opt.status),message=opt.message,rows=nr,shared_real_scalar_variables=dim)
    if not opt.success:return None,rec
    dz=np.zeros_like(table)
    dz[slots]=((opt.x[:dim]-opt.x[dim:2*dim])/scale).reshape((-1,*table.shape[1:]))
    return dz,dict(rec,predicted=(peaks*opt.x[-4:]).tolist())
