"""Validate exact restoration of all six endpoint pose values by three small physical turn changes on each mirror."""
from fractions import Fraction as F
import numpy as np

import r938_check_the_signed_quarter_rotation_and_the_entire_joint_world_chord_of_the_new_spindle_profile as test

P=test.P
data=test.data
ar=test.ar


def arrays(v):
    return [[F.from_float(float(x)) for x in row] for row in v]


def profile_integrals(knot,center,cols,c,w,start,n):
    """Enclose the endpoint map and its three-by-three derivative at zero."""
    tc=F(start[0]);q0=[ar(k) for k in start[1:]];T=[F(0)]*3
    G=[[ar(0) for _ in T] for _ in range(2)]
    A=[F(0)]*3
    for j,h in enumerate(y-x for x,y in zip(knot[:-1],knot[1:],strict=True)):
        mul=P.product(w[j:j+2],c[j:j+2])
        ff=P.product(mul,center[j:j+2]);der=[P.product(mul,col[j:j+2]) for col in cols]
        for f,g1,g2,g3 in zip(*(data.divide(z,n) for z in (ff,*der)),strict=True):
            turn=P.integral(f,tc,h/n);tc=turn[-1]
            phi=[P.integral(g,t,h/n) for g,t in zip((g1,g2,g3),T,strict=True)]
            T=[row[-1] for row in phi];A=[max(a,max(map(abs,row))) for row,a in zip(phi,A,strict=True)]
            q0=data.advance(q0,turn,f,h/n)
            deg=test.fr.bounds(turn);N=[deg.cos(),-deg.sin()]
            for k,r in enumerate(phi):
                e=ar(h/n)*test.fr.bounds(r)
                for i in (0,1):G[i][k]+=e*N[i]
    return [ar(tc),*q0],[[ar(x) for x in T],*G],A


def root_box(E,J,A,L):
    # J(0) should be close to I by the preparatory right inverse but no
    # preconditioner accuracy is assumed in either directed inequality.
    gap=max(abs(z).upper() for z in E)
    lip=max(sum(abs(x-ar(int(i==j))).upper() for j,x in enumerate(row)) for i,row in enumerate(J)).upper()
    growth=ar(L*sum(A)**2)
    for k in range(62,11,-1):
        r=F(1,1<<k);rr=ar(r);bound=(lip+rr*growth).upper()
        if bound<1 and gap+rr*bound<rr:
            return r,dict(radius=str(r),endpoint_residual_upper=str(gap),base_jacobian_defect=str(lip),
                contraction_upper=str(bound),self_mapping_slack=str((rr-gap-rr*bound).lower()))
    return None,dict(endpoint_residual_upper=str(gap),base_jacobian_defect=str(lip),hessian_bound=str(growth))


def validate_endpoints(movement,raw,ref,controls,n=48):
    from r938_move_the_registered_mirror_frames_and_world_chords_on_the_same_103_coefficient_spindle_radius import Grid
    import json
    # Freeze the selected central physical coefficient at every original knot.
    old=json.loads(str(raw['rational_radius_definition']))
    new={**raw,'coefficients':raw['coefficients'].copy()}
    count=len(raw['spans'])
    new['coefficients'][count:3*count]=movement.actual_nodes(controls)[:,::2].ravel()
    k,b,c,w,_=test.expand(new,old);_,bo,_,_,_=test.expand(raw,old)
    edges=k[::2];g=Grid(movement,6,10);_,_,jac=g.positions(controls)
    target=json.loads(str(raw['data']))['ports'][0];matches=[];saved=[];ranges=[]
    for i in (0,1):
        m=movement.m
        J=jac[-1,i*3:i*3+3,i*m:(i+1)*m]
        inv=np.linalg.pinv(J,rcond=1.e-12)
        dc=movement.bcols[i,::2,1:]@inv
        if np.max(abs(dc[[0,1,-2,-1]]))>0:raise ValueError('An end adjustment altered a hard open interval')
        # Store the dyadic quantities actually used. Their rational midpoints
        # enter the requested halfspan representations without float rounding.
        coarse=arrays(dc.T)
        def twice(x):
            z=[]
            for a,d in zip(x[:-1],x[1:],strict=True):z.extend((a,(a+d)/2))
            return z+[x[-1]]
        cols=[twice(z) for z in coarse]
        zero=[[F(0)]*len(k)]*3
        start=[P.fraction(target[i]['angle']),*(P.fraction(x) for x in target[i]['position'])]
        got,J0,A=profile_integrals(k,b[i],cols,c[i],w,start,n)
        want,_,_=profile_integrals(k,bo[i],zero,c[i],w,start,n)
        # The terminal heading difference itself is an exact rational integral.
        E=[a-d for a,d in zip(got,want,strict=True)]
        rad,info=root_box(E,J0,A,k[-1]);info.update(endpoint_difference=list(map(str,E)),heading_generator_bounds=list(map(str,A)))
        if rad is None:return dict(valid=False,curves=matches+[info]),None
        tbound=rad*sum(A)
        spread=[rad*sum(abs(u) for u in z) for z in zip(*cols,strict=True)]
        ranges.append((tbound,spread))
        info.update(max_angle_change=str(tbound),max_position_change=str(k[-1]*tbound))
        matches.append(info);saved.append(dc.copy())
    # All unchanged radial pieces remain common; theta and all dS corrections
    # vanish on the initial collar and do not depend on an ambient pose choice.
    return dict(valid=True,curves=matches,global_angle_change_sum=str(sum(v[0] for v in ranges))), (k,b,c,w,ranges,saved)


