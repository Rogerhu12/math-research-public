"""Signed whole-cell enclosures on the certified R759 two-valley material.

Low-mode Taylor, cone and amplitude records are immutable original R759/R771
objects. New high modes use the same real material and each has its own journal.
"""
from fractions import Fraction as F
from flint import arb
from r689_continuous_native_field_balls_20261128 import Jet,pack_ball,unball
from r734_true_dyadic_tail import I,hull
from r745_true_valley_enclosure import decode,pointbox,iv
from r759_projective_valley_taylor import (a,cover,knots,MID,CUT,slope,transfer,send_cone)
from r759_projective_two_valley_20261128 import digest,bytes_of,unit_name,state_pack,state_unpack
from r771_paid_projective_amplitudes_and_bulk import bounds,weight_range,ins,larger,hi,cap_record


def dec(x):
    lo=iv(F(str(x.lower().fmpq())));hi0=iv(F(str(x.upper().fmpq())))
    return I(lo.lo,hi0.hi)


def intersection(x,y):
    l=max(x.lower(),y.lower());r=min(x.upper(),y.upper())
    if l>r:raise ArithmeticError('Two genuine physical enclosures are disjoint.')
    return cover(l.fmpq(),r.fmpq())


def physical(st,amp):
    axis,scale,z,_=st
    return (amp,scale*amp*z) if axis==0 else (amp*z,scale*amp)


def signed_hull(l,r,x,y,vals,j):
    w=weight_range(l,r,vals);scale=(w.lower()*w.upper()).sqrt().mid()
    growth=(ins(l,r,w,scale,j).exp()-1).upper()
    def from_one(p):
        bound=larger(hi(p[0]),hi(p[1]/scale))*growth
        return p[0]+arb(0,bound.upper()),p[1]+arb(0,(scale*bound).upper())
    return tuple(intersection(v,z) for v,z in zip(from_one(x),from_one(y)))


def segment(l,r,x,y,vals,j,operator=None):
    field=signed_hull(l,r,x,y,vals,j)
    return dict(l=str(l),r=str(r),start=[pack_ball(t) for t in x],end=[pack_ball(t) for t in y],
                field=[pack_ball(t) for t in field],matrix=operator)


def low_side(s,j,vals,vr,ports,oldblocks,prior,amp771,directed745):
    origin='first_ramp_foot';ent=prior[unit_name('original_projective_cone',s,j,origin)]
    block=next(b for b in oldblocks['original_blocks'] if b['label'] in ent['original_unit'])
    if ent['begin']!=2:raise ValueError('Source must be the actual two paid launch pieces.')
    ks=knots(s);tag=','.join(map(str,vr));prefix=unit_name(origin,s,j,tag)
    c=CUT[s];w=weight_range(c,c,vals)
    fp=cover(*(F(q) for q in ports[str((s,j))]['f_0_1_2'][1]))
    p=(a(1),w*(a(c)*fp-j*j));records=[]
    for i in range(2):
        l,r=ks[i:i+2]
        for n in range(64):
            u=l+(r-l)*F(n,64);v=l+(r-l)*F(n+1,64)
            key=f"enc_{block['label']}_p{i}_z{n}"
            row=directed745[key]['data']
            y=tuple(bounds(q) for q in pointbox(*decode(row['states'][str(j)])))
            records.append(segment(u,v,p,y,vals,j));p=y
        p_original=cap_record(block,i,j)
        for z,t in zip(p,p_original):intersection(z,t)
        p=p_original
    st=state_unpack(ent['state'])
    amp=p[0] if st[0]==0 else p[1]/st[1]
    def walk(l,r,st,amp,n):
        fixed=s*(l-MID[0 if s==-1 else 2])>=0 and s*(r-MID[0 if s==-1 else 2])>=0
        tag1='fixed' if fixed else tag
        mk=unit_name('Taylor',s,j,l,r,tag1)
        ck=unit_name('cone',s,j,l,r,origin,tag1,digest(bytes_of(state_pack(st)))[:24])
        if mk not in prior:raise KeyError('Unpaid R759 Taylor node '+mk)
        if prior[mk] is None or prior.get(ck) is None:
            if n>=48:raise ArithmeticError('No completed original low-mode subdivision.')
            m=(l+r)/2;st,amp=walk(l,m,st,amp,n+1);return walk(m,r,st,amp,n+1)
        nxt=state_unpack(prior[ck])
        ak='physical_amplitude|'+ck+'|'+digest(bytes_of(pack_ball(amp)))[:24]
        amp_out=unball(amp771[ak][0])
        records.append(segment(l,r,physical(st,amp),physical(nxt,amp_out),vals,j))
        return nxt,amp_out
    for l,r in zip(ks[2:],ks[3:]):
        st,amp=walk(l,r,st,amp,0);st=state_unpack(prior[unit_name('whole-piece',prefix,l,r)])
    return records


