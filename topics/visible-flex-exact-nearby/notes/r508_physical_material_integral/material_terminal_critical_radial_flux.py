"""Recover radial jets on a physical material cell from its complete angular observations."""
import argparse
import hashlib
import json
import math
from pathlib import Path

import numpy as np

from material_terminal_moments import Bank

N=1062
mode=3*np.arange(355)
mass=np.where(mode==0,1.,.5)
UP=1+2e-8


def directed_sup(x):
    return float(x)*UP+1e-140


def spectral_bounds(block,median,k):
    fair=np.array([1.]+[2.]*708)
    ph=3*np.arange(709)
    delta=(abs(block[0]-median)+np.abs(block[1:]).sum(axis=0))@fair
    return np.r_[delta,[np.sum(fair*ph**float(j)*abs(median)) for j in range(k+1)]]*UP+1e-135


def original_coefficients(bank,a,b):
    js=[i for i,r in enumerate(bank.rows) if r[0][0]<b and r[0][1]>a]
    if not js or bank.rows[js[0]][0][0]>a or bank.rows[js[-1]][0][1]<b:
        raise ValueError('incomplete cubic coefficient window')
    j=next(i for i in js if bank.rows[i][0][0]<=(a+b)/2<=bank.rows[i][0][1])
    base=bank.data(j)[0,:4,:].copy()
    out=np.zeros((4,5))
    for i in js:
        t=bank.data(i)
        for s in range(4):
            bound=spectral_bounds(t[:,s],base[s],3)
            # The 4096 physical samples enclose the first 709 coefficients
            # through the 8.63 Dirichlet price. Include Fourier aliases and tail.
            bound[0]+=(8.63*bank.rows[i][0][s+2]+2e-14)*UP
            out[s]=np.maximum(out[s],bound)
    return out*UP,base[0]


def one(root,name):
    xs=list(root.rglob(name))
    if len(xs)!=1:raise ValueError(('expected single input',name,len(xs)))
    return xs[0]


def f_envelope(dat,a,b):
    p=one(dat,'negative-gauss-time-budgets.npz')
    if hashlib.sha256(p.read_bytes()).hexdigest()!='2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a':
        raise ValueError('different complete negative density')
    with np.load(p,allow_pickle=False) as z:
        if z['width_X'][0]!=0:raise ValueError('missing real physical circle')
        left,right=z['left'],z['right']
        v=(z['upper'][0]+1.885e-9)*UP
        if left[0]>a or right[-1]<b or not np.array_equal(left[1:],right[:-1]):
            raise ValueError('incomplete actual Gauss source')
        d=np.maximum(0,np.minimum(b,right)-np.maximum(a,left))
        return directed_sup(d@v),directed_sup(np.max(v[d>0]))


def trace(L):
    order=np.arange(len(L))
    choices=[math.sqrt(709)*L[0]]
    for e in range(-42,1):
        lam=2.**e
        energy=sum(math.comb(len(L)-1,j)*lam**j*L[j]**2 for j in order)
        dual=np.sum(1/(mass*(1+lam*mode**2)**(len(L)-1)))
        choices.append(math.sqrt(energy*dual)*UP)
    return directed_sup(min(choices))



def inverse_on_real_circle(fourier,variation,true_min):
    # Fourier moments of the positive reference multiplier; even and odd parity.
    # The unnormalized cosine/sine Galerkin matrices have no square-root factors.
    coeff=np.asarray(fourier,float)
    if coeff[0]<0:coeff=-coeff
    ngrid=8192;jmax=354;alpha=6.283185307179586/ngrid
    u=complex(1-alpha**2/2+alpha**4/24-alpha**6/720,alpha-alpha**3/6+alpha**5/120)
    roots=np.ones(ngrid,complex)
    for k in range(1,ngrid):roots[k]=roots[k-1]*u
    costs=[]
    for odd in (0,1):
        j=np.arange(odd,355);a,b=j[:,None],j[None,:]
        diff,summ=coeff[abs(a-b)],coeff[a+b]
        M=(diff+(-1)**odd*summ)*.5
        G=np.linalg.inv(M)
        I=np.eye(len(j))
        er=abs(I-M@G)+2e-13*((abs(diff)+abs(summ))@abs(G))+1e-250
        R=math.sqrt(er.sum(axis=0).max()*er.sum(axis=1).max())*UP
        floor=.5*(true_min-variation)
        if floor<=0:raise ArithmeticError('positive angular model floor')
        inverse_fee=math.sqrt(len(j))*R/floor
        modes=(roots.imag if odd else roots.real)[np.outer(np.arange(ngrid),j)%ngrid]
        sup=0.
        for first in range(0,ngrid,64):
            K=(modes[first:first+64]@G)@modes.T
            sup=max(sup,float(abs(K).mean(axis=1).max()))
        # Integral of |K|: the center rectangles cost (pi*jmax/N) times
        # the integral, by the L1 Bernstein inequality. In the outer angle
        # use a supporting linear functional at the maximizing angle.
        q=3.14159265359*jmax/ngrid
        fee=4e-11*abs(G).sum()+1e-196
        costs.append(directed_sup((sup+fee)/((1-q)*(1-q*q/2))+inverse_fee))
    T=max(costs)
    if T*variation>=.98:return None
    return directed_sup(T/(1-T*variation)),costs