def propagate_bounds(system,ref,B,cells,raw_margins,axis_radius_upper,H):
    """Transfer shape and coupled frame/Spin bounds to every exact root in the two boxes."""
    k,b,c,w,ranges,_=system;D=sum(z[0] for z in ranges);L=k[-1];B=F(B)
    a=list(map(F,ref['a']));p,v=F(ref['p0']),F(ref['v0'])
    minrad=None;minell=None;minmult=None
    for j,h in enumerate(y-x for x,y in zip(k[:-1],k[1:],strict=True)):
        acc=P.product(P.product(w[j:j+2],c[0][j:j+2]),P.product(c[1][j:j+2],a[j:j+2]))
        V=P.integral(acc,v,h);pp=P.integral(V,p,h);p,v=pp[-1],V[-1]
        if min(pp)<=0:raise ValueError('Positive Bernstein radius required for outward factor bounds')
        for i in (0,1):
            radius=ranges[i][1][j:j+2];lo=[u-d for u,d in zip(b[i][j:j+2],radius,strict=True)]
            hi=[u+d for u,d in zip(b[i][j:j+2],radius,strict=True)]
            ml=min(lo);minmult=ml if minmult is None else min(minmult,ml)
            if ml<=0:raise ValueError('Endpoint correction could reverse a physical turn')
            wc=P.product(w[j:j+2],c[i][j:j+2]);f=P.product(list(map(abs,wc)),hi)
            g=B-max(f);minrad=g if minrad is None else min(minrad,g)
            pb=P.product(pp,lo);N=P.product(a[j:j+2],c[1-i][j:j+2])
            N=P.product(N,[F(1)]*(len(pb)-len(N)+1));g=min(B*x-abs(y) for x,y in zip(pb,N,strict=True))
            minell=g if minell is None else min(minell,g)
    # A change of physical mirror heading by d changes its frame by at most d in spectral norm;
    # each world position changes by <=L*d.  |J(+/-h)|<=h and |k|<=h/2.
    pmin=min(z[3][0].lower() for z in cells);eta_max=ar(0)
    for row in cells:
        P0,V0,acc=row[3];K=-acc/P0
        for cc in (ar(0),(ar(B)+K/ar(B))/2):
            eta_max=max(eta_max,test.fr.norm([P0*cc,V0]).upper())
    # Below x=1 use (1-sinc x)/x² >=19/120; above it, |sinc x|<=sin(1)<.85.
    h=test.arb.pi()/4
    rho=min((h*ar(F(19,120)).sqrt()).lower(),(ar(1-F(85,100)**2).sqrt()/max(ar(1),eta_max)).lower())
    joint=(ar(D)*(1+((ar(L)/pmin+3*h/2)/rho)**2).sqrt()).upper()
    spin=(ar(D)/2).upper()
    transferred={}
    for name,datum in raw_margins['whole'].items():
        z=test.arb(datum['lower'])-(joint if name.endswith('_coupled') else spin)
        transferred[name]=str(z.lower())
    witness={}
    for name,datum in raw_margins['physical_exclusions'].items():
        z=test.arb(datum['defect_lower'])-(joint if name.endswith('_coupled') else spin)
        if z>0:witness[name]=str(z.lower())
    return dict(positive_mirror_multiplier=str(minmult),exact_radial_curvature_slack=str(minrad),
        exact_circumferential_bernstein_slack=str(minell),joint_operator_error=str(joint),signed_quaternion_distance_error=str(spin),
        corrected_axes_inside_pole_ball=bool(axis_radius_upper+ar(L*D)<ar(H)),
        true_cell_margins=transferred,true_exclusions=witness)
