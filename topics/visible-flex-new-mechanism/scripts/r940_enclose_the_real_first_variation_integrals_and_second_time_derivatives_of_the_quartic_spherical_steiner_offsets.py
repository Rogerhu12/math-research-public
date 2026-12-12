"""Real-cell bounds on the first variations of area and total mean curvature, including their time derivatives."""
from fractions import Fraction
import numpy as np
from numba import njit
from flint import arb
import r940_refine_only_the_remaining_material_and_time_cells_of_the_balanced_sphere_and_test_actual_representative_contacts as previous

mass=previous.mass;dy=previous.dy


def fractions_controls(k,l,h):
    F=Fraction
    I=[[F(int(i==j)) for j in range(k)] for i in range(k)]
    def combine(weights):
        return [sum(x*y for x,y in zip(weights,col)) for col in zip(*I)]
    if k==3:
        V=[I[0],combine([F(1,2),F(1,2),2]),I[1]]
    else:
        V=[I[0],combine([F(3,4),F(1,4),1,-1,0]),combine([F(1,2),F(1,2),F(4,3),0,F(8,3)]),
           combine([F(1,4),F(3,4),1,1,0]),I[1]]
    def split(P,t):
        a=[P[0]];b=[P[-1]]
        while len(P)>1:
            P=[[(1-t)*x+t*y for x,y in zip(u,v)] for u,v in zip(P,P[1:])]
            a.append(P[0]);b.append(P[-1])
        return a,b[::-1]
    l,h=F(l),F(h)
    V=split(V,h)[0]
    if l:V=split(V,l/h)[1]
    out=[V]
    for _ in (1,2):
        scale=(len(V)-1)/(h-l)
        V=[[scale*(y-x) for x,y in zip(a,b)] for a,b in zip(V,V[1:])]
        out.append(V)
    return out


@njit
def hull(grid,der,n,scale,lo,hi):
    step=np.pi/n
    for i in range(n):
        for j in range(2*n):
            _,vals,_,_=mass.cell(grid,i,j,der,step,True)
            for k in range(6):
                lo[i,j,k]=min(lo[i,j,k],scale*(vals[k,0]-2e-8))
                hi[i,j,k]=max(hi[i,j,k],scale*(vals[k,1]+2e-8))


def real_bounds(fields,l,h,n,controls=fractions_controls):
    weights=controls(len(fields),l,h)
    rule=mass.WorldGrid.axes(None,2*n,False,False)
    groups=[]
    for block in weights:
        low=np.full((n,2*n,6),np.inf);high=np.full_like(low,-np.inf)
        for row in block:
            bound=sum(abs(v) for v in row)
            scale=1
            while bound>scale:scale*=2
            # Each original 16-by-16 node is within 2e-15 of its stored double.
            # The normalized row has l1 at most one. Its coefficient rounding and
            # up to nine products and their sums add <2e-14 to each source sample (all magnitudes <4).
            # Two interpolation matrices have row l1 <4, covered by the cell padding.
            w=np.array([float(v/scale) for v in row])
            nodes=np.einsum('i,iabc->abc',w,fields)
            grid=mass.grid(nodes,rule)
            hull(grid,mass.bounds(grid,n),n,scale,low,high)
        groups.append((low,high))
    umin=float(groups[0][0][:,:,0].min())
    if not umin>0:
        if n<384:
            print('REFINE THE REAL POSITIVE RECIPROCAL-RADIUS CELLS',n,umin,flush=True)
            return real_bounds(fields,l,h,2*n,controls)
        raise ArithmeticError(('unresolved positive reciprocal radius',n,l,h,umin))
    def sqr(v):
        a=v.lower();b=v.upper()
        lo=a if a>0 else (-b if b<0 else arb(0))
        hi=max(abs(a).upper(),abs(b).upper())
        return (lo*lo).union(hi*hi)
    M=arb(0);Mp=arb(0);Mpp=arb(0);App=arb(0)
    lo,hi=groups[0];ld,hd=groups[1];ldd,hdd=groups[2]
    for i in range(n):
        measure=arb.pi()/n*((arb.pi()*i/n).cos()-(arb.pi()*(i+1)/n).cos())
        for j in range(2*n):
            def interval(a,b):
                return arb(float(a)).union(arb(float(b)))
            u,g,hv,a,b,c=[interval(v,w) for v,w in zip(lo[i,j],hi[i,j])]
            up,gp,hp,ap,bp,cp=[interval(v,w) for v,w in zip(ld[i,j],hd[i,j])]
            upp=interval(ldd[i,j,0],hdd[i,j,0])
            sq=sqr(u)+sqr(g)+sqr(hv);assert sq>0 and u>0,(i,j,str(u),str(g),str(hv),str(sq))
            sq2=sqr(sq)
            u2=sqr(u);u3=(u.lower()**3).union(u.upper()**3)
            assert sq2>0 and u3>0
            ds=2*(u*up+g*gp+hv*hp)
            det=a*c-sqr(b);ddet=ap*c+a*cp-2*b*bp
            v1=a*g+b*hv;v2=b*g+c*hv
            q=g*v1+hv*v2
            dq=2*(gp*v1+hp*v2)+ap*sqr(g)+2*bp*g*hv+cp*sqr(hv)
            T=a+c-q/sq;Tp=ap+cp-(dq-q*ds/sq)/sq
            M+=measure*T/(2*u2)
            Mp-=measure*up*det/sq2
            Mpp-=measure*(upp*det+up*ddet-2*up*det*ds/sq)/sq2
            App-=measure*(upp*T+up*Tp-up*T*(3*up/u+ds/(2*sq)))/(u3*sq.sqrt())
    Epp=2*sqr(Mp)+2*M*Mpp-4*arb.pi()*App
    return [abs(Mpp).upper(),abs(Epp).upper()],[str(v) for v in (M,Mp,Mpp,App,Epp)]
