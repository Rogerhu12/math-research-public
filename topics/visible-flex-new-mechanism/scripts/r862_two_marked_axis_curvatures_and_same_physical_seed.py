"""R862 two marked axis profiles on the original material, with an exact finite spatial primitive."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, isqrt
from bisect import bisect_right

import numpy as np

from r860_all_angle_plane_meridians import B, DELTA, HALF_KNOTS, RAY_DEFINITION, slope
from r860_shared_exact_hard_seam import RIM
from r860_whole_positive_outer_collar import CUT, SIM, ZTOP, pack
from r862_true_frozen_length_chord_seed import ChordSeed, binary


def split_bernstein(c):
    tri = [tuple(c)]
    while len(tri[-1]) > 1:
        row = tri[-1]
        tri.append(tuple((a+b)/2 for a,b in zip(row,row[1:])))
    return tuple(row[0] for row in tri), tuple(row[-1] for row in tri[::-1])


def value(c,x):
    row = tuple(c)
    while len(row)>1:
        row = tuple(a + x*(b-a) for a,b in zip(row,row[1:]))
    return row[0]


def slope_derivative(c,step):
    return tuple((len(c)-1)*(v-u)/step for u,v in zip(c,c[1:]))


def upper_sqrt(q):
    gain = 1<<92
    n = isqrt((q.numerator*gain*gain)//q.denominator)
    return Q(n+(n*n*q.denominator < q.numerator*gain*gain),gain)


def physical_bounds(c,step,depth,tau):
    """An outward length upper and exact curvature-squared upper, including both cell edges."""
    a,b=min(c),max(c)
    lower=max(Q(0),a,-b)
    k2=max(map(abs,slope_derivative(c,step)))**2/(1+lower**2)**3
    length=step*upper_sqrt(1+max(abs(a),abs(b))**2)
    if not depth or k2*tau**2 < 1:
        return length,k2
    left,right=split_bernstein(c)
    la,ka=physical_bounds(left,step/2,depth-1,tau)
    lb,kb=physical_bounds(right,step/2,depth-1,tau)
    return la+lb,max(ka,kb)


def atom_key(original_cut,sign):
    return ['R862-binary-cut-axis-true-source-v1',[float(z).hex() for z in original_cut],sign]


def axis_data(chord,sign):
    T=Q(3,4)
    r0=T-T**3/3
    r1=RIM-SIM*CUT
    z0=sign*T*T
    z1=ZTOP-SIM*chord.mass
    g0=sign*2*T/(1-T*T)
    gg0=sign*2*(1+T*T)/(1-T*T)**3
    g1=chord.v
    gg1=-chord.v1/SIM
    return r0,r1,z0,z1,g0,g1,gg0,gg1


def profile_parameters(physical):
    r0,r1,z0,z1,g0,g1,gg0,gg1=physical
    a,b=float(g0),float(g1)
    pi0=a/np.hypot(1.,a);pi1=b/np.hypot(1.,b)
    return dict(d=float(r1-r0),p0=pi0,p1=pi1,k0=float(gg0)/np.hypot(1.,a)**3,
                k1=float(gg1)/np.hypot(1.,b)**3,wi=B*(1+np.hypot(pi0,DELTA)),wo=B*(1+1.e-9))


def inherited_root(mother,sign,parent):
    """Keep the actual paid R860 ray's slope as an initial shape coefficient only."""
    identity='6455c7af60d74b807be6ce1abc6daa95d779a2e7130547a098facac5fe018dd5'
    if parent['identity']!=identity or parent['run_id']!=46245214150:
        raise ValueError('Different completed R860 physical field.')
    saved=parent['record']
    if [float(v).hex() for v in saved['mother_fields']]!=[float(v).hex() for v in mother]:
        raise ValueError('Original R860 ray uses a different paid mother cut.')
    count=parent['angular_count'];index=parent['ray_index']
    sha=parent['member_sha256'];member=parent['member']
    if not (isinstance(count,int) and count>=9 and count%2 and isinstance(index,int) and 0<=index<count
            and isinstance(sha,str) and len(sha)==64 and all(c in '0123456789abcdef' for c in sha)
            and isinstance(member,str) and member and isinstance(parent['original_key'],list)):
        raise ValueError('Incomplete original R860 native ray provenance.')
    key=parent['original_key']
    if not (len(key) in (6,7) and key[0]==RAY_DEFINITION and key[1]==identity and key[3]==count
            and [float(v).hex() for v in key[5]]==[float(v).hex() for v in mother]
            and (len(key)==6 or key[6]==index)):
        raise ValueError('Original R860 paid ray/tensor key mismatches its stated angular label or mother.')
    target=0 if sign==1 else (count+2)//4
    phi=float(saved['sigma']);actual=float(np.arange(count)[index]*(2*np.pi/count))
    if index!=target or phi.hex()!=actual.hex() or not (-1<float(saved['root'])<1):
        raise ValueError('Not the actual high ray or the nearest retained low ray.')
    return dict(lam=float(saved['root']),original_phi_hex=phi.hex(),original_index=index,
                original_count=count,original_member=member,original_member_sha256=sha,
                original_key=parent['original_key'],original_identity=identity,
                received_true_high_or_neighbor_label=True,original_root_reexecuted=False)


