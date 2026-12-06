"""Outward transfer enclosures for a finite-width C2 revolving collar and its clamped velocity fields."""
import json
import math
import sys
from pathlib import Path
from flint import arb, ctx

def q(a,b=1):return arb(a)/b

def rng(a,b):return a.union(b)

def mm(A,B):
    return [[sum((A[i][j]*B[j][k] for j in (0,1)),arb(0)) for k in (0,1)] for i in (0,1)]

I=[[arb(1),arb(0)],[arb(0),arb(1)]]

def eyeadd(A):
    return [[A[i][j]+I[i][j] for j in (0,1)] for i in (0,1)]

def comp(A,B):return [[A[i][j].union(B[i][j]) for j in (0,1)] for i in (0,1)]

def step5(t):return t**3*(10-15*t+6*t**2)

def up(x):return math.nextafter(float(x.upper()),math.inf)

def down(x):return math.nextafter(float(x.lower()),-math.inf)

def size(A,C):
    return [max(up(abs(A[i][0])*C+abs(A[i][1])),0) for i in (0,1)]

def expint(lo,hi,d):
    # (exp(ell*d)-1)/ell is increasing even at ell=0.
    def at(v):
        return d if v.is_zero() else (v*d).expm1()/v
    return rng(at(lo),at(hi))

def ramp_rates(high,low,ell0,ell1,pmu,balanced=False):
    # Q=w+(1-w/high)ell²/M, B=ell²/Q.
    # low is a box for w/high. Both ratios are monotone on each coordinate.
    wlo,wupper=max(arb(0),low.lower()),min(arb(1),low.upper())
    if balanced:
        def root(w,s):
            L=s*s/pmu
            d=(2*w-1)*(high-L)
            if s.is_zero():return (d+abs(d))/2
            return (d+(d**2+4*high*L).sqrt())/2
        return (rng(root(wlo,ell0),root(wupper,ell1)),
                pmu/high*rng(root(1-wupper,ell0),root(1-wlo,ell1)))
    def Q(w,s):return high*w+(1-w)*s*s/pmu
    def B(w,s):
        if w.is_zero(): return pmu
        return s*s/Q(w,s)
    return rng(Q(wlo,ell0),Q(wupper,ell1)),rng(B(wupper,ell0),B(wlo,ell1))

def exponential_step(m,s,Q,R,dt):
    # Entrywise Peano-Baker series evaluation with independent A(t) enclosures.
    k=m*m-1
    A=[[-k*s*dt,-m*m*Q*dt],[k*R*dt,m*m*s*dt]]
    # Scale the transition substep in a weighted max row norm to account
    # for very different two off-diagonal terms. The scale is only used in
    # the positive tail; all displayed powers use unscaled interval A.
    a=abs(A[0][1]).upper();b=abs(A[1][0]).upper()
    ratio=(b/a).sqrt() if a>0 and b>0 else arb(1)
    v=max((abs(A[0][0])+a*ratio).upper(),(abs(A[1][1])+b/ratio).upper())
    order=9
    err=(v**(order+1)*v.exp()/math.factorial(order+1)).upper()
    P=I;Z=I
    for j in range(1,order+1):
        P=mm(P,A);P=[[v/j for v in row] for row in P]
        Z=[[Z[i][j]+P[i][j] for j in (0,1)] for i in (0,1)]
    scales=[[1,1/ratio],[ratio,1]]
    return [[Z[i][j]+rng(-err*scales[i][j],err*scales[i][j]) for j in (0,1)] for i in (0,1)]

