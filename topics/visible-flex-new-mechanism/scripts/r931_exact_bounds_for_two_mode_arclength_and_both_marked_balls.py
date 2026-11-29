"""Exact rational checks of the R931 two-mode length and full fixed-source normal-ball bounds."""
from fractions import Fraction as Q
from math import comb

def q(s):
    return Q(str(s))


def solve():
    tau=Q(3,25);L=Q(47,40);eps=Q(1,2048);delta=eps+Q(1,20)
    vleft=(delta-eps)/(L-2*delta)
    upper=tuple(map(q,('.646','.526','.588','.788','1.052','1.341','1.641','1.949')))
    for i,b in enumerate(upper):
        z=q('-.539')+q('.322')*(i+Q(1,2))
        assert b*b>q('.514')**2+z*z+q('.322')**2/12
    mass=2*delta*(1+vleft)+sum(upper)/8
    assert mass<q('1.173')<L
    chord=(('.130','.188','.228'),('.119','.065','.135'),('.287','.784','.834'))
    for h,z,lo in chord:assert q(h)**2+q(z)**2>q(lo)**2
    assert sum(q(lo) for _,_,lo in chord)>L
    quad=q('1.2544')-q('1.30')*(q('.249')+q('.116'))-2*(q('.217')+q('.034'))*q('1.24')
    lin=q('.0068')+2*(q('.217')+q('.034'))*q('.075')
    angular=lin**2/(4*quad)
    assert quad>0 and angular<q('.0036')
    def square(co):
        out=[Q(0)]*(2*len(co)-1)
        for i,x in enumerate(co):
            for j,y in enumerate(co):out[i+j]+=x*y
        return out
    coeff=square(list(map(q,('.0475','.542','-1.288'))))
    for j,v in enumerate(square(list(map(q,('.011','.503'))))):coeff[j]+=v
    coeff[1]-=2*tau*q('.345')
    coeff[2]-=2*tau*q('.362')+q('.0036')
    controls=[]
    for j in range(18):
        s=Q(j,40)
        powers=[sum(comb(i,k)*coeff[i]*s**(i-k) for i in range(k,5))/40**k for k in range(5)]
        controls.append([sum(Q(comb(i,k),comb(4,k))*powers[k] for k in range(i+1)) for i in range(5)])
    lower=min(v for row in controls for v in row)
    assert lower>Q(1,10000)
    tail=q('1.2544')-q('1.30')*q('.70')
    loss=q('.0068')**2/(4*tail)
    assert loss<q('.00004') and (q('.2373')-q('.116'))**2-loss>tau**2
    return dict(source_angle='pi/2',source_raw_distance=str(eps),fixed_radius=str(tau),sector_abs_cos=str(q('.12')),
           mass_interval_at_0322=[str(mass),str(L)],axis_roots=['.322','.44'],
           angle_square_debit=str(angular),bernstein=[[str(v) for v in row] for row in controls],
           minimum_polynomial_coefficient=str(lower),end_angular_loss=str(loss),
           source_both_signs=True,all_first_connector_targets=True,reverse_order_from_target=False,
           required_zero_36_shape_controls=True,required_widths=['1/10','1/10'],
           certified_continuous_angular_Gram=False,certified_full_reach=False)

