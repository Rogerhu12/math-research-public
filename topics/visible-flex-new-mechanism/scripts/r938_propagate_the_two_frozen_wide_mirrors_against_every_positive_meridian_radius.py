"""Directed reachability of every C2 radius on two prescribed unit-speed mirror curves."""
from fractions import Fraction as Q
import math

from flint import arb
import r938_read_the_two_coupled_frames_and_the_registered_spin_from_the_saved_wide_mirror_boxes as frame

ar=frame.ar
DEN=1 << 46


def lower(x):
    if isinstance(x,Q):
        return Q((x.numerator*DEN)//x.denominator,DEN)
    if not x.is_finite():
        raise ArithmeticError('Finite outward rounding failed')
    n=math.floor(float(x.lower())*DEN)-2
    while not ar(Q(n,DEN))<x:
        n-=max(1,abs(n)//(1<<51))
    return Q(n,DEN)


def upper(x):
    return -lower(-x)


def pair(a,b):
    return lower(a),upper(b)


def hull(a,b):
    return ar(a).union(ar(b))


def cap(*boxes):
    return max(x[0] for x in boxes),min(x[1] for x in boxes)


def cubic(lo,hi,knots,c):
    a,b,x,y=[frame.deboor(knots,c,lo+(hi-lo)*i/3) for i in range(4)]
    u=27*b-8*a-y;v=27*x-a-8*y
    return a,(2*u-v)/18,(2*v-u)/18,y


def geom_fields(curves,angles,certificate):
    n=len(angles[0])-1;L=Q(certificate['exact_length']);h=L/n
    knots=list(map(Q,certificate['original_knots']))
    coeff=[list(map(Q,row)) for row in certificate['original_f']]
    if not all((v*n).denominator==1 for v in knots):
        raise ValueError('Every original turning break must lie on the directed grid')
    records=[];qp=[1/arb(2).sqrt(),arb(0),arb(0),-1/arb(2).sqrt()]
    for j in range(n):
        q=[];t=[];nu=[];theta=[];rates=[]
        for i in range(2):
            rate=cubic(Q(j,n),Q(j+1,n),knots,coeff[i])
            rates.append((min(rate),max(rate)))
            fmax=max(map(abs,rate));angular=ar(fmax*h/2)
            th=hull(angles[i][j][0],angles[i][j+1][0])+(-angular).union(angular)
            theta.append(th)
            sin,cos=th.sin(),th.cos()
            point=[arb(0),arb(0),arb(0)]
            for a in (i,2):
                x0,_,e0,_=curves[i][j];x1,_,e1,_=curves[i][j+1]
                point[a]=hull(min(Q(x0[a])-Q(e0[a]),Q(x1[a])-Q(e1[a]))-h/2,
                              max(Q(x0[a])+Q(e0[a]),Q(x1[a])+Q(e1[a]))+h/2)
            tangent=[arb(0),arb(0),cos];normal=[arb(0),arb(0),-sin]
            tangent[i]=sin;normal[i]=cos
            q.append(point);t.append(tangent);nu.append(normal)
        delta=lambda v:[b-a for a,b in zip(*v,strict=True)]
        D=delta(q)
        qrot=frame.qmul(frame.qmul(frame.qy(theta[0]+arb.pi()/2),qp),frame.qy(-theta[1]-arb.pi()/2))
        sig=[sg for sg in (-1,1) if all(max(sg*a,sg*b)>0 for a,b in rates)]
        records.append(dict(D=D,T=delta(t),N=delta(nu),heading=qrot,
                            signs=sig,H=min(max(abs(a),abs(b)) for a,b in rates),
                            floor=max(Q(),lower(frame.norm(D)*2/arb.pi()))))
    return records


def forward_upper(H,h,p0,v0):
    # Integral comparison with p'' <= H*p. Signed initial velocity is retained.
    p=p0;v=v0;out=[]
    for a in H:
        den=1-a*h*h/2
        if den<=0:raise ValueError('Refine the physical cells before this comparison')
        u=upper((p+h*max(v,0))/den);u=max(u,Q())
        out.append(u)
        p=upper(p+h*v+h*h*a*u/2)
        v=upper(v+h*a*u)
    return out


def initialize(rows,h,ends,B):
    p0,v0,p1,v1=ends
    H=[min(B*B,B*g['H']) for g in rows]
    rev=forward_upper(H[::-1],h,p1,-v1)[::-1]
    U=[min(a,b) for a,b in zip(forward_upper(H,h,p0,v0),rev,strict=True)]
    VA=upper(min(abs(v0),abs(v1))+sum(U[j]*H[j]*h for j in range(len(H))))
    n=len(rows)
    P=[(Q(),max(U))]*(n+1);V=[(-VA,VA)]*(n+1)
    P[0]=(p0,p0);P[-1]=(p1,p1);V[0]=(v0,v0);V[-1]=(v1,v1)
    acc=[(-upper(w*m),upper(w*m)) for w,m in zip(H,U,strict=True)]
    return H,U,P,V,acc


def all_times(P,V,A,h):
    l,u=A;lp,up=P;lv,uv=V
    return (lp+h*min(lv,0)+h*h*min(l,0)/2, up+h*max(uv,0)+h*h*max(u,0)/2)


def cell_ranges(j,rows,U,P,V,A,h):
    a,b=A[j]
    p=cap((rows[j]['floor'],U[j]),all_times(P[j],V[j],(a,b),h),
          all_times(P[j+1],(-V[j+1][1],-V[j+1][0]),(a,b),h))
    v=cap((V[j][0]+h*min(a,0),V[j][1]+h*max(b,0)),
          (V[j+1][0]-h*max(b,0),V[j+1][1]-h*min(a,0)))
    return p,v


def propagate(P,V,A,h):
    n=len(A)
    for forward in (True,False):
        step=1 if forward else -1
        for j in (range(n) if forward else reversed(range(n))):
            i=j if forward else j+1;k=i+step
            v0,v1=V[i] if forward else (-V[i][1],-V[i][0])
            a,b=A[j]
            P[k]=cap(P[k],pair(P[i][0]+h*v0+h*h*a/2,P[i][1]+h*v1+h*h*b/2))
            dv=(h*a,h*b) if forward else (-h*b,-h*a)
            V[k]=cap(V[k],pair(V[i][0]+dv[0],V[i][1]+dv[1]))
            if P[k][0]>P[k][1] or V[k][0]>V[k][1]:
                return dict(test='endpoint transport',station=k,p=list(map(str,P[k])),v=list(map(str,V[k])))
    return None


def box_parts(p,n):
    return [hull(p[0]+(p[1]-p[0])*j/n,p[0]+(p[1]-p[0])*(j+1)/n) for j in range(n)]


def curvature_excess(g,P,V,k,B,signed):
    # A high positive K can only tighten these tests: |D|<=quarter length.
    # The signed SU(2) center moves by at most the decrease in its ball radius.
    # Test each possible sign independently on an outward physical cell.
    if not g['signs']:return True
    alpha=arb.pi()/2;l=alpha*P
    b=ar(B);kr=ar(k);d=(b-kr/b)/2
    R=[t-V/P*x for t,x in zip(g['T'],g['D'],strict=True)]
    for sig in g['signs']:
        h=sig*(b+kr/b)/2
        first=[a+h*x for a,x in zip(g['N'],g['D'],strict=True)]
        if frame.opnorm(first,R)>d*l:continue
        tilt=P*h
        rate=frame.norm([tilt,V])
        if rate>0:
            a=alpha*rate/2
            sinc=a.sin()/rate
            q=[a.cos(),tilt*sinc,arb(0),V*sinc]
            ip=frame.dot(q,g['heading'])
            if signed and d*l<2*arb.pi() and (d*l/2).cos()>ip:continue
            if d*l<arb.pi() and (d*l/2).cos()>abs(ip):continue
            if P*d<1 and abs((arb.pi()*rate/2).cos())>(arb.pi()*P*d/2).sin():continue
            # The true endpoint frames have e0=ey, e1=-ex. At any test
            # curvature k <= the actual positive K their angular generators
            # still lie in the larger disk centered at sig*(B+k/B)/2.
            omega=rate/P
            U=a.sin()/omega
            V2=2*(a/2).sin()**2/(omega**2)
            eplus=(-1,1,0)
            delta=[dx-U*e-V2*(V/P*t-h*n) for dx,e,t,n in zip(g['D'],eplus,g['T'],g['N'],strict=True)]
            if frame.norm(delta)>frame.half_chord_error((B-k/B)/2,l):continue
        return False
    return True


def signed_cell(g,p,v,old,B,parts,iterations,signed):
    pl,pu=p;H=old
    if not g['signs']:return Q()
    if pl<=0:return H
    pc=box_parts(p,parts);vc=box_parts(v,parts)
    # First-column all-direction root is probed without division. This short
    # test uses the full-vector inequality even for a broad slope enclosure.
    def excludes(k):
        return all(curvature_excess(g,P,V,k,B,signed) for P in pc for V in vc)
    if not excludes(H):return H
    if excludes(Q()):return Q()
    l=Q();u=H
    for i in range(iterations):
        m=(l+u)/2
        if excludes(m):u=m
        else:l=m
    return upper(u)


def scalar_cell(g,p,v,B):
    # This column holds also on an indefinite latitude.
    if p[0]<=0:return None
    P=hull(*p);V=hull(*v)
    R=[t-V/P*x for t,x in zip(g['T'],g['D'],strict=True)]
    return lower(4*ar(B)*frame.norm(R)/arb.pi()-ar(B*B)*P)


def moments(A,h,v0,v1,p0,p1):
    # Test both signs of 1 and s-s_j without summing interval roundoff.
    n=len(A);L=n*h;m0=v1-v0;m1=L*v1-p1+p0
    pr=[]
    for idx in (0,1):
        ar0=[Q()];ar1=[Q()]
        for j,x in enumerate(A):
            ar0.append(ar0[-1]+h*x[idx]);ar1.append(ar1[-1]+(j+Q(1,2))*h*h*x[idx])
        pr.append((ar0,ar1))
    best=None
    def add(deficit,kind,station):
        nonlocal best
        if best is None or deficit>best[0]:best=(deficit,kind,station)
    add(m0-pr[1][0][-1],'positive constant',0);add(pr[0][0][-1]-m0,'negative constant',0)
    for j in range(n+1):
        t=j*h
        # Negative t-side coefficient uses the lower acceleration in the supremum.
        def weighted(k,left):
            a,b=pr[k];x=b[j]-t*a[j]
            return x if left else b[-1]-t*a[-1]-x
        req=m1-t*m0
        add(req-weighted(0,True)-weighted(1,False),'s minus station',j)
        add(weighted(1,True)+weighted(0,False)-req,'station minus s',j)
    return dict(lower=str(best[0]),value=float(best[0]),weight=best[1],station=best[2])



def endpoint_moment_boxes(P,V,A,h,ends,neach):
    # For every node and each of the two functionals k=1_{s<t}, (t-s)_+,
    # subtract an affine function through two proposed knots. Its integral
    # against p'' is fixed by the two boundary moments. The remaining positive
    # and negative parts are integrated exactly on four contiguous subranges.
    n=len(A);p0,v0,p1,v1=ends;L=n*h;m0=v1-v0;m1=L*v1-p1+p0
    sums=[]
    for z in (0,1):
        a=[Q()];b=[Q()]
        for j,k in enumerate(A):
            a.append(a[-1]+h*k[z]);b.append(b[-1]+(j+Q(1,2))*h*h*k[z])
        sums.append((a,b))
    def integral(i,j,index,x):
        aa,bb=sums[index]
        return bb[j]-bb[i]-x*(aa[j]-aa[i])
    def both(l,r,slope,root):
        if not slope:return (0,0)
        # root lies in [l,r]; the two intervals have opposite integrand signs.
        x=root*h
        low=integral(l,root,1,x)+integral(root,r,0,x)
        high=integral(l,root,0,x)+integral(root,r,1,x)
        return (slope*low,slope*high) if slope>0 else (slope*high,slope*low)
    for j in range(1,n):
        t=j*h
        left=sorted({j*k//neach for k in range(neach+1)})
        right=sorted({j+(n-j)*k//neach for k in range(neach+1)})
        for position,field in ((True,P),(False,V)):
            l,u=field[j];initial=p0+t*v0 if position else v0
            for a in left:
                phi=(j-a)*h if position else Q(1)
                for b in right:
                    if b==a:continue
                    k=-phi/((b-a)*h);offset=-k*b*h
                    v=initial+offset*m0+k*m1
                    z1,z2=both(0,j,(-1 if position else 0)-k,a)
                    z3,z4=both(j,n,-k,b)
                    l=max(l,v+z1+z3);u=min(u,v+z2+z4)
            field[j]=pair(l,u)
            if l>u:
                return dict(test='two endpoint moments at one interior station',
                            field='radius' if position else 'slope',station=j,bounds=[str(l),str(u)])
    return None

def contract(rows,L,ends,B,op,signed,checkpoint):
    n=len(rows);h=L/n
    H,U,P,V,A=initialize(rows,h,ends,B);positive_cap=H.copy()
    for it in range(op['passes']):
        found=endpoint_moment_boxes(P,V,A,h,ends,op['dual_directions_per_side'])
        if found:return found
        found=propagate(P,V,A,h)
        if found:return found
        stats=[];material=[]
        for j,g in enumerate(rows):
            p,v=cell_ranges(j,rows,U,P,V,A,h)
            if p[0]>p[1] or v[0]>v[1]:
                return dict(test='cell transport',cell=j,p=list(map(str,p)),v=list(map(str,v)))
            k=signed_cell(g,p,v,positive_cap[j],B,op['parts'],op['bisect_steps'],signed)
            positive_cap[j]=min(k,positive_cap[j]);w=scalar_cell(g,p,v,B)
            lo=max(A[j][0],lower(-positive_cap[j]*p[1]))
            if w is not None:lo=max(lo,w)
            a,b=cap(A[j],(lo,upper(H[j]*p[1])))
            if a>b:return dict(test='empty acceleration interval',cell=j,bounds=[str(a),str(b)])
            A[j]=(a,b);U[j]=min(U[j],p[1]);stats.append(k);material.append((p,v))
        m=moments(A,h,ends[1],ends[3],ends[0],ends[2])
        checkpoint(it,P,V,A,material,positive_cap,m)
        if Q(m['lower'])>0:return dict(test='two exact endpoint moments',**m)
    return None