def certify(m,lo,hi,M,eta,parts,balanced=False,snapshots=None):
    s=rng(lo,hi);k=m*m-1; C=q(m*m,8)
    # A_n starts with U/(gamma ell^3),H. Next ell doubles, hence first row /8.
    P=I;maxima=[1.,1.]
    def update(step):
        nonlocal P,maxima
        P=mm(step,P)
        maxima=[max(a,b) for a,b in zip(maxima,size(P,C))]
    def flat(Q,R,d):
        b=expint(lo,hi,d)
        A=[[-k*s*b,-m*m*Q*b],[k*R*b,m*m*s*b]]
        # Include all intermediate positions on this constant-slope step.
        QP=mm(comp(I,eyeadd(A)),P)
        nonlocal maxima
        maxima=[max(a,b) for a,b in zip(maxima,size(QP,C))]
        update(eyeadd(A))
    d=(1-2*eta)/2;flat(arb(1),s*s,d)
    for j,rising in enumerate((False,True)):
        high=arb(4) if rising else arb(1)
        for j0 in range(parts):
            tlo=q(j0,parts);thi=q(j0+1,parts)
            if rising:u,v=step5(tlo),step5(thi)
            else:u,v=step5(1-thi),step5(1-tlo)
            # Endpoint construction is pinned to exact 0 and 1, and the
            # quintic is nondecreasing. Intersect only with its real range.
            u=max(u.lower(),arb(0));v=min(v.upper(),arb(1))
            Q,R=ramp_rates(high,rng(u,v),lo,hi,M,balanced)
            E=exponential_step(m,s,Q,R,eta/parts)
            # All intermediate fields, enclosed by replacing dt with [0,dt].
            Ef=exponential_step(m,s,Q,R,rng(arb(0),eta/parts))
            maxima=[max(a,b) for a,b in zip(maxima,size(mm(Ef,P),C))]
            update(E)
            if snapshots is not None:
                # True physical jet at this location of the largest single layer.
                if lo != hi: raise ArithmeticError('snapshot requires one scale')
                t=q(j0+1,parts)
                phi=step5(t) if rising else step5(1-t)
                dv=(30*t*t*(1-t)**2)/eta*(1 if rising else -1)
                q0,p0=ramp_rates(high,phi,lo,hi,M,balanced)
                if balanced:
                    L=hi**2/M
                    dk=2*dv*(high-L)
                    # R=(M/high)*Q(1-w,L); use an always positive denominator.
                    # Equivalently R_v=-d_v R²/(ell²+high R²/M).
                    Rprime=-dk*p0*p0/(hi**2+high*p0*p0/M)
                else:Rprime=-dv*(high-hi**2/M)*hi**2/q0**2
                pos=(d+eta*t) if not rising else (2*d+eta+eta*t)
                snapshots.append((P,pos,q0,p0,Rprime))
        if not rising:flat(s*s/M,M,d)
    sy=P[1][1]+rng(-C,C)*P[1][0]
    sx=(P[0][1]+rng(-C,C)*P[0][0])/8
    output=dict(mode=m,lo=down(lo),hi=up(hi),growth=down(abs(sy)),slope=up(abs(sx/sy)) if not sy.contains(0) else None,
                C=up(C),max_z=maxima[0],max_H=maxima[1],
                entries=[[str(P[i][j]/(8 if i==0 else 1)) for j in (0,1)] for i in (0,1)])

    return output,P

def natural(m,M,eta,parts,n,balanced):
    cone=rng(-q(m*m,8),q(m*m,8))
    history=[]
    for j in range(n,-1,-1):
        ell=q(1,8*2**j)
        snapshots=[] if j==0 else None
        incoming=cone
        _,mat=certify(m,ell,ell,M,eta,parts,balanced,snapshots)
        den=mat[1][1]+mat[1][0]*cone
        if den.contains(0):
            return dict(closed=False,stopped=j,history=history)
        # Monotonicity of the exact fractional linear map follows from
        # det(T)=exp(ell)/8. Use the same unknown in its two occurrences.
        def act(x):return (mat[0][0]*x+mat[0][1])/(8*(mat[1][0]*x+mat[1][1]))
        cone=rng(act(cone.lower()),act(cone.upper()))
        history.append([j,str(cone)])
    # At the next-scale boundary s=1/4 and H=1,
    # U=gamma (2ell)^3 * cone. Include the true physical r derivative.
    gamma=q(1,8) if balanced else q(1,4)
    U=gamma*q(1,4)**3*cone
    qend=gamma/16;rout=2*q(1,4).exp()
    U_r=(-(m*m-1)*U-m*m*qend)/rout
    H_r=((m*m-1)*U/qend+m*m)/rout
    peak=arb(0); where=None
    # H at the outer boundary is exactly one. The incoming normalization
    # multiplies every quantity by 1/den. Keep both signs in that interval.
    for P,y,Q,R,Rv in snapshots:
        z=(P[0][0]*incoming+P[0][1])/den
        r=2*(ell*(1+y)).exp(); physicalq=gamma*ell**2*Q
        a=(1+physicalq**2).sqrt()
        cur=(m*m-1)*z*Rv/(ell**2*r*r*a)
        candidate=abs(cur).lower()
        if candidate>peak:
            peak=candidate;where=[str(y),str(r),str(physicalq),str(cur)]
    return dict(closed=True,history=history,end_U=str(U),end_Ur=str(U_r),end_Hr=str(H_r),end_H=1,
                observed_absolute_meridian_curvature_derivative_lower=down(peak),witness=where)

