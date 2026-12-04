"""Select a genuinely new rotational profile from one stored material world and both exact donor jets."""
import numpy as np
from fractions import Fraction as F
from math import comb
from scipy.optimize import linprog
import r938_clamp_the_rotational_radius_to_both_exact_wide_donor_jets_and_certify_the_complete_gauss_budget as core

ar=core.ar


def basis(x,n):
    x=np.asarray(x);return np.stack([comb(n,j)*x**j*(1-x)**(n-j) for j in range(n+1)],axis=-1)


def mid(c):return np.array([float(x.mid()) for x in c])


def first_form(W):
    T,U=W[1],W[2]
    return np.sum(T*T,axis=-1),np.sum(T*U,axis=-1),np.sum(U*U,axis=-1)


def read_metric(form,A,Q):
    E,F,G=form
    e=E/A[:,None];g=G/Q[:,None];f=F/np.sqrt((A*Q)[:,None])
    a=(e+g)/2;d=np.hypot((e-g)/2,f);lo=a-d;hi=a+d
    err=np.maximum(hi-1,1-lo)
    k=np.unravel_index(int(np.argmax(err)),err.shape)
    return dict(worst=float(err[k]),radial_and_angular_index=[int(s) for s in k],
        lower_eigen=float(lo.min()),upper_eigen=float(hi.max()),rms=float(np.sqrt(np.mean((e-1)**2+2*f**2+(g-1)**2))))


def terminal_base(left,right,L,n):
    def squared(j):
        p,v,h=j
        return [p*p,2*p*v,2*(v*v+p*h)]
    C=core.elevate(core.hermite(squared(left),squared(right),L),n)
    return [ar(1)]*(n+1),C


def soft_selection(x,I,A0,Q0,L,op):
    n=len(A0)-1;E,Fv,G=I;M=basis(x,n);rawA,rawQ=mid(A0),mid(Q0)
    na=n-5;inner=M[:,3:-3]
    # The paired vertical mirrors supply both mixed signs at the same station.
    aa=[];qq=[];lower=[];upper=[]
    ref=np.maximum(M@rawQ,.12)
    for angle in np.linspace(0.,np.pi/2,op['directions']):
        v=np.cos(angle);w=np.sin(angle)/np.sqrt(ref)
        residual=v*v*E+w[:,None]**2*G;margin=2*abs(v*w[:,None]*Fv)
        aa.extend(v*v*inner);qq.extend(w[:,None]**2*inner)
        lower.extend((residual+margin).max(axis=1))
        upper.extend((residual-margin).min(axis=1))
    X=np.column_stack((np.asarray(aa),np.asarray(qq)))
    gbase=np.concatenate([np.cos(theta)**2*(M@rawA)+np.sin(theta)**2/ref*(M@rawQ)
                        for theta in np.linspace(0.,np.pi/2,op['directions'])])
    lower=np.asarray(lower);upper=np.asarray(upper)
    if min(lower.min(),upper.min())<=0:raise ValueError('A reference Rayleigh direction is nonpositive')
    V=np.eye(n+1)[:,3:-3];Z=np.zeros_like(V)
    blocks=[];limits=[]
    # Derivative controls are working smoothness restrictions on the proposed correction.
    for side,factors in enumerate((op['lapse_squared_control_trust'],op['radius_squared_control_trust'])):
        H=np.column_stack((V,Z)) if side==0 else np.column_stack((Z,V))
        for order,b in enumerate(factors):
            blocks.extend([H,-H]);limits.extend([np.full(H.shape[0],b),np.full(H.shape[0],b)])
            H=(n-order)*np.diff(H,axis=0)/L
    H=np.vstack(blocks);b=np.concatenate(limits)
    # A feasibility bisection with l1 control minimization. Every accepted profile later
    # undergoes a fresh full physical Rayleigh read and entire-interval curvature certificate.
    sz=2*na;zero=np.zeros_like(X);zeros=np.zeros_like(H);ID=np.eye(sz)
    lhs=np.vstack((np.column_stack((-X,zero)),np.column_stack((X,zero)),np.column_stack((H,zeros)),
                   np.column_stack((ID,-ID)),np.column_stack((-ID,-ID))))
    bounds=[(-op['control_box'],op['control_box'])]*sz+[(0.,op['control_box'])]*sz
    objective=np.r_[np.zeros(sz),np.ones(sz)];out=[];best=None
    hi=max(.98,float(np.max(lower/gbase-1))+.03,float(np.max(1-upper/gbase))+.03);lo=0.
    for i in range(op['bisections']):
        e=hi if i==0 else (lo+hi)/2
        # When eps>=1 the lower metric inequality places no positive upper limit.
        up=upper/(1-e) if e<1 else np.full(X.shape[0],1e3)
        rhs=np.r_[gbase-lower/(1+e),up-gbase,b,np.zeros(2*sz)]
        sol=linprog(objective,A_ub=lhs,b_ub=rhs,bounds=bounds,method='highs',options={'time_limit':op['lp_seconds']})
        out.append(dict(eps=float(e),status=int(sol.status),rows=len(rhs),message=str(sol.message)))
        if sol.success:
            best=sol.x[:sz].copy();hi=e
        else:
            if i==0:break
            lo=e
    return best,out


