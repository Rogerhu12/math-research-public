"""Signed physical Wronskian and axial mean on the complete two genuine R745 caps."""
from bisect import bisect_right
from fractions import Fraction

from r734_true_dyadic_tail import I, B, ONE, ZERO, L0, hull, sym, monotone_trans
from r738_negative_tail_and_macro_source import FIRST, checked_line
from r772_paid_true_ray import (StableRay, RATIOS, BASE_LENGTH, into_interval, values,
                                 matvec, reverse, inter)
from r776_signed_second_order_cells import (TARGETS, amplitude_identity, native_fields,
                                             material, signed_field, true_leaves, fourier_force)
from r776_true_cut_from_infinity import HigherStable, eigendata, uniform_forcing

AMPLITUDES={2:(ONE,ZERO),3:(ONE,ZERO)}


def physical(s,length,r,w,j,state):
    rho=into_interval(RATIOS[s]);R=rho*B;k=j*j
    F,Z=state
    f=(r/R)**k*F
    fp=k*f/r+s*(R/r)**k*length**4*Z/(32*rho*w)
    return f,fp


class Extended:
    def extend(self,desc):
        self.first=FIRST[self.side]
        for n in range(-1,self.first-1,-1):
            line=desc['negative_cells'][str(n)]
            if line['cell']!=n:raise ValueError('Wrong negative cell index.')
            self.lines[n]=line
            vals=values(line['line'])
            self.data[n]=vals
            pivot=next(i for i in (0,1) if vals[i].lo==vals[i].hi==1)
            M=values(self.paid(self.key(n)+'_depth'+str(line['depth'])+'_complete'))
            incoming=self.normalized_state(n+1)
            self.gauge[n]=matvec(reverse(M),incoming)[pivot]/16


class Low(Extended,StableRay):pass
class High(Extended,HigherStable):pass


def five_rays(source,donor,s,depth):
    """donor.records exposes all original data, donor.once charges only an absent primitive."""
    def read(key):return donor.records[key]['data']
    out={}
    for j in (2,3,*TARGETS):
        ray=Low(source,read,donor.once,s,j) if j<4 else High(read,s,j)
        original=source if j<4 else dict(completed_modes={('inner' if s==-1 else 'outer')+str(j):
                     dict(kind='certified_tail_port',paid_outer_lines=[dict(cell=0,line=ray.lines[0]['line'])])})
        row=checked_line(original,s,j,donor,depth)
        if not row['available']:raise ArithmeticError(f'Unresolved genuine cap line s={s}, j={j}.')
        ray.extend(row);out[j]=ray
    return out


def endpoint(rays,n):
    s=rays[2].side;L=L0/I(2)**n;rho=into_interval(RATIOS[s]);r=rho*(B-s*L);w=L**4/2
    return {j:physical(s,L,r,w,j,ray.normalized_state(n)) for j,ray in rays.items()}


def local_densities(r,w,wp,pairs):
    """Three signed physical determinants and both physical squared low-mode means, per dr."""
    m=monotone_trans(1+w*w,'sqrt')
    native={j:((m+1)*pairs[j][1]/(j*w),j*m*m*pairs[j][0]/(r*w)-w*pairs[j][1]/j)
            for j in (2,3)}
    _,q=fourier_force(r,w,wp,native,AMPLITUDES)
    high={j:-r*w*w*pairs[j][1]*q[j][1]/(j*m*m) for j in TARGETS}
    mean={}
    for j in (2,3):
        f,fp=pairs[j];u=f/r
        mean[j]=-((1+3*w*w)*fp**2-2*m*m*j*j*fp*u+m*m*j*j*u**2)/(4*w)
    return high,mean


