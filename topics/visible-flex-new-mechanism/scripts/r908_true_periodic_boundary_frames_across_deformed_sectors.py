"""One radial frame through independently deformed R908 sectors, including seams crossed en route."""
from fractions import Fraction as Q
from r871_enneper_interval_equations import base
from r907_true_material_on_two_complete_collars import T,I,DEN,val,union,hull
from r907_periodic_six_jets_at_the_full_isometric_rim import UNIT,add,scaled,combine

KMAX=Q(43,20)
EDGE=Q(99,100)


def world_ray(j,co,si):
    return ((co,si),(-si,co),(-co,-si),(si,-co))[j%4]


def polar(v):
    si=1/(1+v.sq()).sqrt()
    return v*si,si


def curvatures(atlas,rim,v,j):
    interpretations=[]
    box=union(-KMAX,KMAX)
    def include(sector,cs,sn):
        rad=rim['radius']
        pq=atlas.at(sector,rad*cs,rad*sn)
        if pq is None:return
        p,q=pq
        pref=((-1)**sector)*rim['k']/((p+q)*rim['scale'].sq())
        l,m,n=2*pref,(p-q)*pref,-2*p*q*pref
        interpretations.append(((l*cs.sq()+2*m*cs*sn+n*sn.sq()).meet(box),
             (m*(cs.sq()-sn.sq())+(n-l)*cs*sn).meet(box),
             (l*sn.sq()-2*m*cs*sn+n*cs.sq()).meet(box)))
    co,si=polar(v)
    include(j,co,si)
    # A shifted boundary has |x/y - (+/-1)| < WIDTH*2^-24/START.
    # Use both true charts in the corresponding collar, even for a single material ray.
    if v.hi>=EDGE*DEN:
        a,b=polar(v.meet(union(EDGE,1)))
        include((j-1)%4,-b,a)
    if v.lo<=-EDGE*DEN:
        a,b=polar(v.meet(union(-1,-EDGE)))
        include((j+1)%4,b,-a)
    if not interpretations:raise ArithmeticError('no true sector covers this physical material interval')
    return tuple(hull([t[k] for t in interpretations]) for k in range(3))


def six(atlas,j,lo,hi,radial_steps):
    if type(j)!=int or not 0<=j<4 or not -1<=lo<=hi<=1 or type(radial_steps)!=int or radial_steps<1:
        raise ValueError('invalid fixed angular material ray')
    v=union(lo,hi);cos0,sin0=polar(v);cs,sn=world_ray(j,cos0,sin0)
    f,fx,fy,frame=base(T*cs,T*sn)
    es=combine(fx,cs/(1+T*T),fy,sn/(1+T*T))
    et=combine(fx,-sn/(1+T*T),fy,cs/(1+T*T));normal=frame[2]
    end=atlas.collar.end
    levels=sorted({end*i/radial_steps for i in range(radial_steps+1)}|set(atlas.collar.knots))
    for a,b in zip(levels,levels[1:]):
        rim=atlas.collar.physical(a,b)
        kr,km,_=curvatures(atlas,rim,v,j)
        ds=b-a;err=union(-ds*KMAX,ds*KMAX)
        esb,etb,nb=[[ (w+err).meet(UNIT) for w in col] for col in (es,et,normal)]
        def advance(col,velocity):
            return [(u+ds*du).meet(UNIT) for u,du in zip(col,velocity,strict=True)]
        f=add(f,scaled(esb,ds))
        es=advance(es,scaled(nb,kr));et=advance(et,scaled(nb,km))
        normal=advance(normal,combine(esb,-kr,etb,-km))
    rim=atlas.collar.physical(end,end)
    kr,km,kt=curvatures(atlas,rim,v,j)
    d,ds=rim['D'],rim['Ds']
    rows=[f,es,scaled(et,d),scaled(normal,kr),combine(et,ds,normal,d*km),
          combine(es,-d*ds,normal,d.sq()*kt)]
    return dict(material=atlas.collar.name,true_arclength=str(end),base_quarter=j,
                fixed_cotangent=[str(lo),str(hi)],physical_six=[[x.pack() for x in row] for row in rows],
                oriented_normal=[x.pack() for x in normal],
                radial_mixed_and_angular_curvatures=[x.pack() for x in (kr,km,kt)],
                transported_in_one_fixed_hard_world=True)