def uniform_flux(hs,h,fp,intV,peakV,fpt,bounds,da,de,dd,E,D,V,At,Et,iw,u,T):
    P=8.;N=1062;E0=bounds[1,1:];D0=bounds[2,1:]
    U=[];H=hs[:3]+[hs[2]*N,hs[2]*N**2]
    Atheta=bounds[0,2]+P*2*N*da
    Etheta=E0[1]+P*2*N*de
    Dtheta=D0[1]+P*2*N*dd
    floor=1-2*T*da
    denom=floor-.5*h*T*N*P*de
    if denom<=0:return None
    for m in (0,1):
        # d^m of g=P fP-P(Eh_theta)-d P(E0 h). The operator to its
        # left is A_s^-1 P so the polynomial piece is measured before P.
        G=(min(P*N**m,math.factorial(m)/.005**m) if m else 1)*fp
        G+=E*H[m+1]+(Etheta*H[1]+Atheta*U[0] if m else 0.)
        G+=sum(math.comb(m+1,j)*E0[j]*H[m+1-j] for j in range(m+2))
        p=m+1
        smooth=sum(math.comb(p,k)*D0[k]*H[p+1-k] for k in range(p+1))
        angular=min(P*N**p*D*H[1],smooth+P*N**p*dd*H[1])
        if m:angular+=P*N**p*de*U[0]
        regular=angular+(P*N**m if m else 1)*V*H[0]
        rhs=2*H[m]/h+T*(2*G+(P*N**m if m else 1)*intV+.5*h*regular)
        U.append(directed_sup(rhs/(denom if m==0 else floor)))
    tt=directed_sup(T*((At+Etheta)*U[0]+2*E*U[1]+(Dtheta+Et)*H[1]+D*H[2]+V*H[0]+fpt+peakV))
    slots=[H[0],iw*U[0],iw*H[1],iw**2*(tt+u*U[0]),iw**2*(U[1]+u*H[1]),
           iw**2*(H[2]+u*U[0]),iw**2*U[0],iw**2*H[1]]
    return [directed_sup(v) for v in slots]