def correction_controls(y,h):
    """Exact degree-four restriction of 30 s²(1-s)² on [y,y+h]."""
    coeff=(0,0,30,-60,30)
    power=[sum((Q(coeff[i])*comb(i,j)*y**(i-j)*h**j for i in range(j,5)),Q(0))
           for j in range(5)]
    return tuple(sum((Q(comb(k,j),comb(4,j))*power[j] for j in range(k+1)),Q(0)) for k in range(5))


def axis_table(physical,root,subdivisions,certificate_depth):
    if not (4<=subdivisions<=1024 and 0<=certificate_depth<=12):
        raise ValueError('Unsupported true axis refinement.')
    r0,r1,z0,z1,g0,g1,gg0,gg1=physical
    D=r1-r0
    e=profile_parameters(physical)
    cuts=np.unique(np.r_[0.,1.,HALF_KNOTS*e['wi']/e['d'],1-HALF_KNOTS*e['wo']/e['d']])
    edges=sorted({binary(x) for a,b in zip(cuts,cuts[1:]) for x in np.linspace(a,b,subdivisions+1)})
    if edges[0]!=0 or edges[-1]!=1:
        raise ValueError('Wrong normalized true axis labels.')
    nodes=np.array([float(t) for t in edges])
    dz,ddz,_,_=slope(e,root['lam'],nodes)
    slopes=[binary(x) for x in dz];dd=[binary(x) for x in ddz]
    slopes[0],slopes[-1]=g0,g1;dd[0],dd[-1]=gg0,gg1
    old=[];old_mass=Q(0)
    for i,(a,b) in enumerate(zip(edges,edges[1:])):
        h=D*(b-a)
        cubic=(slopes[i],slopes[i]+h*dd[i]/3,slopes[i+1]-h*dd[i+1]/3,slopes[i+1])
        old.append((cubic[0],*((k*cubic[k-1]+(4-k)*cubic[k])/4 for k in range(1,4)),cubic[3]))
        old_mass+=h*sum(cubic)/4
    scale=(z1-z0-old_mass)/D
    rows=[];prefix=[z0];length=Q(0);peak=Q(0)
    tau=binary(.068)
    z_lower,z_upper=z0,z0
    for i,(a,b) in enumerate(zip(edges,edges[1:])):
        step=D*(b-a);gain=correction_controls(a,b-a)
        c=tuple(x+scale*y for x,y in zip(old[i],gain,strict=True))
        rows.append([pack(x) for x in c])
        height_controls=[prefix[-1]]
        for v in c:
            height_controls.append(height_controls[-1]+step*v/5)
        prefix.append(height_controls[-1])
        z_lower=min(z_lower,min(height_controls));z_upper=max(z_upper,max(height_controls))
        n,k=physical_bounds(c,step,certificate_depth,tau)
        length+=n;peak=max(peak,k)
    if prefix[-1]!=z1:
        raise ArithmeticError('The exact finite axis did not close in height.')
    return dict(edges=[pack(x) for x in edges],slopes=rows,prefix=[pack(x) for x in prefix],
                hard_z=[pack(z0),pack(z1)],common_gap=pack(D),initial_rho=pack(r0),
                raw_axis_height_error=pack(old_mass-(z1-z0)),exact_height_correction_scale=pack(scale),
                height_lower=pack(z_lower),height_upper=pack(z_upper),
                arc_length_upper=pack(length),normal_curvature_squared_upper=pack(peak),
                both_signs_axis_curvature_enclosed_below_inverse_tau=peak*tau*tau<1,
                physical_widths=[e['wi'],e['wo']],resolution=subdivisions,original_axis_seed=root)


