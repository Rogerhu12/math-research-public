"""Actual polar fields and a directed degree-five test for the 3/13 double meridian kernel."""
from copy import copy
from fractions import Fraction as Q

import numpy as np

from r935_dyadic_chebyshev_series_and_regular_polar_division import Space
from r935_graded_polar_fourier_series_for_the_lower_threefold_spatial_fields import Ring,cartesian,dfield,tensor
from r935_normalized_ground_defect_and_parameter_derivatives_on_the_octic_rectangle import (
    Data,Reused,interval_mul,mids,ser,signed)
from r935_verify_the_even_polar_responses_for_a_general_octic_meridian import certify_operator
from r935_the_meridian_reciprocity_square_in_the_forced_thirteenth_fifth_work import weighted_mean


def plus(*vs):
    return sum(x[0] for x in vs),sum(x[1] for x in vs)


def scale(v,c):
    return tuple(sorted((c*v[0],c*v[1])))


def diff(v,w):
    return plus(v,scale(w,-1))


def series_range(c,x):
    result=(Q(0),Q(0))
    for a in c[::-1]:result=plus(interval_mul(result,x),a)
    return result


class Mixed(Data):
    second_order_harmonics=(0,2,4,6,8,10,12,14,16,18,24,26,28)

    def __init__(self,old,rect,cfg,emit):
        f=copy(old);f.range=rect
        f.sp=[Space(r,cfg['degree'],cfg['bits']) for r in cfg['mixed_radii']]
        if len(f.sp)!=7 or f.sp[0].r>old.sp[8].r or any(a.r<=b.r for a,b in zip(f.sp,f.sp[1:])):
            raise ValueError('the two measured first radial functions need seven strictly decreasing common ellipses')
        f.rs=[Ring(g) for g in f.sp];f.recip_sqrt=old.recip_sqrt.shrink(f.sp[0])
        f.cache={};f.norms={};self.emit=emit
        super().__init__(f,*rect)

    def solve(self,k,i,rhs,center=0):
        tag=(k,i)
        if k not in self.second_order_harmonics or k==0 or i!=4 or center:
            raise ValueError('unexpected double-kernel meridian range problem')
        if tag not in self.inv:
            V=(k*k-1)*self.regular.shrink(self.sp[i]);opt=self.cfg;proof=None
            for n in opt['sizes']:
                try:
                    rec=certify_operator(k,V,n,opt['cut'],opt['max_columns'],Q(opt['margin']))[0]
                except (ArithmeticError,ValueError,OverflowError) as ex:
                    rec=dict(harmonic=k,size=n,proved=False,error=repr(ex))
                self.emit('new mixed second-order operator',dict(stage=i,**rec))
                if rec['proved']:
                    proof=rec
                    break
            if proof is None:raise ArithmeticError('unresolved new even meridian '+str(k))
            self.inv[tag]=Reused(self.sp[i],k,V,proof,opt,self.world.cache)
        return self.inv[tag].apply(rhs)

    def first(self,k,A):
        R,_,_,T,_=self.G(1);r=self.rs[1];a=A.shrink(r.g)
        high=a.scale(Q(k-1,2*k));low=(r.S*a).scale(Q(k+1,2*k))
        h=-(R*self.D(A,k+1,1)+(k*k-1)*T*a).scale(Q(1,k*k))
        return cartesian(r,k,high,low,h)

    def stresses(self,V,W,P,us):
        r=self.rs[6];g=r.g;_,ri,_,t,L=self.G(6)
        E,D,G=tensor([dfield(V,r),dfield(W,r)],P)
        out=[]
        for k in (3,13):
            A=us[k];a=A.shrink(g);b=self.D(A,k+1,6)
            e=-E.component(k,0,-4);d=-D.component(k,1,-2);v=-G.component(k,0,0)
            density=a*ri*(e+L*v)-(b*ri-a*t*ri*ri)*d*Q(2,k)
            out.append(scale(weighted_mean(density,k-2),Q(k*k-1,2)))
        return out

    def quartics(self,us,sigma):
        modes=[self.first(k,us[k]) for k in (3,13)]
        interactions=[((0,),(0,2,4,6,8)),((0,1),(8,10,12,14,16,18)),((1,),(0,2,24,26,28))]
        final=[]
        for name,P in [('mean',(sigma,sigma,Q(1))),('traceless',(Q(1),-Q(1),Q(0)))]:
            C=[(Q(0),Q(0)) for _ in range(5)]
            grad=[[(Q(0),Q(0)) for _ in range(4)] for _ in range(2)]
            for j,(indices,channels) in enumerate(interactions):
                W,_=self.responses([modes[i] for i in indices],1,P,2,channels=channels)
                for i,V in enumerate(modes):
                    for h,iv in enumerate(self.stresses(V,W,P,us)):
                        grad[h][i+j]=plus(grad[h][i+j],iv)
                        C[h+i+j]=plus(C[h+i+j],scale(iv,Q(1,4)))
                self.emit('quartic interaction',dict(tensor=name,interaction=j,channels=list(channels),
                    spatial_polar_coefficients=[[[n,t,[float(Q(c,value.g.D)) for c in value.c[:self.cfg['physical_degree']+1]]] for (n,t),value in component.c.items()] for component in W],
                    accumulated_coefs=[ser(x) for x in C],residuals={str(k):v.err[-1] for k,v in self.inv.items()}))
            for i in range(5):
                # Both Euler partials describe the same polarized quartic at the isolated parameters.
                checks=[C[i]]
                if i<4:checks.append(scale(grad[0][i],Q(1,4-i)))
                if i>0:checks.append(scale(grad[1][i-1],Q(1,i)))
                if i==3 or (name=='mean' and i==1):checks.append((Q(0),Q(0)))
                C[i]=max(x[0] for x in checks),min(x[1] for x in checks)
                if C[i][0]>C[i][1]:raise ArithmeticError('incompatible cofactor polarizations at degree '+str(i))
            self.emit('projected joint quartic',dict(tensor=name,coefs=[ser(x) for x in C]))
            final.append(C)
        return final


