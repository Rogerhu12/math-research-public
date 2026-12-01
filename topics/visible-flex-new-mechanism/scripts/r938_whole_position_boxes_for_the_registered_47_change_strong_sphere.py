"""Interval position of the complete retained 47-step Cartesian shell, in solid strip coordinates."""
from functools import lru_cache
import numpy as np
from r938_outward_binary_intervals_for_the_actual_registered_strip import (
    Box,asbox,up,down,exact_monotone,sm,primitive_smooth,negative_exponential,sincos,stack,total,linear,polynomial)
import r938_the_rounded_material_strip_and_its_whole_cartesian_reference as mild
import r938_the_supersemicircular_primitive_and_full_tip_to_tip_meridians as long
from r938_shear_the_complete_strong_turn_and_measure_signed_curvature_area import centers
from r938_axial_compression_and_transverse_area_recovery_on_the_original_strong_turn import dimensions,INNER,OUTER

def phase_at(x,kind):
    source=long if kind=='long' else mild
    end=long.ANGLE if kind=='long' else np.pi
    edge=source.EDGE;ramp=source.RAMP
    def inside(z):
        return (primitive_smooth((z+edge)/ramp)-primitive_smooth((z-edge+ramp)/ramp))*ramp/source.TURN
    # The derivative of the interior antiderivative difference is nonnegative.
    v=exact_monotone(inside,x.clip(-edge,edge))
    below=x.hi<=-edge;above=x.lo>=edge
    l=np.where(below,0.,np.where(above,end,np.where(x.lo<=-edge,np.minimum(0.,v.lo),v.lo)))
    h=np.where(below,0.,np.where(above,end,np.where(x.hi>=edge,np.maximum(end,v.hi),v.hi)))
    l=np.where(x.hi>=edge,np.minimum(l,end),l)
    h=np.where(x.lo<=-edge,np.maximum(h,0.),h)
    return Box(l,h)

@lru_cache(maxsize=None)
def data(kind):
    nodes,weights=mild.rule()
    coef=mild.velocity(float(long.ANGLE/np.pi) if kind=='long' else mild.START)[0].coef
    cuts=long.CUTS if kind=='long' else (np.unique(np.r_[mild.BREAKS,-OUTER,-INNER,INNER,OUTER]) if kind=='axial' else mild.BREAKS)
    return (Box(nodes)+1)/2,weights,coef,np.asarray(cuts)

def panel(lo,width,kind):
    v,w,c,_=data(kind)
    s=lo+width[...,None]*v
    x=phase_at(s,kind)/(long.ANGLE if kind=='long' else np.pi)
    mult=Box(1.) if kind!='axial' else 1.-sm((s.abs()-INNER)/(Box(OUTER)-INNER))
    return stack([width*total(polynomial(x,a)*mult*Box(w),-1)/2 for a in (c.real,c.imag)])

@lru_cache(maxsize=None)
def full_panel(lo,hi,kind):return panel(lo,Box(hi)-lo,kind)

def centerline(u,kind):
    c=data(kind)[2];cuts=data(kind)[-1]
    zero=Box(np.zeros_like(u.lo));tail=(u-mild.L/2).clip(0.,np.inf)
    if kind=='axial':out=stack([zero,zero])
    else:
        head=(u+mild.L/2).clip(-np.inf,0.)
        out=stack([head+tail*polynomial(Box(1.),c.real),tail*polynomial(Box(1.),c.imag)])
    for lo,hi in zip(cuts[:-1],cuts[1:]):
        # Preserve all real cut values from the parent's arrays. Bounds include subtraction rounding.
        complete=u.lo>=hi;active=(u.hi>lo)&~complete
        left=np.zeros_like(out.lo);right=np.zeros_like(out.hi)
        if np.any(complete):
            allp=full_panel(float(lo),float(hi),kind)
            left[complete]=allp.lo;right[complete]=allp.hi
        if np.any(active):
            bound=Box(hi)-lo
            width=(u[active]-lo).clip(0.,float(bound.hi))
            part=panel(lo,width,kind);left[active]=part.lo;right[active]=part.hi
        out=out+Box(left,right)
    return out

