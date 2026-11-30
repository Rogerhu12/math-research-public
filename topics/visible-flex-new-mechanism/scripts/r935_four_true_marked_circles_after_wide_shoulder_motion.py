"""Distinct marked cap centers in two true phases of the new complete, translated-cap field."""
from fractions import Fraction as Q
from r935_identifiable_cap_circle_distances_for_independent_axes import point,plus,minus,neg,mul,square,turn,total
from r912_displaced_circular_meridian_and_folded_sheet import TOP
from r912_entire_displaced_and_folded_closed_shell_observations import MARKS


def sum_i(a):
    a=list(a);return sum(x[0] for x in a),sum(x[1] for x in a)


def printed(x):
    n=2**80
    return [str(Q((x[0]*n).__floor__(),n)),str(Q((x[1]*n).__ceil__(),n))]


def pose(half,side,x,y):
    k=half.basis.n;a=total(half.q[:k],half.angle_end);h=total(half.q[k:],half.lift_end)
    return turn([point(x),point(y),mul(point(1-2*side),plus(point(TOP),h))],2,a)


def exact_rot(q):
    w,x,y,z=map(lambda t:Q(float(t)),q);s=w*w+x*x+y*y+z*z
    r=[[w*w+x*x-y*y-z*z,2*(x*y-w*z),2*(x*z+w*y)],
       [2*(x*y+w*z),w*w-x*x+y*y-z*z,2*(y*z-w*x)],
       [2*(x*z-w*y),2*(y*z+w*x),w*w-x*x-y*y+z*z]]
    return [[(v/s,v/s) for v in row] for row in r]


def certificate(S):
    wide=S.parent;P=wide.raw;incoming=P.S;coords={}
    for s in (0,1):
        data=incoming.basis.exact_end_data(incoming.q[s]);R=exact_rot(data[:4]);shift=[point(t) for t in data[4:]]
        qw,vw=wide.added(s);Rw=exact_rot(qw)
        final_shift=[plus(point(d),point(e)) for d,e in zip(vw,S.q[s,0],strict=True)]
        for x,y,kind in MARKS:
            if (kind==4)!=(s==1):continue
            v=pose(incoming.parent.sides[s],s,x,y)
            phases=[]
            for sign in (1,-1):
                row=[mul(point(sign),v[0]),mul(point(sign),v[1]),v[2]]
                first=[plus(t,sum_i(mul(w,z) for w,z in zip(rr,row,strict=True))) for t,rr in zip(shift,R,strict=True)]
                phases.append([plus(t,sum_i(mul(w,z) for w,z in zip(rr,first,strict=True))) for t,rr in zip(final_shift,Rw,strict=True)])
            coords[kind]=phases
    def sub(a,b):return [minus(t,j) for t,j in zip(a,b,strict=True)]
    def triple(a,b,c):
        return sum_i(mul(a[i],minus(mul(b[(i+1)%3],c[(i+2)%3]),mul(b[(i+2)%3],c[(i+1)%3]))) for i in range(3))
    affine=triple(*(sub(coords[i][0],coords[4][0]) for i in (1,2,3)))
    results=[]
    for i in (1,2,3):
        d=[sum_i(square(z) for z in sub(coords[i][k],coords[4][k])) for k in (0,1)];v=minus(d[1],d[0])
        results.append(dict(pair=[i,4],signed_squared_interval=printed(v),different=v[0]>0 or v[1]<0))
    return dict(phase_zero_marker_tetrahedron=printed(affine),affinely_independent=affine[0]>0 or affine[1]<0,
        actual_rigid_cap_center_evidence=results,distance_changes=any(x['different'] for x in results),
        positive_delta_E_conditional_on_embeddedness_and_uniquely_identifiable_circle_singularities=any(x['different'] for x in results),
        absolute_material_motion_threshold_is_separate=True,quantitative_Hausdorff_lower=None)
