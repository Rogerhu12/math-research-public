"""First-derivative boxes on the actual Cartesian annulus, including every retained localized repair."""
from bisect import bisect_right
from fractions import Fraction as Q
from functools import lru_cache

from r894_certified_mass_energy_on_registered_tangent_boxes import PI,hull,interval,wave
from r937_recover_the_actual_twenty_steps_and_rejected_witnesses import scalar_basis


def extent(values):
    return hull(min(v.lo for v in values),max(v.hi for v in values))


def apply(row,controls):
    return tuple(sum((v*controls[i][k] for i,v in row.items() if v),Q(0)) for k in range(3))


def curve_controls(edges,lookup,derivative):
    # Each interval lies in one cubic polynomial span. Derivative weights are
    # the three adjacent differences of its four true Bernstein control rows.
    for a,b in zip(edges[:-1],edges[1:],strict=True):
        if a>=b:continue
        v,d=lookup(a);w,e=lookup(b);h=(b-a)/3
        p=(v,{j:v[j]+h*d[j] for j in v},{j:w[j]-h*e[j] for j in w},w)
        if derivative:
            for l,r in zip(p[:-1],p[1:],strict=True):yield {j:(r[j]-l[j])/h for j in l}
        else:yield from p


class FirstSpline:
    def __init__(self,field):self.f=field

    @lru_cache(maxsize=384)
    def axes(self,a,b,dt):
        f=self.f
        # The positive exact primitive is normalized with its original total mass.
        x,y=f.coord(a),f.coord(b)
        if x>=y:return (),interval(0)
        den=2**60;x=Q((x*den).__floor__(),den);y=Q((y*den).__ceil__(),den)
        knots=sorted({x,y}|{k for k in f.k if x<k<y})
        controls=[]
        for row in curve_controls(knots,f.radial,dt):
            rr={i:v for i,v in row.items() if v}
            controls.append(tuple(tuple(sum((v*f.q[i][j][k] for i,v in rr.items()),Q(0))
                                for k in range(3)) for j in range(f.n)))
        scale=interval(1)
        if dt:
            speed=[]
            lo=max(0,bisect_right(f.x,a)-1);hi=min(len(f.bern),bisect_right(f.x,b))
            for j in range(lo,hi):
                A=f.bern[j];h=f.x[j+1]-f.x[j]
                speed.extend(4*(v-u)/(h*f.mass[-1]) for u,v in zip(A[:-1],A[1:],strict=True))
            if not speed:raise ArithmeticError('no actual clock span')
            scale=hull(min(speed),max(speed))
        return tuple(controls),scale

    def add(self,Y,a,b,p,q):
        f=self.f
        if b<=f.x[0] or a>=f.x[-1]:return
        left=max(a,f.x[0]);right=min(b,f.x[-1]);outer=left>a or right<b
        if f.harm is None:
            cuts=sorted({p,q}|{Q(i,f.n) for i in range(1,f.n) if p<Q(i,f.n)<q})
        for row_index,(dt,dp) in enumerate(((1,0),(0,1))):
            cs,scale=self.axes(left,right,dt)
            if not cs:continue
            if f.harm is not None:
                tr=[]
                for j in f.harm:
                    if j:
                        c,s=wave(p,q,abs(j))
                        tr.append((s if j<0 else c) if not dp else (abs(j)*c if j<0 else -j*s))
                    else:tr.append(interval(0 if dp else 1))
                vals=[extent([sum((u*v[k] for u,v in zip(tr,z,strict=True)),interval(0)) for z in cs]) for k in range(3)]
            else:
                if p==q:
                    rays=[f.azimuth(p)[dp]]
                else:rays=list(curve_controls(cuts,f.azimuth,dp))
                points=[apply(r,z) for z in cs for r in rays]
                vals=[hull(min(v[k] for v in points),max(v[k] for v in points)) for k in range(3)]
                if dp:scale=scale/(2*PI)
            for k,v in enumerate(vals):
                v=v*scale
                if outer:v=hull(min(0,v.lo),max(0,v.hi))
                Y[row_index][k]+=v


class FirstBoxes:
    def __init__(self,world):
        self.old=world.parent.base.model;self.edges=tuple(sorted(self.old.edges))
        self.splines=[FirstSpline(f) for f in world.parent.splines]
        self.local=world.direct

    def field(self,a,b,p,q):
        if not 0<=p<=q<=1 or not a<b:raise ValueError('use a split material rectangle in one angular turn')
        if any(a<k<b for k in self.edges):raise ValueError('missed a base radial knot')
        Y=[list(z) for z in self.old.field(a,b,p,q)[1:3]]
        for f in self.splines:f.add(Y,a,b,p,q)
        for layer in self.local:
            for (c,v,h,w),block in zip(layer.centres,layer.q,strict=True):
                if b<=c-h or a>=c+h:continue
                x=hull(max(-1,(a-c)/h),min(1,(b-c)/h))
                for shift in (-2,-1,0,1,2):
                    z=(2*PI*hull(p-shift,q-shift)-v)/w
                    if z.hi<=-1 or z.lo>=1:continue
                    y=hull(max(-1,z.lo),min(1,z.hi))
                    outside=a<=c-h or b>=c+h or z.lo<=-1 or z.hi>=1
                    for row,(dt,dp) in enumerate(((1,0),(0,1))):
                        vals=[interval(0) for _ in range(3)]
                        for (i,j,weight),co in zip(((0,0,1),(1,0,1),(0,1,1),(2,0,Q(1,2)),
                                         (1,1,1),(0,2,Q(1,2))),block,strict=True):
                            v0=weight*scalar_basis(x,i,dt)*scalar_basis(y,j,dp)/(h**dt*w**dp)
                            for k in range(3):vals[k]+=v0*co[k]
                        for k,v0 in enumerate(vals):
                            if outside:v0=hull(min(0,v0.lo),max(0,v0.hi))
                            Y[row][k]+=v0
        return Y
