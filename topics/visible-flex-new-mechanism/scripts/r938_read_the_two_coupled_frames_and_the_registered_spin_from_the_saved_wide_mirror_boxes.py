"""Enclose new frame and spin tests on a saved pair of physical meridians, with no position integration."""
import argparse
from bisect import bisect_right
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import time
import traceback
from flint import arb,ctx,fmpq
import numpy as np


def ar(x):
    x=Q(x)
    return arb(fmpq(x.numerator,x.denominator))


def norm(x):
    low=sum(max(arb(0),abs(v).lower())**2 for v in x).sqrt().lower()
    high=sum(abs(v).upper()**2 for v in x).sqrt().upper()
    return low.union(high)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))


def opnorm(x,y):
    a=norm(x)**2;b=norm(y)**2
    v=(a+b+norm([a-b,2*dot(x,y)]))/2
    return max(arb(0),v.lower()).sqrt().lower()


def qmul(a,b):
    w,x,y,z=a;v,i,j,k=b
    return [w*v-x*i-y*j-z*k,w*i+x*v+y*k-z*j,
            w*j-x*k+y*v+z*i,w*k+x*j-y*i+z*v]


def qy(t):
    return [(t/2).cos(),arb(0),(t/2).sin(),arb(0)]


def deboor(knots,c,t):
    n=len(c);j=max(3,min(n-1,bisect_right(knots,t)-1))
    v=c[j-3:j+1].copy()
    for r in range(1,4):
        for a in range(3,r-1,-1):
            i=j-3+a;w=(t-knots[i])/(knots[i+4-r]-knots[i])
            v[a]=v[a-1]+w*(v[a]-v[a-1])
    return v[3]


def headings(certificate,initial,n):
    k=list(map(Q,certificate['original_knots']));L=Q(certificate['exact_length'])
    if not all((v*n).denominator==1 for v in k):raise ValueError('Missing original turning spline break')
    out=[]
    for c,datum in zip(certificate['original_f'],initial,strict=True):
        c=list(map(Q,c));theta=Q.from_float(float(datum['theta']));rows=[]
        for j in range(n+1):
            x=Q(j,n);rate=deboor(k,c,x);rows.append((theta,rate))
            if j<n:
                h=Q(1,n)
                theta+=L*h*(rate+4*deboor(k,c,x+h/2)+deboor(k,c,x+h))/6
        out.append(rows)
    return out


def ars(q,e):
    return [ar(a)+(-ar(b)).union(ar(b)) for a,b in zip(q,e,strict=True)]


def rotate_disk_pole(z):
    # Single finite position trace at the original pole. Apply the same +quarter
    # material shift and -quarter spatial rotation as the frozen positive disk.
    c=z['coefficients'][0,1]
    unit=[(1,0),(0,1),(-1,0),(0,-1)]
    rows=[]
    for quarter in (1,2):
        V=[]
        for column in c.T:
            total=Q()
            for k,coef in enumerate(column):
                a,b=unit[k*quarter%4]
                total+=a*Q.from_float(float(coef.real))-b*Q.from_float(float(coef.imag))
            V.append(total)
        rows.append([V[1],-V[0],V[2]])
    return rows


def half_chord_error(d,length):
    # Integrate the angular-velocity error on both half arcs relative to the
    # midpoint frame, or relative to the two separate prescribed end frames.
    if d==0:return arb(0)
    a=ar(d);ratio=a*length/2
    if ratio<arb.pi():
        return (16*(ratio/4).sin()**2/a).upper()
    # The algebraic cap is also finite when the switch is unresolved.
    return min((a*length**2/4).upper(),(2*length).upper())


