"""An exact inherited bottom footprint and the same-labeled R859 shape row, for every actual spatial vector."""
from fractions import Fraction as Q
import json
from math import comb
import numpy as np
from r851_native_paid_book import aid
from r858_shared_paid_Fourier_meridian_jets import unpair,pair,controls
from r858_full_depth_trial_jets import lit
from r858_outer_positive_material_graph import T0


def de_casteljau(c,u):
    c=list(c)
    while len(c)>1:c=[(1-u)*x+u*y for x,y in zip(c,c[1:])]
    return c[0]


class Footprint:
    def __init__(self,world,receipt,source):
        self.w=world;self.t=Q(receipt['final_valley']['t']);self.receipt=receipt
        self.native=unpair(receipt['zero_field_axes']['finite_bottom']['bottom_z'][0])
        if (receipt['original_complete_q']!=source.account['source_q'] or
                receipt['original_frozen']!=source.account['frozen']):raise ValueError('different completed R857 world')
        if not 0<self.t<lit(.63) or not receipt['final_valley_two_ordered_bottom_tests']['literal_native_flat_disk']['strictly_inside_inward_ball']:
            raise ValueError('different original complete valley')
        # Use the same exact R858 stationary cap. The finite R857 disk plane is
        # a second physical readout and is never substituted for that cap.
        iu=source.get('R858_true_static_half_meridian_integral',[source.fp,64,'1'])
        if iu is None:
            # 0<=integral_0^pi sqrt(sin)<=pi<22/7 globally, any precision.
            iu=[Q(0),Q(22,7)]
        else:iu=[lit(z) for z in iu]
        static=lit(-.61)-2*lit(.070);self.ideal=[static-lit(.003)*u for u in reversed(iu)]
        self.radius=lit(.068)
        self.q0=source.account['source_q']

    def tighten_bottom(self,book,n):
        # sqrt(sin(theta)) is strictly concave on (0,pi).
        # Trapezoid and midpoint sums give two independent directed sides.
        from r857_complete_finite_shoulder_position_bounds import R,rng,rational,root
        from r858_continuous_ordered_normal_ball_blocks import interval
        from r858_full_depth_trial_jets import PI,sine_cosine
        def calculate():
            pi=interval(*PI)
            def val(i):
                if i in (0,2*n):return rng(0.)
                s=sine_cosine(pi*rational(Q(i,2*n)))[0]
                return root(R(max(0.,s.lo),max(0.,s.hi)))
            low=sum((val(2*j) for j in range(1,n)),rng(0.))*pi/n
            high=sum((val(2*j+1) for j in range(n)),rng(0.))*pi/n
            return [float(low.lo),float(high.hi)]
        l,r=map(lit,book.unit('R859_directed_concave_full_static_bend_mass',n,calculate))
        z=lit(-.61)-2*lit(.070);c=lit(.003)
        self.ideal=[max(self.ideal[0],z-c*r),min(self.ideal[1],z-c*l)]
        if self.ideal[0]>self.ideal[1]:raise ArithmeticError('disjoint true stationary cap enclosures')

    def candidate(self,book,q,trust,margin):
        row=self.evaluate(book,q)
        def choose():
            if not row['rho_on_unmarked_disk']:return dict(available=False,reason='original footprint outside true flat disk')
            required=max(Q(0),2*self.radius+lit(margin)-unpair(row['R858_ideal_gap'][0]))
            if not required:return dict(available=False,reason='no remaining height deficit')
            t=self.t;y=2*t-1;c=lit(.10)*64*(t*(1-t))**3
            T=[Q(1),y]
            while len(T)<=self.w.degree[0]:T.append(2*y*T[-1]-T[-2])
            n2=sum((v*v for v in T),Q(0));n=(len(q)-10)//2
            m=self.w.degree[1]+1
            # All updated binary parameters must differ from their original by a
            # literal dyadic multiple of the *same* three integer coefficients.
            for e in range(-55,-9):
                quantum=Q(1,2**(-e));hs=[quantum*round(required*z/(16*c*n2*quantum)) for z in T]
                delta=16*c*sum((h*v for h,v in zip(hs,T,strict=True)),Q(0))
                if delta<required:
                    add=(required-delta)/(16*c*quantum)
                    hs[0]+=quantum*(-((-add.numerator)//add.denominator))
                cand=np.array(q,copy=True);bound=Q(0);exact=True
                for j,h in enumerate(hs):
                    for k,b in ((0,8),(1,-9),(3,1)):
                        ix=n+j*m+k;v=lit(cand[ix])+b*h;rounded=float(v)
                        exact=exact and lit(rounded)==v;cand[ix]=rounded
                    bound+=146*h*h
                if not exact:continue
                delta=16*c*sum((h*v for h,v in zip(hs,T,strict=True)),Q(0))
                if delta<required:raise ArithmeticError('exact structural step did not lift enough')
                return dict(available=True,within_trust=bound<=lit(trust)**2,source_q=aid(q),q=cand,
                    actual_q=aid(cand),exact_squared_step=pair(bound),required=pair(required),
                    actual_vertical_lift=pair(delta),dyadic_exponent=e,scales=[pair(h) for h in hs],
                    preserves_high_raw_axial_six_and_entire_two_edges=True)
            # Independent nearest rounding of q+delta can spoil exact high-ray
            # cancellation, especially when some old coefficients are very
            # small. Preserve the exact mathematical candidate as an operand;
            # measure the real binary step used by the solver separately.
            hs=[required*v/(16*c*n2) for v in T]
            cand=np.array(q,copy=True)
            for j,h in enumerate(hs):
                for k,b in ((0,8),(1,-9),(3,1)):
                    ix=n+j*m+k;cand[ix]=float(lit(q[ix])+b*h)
            def differences():
                return [[lit(cand[n+j*m+k])-lit(q[n+j*m+k]) for k in range(m)] for j in range(len(T))]
            df=differences()
            def lift_of(df):
                return c*sum((p*sum(((-1)**k*z for k,z in enumerate(r)),Q(0))
                              for p,r in zip(T,df,strict=True)),Q(0))
            delta=lift_of(df)
            if delta<required:
                j=n;change=(required-delta)/c
                cand[j]=np.nextafter(float(lit(cand[j])+change),np.inf);df=differences();delta=lift_of(df)
            if delta<required:raise ArithmeticError('rounded physical correction still too small')
            rem=[[sum(r,Q(0)),sum((-(2*k)**2*z for k,z in enumerate(r)),Q(0))] for r in df]
            bound=sum((z*z for r in df for z in r),Q(0))
            return dict(available=True,within_trust=bound<=lit(trust)**2,source_q=aid(q),q=cand,
                actual_q=aid(cand),exact_squared_step=pair(bound),required=pair(required),
                actual_vertical_lift=pair(delta),exact_ideal_scales=[pair(h) for h in hs],
                preserves_high_raw_axial_six_and_entire_two_edges=not any(w for r in rem for w in r),
                actual_high_ray_value_and_second_angle_coefficient_remainders=[[pair(w) for w in r] for r in rem],
                preserves_both_physical_hard_edges=True)
        return book.unit('R859_exact_repair_of_one_true_stationary_ball_in_native_columns',[aid(q),trust,margin],choose)

    def base(self):
        w=self.w;t=self.t;T=Q(3,4);I=lit(.60)
        from r859_canonical_numerical_Enneper_world import exact_weights
        hw=[row[0] for row in exact_weights(t)]
        left_r,left_z=w.tail.axis_derivatives(T0)
        rs=[T-T**3/3,I*(1-T*T),-2*T*I*I,*left_r[:3]]
        zs=[-T*T,-2*T*I,-2*I*I,*left_z[:3]]
        out=[sum((k*a for k,a in zip(hw,v,strict=True)),Q(0)) for v in [rs,zs]]
        knots=[lit(x) for x in w.knots]
        i=next(i for i,(a,b) in enumerate(zip(knots,knots[1:])) if a<=t<=b)
        a,b=knots[i:i+2];u=(t-a)/(b-a);h=b-a
        for comp in range(2):
            for k in range(w.c.shape[0]):
                # Real[coefficient * exp(ik*pi/2)], retaining all real and imaginary donors.
                g=(1,1,-1,-1)[k%4];im=(k%2)==1
                if im:g=-g
                src=w.c[k,:,:,comp].imag if im else w.c[k,:,:,comp].real
                c=controls([lit(z) for z in src[:,i]],[lit(z) for z in src[:,i+1]],h)
                out[comp]+=(1 if k==0 else 2)*g*de_casteljau(c,u)
        n,m,bands=w.degree
        hlist=[Q(1)]
        if n:hlist.append(2*t-1)
        while len(hlist)<=n:hlist.append(2*(2*t-1)*hlist[-1]-hlist[-2])
        base=lit(.10)*64*t**3*(1-t)**3
        return [*map(pair,out)], [pair(base*a*(-1)**j) for a in hlist for j in range(m+1)]

    def evaluate(self,book,q):
        base,mode=book.unit('R859_exact_two_component_source_at_completed_R857_valley',
                             [str(self.t),self.q0],self.base)
        def read():
            qsp=q[:-10];n=len(qsp)//2
            weights=[unpair(z) for z in mode]
            if len(weights)>n:raise ValueError('wrong native spatial parameter packing')
            rho,z=(unpair(a)+sum((x*lit(v) for x,v in zip(weights,block)),Q(0))
                   for a,block in zip(base,(qsp[:n],qsp[n:]),strict=True))
            active=Q(1,4)<rho<lit(1.02)
            gap=[z-b for b in reversed(self.ideal)];native_gap=z-self.native
            # An inward normal-ball failure when q lies above the real flat cap.
            exact_fails=bool(active and gap[0]>0 and gap[1]<2*self.radius)
            grad=np.zeros(len(qsp))
            if active:grad[n:n+len(weights)]=[-float(v/(2*self.radius)) for v in weights]
            # Signed dimensionless residual uses the conservative lower gap. Its
            # positive-part smoothing is deferred to the numerical fit.
            ratio=(2*self.radius-gap[0])/(2*self.radius) if active else Q(0)
            nz=sum((w*w for w in weights),Q(0))
            needed=max(Q(0),2*self.radius-gap[1])
            oldrange=self.receipt['final_valley']
            def shift(v,r):return [pair(v-lit(r[1])),pair(v-lit(r[0]))]
            return dict(material_t=pair(self.t),raw_azimuth='pi/2',rho=pair(rho),z=pair(z),
                exact_vertical_shape_row_norm_squared=pair(nz),
                necessary_squared_vertical_control_move_if_foot_stays=pair(needed**2/nz) if active and gap[0]>0 else None,
                radius_change_from_R857_bounds=shift(rho,oldrange['rho']),height_change_from_R857_bounds=shift(z,oldrange['z']),
                R858_ideal_static_height=[pair(v) for v in self.ideal],R858_ideal_gap=[pair(v) for v in gap],
                R857_native_bottom_gap=pair(native_gap),rho_on_unmarked_disk=active,
                strict_ideal_inward_ball_violation=exact_fails,
                strict_native_inward_ball_violation=bool(active and 0<native_gap<2*self.radius),
                lower_bound_required_height_increase_if_point_stays_above_its_fixed_flat_foot=pair(max(Q(0),2*self.radius-gap[1])) if active and gap[0]>0 else None,
                conservative_ratio=float(ratio),all_raw_ratio_columns=grad,complete_q=aid(q))
        return book.unit('R859_true_completed_valley_and_two_stationary_planes',aid(q),read)