def certified_candidates(left,right,L,state,op):
    n=op['bernstein_degree'];A0,Q0=terminal_base(left,right,L,n);sz=n-5
    I=first_form(state['material']);best,log=soft_selection(state['x'],I,A0,Q0,float(L.mid()),op)
    if best is None:best=np.zeros(2*sz)
    out=[];profiles=[]
    for alpha in op['physical_profile_fractions']:
        coeff=alpha*best;A=A0.copy();P=Q0.copy()
        for j in range(sz):
            A[3+j]+=ar(F(float(coeff[j])));P[3+j]+=ar(F(float(coeff[sz+j])))
        verdict=core.gauss(A,P,L,op['gauss_limit'],op['bernstein_depth'])
        pm=mid(P);am=mid(A);M=basis(state['x'],n)
        row=dict(fraction=alpha,certificate=verdict,work_coefficients=coeff.tolist(),degree=n)
        if verdict[-1] and min(M@pm)>0 and min(M@am)>0:
            row['coarse']=read_metric(I,M@am,M@pm)
        out.append(row);profiles.append((A,P))
    return profiles,out,log


def scalar_window(A,Qc,L,left,right,B,hard,pieces):
    # Each material ring has P=sqrt(Qc); P varies independently of the lapse sqrt(A).
    P1=core.derivative(Qc,L);P2=core.derivative(P1,L);A1=core.derivative(A,L)
    cells=[(A,Qc,P1,P2,A1)]
    for _ in range(pieces):
        vals=[]
        for k in cells:
            h=[core.moments.old.split(v) for v in k]
            vals.extend(([q[t] for q in h] for t in range(2)))
        cells=vals
    width=L/len(cells);TV=[];TVlo=[];rows=[];length=ar(0)
    for k in cells:
        a,q,d,dd,da=map(core.moments.span,k)
        if not (a>0 and q>0):raise ValueError('Unresolved positive invariant')
        p=q.sqrt();pt=d/(2*p);K=-(2*a*q*dd-a*d*d-q*d*da)/(4*a*a*q*q)
        length+=width*a.sqrt();TV.append(width*abs(pt).upper())
        TVlo.append(abs(k[1][-1].sqrt()-k[1][0].sqrt()).lower());rows.append((K,p,pt))
    # The shoulder starts on a convex planar waist, P grows from one. The exact
    # positive Smyth disk has |mean(P ell)|=p*c/Pscale at the marked terminal ring.
    left_abs=ar(1)+B*(left[0]-1);right_abs=right
    left_sum=ar(0);right_sum=sum(TV);excess=[];upper=[]
    # Enclose the upper envelope at both ends of a cell. Subtracting an upper estimate
    # from a genuine lower bound yields a sound positive-excess obstruction only.
    for j,(K,p,_) in enumerate(rows):
        left_sum+=TV[j]
        cap=min((left_abs+B*left_sum).upper(),(right_abs+B*right_sum).upper())
        caplo=min((left_abs+B*sum(TVlo[:j])).lower(),(right_abs+B*sum(TVlo[j+1:])).lower())
        upper.append(core.moments.old.upper(p.upper()*max(ar(0),K.upper())-B*caplo))
        if K>0:excess.append(core.moments.old.lower(p*K-B*cap))
        right_sum=sum(TV[j+1:])
    return dict(whole_length=rim_bounds(length),total_variation_upper=core.moments.old.upper(sum(TV)),
        greatest_lower_positive_mean_violation=max(excess,default=None),whole_positive_mean_envelope_excess_upper=max(upper),hard_registered_max_chord_upper=hard,
        registered_length_room_lower=core.moments.old.lower(length-ar(F(hard))))


def rim_bounds(v):return core.rim.bounds(v)


def boundary_distance(z):
    grid=128;diff=[]
    for row1,row0 in zip(z['original_right'][0],z['original_left'][0],strict=True):
        diff.append([(ar(F(float(x.real)))-ar(F(float(y.real))),ar(F(float(x.imag)))-ar(F(float(y.imag)))) for x,y in zip(row1,row0,strict=True)])
    dd=sum(m*m*sum(abs(a)+abs(b) for a,b in row) for m,row in enumerate(diff))
    largest=ar(0);low=0.
    for j in range(grid):
        x=[ar(0)]*3
        for m,row in enumerate(diff):
            u=2*arbpi()*F(j*m,grid).numerator/F(j*m,grid).denominator
            co,si=u.cos(),u.sin()
            for d,(a,b) in enumerate(row):x[d]+=a*co-b*si
        norm=sum(v**2 for v in x).sqrt()
        largest=core.moments.span([largest,norm]);low=max(low,core.moments.old.lower(norm))
    return low,core.moments.old.upper(largest+dd*(2*arbpi()/grid)**2/8)


def arbpi():
    from flint import arb
    return arb.pi()
