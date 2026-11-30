"""Two-rim necessary tests on the actual fixed eight-angle R937 metric."""
import argparse
import cmath
import hashlib
import json
import math
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

from r894_certified_mass_energy_on_registered_tangent_boxes import PI,hull,interval,wave
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import J,one,zero,DRIFT
from r932_enclose_the_extended_actual_ports_and_cartesian_shell import angle,bend
from r934_fixed_registered_orbit_metric_and_boundary_scattering import (
    acos_lower,cross,dot,norm2,pack,plane_lower,turning_bound,unit)
from r937_directed_two_open_collars_and_frozen_target import (
    A,START,SPAN,END,T,TOP,interval_jets,meridian,tensor_data)

LEFT=START+SPAN*A
RIGHT=END-(END-T)*A
PORT=(Q(1,80),Q(1,400),Q(1,640))
FROZEN=dict(port=list(map(str,PORT)),angular_rule=[[str(Q(j,8)),'1/8'] for j in range(8)])
RADIUS=Q(17,200)  # squared value checked with the actual hard-point chord below
TOL=Q(1,10**6)


def mesh():
    points={LEFT,RIGHT,T,START+2*SPAN*A,END-2*(END-T)*A,END-3*(END-T)*A,
            T*Q(15,100),T*Q(8,10)}
    for rr in DRIFT:
        points.update(T*(Q(1,20)+Q(19,20)*Q(x)) for x in rr[:2])
    return sorted(x for x in points if LEFT<=x<=RIGHT)


def boxes(a,b,depth=0):
    patch='bridge' if b<=T else 'return'
    try:
        (E,B,C),_,m=tensor_data(FROZEN,patch,a,b)
        D=C.sqrt()
        if D.lo<=0 or m.lo<=0:raise ArithmeticError('indefinite material')
        # Exact whole input lies in both this evaluation and its true finite cell.
        return [(a,b,m,D,B)]
    except ArithmeticError:
        if depth>=13:raise
        h=(a+b)/2
        return boxes(a,h,depth+1)+boxes(h,b,depth+1)


@lru_cache(None)
def inlet(p):
    th=angle(p,p,PORT[0])
    sn,cs=th.sincos();s2,c2=(2*th).sincos();s3,c3=(3*th).sincos()
    hh=c2/2+(c3+s3)/4;hp=-s2+Q(3,4)*(c3-s3)
    h=Q(33,40)+Q(11,20)*cs+PORT[0]*hh
    ht=-Q(11,20)*sn+PORT[0]*hp
    t,_=interval_jets((LEFT,LEFT,p,p))
    Y=(h*cs-ht*sn,h*sn+ht*cs,Q(13,50)+t)
    return [list(row) for row in zip(*(x.d for x in Y),strict=True)][:3]


def outlet(p):
    t,phi=interval_jets((RIGHT,RIGHT,p.lo,p.hi))
    rho,_,_=meridian(t);sn,cs=phi.sincos()
    Y=bend(rho*cs,rho*sn,J(TOP),PORT[1],PORT[2])
    return [list(row) for row in zip(*(x.d for x in Y),strict=True)][:3]


def port_frame(y,p):
    _,u,v=y;D=norm2(v).sqrt();Tvec=unit(v);B=dot(u,v)
    radial=unit([x-B*z/D.sq() for x,z in zip(u,v,strict=True)])
    w=interval(p)/D
    return [z*(one-w.sq()).sqrt()+b*w for z,b in zip(radial,Tvec,strict=True)]


def labels(delta):
    # Floating trigonometry only proposes grid labels; each actual result below
    # is computed again with directed coefficients at its exact rational label.
    g=float((delta.lo+delta.hi)/2)
    z=.8000*cmath.exp(1j*g)-.825
    center=round((math.pi-cmath.phase(z))*96/(2*math.pi))
    return sorted({Q((center+i)%96,96) for i in (-2,0,2)}|{Q(19,24),Q(5,24),Q(0),Q(1,2)})


def sample(kind,length,turn,p):
    eta=interval(TOL);Lplus=(one+eta).sqrt()*length
    best=None;records=[]
    for sign in (-1,1):
        radians=turn[0]+sign*turn[1]
        d=radians/(2*PI)
        for start in labels(radians):
            Y=inlet(start);Z=outlet(interval(start)+d)
            chord=[b-a for a,b in zip(Y[0],Z[0],strict=True)]
            span=norm2(chord).sqrt()
            if span.lo<=0:continue
            e=[v/span for v in chord]
            n0=unit(cross(Y[1],Y[2]))
            # The terminal sheet is a cylinder over the x-z graph, bent through
            # either registered amplitude; its upward normal is (-sin b,0,cos b).
            n1=[hull(-PORT[1],PORT[1]),zero,hull(1-PORT[1]**2/2,1)]
            c=plane_lower(dot(e,n0));b=plane_lower(dot(e,n1))
            upper=turning_bound(interval(Lplus.hi),c,b,RADIUS,32)
            floor=(span.sq()/length.sq()-1).lo
            rec=dict(start=str(start),offset_sign=sign,endpoint_offset_turns=pack(d),hard_chord=pack(span),
                     relative_metric_lower=str(floor),near_metric_and_reach_margin=str(span.lo-upper),
                     finite_strict_rejection=span.lo>upper or floor>TOL)
            if p is not None:
                try:
                    U=port_frame(Y,sign*p);V=port_frame(Z,sign*p)
                    c0=acos_lower(dot(e,U));c1=acos_lower(dot(e,V))
                    margin=span.lo-turning_bound(length,c0,c1,RADIUS,32)
                    rec.update(exact_geodesic_support_margin=str(margin),exact_rejection=margin>0 or floor>0)
                except ArithmeticError as exc:
                    rec['exact_terminal_tangent_unresolved']=str(exc)
            records.append(rec)
            if best is None or Q(rec['near_metric_and_reach_margin'])>Q(best['near_metric_and_reach_margin']):best=rec
    return dict(kind=kind,length=pack(length),best_support=best,
                maximal_chord_floor=str(max(Q(r['relative_metric_lower']) for r in records)),
                finite_rejection=any(r['finite_strict_rejection'] for r in records),
                exact_rejection=any(r.get('exact_rejection',False) or Q(r['relative_metric_lower'])>0 for r in records),
                labels=records)


