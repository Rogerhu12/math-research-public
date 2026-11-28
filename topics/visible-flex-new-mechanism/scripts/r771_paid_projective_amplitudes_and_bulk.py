"""Use the original R759 projective cones AND matrices; transport only the missing absolute normalizations."""
from fractions import Fraction as F
from flint import arb
from r689_continuous_native_field_balls_20261128 import pack_ball,unball
from r759_projective_valley_taylor import a,cover,knots,MID,CUT
from r759_projective_two_valley_20261128 import state_pack,state_unpack,bytes_of,digest,unit_name
from r745_true_valley_enclosure import weight,iv,decode,pointbox


def hi(x):
    return abs(x).upper()


def larger(x,y):
    return (x if x>=y else y).upper()


def bounds(x):
    return cover(F(str(x.lo)),F(str(x.hi)))


def ins(left,right,ws,sc,j):
    r=min(left,right);k=j*j
    first=k+sc/ws.lower()
    second=k*(k-1)*ws.upper()/sc+abs(1-k)
    return (larger(first.upper(),second.upper())*a(abs(right-left))/a(r)).upper()


def weight_range(left,right,vals):
    x=weight(left,vals);y=weight(right,vals)
    return cover(min(F(str(x.lo)),F(str(y.lo))),max(F(str(x.hi)),F(str(y.hi))))


def cap_record(block,i,j):
    item=next(r['cached_value']['data'] for r in block['piece_endpoints'] if r['piece']==i)
    p=pointbox(*decode(item['states'][str(j)]))
    return tuple(bounds(z) for z in p)


def cone_side(s,j,vals,vr,ports,oldblocks,original,book):
    origin='first_ramp_foot';entry=original[unit_name('original_projective_cone',s,j,origin)]
    before=next(x for x in oldblocks['original_blocks'] if x['label'] in entry['original_unit'])
    if entry['begin']!=2:raise ValueError('The R759 first_ramp_foot launch must be the original second piece.')
    ks=knots(s);out=[];cut=CUT[s]
    w=weight_range(cut,cut,vals)
    fp=cover(*(F(x) for x in ports[str((s,j))]['f_0_1_2'][1]))
    phys=(a(1),w*(a(cut)*fp-j*j))
    for i in range(2):
        l,r=ks[i:i+2]
        v=weight_range(l,r,vals)
        sc=(v.lower()*v.upper()).sqrt().mid()
        amp=larger(hi(phys[0]),hi(phys[1]/sc))
        # Only the two original R745 endpoint enclosures exist here. The functional
        # envelope between them is new. No transfer is reassembled.
        growth=ins(l,r,v,sc,j).exp().upper()
        out.append((min(l,r),max(l,r),amp*growth,sc*amp*growth))
        phys=cap_record(before,i,j)
    state=state_unpack(entry['state'])
    amp=phys[0] if state[0]==0 else phys[1]/state[1]
    tag=','.join(map(str,vr));prefix=unit_name(origin,s,j,tag)
    def walk(l,r,st,am,depth):
        fixed=s*(l-MID[0 if s==-1 else 2])>=0 and s*(r-MID[0 if s==-1 else 2])>=0
        tag1='fixed' if fixed else tag
        matrix_key=unit_name('Taylor',s,j,l,r,tag1)
        M=original[matrix_key]
        step_key=unit_name('cone',s,j,l,r,origin,tag1,digest(bytes_of(state_pack(st)))[:24])
        new=original.get(step_key)
        if M is None or new is None:
            if depth>=48:raise ArithmeticError('The paid branch has no successful immutable R759 subdivision.')
            c=(l+r)/2
            z,k=walk(l,c,st,am,depth+1)
            return walk(c,r,z,k,depth+1)
        outstate=state_unpack(new)
        def amplitude_only():
            axis,oldscale,oldz,_=st;scale=unball(M[0]);rows=[unball(x) for x in M[1]]
            z=oldz*(oldscale/scale if axis==0 else scale/oldscale)
            A=am*(1 if axis==0 else oldscale/scale)
            p=2*outstate[0]
            result=A*(rows[p+axis]+rows[p+1-axis]*z)
            # Every already accepted Taylor matrix proved full 4x4 row norm <.65.
            upper=(hi(A)*larger(a(1),hi(z))*a('.65').exp()).upper()
            return [pack_ball(result),pack_ball(upper),pack_ball((scale*upper).upper())]
        val=book.once('physical_amplitude|'+step_key+'|'+digest(bytes_of(pack_ball(am)))[:24],amplitude_only)
        out.append((min(l,r),max(l,r),unball(val[1]).upper(),unball(val[2]).upper()))
        return outstate,unball(val[0])
    for l,r in zip(ks[2:],ks[3:]):
        state,amp=walk(l,r,state,amp,0)
        whole=state_unpack(original[unit_name('whole-piece',prefix,l,r)])
        if whole[0]!=state[0] or not (whole[2]-state[2]).contains(0):
            raise ArithmeticError('Mismatch with original R759 whole-piece projective chart.')
        # Original parent side() reloads each whole-piece receipt before the next one.
        state=whole
    axis,sc,z,_=state
    return sorted(out),sc*(amp if axis==1 else amp*z)


def beta_bulk(s,envelopes,vals):
    # Join the two REAL (generally different) mode partitions. Each coefficient
    # interval is monotone on its own R745 material piece, including the valley box.
    x,y=(envelopes[s,j] for j in (2,3));i=j=0;total=a(0);parts=0
    while i<len(x) and j<len(y):
        l=max(x[i][0],y[j][0]);r=min(x[i][1],y[j][1])
        if l>=r:raise ArithmeticError('Different or discontinuous radial domains for the two kernels.')
        w=weight_range(l,r,vals).lower()
        A=(x[i][3]*y[j][3]/w**2+24*x[i][2]*y[j][2])/(2*w*a(l)**3)
        total+=a(r-l)*A;parts+=1
        if x[i][1]==r:i+=1
        if y[j][1]==r:j+=1
    if i!=len(x) or j!=len(y):raise ArithmeticError('One authenticated kernel stops before the matching section.')
    return total.upper(),parts
