"""Bound which compact world supports can act together on one long initial or terminal chord."""
from fractions import Fraction as Q
from functools import lru_cache
import numpy as np
import r940_solve_for_supported_physical_torus_deformations_using_the_true_normalized_critical_radius_of_every_opposite_normal_pair as critical

def rational(x):return Q.from_float(float(x))
def footprint_groups(q,amplitudes):
    centers,lin,second,normal,radii,translation,_=q
    first=(centers[None],lin[None],second[None],normal[None],radii)
    if translation is None:upper,_=critical.base.exact_sizes(first)
    else:upper,_=critical.sizes((*first,translation[None]))
    grouped={}
    for c,r,m,a in zip(centers,radii,upper[0],amplitudes,strict=True):
        v=m*abs(rational(a))
        if not v:continue
        key=tuple(rational(x) for x in c);prev=grouped.get(key,(Q(0),Q(0)))
        grouped[key]=(max(prev[0],rational(r)),prev[1]+v)
    return [(k,r,w) for k,(r,w) in grouped.items()]

def long_chord_bound(groups,length):
    if not groups:return Q(0),dict(groups=0,states=0,edges=0)
    n=len(groups);all_mask=(1<<n)-1
    W=[x[2] for x in groups];total=sum(W)
    if 2*max(g[1] for g in groups)>=length:
        return 2*total,dict(groups=n,states=0,edges=0,single_ended=False)
    adjacent=[0]*n
    for i,(a,r,w) in enumerate(groups):
        for j,(b,s,jw) in enumerate(groups[:i]):
            rs=r+s;gap=length-rs
            ds=sum((x-y)**2 for x,y in zip(a,b))
            if gap>0 and rs*rs<ds<gap*gap:
                adjacent[i]|=1<<j;adjacent[j]|=1<<i
    def ids(mask):
        while mask:
            bit=mask&-mask;yield bit.bit_length()-1;mask^=bit
    def clique_cover(mask):
        # A partition into sets of mutually incompatible footprints.
        # One support per part can contribute. The colouring only has to be sound.
        cliques=[];best=[]
        for i in sorted(ids(mask),key=lambda j:W[j],reverse=True):
            for k,part in enumerate(cliques):
                if part&~adjacent[i]==0:
                    cliques[k]|=1<<i;break
            else:cliques.append(1<<i);best.append(W[i])
        return sum(best,Q(0))
    visits=[0]
    @lru_cache(None)
    def upper(mask):
        if not mask:return Q(0)
        v=max(ids(mask),key=lambda i:(mask&adjacent[i]).bit_count())
        if not (mask&adjacent[v]):return sum((W[k] for k in ids(mask)),Q(0))
        if visits[0]>=2500:return clique_cover(mask)
        visits[0]+=1;others=mask^(1<<v)
        return max(upper(others),W[v]+upper(others&~adjacent[v]))
    value=upper(all_mask)
    return value,dict(groups=n,states=visits[0],edges=sum(v.bit_count() for v in adjacent)//2,
                      single_ended=True,total_weight=str(total),budget=str(value))

def propagate(left,right,D,Dlower,end_lower):
    history=[]
    for initial,terminal in zip(left,right,strict=True):
        gi=footprint_groups(initial[0],initial[1]);ge=footprint_groups(terminal[0],terminal[1])
        s0=1+rational(initial[2]);s1=1+rational(terminal[2])
        if min(s0,s1)<=0:raise ArithmeticError("nonpositive world dilation")
        total=sum(g[2] for g in gi)
        cutoff=D-2*total/s0
        v,h=long_chord_bound(gi,cutoff)
        if v==2*total and gi and cutoff<=2*max(g[1] for g in gi):
            Dnew=s0*D+v
        else:Dnew=max(s0*max(Q(0),cutoff)+2*total,s0*D+v)
        dl,h0=long_chord_bound(gi,Dlower)
        de,h1=long_chord_bound(ge,end_lower)
        Dlower=s0*Dlower-dl;end_lower=s1*end_lower-de;D=Dnew
        if Dlower<=0 or end_lower<=0 or Dlower>D:raise ArithmeticError("lost diameter ordering")
        history.append(dict(initial_long=h,initial_existing_chord=h0,terminal_existing_chord=h1,
                       initial_lower=str(Dlower),initial_upper=str(D),terminal_lower=str(end_lower)))
    return dict(D0_upper=str(D),D0_lower=str(Dlower),terminal_diameter_lower=str(end_lower),
            image_motion_lower=str((end_lower-D)/2),working_radius_upper=str(D/10),required_radius_lower=str(Dlower/10),
            display=[float(x) for x in (Dlower,D,(end_lower-D)/2)],layers=history)