def signed_cap_cell(rays,n,panels,once):
    s=rays[2].side;rho=into_interval(RATIOS[s]);l=BASE_LENGTH*Fraction(2)**(-n);L=into_interval(l)
    if panels<1:raise ValueError('Positive scientific refinement required.')
    leaves={j:true_leaves(ray.paid,s,j,n,ray.lines[n]['depth']) for j,ray in rays.items()}
    anchors={j:signed_field(ray,n,leaves[j]) for j,ray in rays.items()}
    edges={j:[q.left for q in a] for j,a in leaves.items()}
    mesh=sorted({Fraction(1),*(z for e in edges.values() for z in e)})
    sums={j:ZERO for j in rays}
    for start,end in zip(mesh,mesh[1:]):
        states={j:anchors[j][bisect_right(edges[j],start)-1] for j in rays}
        for i in range(panels):
            a=start+(end-start)*i/panels;b=start+(end-start)*(i+1)/panels
            def evaluate():
                r,w,wp=material(s,l,hull(into_interval(a),into_interval(b)))
                fs={j:physical(s,L,r,w,j,v) for j,v in states.items()}
                high,mean=local_densities(r,w,wp,fs)
                dr=-s*rho*L*into_interval(b-a)
                return {str(j):(dr*z).bounds() for j,z in {**high,**mean}.items()}
            ident=f'r780_cell_{s}_{n}_{a.numerator}_{a.denominator}_{b.numerator}_{b.denominator}'
            row=once(ident,evaluate)
            for j in sums:sums[j]+=I(*row[str(j)])
    return {str(j):z.bounds() for j,z in sums.items()}


def absolute_cap_cell(rays,n,once):
    s=rays[2].side;rho=into_interval(RATIOS[s]);L=L0/I(2)**n
    def cooked():
        u=uniform_forcing(rays,AMPLITUDES,n)
        return {k:({str(i):v.bounds() for i,v in z.items()} if isinstance(z,dict) else z.bounds())
                for k,z in u.items()}
    raw=once(f'r776_abs_v1_{amplitude_identity(AMPLITUDES)}_s{s}_n{n}',cooked)
    sizes={int(j):I(*v) for j,v in raw['coordinates'].items()};q=I(*raw['q'])
    R=rho*B;lo=rho*(B-L0);hi=rho*(B+L0)
    wmin=L**5/1024;wmax=8*L**3;ds=rho*L/2
    result={}
    for j in rays:
        k=j*j;f=sizes[j]*(hi/R)**k
        fp=k*f/lo+sizes[j]*(R/lo)**k*32/(rho*L)
        if j in TARGETS:
            result[j]=ds*hi*wmax*wmax*fp*q/j
        else:
            u=f/lo;m2=1+wmax*wmax
            result[j]=ds*((1+3*wmax*wmax)*fp**2+2*m2*k*fp*u+m2*k*u**2)/(4*wmin)
    return result


def cap_functionals(rays,panels,nsigned,once):
    s=rays[2].side;first=FIRST[s];end=max(r.nstar for r in rays.values())
    if not 0<=nsigned<=min(r.nstar for r in rays.values()):raise ValueError('Signed depth exceeds full archives.')
    gamma=ONE/1800
    while any(eigendata(ray,end)[2].hi>gamma.lo for ray in rays.values()):end+=1
    initial=absolute_cap_cell(rays,end,once)
    sums={j:sym((value/((1-2**7*gamma**3)**2 if j in TARGETS else 1-2**6*gamma**2)).hi)
          for j,value in initial.items()}
    for n in range(nsigned,end):
        bound=absolute_cap_cell(rays,n,once)
        for j in sums:sums[j]+=sym(bound[j].hi)
    cuts=[]
    for n in range(nsigned-1,first-1,-1):
        row=once(f'r780_paid_wr_mean_{s}_{n}_{panels}',lambda n=n:signed_cap_cell(rays,n,panels,once))
        for j in sums:sums[j]+=I(*row[str(j)])
        cuts.append(dict(cell=n,from_cap_raw_zero_cell_normalization={str(j):z.bounds() for j,z in sums.items()}))
    fields=endpoint(rays,first)
    fs={j:pair[0] for j,pair in fields.items()}
    if any(v.distance_from_zero()==0 for v in fs.values()):raise ArithmeticError('A true cut normalization meets zero.')
    normal={4:fs[2]**2,5:fs[2]*fs[3],6:fs[3]**2}
    wr={str(j):(sums[j]/(fs[j]*normal[j])).bounds() for j in TARGETS}
    mean={str(j):(sums[j]/fs[j]**2).bounds() for j in (2,3)}
    return dict(side=s,signed_from_cell=first,signed_through_exclusive=nsigned,
                first_whole_geometric_layer=end,capacity_cuts=cuts,wr=wr,mean_z=mean,
                cut_fprime={str(j):(v[1]/fs[j]).bounds() for j,v in fields.items()},
                original_cut_f={str(j):v.bounds() for j,v in fs.items()},every_infinite_cell_covered=True)
