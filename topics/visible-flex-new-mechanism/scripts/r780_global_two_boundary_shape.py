"""Two-boundary physical variation on the complete certified R759 central segment."""
from bisect import bisect_right
from fractions import Fraction as F
from flint import arb
from r734_true_dyadic_tail import I,ZERO,ONE,hull,monotone_trans
from r745_true_valley_enclosure import iv
from r689_continuous_native_field_balls_20261128 import pack_ball,unball
from r759_projective_valley_taylor import MID,a
from r771_paid_projective_amplitudes_and_bulk import weight_range
from r772_paid_true_ray import inter
from r776_signed_second_order_cells import TARGETS,fourier_force
from r780_physical_cap_functionals import AMPLITUDES,local_densities
from r780_true_valley_modes import dec,signed_hull


def saved_pair(p):return tuple(unball(z) for z in p)


def det(x,y):return x[0]*y[1]-x[1]*y[0]


def determinants(fields):
    ans={}
    for j in TARGETS:
        p,q=[saved_pair(fields[s,j][-1]['end']) for s in (-1,1)]
        ans[str(j)]=pack_ball(det(p,q)/a(MID[1]))
    return ans


def foreign(rows,central,vals,j):
    """Carry the other genuine central ray backward using the already-paid exact matrices."""
    state=central;out=[]
    for rec in reversed(rows):
        l,r=F(rec['l']),F(rec['r']);raw=rec['matrix'];sc=unball(raw[0])
        M=list(map(unball,raw[1]));d=a(r/l)
        p,z=state[0],state[1]/sc
        prior=((M[3]*p-M[1]*z)/d,sc*(-M[2]*p+M[0]*z)/d)
        enc=signed_hull(l,r,prior,state,vals,j)
        out.append(dict(l=str(l),r=str(r),start=[pack_ball(u) for u in prior],
                        end=[pack_ball(u) for u in state],field=[pack_ball(u) for u in enc]))
        state=prior
    return list(reversed(out))


def beta0(r,w,pairs):
    f,fp=pairs[2];g,gp=pairs[3]
    v=w*(r*fp-4*f);u=w*(r*gp-9*g)
    return -(v*u/w**2-24*f*g)/(2*w*r**3)


def other_low_positions(r,w,pairs):
    f,fp=pairs[2];g,gp=pairs[3];v=w*(r*fp-4*f);u=w*(r*gp-9*g)
    K=w*(9*fp*g/(2*r)-4*f*gp/(3*r)-6*f*g/(r*r))
    J=(r*(1+19*w*w/6)*fp*gp-(9+21*w*w/2)*fp*g
       -(4+14*w*w/3)*f*gp+12*(1+w*w)*f*g/r)/2
    A=-(1+7*w*w/6)*fp*gp/2
    C=-(v*u/6+6*f*g)/(2*r)
    return K,A+K*w/2+J/r,C


def observe_cells(s,fields,back,vals,vr,ratios,subdivisions,once):
    from r780_true_valley_modes import signed_wprime
    allrows={('native',j):rows for (side,j),rows in fields.items() if side==s}
    allrows.update({('foreign',j):row for j,row in back.items()})
    ordered={k:sorted(v,key=lambda z:min(F(z['l']),F(z['r']))) for k,v in allrows.items()}
    starts={k:[min(F(z['l']),F(z['r'])) for z in v] for k,v in ordered.items()}
    joint=sorted({x for vs in starts.values() for x in vs}|{max(max(F(v[-1]['l']),F(v[-1]['r'])) for v in ordered.values())})
    out=[]
    for p,q in zip(joint,joint[1:]):
        current={k:v[bisect_right(starts[k],p)-1] for k,v in ordered.items()}
        if any(not min(F(z['l']),F(z['r']))<=p<q<=max(F(z['l']),F(z['r'])) for z in current.values()):
            raise ArithmeticError('The complete physical partitions do not have common support.')
        for i in range(subdivisions):
            l=p+(q-p)*i/subdivisions;h=p+(q-p)*(i+1)/subdivisions
            def sample():
                r=hull(iv(l),iv(h));w=dec(weight_range(l,h,vals));wp=signed_wprime(l,h,vr)
                m=monotone_trans(1+w*w,'sqrt')
                def phys(pair,j):
                    x,v=(dec(unball(z)) for z in pair)
                    return x,(j*j*x+v/w)/r
                pairs={j:phys(current['native',j]['field'],j) for j in (2,3,*TARGETS)}
                far={j:phys(current['foreign',j]['field'],j) for j in TARGETS}
                if s==1:
                    for j in (2,3):pairs[j]=tuple(x*ratios[j] for x in pairs[j])
                native,means=local_densities(r,w,wp,pairs)
                low={j:((m+1)*v[1]/(j*w),j*m*m*v[0]/(r*w)-w*v[1]/j) for j,v in pairs.items() if j<4}
                _,force=fourier_force(r,w,wp,low,AMPLITUDES)
                other={j:-r*w*w*far[j][1]*force[j][1]/(j*m*m) for j in TARGETS}
                K,base,C=other_low_positions(r,w,pairs)
                # The signed original projective coordinates v_j are already stored.
                # Do not lose the cancellation in beta by recovering v from a divided derivative.
                ns={j:[dec(unball(z))*(ratios[j] if s==1 else ONE)
                       for z in current['native',j]['field']] for j in (2,3)}
                direct_beta=-(ns[2][1]*ns[3][1]/w**2-24*ns[2][0]*ns[3][0])/(2*w*r**3)
                measured_beta=inter(direct_beta,beta0(r,w,pairs))
                return dict(l=str(l),r=str(h),rad=r.bounds(),w=w.bounds(),wp=wp.bounds(),
                        wr={str(t):{str(j):z.bounds() for j,z in row.items()} for t,row in ((s,native),(-s,other))},
                        low={str(j):[z.bounds() for z in pairs[j]] for j in (2,3)},
                        high={str(t):{str(j):[z.bounds() for z in src[j]] for j in TARGETS}
                              for t,src in ((s,pairs),(-s,far))},
                        Q={str(j):force[j][1].bounds() for j in (1,*TARGETS)},
                        beta=measured_beta.bounds(),mean_z=sum(means.values(),ZERO).bounds(),
                        horizontal_K=K.bounds(),horizontal_U_base=base.bounds(),horizontal_C=C.bounds())
            out.append(once(f'r780_core_observables_{s}_{l}_{h}',sample))
    return out


