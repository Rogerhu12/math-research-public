"""Read every periodic boundary two-jet on each actual R907 isometric disk."""
from fractions import Fraction as Q

from r871_enneper_interval_equations import base
from r907_true_material_on_two_complete_collars import T, DEN, val, union

UNIT=union(-1,1)
KMAX=Q(208,100)


def add(a,b):
    return [x+y for x,y in zip(a,b,strict=True)]


def scaled(a,k):
    return [k*x for x in a]


def combine(a,k,b,l):
    return add(scaled(a,k),scaled(b,l))


def phase(v,j):
    x,y,z=v
    cases=[[x,y,z],[-y,x,-z],[-x,-y,z],[y,-x,-z]]
    return cases[j%4]


def relative_shape(atlas,metric,v,co,si):
    p,q=atlas.query(metric['radius'],v)
    scale=metric['scale'].sq()
    fac=metric['k']/((p+q)*scale)
    l,m,n=2*fac,(p-q)*fac,-2*p*q*fac
    if v.lo==v.hi and abs(v.lo)==DEN:
        # Both characteristic traces have L=k, M=0, N=-k exactly.
        return val(0),-2*co*si*metric['k']/scale,val(0)
    kr=l*co.sq()+2*m*co*si+n*si.sq()
    cross=m*(co.sq()-si.sq())+(n-l)*co*si
    kt=l*si.sq()-2*m*si*co+n*co.sq()
    return tuple(z.meet(union(-KMAX,KMAX)) for z in (kr,cross,kt))


def frame_step(atlas,state,v,co,si,s0,s1):
    pos,es,et,n=state
    met=atlas.collar.physical(s0,s1)
    kr,km,_=relative_shape(atlas,met,v,co,si)
    ds=s1-s0
    error=union(-ds*KMAX,ds*KMAX)
    # The radial path has unit speed and geodesic curvature zero.
    # The shape operator bounds the Euclidean speed of each frame column.
    es_box,et_box,n_box=[[ (w+error).meet(UNIT) for w in col] for col in (es,et,n)]
    def update(col,vel):
        return [(z+ds*d).meet(UNIT) for z,d in zip(col,vel,strict=True)]
    return (add(pos,scaled(es_box,ds)), update(es,scaled(n_box,kr)),
            update(et,scaled(n_box,km)),update(n,combine(es_box,-kr,et_box,-km)))


def six(atlas,lo,hi,radial_steps,quarter=0,s_endpoint=None):
    """The returned boxes cover every ray lo<=cot(phi)<=hi and the six jets at its endpoint."""
    if not -1<=lo<=hi<=1 or type(quarter)!=int or type(radial_steps)!=int or radial_steps<1:
        raise ValueError('invalid material interval, quadrant copy or radial resolution')
    end=atlas.collar.end if s_endpoint is None else Q(s_endpoint)
    if not 0<=end<=atlas.collar.end:
        raise ValueError('requested boundary exceeds this material disk')
    v=union(lo,hi);sn=1/(1+v.sq()).sqrt();cs=v*sn
    f,fx,fy,frame=base(T*cs,T*sn)
    es=combine(fx,cs/(1+T*T),fy,sn/(1+T*T))
    et=combine(fx,-sn/(1+T*T),fy,cs/(1+T*T))
    state=(f,es,et,frame[2])
    levels=sorted({end*i/radial_steps for i in range(radial_steps+1)} |
                  {w for w in atlas.collar.knots if 0<w<end})
    for a,b in zip(levels,levels[1:]):
        state=frame_step(atlas,state,v,cs,sn,a,b)
    pos,es,et,n=state
    met=atlas.collar.physical(end,end)
    kr,km,kt=relative_shape(atlas,met,v,cs,sn)
    if lo==hi and abs(lo)==1:
        # Four full straight geodesics, including their signed Cartesian heights.
        es=[cs,sn,val(0)]
        pos=scaled(es,T+T**3/3+end)
    d,ds=met['D'],met['Ds']
    rows=[pos,es,scaled(et,d),scaled(n,kr),combine(et,ds,n,d*km),
          combine(es,-d*ds,n,d.sq()*kt)]
    normal=scaled(phase(n,quarter),(-1)**(quarter%4))
    return dict(material=atlas.collar.name,conformal_radius=met['radius'].pack(),true_s=str(end),
                sector_cotangent_bounds=[str(lo),str(hi)],quarter_turn=quarter%4,
                physical_six=[[w.pack() for w in phase(row,quarter)] for row in rows],
                oriented_normal=[w.pack() for w in normal],
                radial_normal_mixed_angular_curvatures=[(((-1)**(quarter%4))*w).pack() for w in (kr,km,kt)],
                coordinates=['position','s','phi_radians','ss','s_phi','phi_phi'],
                scale_bits=88,exact_input='R907 marked full disk, true arclength, periodic angular coordinate')
