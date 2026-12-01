"""Directed endpoint registration and whole initial diameter bounds for the two actual transformed bodies."""
from functools import lru_cache
from fractions import Fraction as Q
from math import atan2,pi,isqrt
from mpmath import iv
import numpy as np
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F,squared_lower,ceiling_sqrt
from r935_enclose_the_actual_centered_tangent_integrals_at_named_endpoint_labels import lo,hi,real,spatial,table
from r935_enclose_the_actual_cartesian_bicycle_displacement_and_registered_endpoints import DressedEndpoint
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


INNER=Q(29,20);OUTER=Q(18,5);VMAX=Q(9,50);K=1/INNER-1/OUTER


def cut(r):
    if r<=INNER:return Q(1)
    if r>=OUTER:return Q(0)
    v=(1/INNER-1/r)/K
    return 1-v**3*(10-15*v+6*v*v)


def interval(l,h):return iv.mpf([real(l).a,real(h).b])


def parameters(row):
    v=[F(i) for i in row];n=sum(x*x for x in v[:3]);h=iv.sqrt(1+real(n/VMAX**2))
    return [real(a)/h for a in v[:3]],iv.exp(real(v[3])),v[4:7],v[7:10]


def position(x,row):
    w,s,a,b=parameters(row);rr=sum(u**2 for u in x);r=iv.sqrt(rr)
    ch=interval(cut(hi(r)),cut(lo(r)))
    ww=sum(i**2 for i in w)
    den=1+2*ch*sum(u*v for u,v in zip(x,w))+ww*ch**2*rr
    floor=(1-OUTER*VMAX)**2
    den=interval(max(floor,lo(den)),hi(den))
    x=[s*(u+ch*v*rr)/den for u,v in zip(x,w)]
    for i,(l,k) in enumerate(zip(a,b)):
        t=x[i];j=(i+1)%3
        x[j]+=real(l)*t+real(k)*t**2/(1+t**2)
    return x


def bound_initial(old,row):
    if not np.any(row):return old
    w,s,a,b=parameters(row);ww=hi(iv.sqrt(sum(v**2 for v in w)))
    # Bound the norm of the exact cutoff derivative before the uniform dilation.
    # Inside each radial bin use monotonic chi and dchi/dr=(−30v²(1−v)²)/(K r²).
    lip=Q(1)
    for i in range(120):
        l=OUTER*i/120;r=OUTER*(i+1)/120
        top=cut(l);grad=Q(0)
        if r>INNER and l<OUTER:
            vl=max(Q(0),(1/INNER-1/max(l,INNER))/K)
            vr=min(Q(1),(1/INNER-1/min(r,OUTER))/K)
            vc=max(vl,min(vr,Q(1,2)))
            grad=30*(vc*(1-vc))**2/K
        lip=max(lip,(1+ww*grad)/(1-r*top*ww)**2)
    for x,y in zip(a,b):
        h=abs(x)+Q(13,20)*abs(y)
        lip*=ceiling_sqrt(1+h*h/4)+h/2
    return old*hi(s)*lip



class MappedCells:
    # diameter() applies its support cover to boxes. Each box returned below already
    # encloses an entire angular cell; no Fourier coefficients of the new map are assumed.
    def __init__(self,body,row,nz,nphi):
        from r935_directed_fourier_positions_and_complete_diameter_of_the_spinning_latitudes import Bilinear
        from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import midpoint_sin_cos
        self.original=Bilinear(body,nz);self.row=row;self.nphi=nphi;self.maxk=0
        self.angles=[[midpoint_sin_cos(Q(i,nphi),k,Q(0)) for k in range(body.maxk+1)] for i in range(nphi)]

    def radial(self,l,r):
        rad=self.original.radial(l,r)
        self.bearings=[self.original.position(rad,p) for p in self.angles]
        self.err=[sum(k*k*max(abs(a.a),abs(a.b)) for j,k,typ,a in rad if j==axis)
                  *(2*Q(355,113)/self.nphi)**2/8 for axis in range(3)]
        self.j=0
        return []

    def position(self,unused_rad,unused_angle):
        from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import box
        j=self.j;self.j+=1
        a=self.bearings[j];b=self.bearings[(j+1)%self.nphi]
        full=[interval(min(l.a,r.a)-e,max(l.b,r.b)+e) for l,r,e in zip(a,b,self.err)]
        return [box(lo(x),hi(x)) for x in position(full,self.row)]

def verify(old,state,q,world,cfg):
    iv.dps=42
    p=state['power_controls'];fs=state['fields'];before=len(p[0])-3*len(fs)
    X=DressedEndpoint(old['meridian_model'],list(map(tuple,old['stages'])),old['degree'],old['radial_degree'],
                      old['phase_degree'],p,fs,before)
    D=bound_initial(Q(state['directed_endpoint']['diameter_upper']),q[0]);turn=Q(old['turn'])
    diameter_record=dict(global_lipschitz_bound=str(D))
    if np.any(q[0]):
        from r935_support_direction_diameter_of_a_whole_angular_polynomial_sphere import diameter
        nz,np_,nd=cfg['whole_support']
        whole=diameter(MappedCells(X,q[0],nz,np_),nz,np_,nd)
        whole['box_method']='two adjacent material bearings, existing radial and angular errors, then full nonlinear interval position'
        diameter_record['physical_support']=whole
        D=min(D,Q(whole['upper']))
    @lru_cache(maxsize=300)
    def rad(z):return table(X,z)
    @lru_cache(maxsize=3000)
    def position_at(z,p,i):
        return position(spatial(rad(z),p-i*turn,0),q[i])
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
    if not np.any(q[:2]):lo_amp=max(lo_amp,Q(state['directed_endpoint']['material_ratio_lower'])*D)
    return dict(diameter_upper=str(D),diameter_bounds=diameter_record,material_lower=str(lo_amp),relative_lower=str(lo_amp/D),by_handedness=records,
                two_label_lower=str(chord),length_intervals=[list(map(str,v)) for v in lengths],
                chord_labels=[[str(z),str(p)] for z,p in tags])
