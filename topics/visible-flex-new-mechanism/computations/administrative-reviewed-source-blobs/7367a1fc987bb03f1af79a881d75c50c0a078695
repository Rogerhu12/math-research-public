"""Directed L2 eigenvalue counts for the selected new binary octic and its nearby parameter rectangles."""
from fractions import Fraction as Q
from math import comb
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box,DEN,ONE,ZERO
from r935_whole_regular_meridian_wronskians_from_both_analytic_endpoints import plus,scaled,times,engine
from r935_signed_meridian_energy_gaps_by_two_oriented_sturm_counts import lower_abs,sign,hull


def shift(p,z):
    return [sum((p[i]*(comb(i,j)*z**(i-j)) for i in range(j,len(p))),ZERO) for j in range(len(p))]


def bern(p,width):
    n=len(p)-1
    return [sum((p[j]*Q(comb(i,j),comb(n,j))*width**j for j in range(i+1)),ZERO) for i in range(n+1)]


def diff(p):
    return [j*c for j,c in enumerate(p) if j] or [ZERO]


def coefficients(a,b,d,k,value):
    U=[b,ZERO,1-b+a-d,ZERO,-a+3*d,ZERO,-2*d]
    low=min(x.a for x in [b,b+(1-b+a-d)/3,b+2*(1-b)/3+(a+d)/3,ONE])
    if low<=0:raise ValueError('the octic regular factor has no positive Bernstein lower bound')
    C=Q(low,DEN)
    M1=max(Q(v.mag(),DEN) for v in bern(diff(U),1))
    M2=max(Q(v.b,DEN) for v in bern(diff(diff(U)),1))
    # h <= |R'/R|^2 + sup R''/R. Use max(0,M2) when replacing U by its lower bound.
    upper=M1**2/(4*C**2)+max(Q(0),M2)/(2*C)
    P=times([ONE,ZERO,-ONE],U)
    A=scaled(times(P,P),4)
    dp=diff(P)
    H=plus(scaled(plus(scaled(times(P,diff(dp)),2),scaled(times(dp,dp),-1)),k*k-1),scaled(A,value))
    return A,H,max(Q(0),(k*k-1)*upper+value)


def advance(A,H,k,step,state,options):
    den,ratio,orientation=state
    M=None
    for factor in (3,2,Q(3,2),Q(5,4)):
        try:
            f,df=engine((A,[ZERO],H),[ONE,ZERO],False,step,step*factor,options['terms'])
            g,dg=engine((A,[ZERO],H),[ZERO,ONE],False,step,step*factor,options['terms'])
            M=((f,k*g),(df/k,dg));break
        except ValueError:continue
    if M is None:raise ValueError('ordinary directed Taylor radius not resolved')
    ends=[]
    for t in (ratio.a,ratio.b):
        ends.append([row[den]+row[1-den]*Box(t) for row in M])
    ranges=[hull(ends[0][j],ends[1][j]) for j in (0,1)]
    i=max((0,1),key=lambda j:lower_abs(ranges[j]))
    if not sign(ranges[i]):raise ValueError('uncertain oriented projective component')
    return i,hull(ends[0][1-i]/ends[0][i],ends[1][1-i]/ends[1][i]),orientation*sign(ranges[i])


def count(a,b,d,k,value,options):
    A,H,cap=coefficients(a,b,d,k,value)
    z=Q(0);state=(0,ZERO,1);prev=Q(0);last=1;zeros=0
    brackets=[];refines=0;nodes=0
    end=Q(options['end']);base=Q(1,options['steps'])
    while z<end:
        size=min(base,end-z)
        Az,Hz=shift(A,z),shift(H,z)
        while True:
            try:
                if cap*(z+size-prev)**2>=9:raise ValueError('zero separation not resolved')
                new=advance(Az,Hz,k,size,state,options);break
            except ValueError as ex:
                if size<=Q(1,options['min_denominator']):
                    return dict(proved=False,reason=str(ex),at=str(z),nodes=nodes,zeros_seen=zeros,refinements=refines)
                size/=2;refines+=1
        state=new;z+=size;nodes+=1
        i,r,ori=state;sg=ori if i==0 else ori*sign(r)
        if sg:
            if sg!=last:zeros+=1;brackets.append([str(prev),str(z)])
            prev,last=z,sg
        if sg and r.a>0:
            tail_max=max(v.b for v in bern(shift(H,z),1-z))
            if tail_max<0:
                return dict(proved=True,energy=str(value),nodes=nodes,zeros=zeros,zero_brackets=brackets,endpoint=str(z),
                            remaining_potential_numerator_upper=str(Q(tail_max,DEN)),ratio=r.serialized(),refinements=refines)
    return dict(proved=False,reason='no uniform final growth before the selected endpoint',nodes=nodes,zeros_seen=zeros)


def certify(row,model,options):
    one=lambda v:Q.from_float(float(v))
    a=Box.exact(one(model['a']));b0=one(model['b']);d0=one(model['secondary_bias'])
    lam=one(row['secondary_eigenvalue']);j=row['index'];k=row['k']
    left,right=sorted([lam*Q(1,4),lam*Q(7,4)])
    records=[]
    boxes=[(b0,b0,d0,d0)]
    bracket=row.get('same_side_sampled_fifth_bracket')
    if bracket and 'bracket_primary_bs' in row:
        lo,hi=sorted(map(one,row['bracket_primary_bs']))
        margin=max(hi-lo,Q(1,10**13))/4
        boxes.append((lo-margin,hi+margin,one(bracket[0]),one(bracket[1])))
    for bl,bh,dl,dh in boxes:
        b=Box.bounds(bl,bh);d=Box.bounds(dl,dh)
        lo=count(a,b,d,k,left,options);hi=count(a,b,d,k,right,options)
        ok=lo.get('proved') and hi.get('proved') and lo['zeros']<=j<hi['zeros']
        records.append(dict(b=[str(bl),str(bh)],d=[str(dl),str(dh)],lower_shot=lo,upper_shot=hi,
                            all_binary_parameter_spectra_between=[str(left),str(right)] if ok else None,
                            index=j,frequency=k,keeps_one_side=bool(ok and left*right>0)))
    return records
