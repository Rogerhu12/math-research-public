"""Integrate one stored meridian pair's Gauss signs from its fixed Cartesian and radius coefficients."""
from fractions import Fraction as Q
from math import comb
import numpy as np
from numpy.polynomial.legendre import leggauss
import r938_replace_both_excluded_wide_mirror_meridians_by_cartesian_curves_with_one_true_common_arclength as moving
import r938_measure_the_full_rotation_and_position_between_two_registered_rims_at_every_material_angle as gates


def product(a,b):
    n=len(a)-1;m=len(b)-1
    return [sum(Q(comb(n,i)*comb(m,k-i),comb(n+m,k))*a[i]*b[k-i]
                for i in range(max(0,k-m),min(n,k)+1)) for k in range(n+m+1)]


def split(coeff):
    l=[];r=[];c=coeff
    while c:
        l.append(c[0]);r.append(c[-1])
        c=[(u+v)/2 for u,v in zip(c[:-1],c[1:],strict=True)]
    return l,r[::-1]


def signs(coeff,tol):
    uncertain=[];exact=[];flat=[]
    def visit(c,lo,hi):
        if not any(c):flat.append((lo,hi));return
        if not c[0]:exact.append(lo)
        if not c[-1]:exact.append(hi)
        if min(c)>=0 or max(c)<=0:return
        if hi-lo<=tol:uncertain.append((lo,hi));return
        a,b=split(c);mid=(lo+hi)/2;visit(a,lo,mid);visit(b,mid,hi)
    visit(coeff,Q(0),Q(1))
    isolated=sorted(set(exact))
    return isolated,uncertain,flat


def curvature_numerator(control):
    c=[[Q.from_float(float(t)) for t in row] for row in control];n=len(c)-1
    v=[[n*(r-s) for r,s in zip(c[i+1],c[i],strict=True)] for i in range(n)]
    a=[[(n-1)*(r-s) for r,s in zip(v[i+1],v[i],strict=True)] for i in range(n-1)]
    fst=product([t[1] for t in v],[t[0] for t in a])
    snd=product([t[0] for t in v],[t[1] for t in a])
    return [u-v for u,v in zip(fst,snd,strict=True)]


class Frozen:
    def __init__(self,curves,z,L,E,panels,order,sign_depth):
        self.c=np.asarray(curves);self.z=np.asarray(z);self.L=L;self.E=E
        self.curve=moving.Arclength(panels,order);self.order=order
        g,w=leggauss(order);self.x=(1+g)/2;self.w=w/2
        self.base=np.linspace(0,L,panels+1);step=L/panels
        sg=(self.base[:-1,None]+step*self.x).ravel()
        a,_,_=self.acc(sg);a=a.reshape(panels,order)
        dv=step*(a@self.w);corr=step**2*(a@(self.w*(1-self.x)))
        self.v=np.r_[E[1],E[1]+np.cumsum(dv)]
        self.p=np.r_[E[0],E[0]+np.cumsum(step*self.v[:-1]+corr)]
        self.sign_boxes=[];b=list(self.base)
        for i,c in enumerate([curvature_numerator(self.c[0]),curvature_numerator(self.c[1]),
                               [Q.from_float(float(v)) for v in z]]):
            points,uncertain,flat=signs(c,Q(1,1<<sign_depth))
            t=sorted(set(points+[t for box in (*uncertain,*flat) for t in box]))
            self.sign_boxes.append(dict(chart='normalized meridian arclength' if i==2 else 'original Cartesian parameter',
                isolated=[str(x) for x in points],uncertain=[[str(x),str(y)] for x,y in uncertain],
                identically_flat=[[str(x),str(y)] for x,y in flat]))
            if not t:continue
            t=np.array(list(map(float,t)))
            if i==2:ss=t*L
            else:
                dd=self.curve.panel_lengths(self.c[i]);idx=np.clip((panels*t).astype(int),0,panels-1)
                st=self.curve.edges[idx];samples=st[:,None]+(t-st)[:,None]*self.x
                ss=np.r_[0.,np.cumsum(dd)][idx]+(t-st)*(moving.lengths(moving.velocity(self.c[i],samples))@self.w)
            b.extend(np.clip(ss,0,L))
        self.breaks=np.unique(np.array(b))
        self.max_inverse_error=0.

    def acc(self,s):
        s=np.asarray(s)
        out=[];worst=0.
        for k in range(0,len(s),2048):
            w=s[k:k+2048]/self.L
            vals=[self.curve.evaluate(c,self.L,w) for c in self.c]
            f0,f1=[a['curvature'] for a in vals]
            a=f0*f1*(moving.bernstein(w,len(self.z)-1)@self.z)
            worst=max(worst,*[v['max_arc_residual'] for v in vals])
            out.append(np.stack((a,f0,f1),axis=0))
        self.max_inverse_error=max(worst,getattr(self,'max_inverse_error',0.))
        return np.concatenate(out,axis=1)

    def evaluate(self,s):
        s=np.asarray(s);j=np.clip(np.searchsorted(self.base,s,side='right')-1,0,len(self.p)-2)
        d=s-self.base[j];x=self.base[j,None]+d[:,None]*self.x
        a=self.acc(x.ravel())[0].reshape(x.shape)
        p=self.p[j]+d*self.v[j]+d*d*(a@(self.w*(1-self.x)))
        ac,f0,f1=self.acc(s)
        return p,ac,f0,f1

    def test(self,first,last,u,B,order):
        out={}
        for mode in (False,True):
            ref=gates.clock(self.evaluate,self.breaks,order,B,mode)
            rep=gates.compare(ref,first,last,u,self.E[[0,3]],self.E[[1,4]],B)
            out['definite_chambers' if mode else 'universal_meridian_turn']={**ref,**rep}
        return out
