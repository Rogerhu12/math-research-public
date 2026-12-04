"""Bound every convex-center mirror by all hard supporting planes and its two open collar returns."""
from fractions import Fraction as Q
import numpy as np
from flint import arb,ctx
import r938_select_two_independent_mirror_support_sections_and_measure_their_complete_nonround_wide_surfaces as parent
P=parent.P

def ar(x):
    if isinstance(x,arb):return x
    return P.old.ar(x if isinstance(x,Q) else Q.from_float(float(x)))

def dnorm(v):
    a,b=parent.norm_bounds(v)
    return arb((a+b)/2,((b-a)/2).upper())

def lower(co,j,n):
    u=2*arb.pi()*j/n;c=u.cos();s=u.sin();coefs=[[ar(1),ar(0)]]
    for _ in range(1,co.shape[1]):
        a,b=coefs[-1];coefs.append([a*c-b*s,b*c+a*s])
    def z(i,der):
        p=co[i];ans=[ar(0) for _ in range(3)]
        for k,(c,s) in enumerate(coefs):
            for m in range(3):
                x=ar(p[k,m].real);y=ar(p[k,m].imag)
                ans[m]+=c*x-s*y if not der else -k*(s*x+c*y)
        return ans
    X,T,U=z(0,0),z(1,0),z(0,1)
    v=P.cross(U,T);w=dnorm(v)
    if not w>0:raise ArithmeticError('Singular marked lower Fourier station')
    return X,[a/w for a in v]

def disk(H,S,cut,h,j,n):
    u=2*arb.pi()*j/n
    z=cut.sin()*u.sin();d=(1-z*z).sqrt();b=(1-h*h*z*z).sqrt()
    t=(cut.tan()*u.cos()).atan()/h;c=t.cos();s=t.sin()
    # Squeeze the incomplete elliptic integral by monotone sums. Its
    # derivative is even and increases with the absolute latitude.
    v=abs(z);lo=ar(0);hi=ar(0);count=96
    for k in range(count+1):
        x=v*k/count;der=((1-h*h*x*x)/(1-x*x)).sqrt()
        if k<count:lo+=der
        if k>0:hi+=der
    E=arb(v*(hi+lo)/(2*count),abs(v*(hi-lo)/(2*count)).upper())
    if z<0:E=-E
    elif not z>=0:E=arb(0,abs(E).upper())
    return [S*h*d*s,S*E,H-S*h+S*h*d*c],[b*s,h*z,b*c]

def clip(poly,a,b,lim):
    out=[]
    for v,w in zip(poly,poly[1:]+poly[:1]):
        f=a*v[0]+b*v[1]-lim;g=a*w[0]+b*w[1]-lim
        if f<=0:out.append(v)
        if (f<0 and g>0) or (f>0 and g<0):
            t=f/(f-g);out.append((v[0]+t*(w[0]-v[0]),v[1]+t*(w[1]-v[1])))
    return out

def run(co,pose,h,o):
    ctx.prec=128;H,S,cut=map(ar,pose);h=ar(h);n=o['support_plane_samples']
    low=[lower(co,j,n) for j in range(n)]
    high=[disk(H,S,cut,h,j,n) for j in range(n)]
    B=1/(H/5);r=1/B;hard=Q(0)
    for (X,N),(Y,M) in zip(low,high):
        v=[b-a for a,b in zip(X,Y)];l=dnorm(v)
        if not l>0:continue
        lo=l.lower()
        for normal in (N,M):
            vcos=abs(P.dot(v,normal)/l).lower();theta=min(ar(1),max(ar(0),vcos)).asin()
            x=min((l.lower()/2).lower(),(theta/B).lower())
            lo+=x-(theta.sin()-(theta-B*x).sin())/B
            # The two paid windows must lie disjointly on the unknown shortest
            # geodesic. Each is bounded by the original chord divided by two.
        hard=max(hard,P.old.outward(lo,-1))
    output=[]
    for aux0 in o['auxiliary_radii_to_bound']:
        aux=ar(aux0);bound=Q(2);rad=Q(31,20);views=[]
        for axis,j in [(0,0),(1,n//4)]:
            poly=[(-bound,-bound),(bound,-bound),(bound,bound),(-bound,bound)]
            for X,N in low+high:
                p=N[axis];q=N[2];p0=Q.from_float(float(p.mid()));q0=Q.from_float(float(q.mid()))
                cost=P.dot(N,X)-aux+ar(bound)*(abs(p-ar(p0))+abs(q-ar(q0)))
                poly=clip(poly,p0,q0,P.old.outward(cost,1))
            if not poly:raise ArithmeticError('Empty necessary polygon for mirror centers')
            C0=low[j];C1=high[j]
            th0=C0[1][2].acos();th1=C1[1][2].acos();delta=th0-th1
            if not delta>0 or not C0[1][axis]>0 or not C1[1][axis]>0:raise ArithmeticError('Wrong mirror Gauss lift')
            rate=lambda V,t:V[0][axis]*t.cos()-V[0][2]*t.sin()
            endterm=rate(C0,th0)-rate(C1,th1)
            verts=[(ar(a),ar(b)) for a,b in poly];m=o['mirror_integral_cells']
            vals=[]
            for k in range(m+1):
                t=th1+delta*k/m
                peak=max((a*t.sin()+b*t.cos()).upper() for a,b in verts)
                # Central symmetry and the retained cylinder of radius .31
                # imply |X|<=1.55 when reach>=D/10. Thus h_C<=1.55-aux.
                vals.append(min(peak,ar(rad)-aux))
            integ=(delta/(2*m)).tan()*(vals[0]+vals[-1]+2*sum(vals[1:-1]))
            extra=ar(o['physical_return_extent']);fee=2*(r*(extra/r).asin()-extra)
            upper=P.old.outward(aux*delta+endterm+integ+fee,1)
            views.append(dict(axis=axis,vertices=len(poly),physical_length_upper=str(upper),same_angle_required_lower=str(hard),
                separated=bool(ar(hard)*(1-ar(Q(1,1000000))).sqrt()>ar(upper)*(1+ar(Q(1,1000000))).sqrt()),
                collar_length_allowance=str(P.old.outward(fee,1))))
        output.append(dict(auxiliary_radius=aux0,mirrors=views))
    return output
