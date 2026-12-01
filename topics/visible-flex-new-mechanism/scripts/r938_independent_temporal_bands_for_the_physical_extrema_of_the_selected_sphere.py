"""Independent C2 time bands on the same physical sphere and its retained wide metric."""
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from r938_registered_coherent_spatial_jets_and_curvature_and_ordered_contacts import Motion
from r938_actual_compact_endpoint_tangent_frames_and_a_complete_bound_for_overlapping_physical_fields import endpoint_bounds


class TimeBands(Motion):
    def __init__(self, base, parent_at, design, patches, nodes):
        super().__init__(base, parent_at, design, [], patches)
        self.nodes=np.asarray(nodes,dtype=float)
        if self.nodes[0]!=0 or self.nodes[-1]!=1 or np.any(np.diff(self.nodes)<=0):
            raise ValueError('invalid whole time partition')
        self.q=None

    def weights(self,t):
        i=int(np.clip(np.searchsorted(self.nodes,t,side='right')-1,0,len(self.nodes)-2))
        a=(t-self.nodes[i])/(self.nodes[i+1]-self.nodes[i])
        # The first two derivatives agree and vanish at each end of each band.
        if a<=.5:
            right=a**3*(10+a*(-15+6*a));left=1-right
        else:
            z=1-a
            left=z**3*(10+z*(-15+6*z));right=1-left
        w=np.zeros(len(self.nodes));w[i:i+2]=(left,right)
        return w

    def field(self,setup,t,cached_parent=None,grad=False):
        M,base,V,B=setup
        original=self.base.physical(base,t,self.coefficients(t))[0] if cached_parent is None else cached_parent
        value=original+B@np.einsum('i,ijk->jk',self.weights(t),self.q)
        if grad:return value,np.zeros((len(M),2,0,3)),B
        return value

    def shape_basis(self,setup,t):
        return setup[3]


def whole_end(receipt,compact,overlaps):
    # Use the old support majorant for displacement only. No time-dependent
    # uniform contraction is applied in this new position function.
    old=endpoint_bounds(receipt,np.zeros((1,0)),compact[None],overlaps)
    e=Fraction(old['true_xyz_displacement_budget'])
    D=Fraction(receipt['complete_compact_diameter_upper'])+2*e
    m=Fraction(receipt['material_lower'])-e
    E=Fraction(receipt['image_lower'])-e
    return dict(displacement=str(e),diameter_upper=str(D),material_lower=str(m),image_lower=str(E),
        qualified=bool(D<=Fraction(41,50) and m>=3*D/10 and E>0))


def scores(records):
    rows=list(records)
    extreme=[max(rows,key=lambda r:r['operator']),max(rows,key=lambda r:r['curvature'][0]),max(rows,key=lambda r:r['balls'][0])]
    return dict(values=[extreme[0]['operator'],extreme[1]['curvature'][0],extreme[2]['balls'][0]],
        labels=[extreme[0]['gram_peak'],extreme[1]['curvature'][1],extreme[2]['balls'][1:3]],
        geometric_times=[r['solver_geometric_time'] for r in extreme],physical_times=[r['physical_time'] for r in extreme],
        minimum=min(r['minimum'][1] for r in rows),coincidences=sum(len(r['coincidences']) for r in rows))


def direction(lines,peak,trust,target):
    # The frame, both principal curvatures and ordered pairs use the same
    # spatial coefficients. A node's true blending weight is supplied at each
    # observed time. The nonzero columns are selected before the linear solve.
    A=[];cost=[];groups=[]
    for typ,value,weight,gradient in lines:
        if value<.72*peak[typ] or weight<=0:continue
        A.append(weight*gradient.ravel()/peak[typ]);cost.append(value/peak[typ]);groups.append(typ)
    if not A:return None,dict(reason='no active material rows')
    A=np.asarray(A);cost=np.asarray(cost);groups=np.asarray(groups);full=A.shape[1]
    active=np.max(abs(A),axis=0)>1.e-14
    if not active.any():return None,dict(reason='all true derivatives vanish')
    A=A[:,active];size=A.shape[1];sz=np.maximum(1.,np.max(abs(A),axis=0))
    B=A/sz
    weights=np.array([1.4,.12,.12]) if target==0 else np.array([.18,1.,1.])
    matrix=np.column_stack((B,-B,-np.eye(3)[groups]))
    limits=[(0.,float(trust*s)) for s in sz]
    sol=linprog(np.r_[np.full(2*size,.00006),weights],A_ub=matrix,b_ub=-cost,
        bounds=limits+limits+[(0.,1.012)]*3,method='highs')
    if not sol.success:return None,dict(reason=sol.message,rows=len(A))
    d=np.zeros(full);d[active]=(sol.x[:size]-sol.x[size:2*size])/sz
    return d.reshape(-1,3),dict(rows=len(A),active_columns=size,nonzero=int(np.count_nonzero(d)),
                                  predicted=(sol.x[-3:]*peak).tolist())


def accept(before,after,local_before,local_after,initial,target):
    b=np.asarray(before['values']);a=np.asarray(after['values']);x=np.asarray(local_before['values']);y=np.asarray(local_after['values'])
    ref=np.asarray(initial['values'])
    if after['coincidences'] or after['minimum']<.98*initial['minimum']:
        return False,'material rank or coincidences'
    if a[0]>b[0]+2.e-10 or np.any(a[1:]>ref[1:]*1.025):
        return False,'global Gram or absolute geometry ceiling'
    if target==0:
        return bool(y[0]<x[0]-1.e-8),'local worst Gram with whole Gram nonincrease'
    if np.any(a[1:]>b[1:]+2.e-7):
        return False,'global curvature or ball increased'
    return bool((y[1:]/ref[1:]).sum()<(x[1:]/ref[1:]).sum()-1.e-7),'two local geometry peaks with all global peaks nonincreasing'
