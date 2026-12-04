"""Measure necessary full-quarter turning costs and two-sided balls at immutable wide-sphere marks."""
from fractions import Fraction as Q
from math import isqrt
import numpy as np
from scipy.optimize import minimize
import r938_lock_the_two_returned_wide_mirrors_and_enforce_every_signed_radius_and_quarter_chord_constraint as h
ax=h.ax


def at(c,t):
    while len(c)>1:c=[a+(b-a)*t for a,b in zip(c[:-1],c[1:],strict=True)]
    return c[0]


def fixed_arcs(data,cert,level):
    N=1<<level;L=Q(cert['exact_length']);old=[Q(k) for k in cert['original_knots']]
    if not all((x*N).denominator==1 for x in old):raise ArithmeticError('A true turn knot was skipped')
    turns=[[Q(k) for k in row] for row in cert['original_f']]
    pos=[[h.dyadic(t) for t in row['X']] for row in data['left']]
    theta=[h.dyadic(row['theta']) for row in data['left']];err=[Q(),Q()]
    phi=[[] for i in range(2)];cells=[]
    P=[[Q(t) for t in row] for row in cert['degree_eleven_p_controls']]
    if N%len(P):raise ValueError('Angular turning grid must contain the radius knots')
    dt=L/N
    for j in range(N+1):
        x=Q(j,N)
        span=min(len(P)-1,j*len(P)//N);y=len(P)*x-span;p=at(P[span],y)
        dp=at([(b-a)*11*len(P)/L for a,b in zip(P[span][:-1],P[span][1:],strict=True)],y)
        acc=at([(c-2*b+a)*110*len(P)**2/L**2 for a,b,c in zip(P[span][:-2],P[span][1:-1],P[span][2:],strict=True)],y)
        cells.append((p,dp,acc))
        for i in range(2):
            a,b=h.trig_mid(theta[i])
            cx=[Q(),Q(),pos[i][1]];cx[i]=pos[i][0]
            cn=[Q(),Q(),-a[0]];cn[i]=a[1]
            ex=[Q(),Q(),err[i]];ex[i]=err[i]
            en=[Q(),Q(),b];en[i]=b
            phi[i].append((cx,cn,ex,en))
            if j==N:continue
            f=ax.cubic_on(x,x+Q(1,N),old,turns[i]);angles=ax.primitive(f,theta[i],dt)
            theta[i]=angles[-1]
            deriv=3*max(abs(b-a) for a,b in zip(f[:-1],f[1:],strict=True))/dt
            step=dt/2
            for q in (Q(1,4),Q(3,4)):
                T,te=h.trig_mid(at(angles,q))
                err[i]+=step*te+step**3*(deriv+max(map(abs,f))**2)/24
                for k in range(2):pos[i][k]+=step*T[k]
    return phi,cells


def lower_norm(a,e):
    n=sum(max(Q(),abs(x)-d)**2 for x,d in zip(a,e,strict=True))
    scale=1<<68
    return Q(isqrt(n.numerator*scale**2//n.denominator),scale)


def upper_margin(x,y,r):
    pos,nor,pe,ne=x;v,nn,ve,ee=y
    d=[b-a for a,b in zip(pos,v,strict=True)];e=[a+b for a,b in zip(pe,ve,strict=True)]
    center=sum(a*b for a,b in zip(d,nor,strict=True));de=sum(abs(a)*s+(abs(b)+s)*t for a,b,s,t in zip(nor,d,e,ne,strict=True))
    # This rational numerator lower bound is positive only upon certified penetration.
    return 2*r*max(Q(),abs(center)-de)-sum((abs(a)+b)**2 for a,b in zip(d,e,strict=True))


def arrays(cloud):
    return tuple(np.array([[float(v) for v in row[k]] for row in cloud]) for k in (0,1))


def candidates(a,b,r,masked=False,count=12):
    X,N=arrays(a);Y,_=arrays(b);best=[]
    for k in range(0,len(X),40):
        D=Y[None]-X[k:k+40,None]
        Z=2*float(r)*abs(np.einsum('ijk,ik->ij',D,N[k:k+40]))-np.einsum('ijk,ijk->ij',D,D)
        if masked:
            i=np.arange(len(Z));Z[i,k+i]=-np.inf
        kkeep=min(count,Z.size);ids=np.argpartition(Z.ravel(),-kkeep)[-kkeep:]
        best+= [(float(Z.ravel()[i]),k+int(i//len(Y)),int(i%len(Y))) for i in ids]
    return sorted(best,reverse=True)[:count]


def transformed(pts,i,rad,z):
    sign=[1,1,z];sign[i]=rad
    return [([a*b for a,b in zip(x,sign,strict=True)],[a*b for a,b in zip(N,sign,strict=True)],px,pn) for x,N,px,pn in pts]


def balls(A,hard,radii,include_mirrors=True):
    out=[]
    def compare(tag,X,Y,same=False):
        for r in radii:
            pts=candidates(X,Y,r,same);rank=[(upper_margin(X[i],Y[j],r),i,j,s) for s,i,j in pts]
            lo,i,j,s=max(rank)
            out.append(dict(kind=tag,r=str(r),source_index=i,target_index=j,finite_ranking_score=s,
                penetration_lower_squared_units=str(lo),lower_float=float(lo),proved_for_stated_boxes=lo>0))
    for i in range(2):
        if include_mirrors:
            for j in range(2):
                for xy in (1,-1):
                    for zz in (1,-1):
                        compare(f'axis {i} to axis {j} with radial sign {xy} height sign {zz}',A[i],
                                transformed(A[j],j,xy,zz),i==j and xy==1 and zz==1)
        for name,cloud in hard:
            compare(f'axis {i} to {name}',A[i],cloud)
            compare(f'{name} to axis {i}',cloud,A[i])
    return out


def support_probes(A,pdata,B,stride):
    from flint import arb,ctx
    ctx.prec=115
    def ar(q):return arb(q.numerator)/q.denominator
    def cum(t):return t-t.sin()
    T=np.array([[0.,1.,0.],[-1.,0.,0.]])
    best=[];allrows=[]
    for j in range(0,len(pdata),stride):
        a,b=A[0][j],A[1][j];d=[y-x for x,y in zip(a[0],b[0],strict=True)];de=[x+y for x,y in zip(a[2],b[2],strict=True)]
        D=np.array(list(map(float,d)));p,v,_=pdata[j];ell=.5*np.pi*float(p);rate=np.hypot(float(B),float(v/p))
        def direction(uv):return np.array([np.cos(uv[0])*np.cos(uv[1]),np.sin(uv[0])*np.cos(uv[1]),np.sin(uv[1])])
        def eval_float(e):
            angle=np.arccos(np.clip(T@e,-1,1));frac=np.clip(.5+(angle[0]-angle[1])/(2*rate*ell),0.,1.)
            beta=np.maximum(0.,angle-rate*ell*np.array([frac,1-frac]))
            return float(e@D-ell+np.sum(angle-np.sin(angle)-beta+np.sin(beta))/rate),frac
        angle0=[np.arctan2(D[1],D[0]),np.arctan2(D[2],np.hypot(D[0],D[1]))]
        res=minimize(lambda uv:-eval_float(direction(uv))[0],angle0,method='Nelder-Mead',options={'maxiter':85,'xatol':1.e-8,'fatol':1.e-11})
        ef=direction(res.x);score,frac=eval_float(ef)
        # Freeze the separating direction and split. Floating optimization only chooses probes.
        eq=list(map(h.dyadic,ef));den=sum(ar(x)**2 for x in eq).sqrt();e=[ar(x)/den for x in eq]
        el=arb.pi()*ar(p)/2;k=(ar(B)**2+ar(v/p)**2).sqrt();a0=e[1].acos();a1=(-e[0]).acos()
        split=ar(h.dyadic(float(frac)));loss=arb(0)
        if not all(x.is_finite() for x in (a0,a1)):continue
        for angle,fr in ((a0,split),(a1,1-split)):
            # K is the largest admissible LATITUDE curvature. Use an upper bound for beta,
            # since g(t)=t-sin t is nondecreasing.
            u=angle-k*el*fr
            up=arb(0) if u<0 else u.upper() if u>0 else abs(u).upper()
            loss+=(cum(angle)-cum(up))/k
        proj=sum(ei*ar(q)-abs(ei)*ar(err) for ei,q,err in zip(e,d,de,strict=True))
        result=proj-el+loss;proved=result>0
        allrows.append(dict(station=j,material_fraction=j/(len(pdata)-1),score=score,
            normalised_direction=ef.tolist(),split=float(frac),lower=float(result.lower()),upper=float(result.upper()),certified_positive=bool(proved),
            signed_interval=str(result)))
    if not allrows:return dict(enclosed=0,proved=False)
    return dict(enclosed=len(allrows),proved=any(z['certified_positive'] for z in allrows),
        best=max(allrows,key=lambda q:q['lower']),rows=allrows)


def transverse_frame(A,pdata,B):
    """The endpoint difference of X_s after subtracting the known circular connection term."""
    pi_upper=Q(104348,33215);rows=[]
    for j,(p,v,acc) in enumerate(pdata):
        x,y=A[0][j],A[1][j]
        D=[b-a for a,b in zip(x[0],y[0],strict=True)]
        de=[b+a for a,b in zip(x[2],y[2],strict=True)]
        T=[x[1][2],-y[1][2],y[1][1]-x[1][0]]
        te=[x[3][2],y[3][2],y[3][1]+x[3][0]]
        ratio=v/p;R=[a-ratio*b for a,b in zip(T,D,strict=True)]
        er=[a+abs(ratio)*b for a,b in zip(te,de,strict=True)]
        K=-acc/p;M=(B-K/B)/2
        if abs(K)>B*B:
            gap=abs(K)-B*B
            rows.append(dict(station=j,excess=float(gap),kind='absolute intrinsic curvature exceeds B squared',lower=str(gap)));continue
        ell=pi_upper*p/2
        plain=lower_norm(R,er)-M*ell
        nrm=h.outward_sqrt(sum(z*z for z in R))
        if nrm==0:continue
        e=[z/nrm for z in R]  # rational vector of norm at most one
        lo=sum(a*b-abs(a)*c for a,b,c in zip(e,R,er,strict=True))
        Ndot=lambda row:abs(sum(a*b for a,b in zip(e,row[1],strict=True)))+sum(abs(a)*c for a,c in zip(e,row[3],strict=True))
        n0,n1=Ndot(x),Ndot(y);nbin=12
        # The minimum of the three affine upper estimates for |e.N| is concave.
        # Its value at a cell midpoint bounds the whole cell AVERAGE from above.
        av=Q()
        for l in range(nbin):
            t=Q(2*l+1,2*nbin)
            av+=min(Q(1),n0+B*ell*t,n1+B*ell*(1-t))/nbin
        bound=max(plain,lo-M*ell*av)
        rows.append(dict(station=j,fraction=j/(len(pdata)-1),excess=float(bound),lower=str(bound),
            kind='integrated transverse shape',unprojected_gap_lower=float(plain),normal_projection_average_upper=float(av)))
    return max(rows,key=lambda r:r['excess']) if rows else None