def test(leaves):
    if not leaves or leaves[0][0]!=LEFT or leaves[-1][1]!=RIGHT or any(x[1]!=y[0] for x,y in zip(leaves,leaves[1:])):
        raise ArithmeticError('incomplete true radial domain')
    H=sum(((b-a)*m for a,b,m,D,B in leaves),zero)
    J0=sum(((b-a)*m/D for a,b,m,D,B in leaves),zero)
    twist=-sum(((b-a)*B/D.sq() for a,b,m,D,B in leaves),zero)
    cases=[]
    t_end,_=interval_jets((RIGHT,RIGHT,Q(0),Q(0)))
    rr=meridian(t_end)[0].d[0]
    height=TOP-Q(7,5)*PORT[1]-(Q(13,50)+LEFT)
    for sw in [Q(x,100) for x in (2,4,6,8,10,12,15,20)]:
        a=2*PI*sw
        length=H*(one+(a/J0).sq()).sqrt()
        case=sample('two constant-speed swings '+str(sw),length,(twist,a),None)
        sn=wave(sw/2,sw/2,1)[1]
        xy=Q(11,20)+(4*Q(33,40)*rr*sn.sq()).sqrt()-Q(3,50)-Q(7,5)*PORT[1]**2/2
        if xy.lo>0 and height>0:
            lower=((xy.sq()+height**2)/length.sq()-1).lo
            case['any_twist_two_circle_metric_floor']=str(lower)
            case['finite_rejection'] |= lower>TOL
            case['exact_rejection'] |= lower>0
        cases.append(case)
    for p in map(Q,('0','1/12','1/6','1/4','1/3','5/12','1/2','7/12','2/3')):
        if any(D.lo<=p for a,b,m,D,B in leaves):continue
        rates=[m/(one-interval(p*p)/D.sq()).sqrt() for a,b,m,D,B in leaves]
        length=sum(((b-a)*v for (a,b,m,D,B),v in zip(leaves,rates,strict=True)),zero)
        turn=sum(((b-a)*p*v/D.sq() for (a,b,m,D,B),v in zip(leaves,rates,strict=True)),zero)
        cases.append(sample('two Clairaut geodesics '+str(p),length,(twist,turn),p))
    return dict(full_partition=True,count=len(leaves),H=pack(H),J=pack(J0),untwist=pack(twist),
                cases=cases,strict_exclusion_at_tolerance=any(q['finite_rejection'] for q in cases),
                strict_exclusion_at_exact_reach=any(q['exact_rejection'] for q in cases))


def main():
    ap=argparse.ArgumentParser();ap.add_argument('output',type=Path)
    ap.add_argument('--refinements',nargs='+',type=int,default=[1,2,4,8,16])
    p=ap.parse_args();p.output.mkdir(parents=True,exist_ok=True)
    # (0,+.8,+47/40) and (0,-.8,-47/40) are unbent hard rim points.
    if RADIUS**2>Q(9,10000)*(Q(8,5)**2+Q(47,20)**2):raise ArithmeticError('invalid required radius bound')
    result=dict(material='original eight-angle R937',frozen=FROZEN,tolerance=str(TOL),reach=str(RADIUS),
                complete=False,levels=[],whole_embedding_certified=False)
    for n in p.refinements:
        leaves=[]
        if n<1:raise ValueError('positive refinement required')
        grid=mesh()
        for a,b in zip(grid[:-1],grid[1:],strict=True):
            for j in range(n):leaves+=boxes(a+(b-a)*j/n,a+(b-a)*(j+1)/n)
        row=test(leaves)
        case_path=p.output/('complete-paths-'+str(n)+'.json')
        cases=row.pop('cases')
        row['maximum_certified_strain_lower']=str(max(max(Q(v['maximal_chord_floor']),
            Q(v.get('any_twist_two_circle_metric_floor',-1))) for v in cases))
        row['maximum_near_reach_support_excess']=str(max(Q(v['best_support']['near_metric_and_reach_margin']) for v in cases))
        case_path.write_text(json.dumps(cases,separators=(',',':'))+'\n')
        row.update(refinement=n,table_sha256=hashlib.sha256(case_path.read_bytes()).hexdigest())
        result['levels'].append(row)
        (p.output/'summary.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
        print(json.dumps(row,separators=(',',':')),flush=True)
        if row['strict_exclusion_at_tolerance']:break
    result['complete']=True
    (p.output/'summary.json').write_text(json.dumps(result,separators=(',',':'))+'\n')


if __name__=='__main__':main()