def original_cap_beta(final,s):
    """Actual five terminal enclosures share the R745 true CUT and original normalization."""
    collection=final['actual']['signed_refinements']
    rows=[I(*z['both_complete_caps'][str(s)]['whole_signed_physical_cut_beta']) for z in collection]
    v=rows[0]
    for item in rows[1:]:v=inter(v,item)
    return -s*v


def scale_caps(cap,final,ratios):
    # Native cap->cut orientation, global inner normalization.
    out={}
    for s in (-1,1):
        f=ratios if s==1 else {2:ONE,3:ONE}
        high={4:f[2]**2,5:f[2]*f[3],6:f[3]**2}
        out[s]=dict(beta=original_cap_beta(final,s)*f[2]*f[3],
             wr={j:I(*cap[s]['wr'][str(j)])*high[j] for j in TARGETS},
             mean_z=sum((I(*cap[s]['mean_z'][str(j)])*f[j]**2 for j in (2,3)),ZERO))
    return out


def primitive(cells,key,initial,s):
    """For every real subcell give both endpoints and the full unfinished integral."""
    total=initial;out={}
    for rec in cells if s==-1 else reversed(cells):
        l,r=F(rec['l']),F(rec['r']);dr=-s*iv(r-l)
        val=I(*(rec[key] if isinstance(key,str) else rec['wr'][str(key[0])][str(key[1])]))
        end=total+dr*val
        out[l,r]=tuple((total,end) if s==-1 else (end,total))+(total+hull(ZERO,dr)*val,)
        total=end
    return out,total


def global_primitives(cells,cap):
    wr={};middle={};beta={};axial={}
    for s in (-1,1):
        beta[s],v=primitive(cells[s],'beta',cap[s]['beta'],s);middle['beta',s]=v
        axial[s],v=primitive(cells[s],'mean_z',cap[s]['mean_z'],s);middle['z',s]=v
        for j in TARGETS:
            wr[s,s,j],v=primitive(cells[s],(s,j),cap[s]['wr'][j],s);middle['wr',s,j]=v
    for s in (-1,1):
        for j in TARGETS:
            # Starting at the common *middle*, integrate outwards on the opposite half.
            wr[-s,s,j],_=primitive(cells[s],(-s,j),middle['wr',-s,j],-s)
    return wr,beta,axial,middle


def physical_high(r,w,mode,fields,Lm,Lp,delta):
    left,right=fields
    f=(Lm*right[0]-Lp*left[0])/delta
    H=(Lm*right[1]-Lp*left[1])/delta
    m=monotone_trans(1+w*w,'sqrt')
    return (m+1)*H/(mode*w),mode*m*m*f/(r*w)-w*H/mode


def polar_modes(rec,Wr,nonres,beta_value):
    r,w,wp=(I(*rec[k]) for k in ('rad','w','wp'))
    m=monotone_trans(1+w*w,'sqrt');mu=w*w/(m*(m+1))
    first={}
    for j in (2,3):
        f,fp=[I(*v) for v in rec['low'][str(j)]]
        first[j]=((m+1)*fp/(j*w),j*m*m*f/(r*w)-w*fp/j)
    (b,d),(c,e)=first[2],first[3]
    a2,a3=d/m+mu*b,e/m+mu*c
    t2,t3=2*(d/m-mu*b),3*(e/m-mu*c)
    z=r*(t2*a3-t3*a2+a2*a3)/2
    cross=((2*b*a3-3*c*a2)/(m+1)-(2*a2*e-3*a3*d))/2
    X=beta_value-I(*rec['horizontal_K'])/2+w*z/r-w*cross/m
    second={1:((m+1)*X/w-z/(r*mu/m),X/w)}
    for j in TARGETS:
        field=[[I(*z) for z in rec['high'][str(t)][str(j)]] for t in (-1,1)]
        second[j]=physical_high(r,w,j,field,Wr[-1,j],Wr[1,j],nonres[j])
    return first,second