class AxisFunction:
    def __init__(self,data):
        from r860_whole_positive_outer_collar import frac
        self.edges=[frac(z) for z in data['edges']]
        self.slope=[tuple(frac(z) for z in c) for c in data['slopes']]
        self.prefix=[frac(z) for z in data['prefix']]
        self.r0=frac(data['initial_rho']);self.D=frac(data['common_gap'])
        self.receipt=data

    @lru_cache(maxsize=8192)
    def radial(self,r):
        y=(r-self.r0)/self.D
        if not 0<=y<=1:
            raise ValueError('Outside the original marked axis.')
        i=min(bisect_right(self.edges,y)-1,len(self.edges)-2)
        left,right=self.edges[i:i+2]
        h=self.D*(right-left);x=(y-left)/(right-left)
        c=self.slope[i];d=slope_derivative(c,h)
        anti=[self.prefix[i]]
        for v in c:anti.append(anti[-1]+h*v/5)
        return (value(anti,x),value(c,x),value(d,x),value(slope_derivative(d,h),x))


class AxisBalancedSeed(ChordSeed):
    """The same horizontal annulus, with both marked height profiles over their true physical radius."""
    def __init__(self, mother, collar, book, *, prior_axis_rows, width=Q(1,3), subdivisions=64, certificate_depth=6):
        super().__init__(mother,collar,width=width)
        self.ax=[]
        for sign in (1,-1):
            p=axis_data(self,sign);k=atom_key(mother,sign)
            root=inherited_root(mother,sign,prior_axis_rows[sign])
            original=[root['original_identity'],root['original_member_sha256'],root['original_index'],root['lam'].hex()]
            table=book.unit('r862_complete_signed_axis_same_primitive_and_full_cells',
                            k+[original,subdivisions,certificate_depth],lambda:axis_table(p,root,subdivisions,certificate_depth))
            self.ax.append(AxisFunction(table))

    @lru_cache(maxsize=8192)
    def radial(self,t):
        original=super().radial(t)
        r,r1,r2,r3=(z[0]+z[1] for z in original)
        vectors=[]
        for axis in self.ax:
            z,a,b,c=axis.radial(r)
            vectors.append((z,a*r1,b*r1*r1+a*r2,c*r1**3+3*b*r1*r2+a*r3))
        high,low=vectors
        return tuple((old[0],old[1],(a-b)/2,(a+b)/2) for old,a,b in zip(original,high,low,strict=True))

    def source_receipt(self):
        from r860_whole_positive_outer_collar import frac
        # Verify the real two hard 0/1/2 jets also on this new subclass.
        result=super().source_receipt()
        h=self.width
        excess=h*abs(self.A[0][1])+2*h*h*abs(self.B[0][1])/7
        length=max(frac(z.receipt['arc_length_upper']) for z in self.ax)+excess
        zlo=min(frac(z.receipt['height_lower']) for z in self.ax)
        zhi=max(frac(z.receipt['height_upper']) for z in self.ax)
        # R860's stationary plane is at the actual native binary BOTTOM, not an ideal decimal.
        from r860_all_angle_plane_meridians import BOTTOM
        gap=zlo-binary(BOTTOM)
        result.update(height_lower=pack(zlo),height_upper=pack(zhi),flat_bottom_vertical_gap_lower=pack(gap),
                      full_central_surface_to_flat_bottom_both_ball_signs=gap>2*binary(.068),
                      length_upper=pack(length),horizontal_excess_upper=pack(excess),
                      raw_two_axis_curvature_certified=all(z.receipt['both_signs_axis_curvature_enclosed_below_inverse_tau']
                                                           for z in self.ax),
                      finite_all_angle_strict_positive_length_root=length<binary(1.52),
                      source_definition='literal integrated corrected quartic slope on both physical axis radii',
                      final_synchronized_global_curvature_certified=False)
        return result
