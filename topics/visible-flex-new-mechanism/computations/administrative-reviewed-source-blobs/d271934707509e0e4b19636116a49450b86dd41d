"""Enclose the whole post-affine post-conformal body and both marked endpoint configurations."""
from fractions import Fraction as Q
from functools import lru_cache
from math import atan2,pi,isqrt
import numpy as np
from mpmath import iv
from r935_directed_full_diameter_and_material_witnesses_after_global_ambient_motion import (
    position,bound_initial,MappedCells,interval,real,lo,hi,table,spatial,DressedEndpoint,
    F,squared_lower,ceiling_sqrt,registration)
from r935_time_resolved_affine_and_conformal_motions_of_the_complete_shell import identity
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import box


def linear(row):
    a,b,c,d,e,f=map(F,row[:6])
    return [[a,d,e],[d,b,f],[e,f,c]]


def geometric_map(points,row):
    L=linear(row)
    radius=iv.exp(real(F(row[10])))
    v=[sum(real(a)*x for a,x in zip(r,points))/radius for r in L]
    par=np.r_[row[6:10],row[11:]]
    return [radius*x for x in position(v,par)]


class ReplayedCells(MappedCells):
    def __init__(self,X,prior,new,nz,nphi):
        super().__init__(X,prior,nz,nphi)
        self.new=new
    def position(self,unused,angle):
        prev=super().position(unused,angle)
        val=geometric_map([interval(x.a,x.b) for x in prev],self.new)
        return [box(lo(x),hi(x)) for x in val]


def verify(old,state,prior,preceding,q,world,cfg):
    iv.dps=42
    p=state['power_controls'];fs=state['fields'];before=len(p[0])-3*len(fs)
    X=DressedEndpoint(old['meridian_model'],list(map(tuple,old['stages'])),old['degree'],old['radial_degree'],
                      old['phase_degree'],p,fs,before)
    last=q[0,-1];turn=Q(old['turn']);D=Q(preceding['diameter_upper'])
    diameter_record=dict(parent_whole_upper=str(D))
    if not np.array_equal(last,identity()):
        from r935_support_direction_diameter_of_a_whole_angular_polynomial_sphere import diameter
        bound=max(sum(abs(v) for v in row) for row in linear(last))
        D=bound_initial(D*bound,np.r_[last[6:10],last[11:]])
        diameter_record['whole_Lipschitz']=str(D)
        nz,np_,nd=cfg['whole_support']
        whole=diameter(ReplayedCells(X,prior[0],last,nz,np_),nz,np_,nd)
        D=min(D,Q(whole['upper']));diameter_record['whole_joint_support']=whole
    @lru_cache(maxsize=300)
    def rad(z):return table(X,z)
    @lru_cache(maxsize=3000)
    def position_at(z,p,i):
        return geometric_map(position(spatial(rad(z),p-i*turn,0),prior[i]),q[i,-1])
    ends=world.endpoint(q);A,B=[s.Y[:,0] for s in ends];ans=registration(A,B,rounds=cfg['certificate_rounds'])
    records=[]
    def tag(n):
        return max(Q(-1),min(Q(1),F(n[2]))),Q(round(atan2(n[1],n[0])/(2*pi)*2**30),2**30)
    for opt in ans['components']:
        w=[F(t) for t in opt['weights']];w=[t/sum(w) for t in w];xx=[];yy=[];err=Q(0);tags=[]
        for j in opt['indices']:
            z,p=tag(world.C.labels[j]);tags.append([str(z),str(p)])
            e=Q(0)
            for i,arr in enumerate((xx,yy)):
                pos=position_at(z,p,i)
                arr.append([(lo(v)+hi(v))/2 for v in pos]);e+=ceiling_sqrt(sum(((hi(v)-lo(v))/2)**2 for v in pos))
            err=max(err,e)
        b=squared_lower(xx,yy,w,opt['parity']);scale=1<<50
        lower=max(Q(0),Q(isqrt((b*scale*scale).numerator//(b*scale*scale).denominator),scale)-err)
        records.append(dict(parity=int(opt['parity']),lower=str(lower),position_error=str(err),
                            exact_material_tags=tags,weights=list(map(str,w))))
    lo_amp=min(Q(v['lower']) for v in records)
    from scipy.spatial.distance import pdist
    from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import edges
    j=int(np.argmax(abs(pdist(A)-pdist(B))));tags=[tag(world.C.labels[i]) for i in edges(j,len(A))]
    lengths=[]
    for i in range(2):
        xx,yy=[position_at(z,p,i) for z,p in tags]
        d=iv.sqrt(sum((a-b)**2 for a,b in zip(xx,yy)));lengths.append((lo(d),hi(d)))
    (a,b),(c,d)=lengths;chord=max(Q(0),a-d,c-b)/2
    lo_amp=max(lo_amp,chord)
    if all(np.array_equal(row[-1],identity()) for row in q):lo_amp=max(lo_amp,Q(preceding['material_lower']))
    return dict(diameter_upper=str(D),diameter_bounds=diameter_record,material_lower=str(lo_amp),relative_lower=str(lo_amp/D),by_handedness=records,
                two_label_lower=str(chord),length_intervals=[list(map(str,v)) for v in lengths],
                chord_labels=[[str(z),str(p)] for z,p in tags])
