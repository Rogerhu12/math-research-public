"""Whole endpoint bounds after independent, compact material patches from the same static octic surface."""
from fractions import Fraction as Q
from math import atan2,pi,isqrt
import numpy as np
from scipy.spatial.distance import pdist
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import (
    Body,I,F,box,SCALE,ceiling_sqrt,squared_lower,true_diameter)
from r935_whole_diameter_of_a_bounded_secondary_response_with_free_shape import Endpoint
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import edges
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r935_paired_open_material_patches_from_a_single_rigidly_placed_reference_sphere import rotation,step,time_weight


class PatchedEnd(Body):
    def __init__(self,w,p,cor,spec,patches):
        self.base=Endpoint(w,p,cor,spec);self.maxk=max(self.base.maxk,1)
        self.b=F(w.model['b']);self.a=F(w.model['a']);self.d=F(w.model['secondary_bias'])
        self.axes=list(map(F,w.axis));self.patches=[]
        for q in patches:
            meta={k:F(q[k]) for k in ('load','time_width')}
            time=time_weight(meta,Q(1))
            if not time:continue
            sites=[list(map(F,v)) for v in q['sites']]
            self.patches.append((sites,F(q['width'])**2,rotation(list(map(F,q['quaternion']))),
                                 list(map(F,q['shift'])),time))
    def radial(self,l,r):
        z=I(l,r);v=z.sq();S=1-v
        U=self.b+(1-self.b)*v+self.a*v*S+self.d*v*S*(2*v-1)
        if U.a<=0:
            # lower Bernstein weights for U=b+(1-b)v+a v(1-v)+d v(1-v)(2v-1)
            cert=min(self.b,Q(1))-abs(self.a)/4-abs(self.d)/4
            U=I(max(U.a,cert),U.b)
        return self.base.radial(l,r),z,S.sqrt(),U.sqrt()
    def position(self,rad,trig):
        rows,z,s,r=rad;y=self.base.position(rows,trig)
        if not self.patches:return y
        n=[s*trig[1][0],s*trig[1][1],z]
        x=[self.axes[0]*r*n[0],self.axes[1]*r*n[1],self.axes[2]*z]
        for sites,hi,R,c,tw in self.patches:
            lo=hi/16;rem=I(1)
            for v in sites:
                D=I(1+sum(q*q for q in v))-2*sum(vv*j for vv,j in zip(v,n))
                clip=lambda t:max(Q(0),min(Q(1),(t-lo)/(hi-lo)))
                rem*=I(step(clip(D.a)),step(clip(D.b)))
            weight=tw*(1-rem)
            if weight.b==0:continue
            out=[]
            for i,source in enumerate(y):
                target=sum(a*b for a,b in zip(R[i],x))+c[i]
                lows=[(1-h)*source.a+h*target.a for h in (weight.a,weight.b)]
                highs=[(1-h)*source.b+h*target.b for h in (weight.a,weight.b)]
                out.append(box(min(lows),max(highs)))
            y=out
        return y


def tag(n):
    z=max(Q(-1),min(Q(1),F(n[2])))
    return z,Q(round(atan2(n[1],n[0])*(2**30)/(2*pi)),2**30)


def directed(initial,terminal,a,b,cfg):
    D,cells=true_diameter(initial,*cfg['diameter_cells'])
    x,y=a.X[:,0],b.X[:,0]
    alignment=registration(x,y,rounds=cfg['rounds'])
    components=[]
    for h in alignment['components']:
        weights=list(map(F,h['weights']));total=sum(weights);weights=[w/total for w in weights]
        xx=[];yy=[];labels=[];err=Q(0)
        for j in h['indices']:
            z,p=tag(a.labels[j]);labels.append([str(z),str(p)])
            p0=initial.point(z,p);p1=terminal.point(z,p-Q(1,2));spread=Q(0)
            for pts,dest in ((p0,xx),(p1,yy)):
                dest.append([(v.a+v.b)/2 for v in pts])
                spread+=ceiling_sqrt(sum(((v.b-v.a)/2)**2 for v in pts))
            err=max(err,spread)
        sq=squared_lower(xx,yy,weights,h['parity'])
        lower=max(Q(0),Q(isqrt(sq.numerator*SCALE**2//sq.denominator),SCALE)-err)
        components.append(dict(parity=h['parity'],lower=str(lower),error=str(err),
                               active_labels=labels,weights=list(map(str,weights))))
    ij=edges(np.argmax(pdist(y)),len(y));zz=[tag(b.labels[i]) for i in ij]
    v,w=[terminal.point(z,p) for z,p in zz];sq=sum((a-b).sq().a for a,b in zip(v,w))
    terminal_chord=Q(isqrt(sq.numerator*SCALE**2//sq.denominator),SCALE)
    return dict(diameter_upper=str(D),cells=cells,material_both_hands=components,
                lower_ratio=str(min(Q(c['lower']) for c in components)/D),
                terminal_chord_lower=str(terminal_chord),terminal_chord_labels=[[str(z),str(p)] for z,p in zz],
                image_gap=str(max(Q(0),(terminal_chord-D)/2)))