def main(cfg,out):
    ctx.prec=110;out.mkdir(exist_ok=True,parents=True)
    ans=[];ellmax=q(1,8);eta=q(1,8);M=arb(cfg['contrast'])
    for m,balanced in [(m,b) for m in cfg['modes'] for b in (False,True)]:
        items=[];stack=[(arb(0),ellmax,0)]
        while stack:
            lo,hi,lev=stack.pop()
            a,_=certify(m,lo,hi,M,eta,cfg['ramp_parts'],balanced)
            if a['growth']>32 and a['slope'] is not None and a['slope']<m*m/8:
                items.append(a)
            elif lev<cfg['depth']:
                mid=(lo+hi)/2;stack.extend([(lo,mid,lev+1),(mid,hi,lev+1)])
            else:items.append(a)
        ok=all(z['growth']>32 and z['slope'] is not None and z['slope']<m*m/8 for z in items)
        res=dict(mode=m,balanced=balanced,ok=ok,boxes=len(items),worst_growth=min(z['growth'] for z in items),
                 maximum_cone_slope=max((z['slope'] if z['slope'] is not None else 1e30) for z in items),
                 max_inside_z=max(z['max_z'] for z in items),max_inside_h=max(z['max_H'] for z in items))
        if ok:
            res['true_end_direction']=natural(m,M,eta,cfg['ramp_parts'],cfg['natural_layers'],balanced)
            # H at the outer edge is one; the incoming height of the nth
            # layer has absolute value <= G^(-n-1). Outward conversions
            # above mean the following binary constants retain their sign.
            G=arb(float(res['worst_growth']));z=arb(float(res['max_inside_z']));h=arb(float(res['max_inside_h']))
            k=m*m-1;gamma=q(1,8) if balanced else q(1,4);qmax=gamma/16;an=(1+qmax*qmax).sqrt();rmin=arb(2)
            mp=15*M/(4*eta) if balanced else 15*4*M*M/(8*eta*ellmax**2)
            u=gamma*ellmax**3*z/G
            hr=(k*M*z/ellmax+m*m*h)/(G*rmin)
            A=k*z*mp/(rmin**2*ellmax**2*G)
            B=k*an*z*M/(rmin**2*ellmax*G)
            C=((m+k*qmax*qmax/m)*hr+(m*h/G+k*qmax*u/m)/rmin)/rmin
            res.update(whole_normalized_curvature_velocity_upper=up(max(A.upper(),B.upper())+C),
                       whole_normalized_velocity_derivative_upper=up((hr**2+((k*u/m+m*h/G)/rmin)**2).sqrt()))
        print('ALL_SCALE_CLAMPED_BENDING',json.dumps(res),flush=True)
        (out/f'all-scale-transfer-mode-{m}-{balanced}.json').write_text(json.dumps(items,indent=1)+'\n')
        ans.append(res)
    (out/'receipt.json').write_text(json.dumps(ans,indent=1)+'\n')
if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