def mixed_roots(AB,sigma,emit):
    A,B=AB;a0,_,b0,_,c0=A;a2,D,b2,_,c2=B;mul=interval_mul
    for orient in (1,-1):
        a,ap=scale(a0,orient),scale(a2,orient)
        if a[0]<=0 or ap[1]>=0 or not signed(D):continue
        s0=scale(mul(a,(1/ap[1],1/ap[0])),-1)
        if not 0<s0[0]<=s0[1]<sigma*sigma:continue
        pos=[scale(x,orient) for x in (b0,plus(b0,mul(s0,b2)),c0,plus(c0,mul(s0,c2)))]
        if min(t[0] for t in pos)>0:
            emit('genuine unique transverse mixed ray on the open q-squared strip',
                dict(global_sign=orient,s0=ser(s0),b_and_c_endpoints=[ser(t) for t in pos],
                     sign_of_ratio=-orient*signed(D),oriented_D=ser(scale(D,orient))))
    C=[scale(mul(a0,D),-1),scale(diff(mul(b0,a2),mul(a0,b2)),2),
       mul(b0,D),scale(diff(mul(c0,a2),mul(a0,c2)),4),
       scale(mul(c0,D),3),scale(diff(mul(c0,b2),mul(b0,c2)),2)]
    emit('degree five resultant',dict(coefficients=[ser(v) for v in C]))
    cp=np.array([float(mids(v)) for v in C][::-1]);cp=np.trim_zeros(cp,'f')
    if len(cp)<2:return []
    roots=np.roots(cp)
    result=[]
    for z in roots:
        if abs(z.imag)>1.e-6*(1+abs(z.real)):continue
        x=Q.from_float(float(z.real));unit=1+abs(x)
        for j in (42,34,26,20,16,12,9,6,4,2,1):
            lo,hi=x-unit/(1<<j),x+unit/(1<<j)
            if lo<=0<=hi:continue
            r0=series_range(C,(lo,lo));r1=series_range(C,(hi,hi))
            if signed(r0)*signed(r1)!=-1:continue
            a=series_range(A,(lo,hi));b=series_range(B,(lo,hi))
            if not signed(b):continue
            s=scale(mul(a,(1/b[1],1/b[0])),-1)
            if not 0<s[0]<=s[1]<sigma*sigma:continue
            row=dict(mixed_ratio=ser((lo,hi)),opposite_resultant_faces=[ser(r0),ser(r1)],
                     q_squared=ser(s),nonzero_B=ser(b))
            emit('genuine common cubic-compatible mixed first ray',row);result.append(row);break
    return result