def read(curves,pdata,angs,pc,r,L,caplength,pole_axes):
    B=1/r;pi=arb.pi();n=len(pdata)-1;doc={};saved=[]
    pmin=[min(row) for row in pc]
    spin_active=0
    if min(pmin)<=0 or n%len(pc):raise ArithmeticError('Missing true radius floor on a physical strip')
    step=n//len(pc)
    # Both physical mirrors meet the regular pole. They fix the exact radial
    # directions on the horizontal coordinate axes. The finite columns select
    # the two discrete signs at that pole; no continuous pose is rounded away.
    err=norm([ar(v-Q(int(i==j))) for i,row in enumerate(pole_axes) for j,v in enumerate(row)])
    angle_tolerance=ar(Q(1,100))
    polar_ok=err<ar(Q(1,1000)) and ar(B*caplength)+angle_tolerance<pi
    ks=[]
    for seq in angs:
        terminal=ar(seq[-1][0])+pi/2
        winding=round(float(-terminal.mid()/(2*pi.mid())))
        delta=terminal+2*pi*winding
        if not abs(delta)+angle_tolerance<pi:polar_ok=False
        ks.append(winding)
    polar_ok=bool(polar_ok)
    def test(name,value,j,info=None):
        lo=value.lower()
        if not lo.is_finite():raise ArithmeticError('Nonfinite '+name)
        if name not in doc or lo>doc[name][0]:
            doc[name]=(lo,dict(station=j,material_fraction=str(Q(j,n)),lower=str(lo),lower_float=float(lo),
                               positive=bool(lo>0),details=info))
    root2=arb(2).sqrt();qp=[1/root2,arb(0),arb(0),-1/root2]
    for j,row in enumerate(pdata):
        p,v,c=map(Q,row);K=-c/p;Lq=ar(p)*pi/2
        test('absolute_intrinsic_curvature',ar(abs(K)-B*B),j)
        if abs(K)>B*B:continue
        xx=[];nn=[];tt=[]
        for i in range(2):
            x,N,xe,ne=curves[i][j];xx.append(ars(x,xe));nn.append(ars(N,ne))
            th=ar(angs[i][j][0])
            if not (th.cos()-nn[i][i]).contains(0) or not (th.sin()+nn[i][2]).contains(0):
                raise ArithmeticError('Registered heading disagrees with the paid normal box')
            t=[arb(0),arb(0),nn[i][i]];t[i]=-nn[i][2];tt.append(t)
        f=angs[0][j][1]
        if K>0 and not f:raise ArithmeticError('Positive Gauss curvature and a zero axial normal curvature')
        h=(1 if f>0 else -1)*(B+K/B)/2 if K>0 else Q()
        d=(B-K/B)/2 if K>0 else B
        d0=(B-K/B)/2
        D=[y-x for x,y in zip(*xx,strict=True)]
        R=[b-a-ar(v/p)*z for a,b,z in zip(*tt,D,strict=True)]
        dN=[b-a for a,b in zip(*nn,strict=True)]
        if K>0:
            first=[a+ar(h)*b for a,b in zip(dN,D,strict=True)]
            test('coupled_positive_shape_operator',opnorm(first,R)-ar(d)*Lq,j,{'K':float(K),'f0':float(f)})
        elif d0>0:
            test('coupled_nonpositive_shape_operator',opnorm([v/ar(B) for v in dN],[v/ar(d0) for v in R])-Lq,j,{'K':float(K)})
        rate2=(v/p)**2+h*h
        omega=ar(rate2).sqrt() if rate2 else arb(0)
        budget=p*d
        if budget<1:
            spin_active+=1
            a=abs((pi*ar(p)*omega/2).cos());b=(pi*ar(budget)/2).sin()
            test('complete_odd_spin',a-b,j,{'p_omega':float(ar(p)*omega),'p_d':float(budget)})
        # Registered physical direction Ts=(sin(theta),cos(theta)) in each
        # mirror plane, positive-y and negative-x angular axes, outward N=e x T.
        # At the upper pole the body quarter is qz(-pi/2).
        A=[ar(angs[i][j][0])+pi/2+2*pi*ks[i] for i in range(2)]
        q=qmul(qmul(qy(A[0]),qp),qy(-A[1]))
        angle=omega*Lq/2
        qc=[angle.cos(),ar(h)*angle.sin()/omega if rate2 else arb(0),arb(0),
            ar(v/p)*angle.sin()/omega if rate2 else arb(0)]
        ip=dot(q,qc);cost=ar(d)*Lq
        if budget<2:test('quarter_frame_without_lift_sign',(cost/2).cos()-abs(ip),j)
        if polar_ok and budget<4:test('quarter_frame_with_registered_pole_lift',(cost/2).cos()-ip,j)
        for fraction in (Q(1,4),Q(1,2),Q(3,4),Q(1)):
            # Use alpha=fraction*pi. The certified radial strip is inside this
            # bridge, where the supplied positive radius Bernstein cells apply.
            if j in (0,n):break
            m=min(j,n-j,max(1,n//10))
            ix0=(j-m)//step;ix1=min(len(pc)-1,(j+m)//step)
            floor=min(pmin[ix0:ix1+1]);b=min(ar(2*L*m/n).lower(),(ar(fraction*floor)*pi).lower())
            length=ar(fraction*p)*pi
            intrinsic=2*ar(r)*(min(b,(pi*ar(r)).lower())/(2*ar(r))).sin()
            model=2*abs((omega*length/2).sin())/omega if rate2 else length
            test('placement_free_midpoint_chord',intrinsic-model-half_chord_error(d,length),j,{'alpha_over_pi':str(fraction)})
        # Two-end *vector* predictor. Its constant-generator arc from each
        # true frame traverses half the actual quarter, in opposite directions.
        a=ar(h);g=ar(v/p);half=Lq/2
        U=(omega*half).sin()/omega if rate2 else half
        V=2*(omega*half/2).sin()**2/ar(rate2) if rate2 else half**2/2
        e0=[arb(0),arb(1),arb(0)];e1=[arb(-1),arb(0),arb(0)]
        diff=[dx-U*(u+w)-V*(-g*(t0-t1)+a*(n0-n1)) for dx,u,w,t0,t1,n0,n1 in zip(D,e0,e1,*tt,*nn,strict=True)]
        test('registered_two_ended_quarter_chord',norm(diff)-half_chord_error(d,Lq),j)
    return dict(radius=str(r),B=str(B),stations=len(pdata),odd_spin_nonvacuous_stations=spin_active,polar_gauge_enabled=polar_ok,pole_rate_travel_bound=str(ar(B*caplength)),
                signed_quarter_conditional_hypothesis="Both prescribed vertical Cartesian reflection planes extend to the regular pole, where symmetry fixes the two outward radial directions exactly on the horizontal x and y axes. The finite pole-column comparison at 1e-3 identifies only their discrete orientation signs.",
                maximum_pole_column_difference=str(err.upper()),real_angular_lift_offsets=ks,
                tests={k:v[1] for k,v in doc.items()},proved_exclusions=[k for k,v in doc.items() if v[1]['positive']])


def main():
    cli=argparse.ArgumentParser()
    for name in ('config','input','out'):cli.add_argument('--'+name,type=Path,required=True)
    args=cli.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns()
    data=dict(status='entered',prior_direction_optimizations_repeated=0,prior_ball_comparisons_repeated=0,
              mirror_position_integrations=0,old_radius_solves=0,budgets=[])
    def persist():
        data['inner_ns']=time.perf_counter_ns()-start
        p=out/'writing.tmp';p.write_text(json.dumps(data,allow_nan=False)+'\n');p.replace(out/'summary.json')
    def get(group,name):
        info=cfg[group][name];raw=(args.input/group/info['name']).read_bytes()
        if len(raw)!=info['bytes'] or hashlib.sha256(raw).hexdigest()!=info['sha256']:
            raise ValueError('Input mismatch: '+group+' '+name)
        return raw
    persist()
    try:
        ctx.prec=135
        import io
        receipt=json.loads(get('current','summary'));registered=json.loads(get('winner','summary'))
        if receipt['status']!='complete' or receipt['mirror_and_metric_checkpoint']!=cfg['current']['field'] or receipt['reference']!=cfg['hard']['field']:
            raise ValueError('The frozen ordered mirror boxes and metric disagree')
        checkpoint=json.loads(get('current','field'))
        ac=checkpoint['curves'];pd=checkpoint['radius_position_slope_acceleration'];n=len(pd)-1
        if n!=512 or len(ac)!=2 or any(len(v)!=n+1 for v in ac):raise ValueError('Incomplete mirror curves')
        with np.load(io.BytesIO(get('hard','field')),allow_pickle=False) as z:
            cert=json.loads(str(z['certificate']))
        if not cert['passed'] or registered['field']!=cfg['original_controls']:
            raise ValueError('Mismatched physical turning functions')
        L=Q(cert['exact_length']);pc=[list(map(Q,q)) for q in cert['degree_eleven_p_controls']]
        with np.load(io.BytesIO(get('winner','field')),allow_pickle=False) as z:
            source_cert=json.loads(str(z['certificate']))
        if (Q(pd[0][0])!=pc[0][0] or Q(pd[-1][0])!=pc[-1][-1] or
            source_cert['rational_f']!=cert['original_f'] or Q(source_cert['exact_length'])!=L):
            raise ValueError('The fixed profile or independent turning controls changed')
        # Use the canonical certificate in the hard file for the exact original
        # turns; the returning summary labels the crossing witnesses and true frames.
        angles=headings(cert,registered['physical_left'],n)
        r=Q(receipt['actual_radius_from_frozen_mirror_and_poles'])
        if r!=Q('0.305335557'):raise ValueError('Different geometric diameter witness')
        a=Q.from_float(float(cfg['physical_T']))-Q.from_float(float(cfg['hard_terminal_t']))
        with np.load(io.BytesIO(get('disk','field')),allow_pickle=False) as z:pole_axes=rotate_disk_pole(z)
        data.update(mirror_boxes=cfg['current']['field'],unchanged_radius=cfg['hard']['field'],
                    original_controls=cfg['original_controls'],two_registered_pole_derivatives=[[str(v) for v in row] for row in pole_axes],
                    true_cap_length_if_regular_target=str(a),diameter_radius_lower=str(r),rational_heading_stations=n+1)
        persist()
        for radius in (r,Q(cfg['second_radius'])):
            data['budgets'].append(read(ac,pd,angles,pc,radius,L,a,pole_axes))
            persist()
        data.update(status='complete',scope='The two-column and unsigned quarter-frame tests concern the exact fixed meridian curves and radius. Both prescribed vertical Cartesian reflection planes extend to the regular pole, where symmetry fixes the two outward radial directions exactly on the horizontal x and y axes. The finite pole-column comparison at 1e-3 identifies only their discrete orientation signs. The signed quarter-frame lift uses these registered signs and the given remaining g-length. The odd period and strip chord use a once-covered smooth sphere pole and its complete rotational reference. Positive lower bounds exclude the stated ideal registered hypothesis. Nonpositive finite probes do not certify an embedded sphere or the entire metric.')
        persist()
    except Exception as exc:
        data.update(status='partial',exception=repr(exc),traceback=traceback.format_exc())
        persist()
        raise


if __name__=='__main__':main()
