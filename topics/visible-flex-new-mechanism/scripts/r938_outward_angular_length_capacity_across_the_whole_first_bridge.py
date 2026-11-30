"""Certify angular-length capacity at every radial label of a new physical first bridge."""
from functools import lru_cache
from fractions import Fraction as Q
from pathlib import Path
import json
from r894_certified_mass_energy_on_registered_tangent_boxes import interval,hull
from r938_actual_horizontal_rank_one_obstruction_at_registered_axis_roots import radius,report
from r938_two_curvature_buffers_and_the_fixed_three_shoulder_metric import Bridge,DEN,E,T,EXTENSION,L1,RM,SCALE
from r917_tilted_annulus_and_exact_three_connector_material import COS,SIN


@lru_cache(None)
def continuation(x,width):
    if x<=E:return x
    if x>=E+width:return E+width/2
    z=(x-E)/width
    return E+width*(z-Q(5,2)*z**4+3*z**5-z**6)


def v(x,width):
    delta=E+width/2
    return (x-continuation(x,width)+continuation(L1-x,width)-delta)/(L1-2*delta)


def mix(x,width,n,eps):
    t=v(x,width)
    return eps*t+(1-eps)*t**n


@lru_cache(None)
def envelope(a,b,width):
    al,bl=continuation(a,width),continuation(b,width)
    ar,br=-continuation(L1-a,width),-continuation(L1-b,width)
    rl=radius(hull(T+T**3/3+EXTENSION+al,T+T**3/3+EXTENSION+bl))
    rr=radius(hull(RM+RM**3/3+ar/SCALE,RM+RM**3/3+br/SCALE))
    rl2=rl.sq();rr2=rr.sq()
    jl=rl*(1+rl2.sq()).sqrt()
    Dr=SCALE*rr*(1+rr2)
    vertical=SCALE**2*rr2*(SIN**2*(1+rr2.sq())+4*COS**2*rr2)/2
    jr=(Dr.sq()-vertical).sqrt()
    mid=LAW.radius(a,b);target=hull(Q(mid.lo,DEN),Q(mid.hi,DEN))
    return jl,jr,target,rl2,SCALE*COS*rr2


def test(width,n,eps):
    def margin(a,b):
        left,right,D,l2,r2=envelope(a,b,width)
        w=hull(mix(a,width,n,eps),mix(b,width,n,eps))
        # Convex support interval avoids counting the same weight twice.
        def blend(l,r):return min((1-x)*l+x*r for x in (w.lo,w.hi)),max((1-x)*l+x*r for x in (w.lo,w.hi))
        jlo,_=blend(left.lo,right.lo);_,jhi=blend(left.hi,right.hi)
        clo,_=blend(l2.lo,r2.lo)
        return D-hull(jlo,jhi),clo
    cut=sorted(set([Q(0),E,E+width,L1-E-width,L1-E,L1,*LAW.knots]))
    stack=list(reversed([(a,b,0) for a,b in zip(cut,cut[1:])]))
    leaves=[];visits=0
    while stack:
        a,b,d=stack.pop();visits+=1
        z,c=margin(a,b)
        if z.lo>0 and c>0:
            leaves.append(dict(x=[str(a),str(b)],mean_margin_lower=str(z.lo),height_second_cosine_lower=str(c)))
        elif d>=17 or z.hi<0:
            return dict(all_radii=False,test='Jensen upper bound',visits=visits,
                        first_unresolved=[str(a),str(b)],enclosed_margin=report(z),original_image_excluded=False)
        else:
            mid=(a+b)/2;stack.extend(((mid,b,d+1),(a,mid,d+1)))
    last=Q(0)
    for row in leaves:
        a,b=map(Q,row['x'])
        if a!=last or a>=b:raise ValueError('gap in the positive radial cover')
        last=b
    if last!=L1:raise ValueError('missing true right edge')
    return dict(all_radii=True,visits=visits,leaves=leaves,
                minimum_true_mean_length_capacity=str(min(Q(v['mean_margin_lower']) for v in leaves)),
                minimum_second_cosine_amplitude=str(min(Q(v['height_second_cosine_lower']) for v in leaves)))


LAW=Bridge(1)


def main():
    out=dict(fixed_material='R938 two curvature buffers',L=str(L1),attempts=[],complete=False,
             other_metric_components_certified=False,whole_surface_qualified=False)
    target=Path('first-bridge-all-radius-angular-capacity.json')
    variants=[(Q(1,8),n,e) for n,e in ((1,Q(1)),(2,Q(1,2)),(3,Q(1,4)),(4,Q(1,8)),(6,Q(1,16)),(10,Q(1,32)),(16,Q(1,128)),(32,Q(1,1024)))]
    variants += [(Q(1,50),n,e) for n,e in ((1,Q(1)),(2,Q(1,2)),(3,Q(1,4)),(4,Q(1,8)),(8,Q(1,32)),(16,Q(1,128)),(64,Q(1,4096)))]
    for w,n,e in variants:
        proof=test(w,n,e);spec=dict(width=str(w),power=n,linear_fraction=str(e))
        out['attempts'].append(dict(**spec,**{k:v for k,v in proof.items() if k!='leaves'}))
        if proof['all_radii']:out.update(complete=True,chosen=spec,cover=proof['leaves'])
        target.write_text(json.dumps(out,sort_keys=True)+'\n')
        print('R938_WHOLE_RADIAL_ANGULAR_CAPACITY',json.dumps(out['attempts'][-1]),flush=True)
        if proof['all_radii']:break


if __name__=='__main__':main()
