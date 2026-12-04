"""Choose a physical-arclength radius before solving for a new wide spatial annulus."""
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog
from flint import arb
import r938_compare_both_true_wide_latitude_shape_means_with_the_entire_gauss_profile_of_a_registered_clock as mean

phase=mean.phase
build=phase.gate.base.build


def elevate3(A):
    # A cubic Bernstein polynomial expressed in the quintic basis.
    from math import comb
    return np.stack([sum(comb(3,i)*comb(2,j-i)/comb(5,j)*A[i]
                         for i in range(max(0,j-2),min(3,j)+1)) for j in range(6)])


def design(controls, station, cap, length):
    S,H,theta,h,axis,_=cap
    ed=build.Edges(controls,Q(float(station)),length,S,theta)
    profile=build.Profiles(ed,[0.,.125,.32,.59,.83,1.],10.42)
    state=profile.initial()
    state[0]=0.
    state[0,::3]=1/length**2
    pl,pr=profile.terminal[1,:,0]
    right=float(mean.cap_mean(cap,1.,128).mid())
    left=-1.
    slope=(right-left)/(pr-pl)
    intercept=left-slope*pl
    B=min(5/H,3.30)
    size=profile.size
    constraints=[];upper=[]
    def bound(A,v,relaxed=False):
        rows=np.atleast_2d(A)
        constraints.append(np.column_stack((rows,np.full(len(rows),-float(relaxed)))))
        upper.append(np.broadcast_to(v,(len(rows),)))
    for i,A in enumerate(profile.B):
        ds=length*(profile.x[i+1]-profile.x[i])
        acc=elevate3(20*np.diff(A,n=2,axis=0)/ds**2)
        bound(-A,-.36);bound(A,1.5)
        # Z=constant+slope P and n=slope obey the signed mean transport identically.
        # These work constraints shape an interior target. The true hard means are tested separately.
        for sig in (-1,1):
            bound((sig*2*slope-B)*A+acc/B,-sig*intercept,True)
            bound(-B*A-acc/B,sig*intercept,True)
        bound(-acc-slope*slope*A,slope*intercept,True)
        bound(acc-9.7*A,0.);bound(-acc-9.7*A,0.)
    # A uniform penalty on physical jerk suppresses concentrated positive curvature.
    for i,A in enumerate(profile.B):
        ds=length*(profile.x[i+1]-profile.x[i])
        jerk=60*np.diff(A,n=3,axis=0)/ds**3
        bound(.045*jerk,0.,True);bound(-.045*jerk,0.,True)
    eq=np.concatenate([profile.eye[0],profile.eye[-1]])
    solve=linprog(np.r_[np.zeros(size),1.],A_ub=np.vstack(constraints),b_ub=np.concatenate(upper),
                  A_eq=np.column_stack((eq,np.zeros(6))),b_eq=profile.terminal[1].ravel(),
                  bounds=[(None,None)]*size+[(0,None)],method='highs')
    if not solve.success:raise ArithmeticError(solve.message)
    state[1]=solve.x[:-1]
    actual=mean.transport(profile,state,cap,Q(1,5),Q(0),5,5)
    return profile,state,dict(length=length,interior_mean_slope=float(slope),objective=float(solve.fun),
                              actual_signed_mean=actual)


def lower_by_phase(table,right,M,raw,scale,samples):
    # Every window coefficient is zero for this new constant physical arclength coordinate.
    # Reuse the identical set of capped angular slopes for cells with the same radius bound.
    br=min([arb(1),right.lower()]+[row[2].lower() for row in table])
    L=sum((d/al.sqrt() for d,al,_,_,_,_,_ in table),arb(0))
    if not L>br:raise ValueError('The opposite cap is too close for the disk calibration')
    # One uniform lower bound on each radial bin gives a smaller transverse integrand.
    bins=np.array_split(np.arange(len(table)),min(40,len(table)))
    weights=[sum((table[i][0]/table[i][1].upper().sqrt() for i in ix),arb(0)).lower() for ix in bins]
    radii=[min(table[i][2].lower() for i in ix) for ix in bins]
    gaps=[]
    for k,cost in enumerate(raw):
        delta=2*arb.pi()*max(0,k-1)/M
        cap=br if k<=1 else br*(delta/2).sin()/(delta/2)
        available=[]
        for j in range(samples):
            c=cap.lower()*phase.a(Q(j,samples-1))*(1-phase.a(Q(1,2**30)))
            val=c*delta+sum((ds*(1-(c/p)**2).sqrt() for ds,p in zip(weights,radii)),arb(0))
            available.append(val.lower())
        gaps.append((max(available)-phase.a(Q(cost,scale))).lower())
    site=min(range(len(gaps)),key=lambda k:float(gaps[k]))
    return bool(min(gaps)>0),str(min(gaps)),site