def estimate(bank,notes,dat,out):
    prices=json.loads(one(dat,'whole-element-prices.json').read_text())
    if len(prices)!=1 or prices[0]['element']!=2032:raise ValueError('wrong physical cell')
    rr=prices[0];hs=[directed_sup(v) for v in rr['continuous'][0]]
    # Read exact dyadic endpoints from the actual stored radial penalties.
    rad=one(dat,'penalties.bin')
    from material_terminal_load_budget import radial_file
    rd=radial_file(rad);a,b=map(float,rd[2032,:2]);length=b-a
    if length!=rr['width'] or a!=5.244888502563817:raise ValueError('wrong material clock')
    bounds,Acenter=original_coefficients(bank,a,b)
    fInt,fMax=f_envelope(dat,a,b)
    data=json.loads((notes/'2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json').read_text())
    rows=[r for l,u,r in zip(data['groups'][:-1],data['groups'][1:],data['upper']) if l<b and u>a]
    R=np.max(rows,axis=0)
    # This cell is inside the negative cut chi=1, and disjoint from the xi pulse.
    if not (4.68<a<b<6.2157 and len(rows)==1):raise ValueError('outside the compact negative cell')
    w,iw,u,kg=R[7]*1.000001,R[8]*1.000001,R[9]+1e-6,R[15]+1e-6
    wbmin=R[11]**(-2/3)
    W=(wbmin-2.0001e-6)*(1-1e-10);J=directed_sup(W**-1.5)
    dJ=directed_sup(1.5*W**-2.5*2.0001e-6)
    dA=directed_sup(J*.0000101+12.252*dJ)
    dE=directed_sup(J*.0000181+1.476*dJ)
    dD=directed_sup(J*.010301+8.207*dJ+J*fMax/.242)
    amin=(1/R[0]-dA)*(1-1e-10); invA=directed_sup(1/amin)
    Amax=directed_sup(R[12]+dA);E=directed_sup(R[13]+dE);D=directed_sup(R[14]+dD)
    V=directed_sup(2*w*w*kg*J+3*w*w*fMax*J/W)
    # Model derivatives are derivatives of the finite Fourier center.
    # In every input parity the derivative of the true multiplication error
    # on the Fourier space equals its commutator with d_theta.
    da=bounds[0,0]+dA;de=bounds[1,0]+dE;dd=bounds[2,0]+dD
    E0=bounds[1,1:]
    Ader=np.array([Amax]+[bounds[0,k+1]+(2*N)**k*da for k in range(1,3)])*UP
    Eder=np.array([E]+[E0[k]+(2*N)**k*de for k in range(1,3)])*UP
    Dtheta=directed_sup(bounds[2,2]+2*N*dd)
    # The exact R618 scalar response bounds retain the auxiliary and both gauges.
    et=1.85154e-12;aux=1.82656e-12+7.224e-20
    fp=directed_sup(1.934144*16*et)
    fv=directed_sup(188.511489*16*et+66*aux)
    intV=directed_sup(w*w*J*fInt+length*fv)
    peakV=directed_sup(w*w*J*fMax+fv)
    # W_tau=-2w(P X+A M), C_tau=M_theta+u(X-C)-K v_tau,
    # M_tau=X_theta-2uM+K v_theta. R608 pays the supplemental Hessian
    # change on physical .005; R567/R575 pay the original width .07158/3.
    X,M,C,P,S=8.217,1.476,12.252,1.54,.72
    wt=directed_sup(2*w*(P*X+S*M))
    ct=directed_sup(2.816/(.07158/3)+.0000181/.005+u*(X+C)+kg*w*P)
    mt=directed_sup(8.357/(.07158/3)+.010301/.005+2*u*M+kg*w*S)
    At=directed_sup(J*ct+1.5*Amax*wt/W)
    Et=directed_sup(J*mt+1.5*E*wt/W)
    fpt=directed_sup(et*(2501*w*w/math.sqrt(W)+.5*24.2*J*wt))
    # K_I A_t has inverse norm at most min(Amax/amin,1/(1-2*da/amin)).
    lower=max(amin/Amax,1-2*da*invA)*(1-1e-9)
    den=lower-.5*length*invA*N*de
    if min(den,amin)<=0:raise ArithmeticError(('insufficient local variation',den,amin))
    U=[];hs.append(directed_sup(N*hs[2]))
    for m in range(3):
        G=N**m*fp
        G+=sum(math.comb(m,j)*Eder[j]*hs[m-j+1] for j in range(m+1))
        G+=sum(math.comb(m+1,j)*E0[j]*hs[m+1-j] for j in range(m+2))
        G+=sum(math.comb(m,j)*Ader[j]*U[m-j] for j in range(1,m+1))
        R0=N*(D*hs[1]+(de*U[0] if m else 0))+V*hs[0]
        rhs=2*hs[m]/length+invA*(2*G+N**m*(intV+length*.5*R0))
        U.append(directed_sup(rhs/(den if m==0 else lower)))
    tt=directed_sup(invA*((At+Eder[1])*U[0]+2*E*U[1]+(Dtheta+Et)*hs[1]+D*hs[2]+V*hs[0]+fpt+peakV))
    vr=trace(U);mix=trace(U[1:]);ttSup=directed_sup(math.sqrt(709)*tt)
    slots=[hs[0],iw*vr,iw*hs[1],iw**2*(ttSup+u*vr),iw**2*(mix+u*hs[1]),
           iw**2*(hs[2]+u*vr),iw**2*vr,iw**2*hs[1]]
    report=dict(cell=2032,interval=[a,b],Amin=amin,fieldVariation=[da,de,dd],normGate=[lower,den],
                rawF=[fInt,fMax],L2TimeDerivatives=U,L2SecondTime=tt,realEight=[directed_sup(k) for k in slots],
                coefficientBounds=[Amax,E,D,V,At,Et],frozenAngularJets=bounds.tolist())
    ti=inverse_on_real_circle(Acenter,da,amin)
    if ti is not None:
        report['angularInverse']=ti
        real=uniform_flux(hs,length,fp,intV,peakV,fpt,bounds,da,de,dd,E,D,V,At,Et,iw,u,ti[0])
        if real is not None:
            report['directRealEight']=real
            report['realEight']=[min(x,y) for x,y in zip(report['realEight'],real)]
    out.mkdir(exist_ok=True,parents=True)
    (out/'material-flux-on-critical-cell.json').write_text(json.dumps(report)+'\n')
    print('MATERIAL_CRITICAL_RADIAL_FLUX',json.dumps(report),flush=True)


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('root',type=Path);cli.add_argument('notes',type=Path);cli.add_argument('out',type=Path)
    o=cli.parse_args();br=o.root/'banks'
    bank=Bank([br/f'material-eight-shard-{i}-47927124421/rows.bin' for i in range(24)],
              br/'ritz-clock.json',br/'directional-head.json')
    estimate(bank,o.notes,o.root,o.out)
