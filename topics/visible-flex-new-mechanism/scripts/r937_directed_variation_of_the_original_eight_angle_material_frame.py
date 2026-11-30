"""Fixed R937 radial coframes and first-order error bounds for an actual two-coordinate update."""
from fractions import Fraction as Q
from functools import lru_cache
from r894_certified_mass_energy_on_registered_tangent_boxes import interval
from r937_two_real_hard_rim_chords_on_the_original_eight_angle_metric import FROZEN,LEFT,RIGHT,mesh,T,tensor_data

@lru_cache(maxsize=512)
def frame(a,b,patch):
    (E,F,G),(dE,dF,dG),m=tensor_data(FROZEN,patch,a,b);D=G.sqrt()
    h=F/D;dD=dG/(2*D);dh=(dF-h*dD)/D;dm=(dE-2*h*dh)/(2*m)
    return (m,h,D),(dm,dh,dD)

def norm(z):
    return sum(x.sq() for x in z).sqrt().hi

def times_inverse(v,old):
    u,f,d=v;m,h,D=old
    return (u/m,(f-d*h/D)/m,d/D)

def difference(a,b):return tuple(x-y for x,y in zip(a,b,strict=True))

def envelope(t,delta,jet_budget,depth=3):
    t,delta,j=map(Q,(t,delta,jet_budget))
    if not LEFT<=t<=RIGHT or min(delta,j)<0:raise ValueError('invalid true-frame trust bounds')
    side='bridge' if t<=T else 'return';base,slope=frame(t,t,side)
    sl=norm(times_inverse(slope,base))
    if not delta:return dict(k=0,omega=0,slope=sl,error=0,gram_error=0,complete=True,cells=0)
    lo=max(LEFT,t-delta);hi=min(RIGHT,t+delta)
    cuts=sorted({lo,hi,*[x for x in mesh() if lo<x<hi]})
    k=Q(0);omega=Q(0);cells=0
    for a,b in zip(cuts[:-1],cuts[1:],strict=True):
        patch='bridge' if b<=T else 'return'
        pieces=[(a,b,0)]
        while pieces:
            l,r,n=pieces.pop()
            try:
                w,dw=frame(l,r,patch)
                u=norm(times_inverse(difference(w,base),base))
                v=norm(times_inverse(difference(dw,slope),base))
            except (ArithmeticError,ZeroDivisionError,ValueError):
                if n>=depth:return dict(complete=False,unresolved=[str(l),str(r)],cells=cells)
                mid=(l+r)/2;pieces.extend(((l,mid,n+1),(mid,r,n+1)));continue
            k=max(k,u);omega=max(omega,v);cells+=1
    e=delta*omega+k*j
    return dict(k=k,omega=omega,slope=sl,error=e,gram_error=2*(1+j+delta*sl)*e+e*e,complete=True,cells=cells)

def actual_update_box(t,chart):
    """Angle-uniform rational bound for the specified finite material coefficients, at this radial label."""
    span=RIGHT-LEFT;x=(t-LEFT)/span;vals=[Q(0),Q(0)];dv=[[Q(0),Q(0)],[Q(0),Q(0)]]
    co=chart.co.reshape(len(chart.basis.bands),len(chart.basis.k),2)
    for (l,r),cc in zip(chart.basis.bands,co,strict=True):
        if not l<x<r:continue
        z=(x-l)/(r-l);h=4*z*(1-z);v=h**3;dx=abs(3*h*h*(4-8*z)/(r-l))
        for k,row in zip(chart.basis.k,cc,strict=True):
            for i in range(2):
                c=abs(Q.from_float(float(row[i])));vals[i]+=v*c
                dv[i][0]+=dx*c;dv[i][1]+=int(k)*v*c
    # Undo the normalized radial coordinate on both material axes.
    dv[0][1]*=span;dv[1][0]/=span
    (m,h,D),_=frame(t,t,'bridge' if t<=T else 'return')
    mag=lambda q:max(abs(q.lo),abs(q.hi))
    a=[[mag(m),Q(0)],[mag(h),mag(D)]]
    b=[[mag(interval(1)/m),Q(0)],[mag(h/(m*D)),mag(interval(1)/D)]]
    # The entrywise sum bounds the Frobenius and operator norms.
    j=sum(a[i][k]*dv[k][l]*b[l][h] for i in range(2) for h in range(2) for k in range(2) for l in range(2))
    return vals[0]*span,j