class Position:
    def __init__(self,coeff,labels):
        self.coeff=coeff
        self.reg=mild.chart(labels)[:,0]
        self.centers=np.asarray(centers());self.tips=mild.tip_labels()
        self.contraction,_,self.width=dimensions(1.)
        self.anchors={}
        for sx in (-1,1):
            for sy in (-1,1):
                a=np.zeros((1,6,3));a[0,0]=[sx*mild.L/2,sy*mild.W,0.]
                self.anchors[sx,sy]=mild.position(a,mild.START)[0,0]
        self.cached={}
    def axial_boxes(self,u):
        ids=list(zip(u.lo.tolist(),u.hi.tolist()))
        missing=sorted(set(ids)-self.cached.keys())
        if missing:
            nu=Box(*np.asarray(missing).T)
            mildc=centerline(nu,'mild');longc=centerline(nu,'long');ax=centerline(nu,'axial')
            c0,s0=sincos(mild.START*phase_at(nu,'mild'));c1,s1=sincos(phase_at(nu,'long'))
            values=stack([mildc[:,0],mildc[:,1],longc[:,0],longc[:,1],ax[:,0],ax[:,1],s0,c0,s1,c1])
            self.cached.update({label:(lo,hi) for label,lo,hi in zip(missing,values.lo,values.hi,strict=True)})
        return Box(np.stack([self.cached[v][0] for v in ids]),np.stack([self.cached[v][1] for v in ids]))
    def evaluate(self,bounds,reference=False):
        u,y,h=[Box(bounds[:,k,0],bounds[:,k,1]) for k in range(3)]
        a=self.axial_boxes(u);y0=mild.W;R=mild.R;L=mild.L
        ref=stack([a[:,0]+h*a[:,6],y,a[:,1]+h*a[:,7]])
        if reference:return ref
        ell=stack([a[:,2]+h*a[:,8],y,a[:,3]+h*a[:,9]])
        side=2*sm((y+y0)/(2*y0))-1.
        base=stack([ref[:,0]-self.contraction*a[:,4],y+(self.width-y0)*side,ref[:,2]-self.contraction*a[:,5]])
        q=self.coeff;n=0
        def take(k):
            nonlocal n
            val=q[n:n+k];n+=k
            return val
        def weighted(features):return linear(stack(features),take(len(features)))
        one=Box(np.ones(len(bounds)))
        scale=Box(1.)
        for cx,cy,cz in self.tips:
            v=((u-cx)/.042).sq()+((y-cy)/.045).sq()+((h-cz)/.045).sq()
            scale=scale*(1.-negative_exponential(v))
        mask=1.-sm((u.abs()-.315)/.046)*sm((h-.065)/.025)
        cx,cy,cz,wx,wy,wz=self.centers.T
        dist=((u[:,None]-cx)/wx).sq()+((y[:,None]-cy)/wy).sq()+((h[:,None]-cz)/wz).sq()
        raw=negative_exponential(.5*dist)
        den=total(raw,-1);safe=Box(np.maximum(den.lo,1.e-260),np.maximum(den.hi,1.e-260))
        qa=take(len(cx));qb=take(len(cx))
        def partition(x):
            frac=linear(raw,x)/safe[:,None]
            low=x.min(axis=0);high=x.max(axis=0)
            # A positive normalized weighted average lies in the coefficient hull, at any logit scale.
            return Box(np.where(den.lo[:,None]>1.e-260,np.maximum(frac.lo,low),low),
                       np.where(den.lo[:,None]>1.e-260,np.minimum(frac.hi,high),high))
        # These are the two exact partition blocks 'old' and 'all-old'.
        out=scale[:,None]*(mask[:,None]*partition(qa)+(1.-mask)[:,None]*partition(qb))
        yn=y/(y0+R);hn=h/R
        out=out+weighted([one,side,u/(L/2+R),yn,hn])
        for xx in (-.30,0.,.30):
            for zz in (-.084,.084):
                w=negative_exponential(.5*(((u-xx)/.22).sq()+((h-zz)/.082).sq()))
                out=out+weighted([w,w*side,w*yn])
        out=out+linear(raw,take(len(cx)))
        for xx in (-.35,-.20,0.,.20,.35):
            z=(u-xx)/.155;w=negative_exponential(z.sq())
            out=out+weighted([w,w*z,w*y/.125,w*h/.105,w*z.sq(),w*(y/.125)*(h/.105)])
        upper=sm((y+.018)/.036)
        for sx in (-1,1):
            axial=sm((sx*u-(L/2-.14))/.14)
            for sy in (-1,1):
                win=axial*(upper if sy>0 else 1.-upper)
                delta=(ref-Box(self.anchors[sx,sy]))/R
                out=out+weighted([win]+[win*delta[:,j] for j in range(3)])
        for c in self.reg:
            s=(u-c[0])/.22
            g=negative_exponential(s.sq()+((y-c[1])/.105).sq()+((h-c[2])/.11).sq())
            out=out+weighted([g,g*s])
        J=take(3)
        if n!=len(q):raise ValueError('stored coefficient order and the registered physical field differ')
        # Group the two complete generating surfaces before interval multiplication to preserve cancellation.
        return out+linear(base,Box(np.eye(3))-J)+linear(ell,J)

def material_shell(bounds):
    u,y,h=[Box(bounds[:,k,0],bounds[:,k,1]) for k in range(3)]
    def term(x,a):
        v=(x.abs()-a).clip(0.,np.inf)
        lo=(v-mild.SIGMA).clip(0.,np.inf).sq().lo
        return Box(lo,v.sq().hi)
    value=h.sq()+term(u,mild.L/2)+term(y,mild.W)
    radius=Box(mild.R).sq()
    return (value.lo<=radius.hi)&(value.hi>=radius.lo)