def high_side(s,j,vals,vr,port,opt,once):
    c=CUT[s];cutw=weight_range(c,c,vals);fp=bounds(I(*port))
    initial_v=cutw*(a(c)*fp-j*j)
    if abs(initial_v).upper()>cutw.upper() and not initial_v.contains(0):
        st=(1,cutw,cutw/initial_v,a(0));amp=initial_v/cutw
    else:
        st=(0,cutw,initial_v/cutw,a(0));amp=a(1)
    ks=knots(s);tag=','.join(map(str,vr));pieces=[]
    def walk(l,r,st,amp,n):
        fixed=s*(l-MID[0 if s==-1 else 2])>=0 and s*(r-MID[0 if s==-1 else 2])>=0
        par=a(0) if fixed else cover(*vr)
        mk=unit_name('r780_high_Taylor',s,j,l,r,'fixed' if fixed else tag)
        def make():
            z=transfer(l,r,j,par,opt['order'],opt['absolute_local_remainder'])
            if z is None:return None
            sc,M,N,err,det=z
            return [pack_ball(sc),[pack_ball(x) for x in M],[pack_ball(x) for x in N],
                    pack_ball(err),pack_ball(det)]
        data=once(mk,make)
        fk=unit_name('r780_high_cone',mk,digest(bytes_of(state_pack(st)))[:24])
        def send():
            sc=unball(data[0]);M=tuple(map(unball,data[1]));N=tuple(map(unball,data[2]))
            try:nxt=send_cone(st,(sc,M,N,unball(data[3]),unball(data[4])))
            except ArithmeticError:return None
            return state_pack(nxt)
        up=once(fk,send) if data else None
        if up is None:
            if n>=opt['maximum_subdivisions']:raise ArithmeticError('High physical kernel unresolved: '+mk)
            mid=(l+r)/2;st,amp=walk(l,mid,st,amp,n+1);return walk(mid,r,st,amp,n+1)
        nxt=state_unpack(up);scale=unball(data[0]);M=list(map(unball,data[1]))
        axis,oldscale,z,_=st
        z=z*(oldscale/scale if axis==0 else scale/oldscale)
        pref=amp*(1 if axis==0 else oldscale/scale)
        row=2*nxt[0];amp_out=pref*(M[row+axis]+M[row+1-axis]*z)
        y=physical(nxt,amp_out)
        pieces.append(segment(l,r,physical(st,amp),y,vals,j,operator=data))
        return nxt,amp_out
    for l,r in zip(ks,ks[1:]):st,amp=walk(l,r,st,amp,0)
    return pieces


def signed_wprime(l,r,vr):
    """On each original true analytic material piece use its interval jet in physical r."""
    pick=(l+r)/2
    Jet.order=1
    try:
        W,_=slope(Jet([cover(min(l,r),max(l,r)),a(1)]),pick,cover(*vr))
        return dec(W.c[1])
    except (ArithmeticError,ValueError,ZeroDivisionError):
        # R745 b<=.56; |b'|<=.56/.018 + |v'|. Only the outer smooth
        # x^4 extension contributes |v'|<.001; (1-.56^2)^(-3/2)<1.77.
        return I(-65,65)
    finally:Jet.order=0
