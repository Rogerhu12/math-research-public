"""Certify an unmarked Hausdorff displacement from the widths of subsets of the physical convex hull."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path
import time

import numpy as np
from flint import arb,ctx

import r939_propagate_the_tapered_second_form_across_the_actual_material_interface_into_the_first_negative_gauss_curvature_part_of_the_shared_free_spindle as bridge
import r939_enclose_the_two_moving_screw_caps_and_their_rolling_centers_at_every_time_of_the_new_equal_perimeter_waist_motion as cap
import r939_enclose_the_actual_wide_native_biquintic_center_and_its_six_support_traces_on_every_source_cell_meeting_the_initial_bridge as native
import r939_make_all_two_jet_interfaces_of_the_initial_rolling_widths_exactly_common_and_bound_the_new_complete_closed_sphere as shared

ar=cap.ar
I=native.I
down=cap.lo
up=cap.hi


def upper_initial(a,c,src):
    S,h,r=ar(1.10),ar(.69),ar(.30);old=shared.yaw.outer.before.Archive(a.input/'enlarged_return')
    family=old.summary['families'][2];frame=next(x for x in family['frames'] if x['time']==0.)
    cv=old.member(frame['mirror_curve']);z=cv['z'];zl=I(z[0]);zr=ar(float(z[-1]))
    net=shared.choose_widths(z,cv['c'][:,:,1])[0];B=max(k for row in net for k in row)
    # The source's true endpoint logarithm correction was already bounded
    # at both genuine donors. A loose 1e-7 also covers the exact receiver
    # and exact shared-jet transfers in the three cited prior certificates.
    free=shared.enclose(B)*arb('1.0000002')+r
    O=ar(1.44)-S*h
    if not zr>O:raise ArithmeticError('Unexpected receiver hemisphere')
    upper=((S*h-r)**2-(zr-O)**2).sqrt()+r
    w=src.wide;nmax=0.;cells=0;possible=0
    for k in range(len(w.grid)-1):
        for i in range(0,w.count,160):
            j=np.arange(i,min(w.count,i+160));controls,ref,s,u=native.controls2(w,k,j)
            X=native.hull(controls)+ref
            # Always |N_z|<=1. Only ambiguous cells need normalized normals.
            use=(X[...,2]-I(.30)).l<=zl.h
            if np.any(use):
                T=native.hull(5*(controls[1:]-controls[:-1])/s)
                U=native.hull(5*(controls[:,1:]-controls[:,:-1])/u)
                V=native.ar.cross(U,T);A=native.ar.length(V)
                if np.any(A.l<=0):raise ArithmeticError('Native area box needs refinement')
                Z=X[...,2]-native.I(.30)*V[...,2]/A
                use=Z.l<=zl.h
                if np.any(use):
                    nmax=max(nmax,float(np.max(np.maximum(abs(X[...,1].l[use]),abs(X[...,1].h[use])))))
                    possible+=int(use.sum())
            cells+=len(j)
    # The original physical waist is the boundary of the straight central
    # strip. The terminal Taylor repair of the initial native geometry
    # multiplies its horizontal position by at most 1+gamma*H^3/64.
    native_width=ar(nmax)*(1+ar(F(1,32))*ar(F(1,512))**3/64)
    return dict(weak_halfwidth=up(free.max(upper).max(native_width)),native=up(native_width),free=up(free),upper=up(upper),
                shared_width_upper=str(B),receiver_center_cut=str(zr),native_boxes=cells,possibly_retained=possible)


def cap_points(t,par,n=96):
    body=cap.Time(ar(t),par);points=[]
    # Spinning the material pair before applying the fixed intrinsic
    # rotation preserves the full spherical disk and its unmarked image.
    for angle in [F(0),F(1,3)*F(.83),F(2,3)*F(.83),F(.83)]:
        alpha=ar(angle);ss,cs=alpha.sin(),alpha.cos()
        for j in range(n if angle else 1):
            u=2*arb.pi()*j/n
            X=body.local(ss*u.sin(),-ss*u.cos(),cs)[0]
            points.append([a+b for a,b in zip(body.orient([x-y for x,y in zip(X,body.pole)]),body.P)])
    return points


def wafer(w):
    source=bridge.spec.cv.v.hard_native(w,0,960,F(0))[0]
    cum=bridge.spec.cv.curve_lengths(w);P=arb(float(cum.l[-1])).union(arb(float(cum.h[-1])))/(2*arb.pi())
    a=(1,2,3,4,3,2,1);nrm=sum(x*x for x in a)
    co=[2*(P-ar(F(31,100)))*ar(F(sum(x*y for x,y in zip(a[:-k],a[k:])),nrm))/(1-4*k*k) for k in range(1,7)]
    sign=float(np.sign(np.cross(w.table[0,0,0,0,:2],w.table[0,0,0,1,:2])))
    old=[];new=[]
    for j in range(128):
        phi=2*arb.pi()*j/128
        h=P+sum(q*(2*k*phi).cos() for k,q in enumerate(co,1))
        d=-sum(2*k*q*(2*k*phi).sin() for k,q in enumerate(co,1))
        e=np.array([float(phi.cos().mid()),sign*float(phi.sin().mid())])
        i=int(np.argmax(source.mid()[:,:2]@e))
        old.append([arb(float(source.l[i,k])).union(arb(float(source.h[i,k]))) for k in (0,1)])
        new.append([h*phi.cos()-d*phi.sin(),sign*(h*phi.sin()+d*phi.cos())])
    return old,new


def cover(points,goal):
    # Proposals use floating midpoints. Each accepted inequality uses the
    # actual Arb input pair and the whole directed angular rectangle.
    xyz=np.asarray([[float(y.mid()) for y in x] for x in points])
    task=[(i,j,8,32) for i in range(8) for j in range(32)];levels=[];floor=None
    for level in range(11):
        remaining=[];accepted=0
        for block_i in range(0,len(task),128):
            block=task[block_i:block_i+128];a,b,m,n=np.asarray(block).T
            h=(a+.5)*np.pi/(2*m);u=(b+.5)*2*np.pi/n
            rays=np.stack((np.sin(h)*np.cos(u),np.sin(h)*np.sin(u),np.cos(h)))
            S=xyz@rays;ii=S.argmax(axis=0);jj=S.argmin(axis=0)
            for (i,j,M,N),p,q in zip(block,ii,jj):
                theta=(ar(i).union(ar(i+1)))*arb.pi()/(2*M)
                phi=(ar(j).union(ar(j+1)))*2*arb.pi()/N
                sn,cs=theta.sin(),theta.cos();ray=(sn*phi.cos(),sn*phi.sin(),cs)
                d=sum(v*(x-y) for v,x,y in zip(ray,points[p],points[q]))
                if d>goal:
                    f=down(d);floor=f if floor is None else min(floor,f);accepted+=1
                else:remaining.extend((2*i+x,2*j+y,2*M,2*N) for x in (0,1) for y in (0,1))
        levels.append([len(task),accepted,len(remaining)]);task=remaining
        if not task or len(task)>170000:break
    return dict(complete=not task,accepted_width_floor=floor,remaining_count=len(task),levels=levels,
                remaining_parameter_measure=str(F(len(task),task[0][2]*task[0][3])) if task else '0')


def main(a,c):
    ctx.prec=160;start=time.perf_counter();src=bridge.original.Source(a,c)
    initial=upper_initial(a,c,src);old,new=wafer(src.wide)
    fit=bridge.arc.base.parameters(np.asarray(c['shoulder_refinement']['disk_velocity']))
    report=dict(initial=initial,stages=[])
    def save():report['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(report,allow_nan=False)+'\n')
    save()
    for s,goal in ((F(1),F(31,20)),(F(3,4),F(8,5)),(F(1,2),F(7,4))):
        tm=ar(s);P=cap_points(s,fit)
        for xo,xn in zip(old,new):P.append([(1-tm)*xo[k]+tm*xn[k] for k in (0,1)]+[ar(.01)])
        P+= [[x,y,-z] for x,y,z in P]
        result=cover(P,ar(goal));result.update(time=str(s),point_count=len(P),requested_lower_width=str(goal))
        if result['complete']:
            result['guaranteed_unmarked_displacement']=down((ar(goal)-2*ar(initial['weak_halfwidth']))/2)
        report['stages'].append(result);save()
    report['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('input','out','config'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
