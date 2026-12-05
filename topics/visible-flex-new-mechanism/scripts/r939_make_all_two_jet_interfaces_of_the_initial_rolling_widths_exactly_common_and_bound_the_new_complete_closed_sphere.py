"""Give every initial radial interface exactly one two-jet and certify the closed-sphere budgets."""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb,ctx
import r939_enclose_the_spindle_position_and_radius_at_a_prescribed_frozen_normal_by_direct_gauss_inversion_and_cosine_power_primitives as rx
import r939_enclose_the_actual_wide_native_biquintic_center_and_its_six_support_traces_on_every_source_cell_meeting_the_initial_bridge as lower

yaw=lower.yaw;ar=lower.ar


def choose_widths(grid,coeff):
    """Exact rational Bernstein controls, choosing the average incident jet at each interior knot."""
    xs=[Q(float(t)) for t in grid]
    rows=[[Q(float(v)) for v in coeff[:,j]] for j in range(len(xs)-1)]
    def jets(p,x):
        d=[(len(p)-1)*(b-a)/x for a,b in zip(p,p[1:])]
        dd=[(len(d)-1)*(b-a)/x for a,b in zip(d,d[1:])]
        return (p[0],d[0],dd[0]),(p[-1],d[-1],dd[-1])
    both=[jets(p,b-a) for p,(a,b) in zip(rows,zip(xs,xs[1:]))]
    shared=[both[0][0]]
    jumps=[]
    for a,b in zip(both,both[1:]):
        jumps.append([r-l for l,r in zip(a[1],b[0])])
        shared.append(tuple((l+r)/2 for l,r in zip(a[1],b[0])))
    shared.append(both[-1][1])
    out=[];bounds=[]
    for i,(p,a,b) in enumerate(zip(rows,xs,xs[1:])):
        L=b-a;l,lp,lpp=shared[i];r,rp,rpp=shared[i+1]
        new=[l,l+L*lp/5,l+2*L*lp/5+L*L*lpp/20,
             r-2*L*rp/5+L*L*rpp/20,r-L*rp/5,r]
        if jets(new,L)!=(shared[i],shared[i+1]):raise ArithmeticError('Rational width interface mismatch')
        if min(new)<=0 or min(p)<=0:raise ArithmeticError('An actual width lost its positive control floor')
        dp=[v-w for v,w in zip(new,p)]
        values=[];magnitudes=[];current=p.copy();floor=min(current)
        for order in range(3):
            values.append(max(map(abs,dp)));magnitudes.append(max(map(abs,current)))
            dp=[(len(dp)-1)*(v-u)/L for u,v in zip(dp,dp[1:])]
            current=[(len(current)-1)*(v-u)/L for u,v in zip(current,current[1:])]
        e0=values[0]/floor
        e1=(values[1]+e0*magnitudes[1])/floor
        e2=(values[2]+2*e1*magnitudes[1]+e0*magnitudes[2])/floor
        bounds.append((e0,e1,e2));out.append(new)
    return out,jumps,bounds


def enclose(q):return arb(str(q.numerator))/arb(str(q.denominator))
def hi(q):return float(ar.arbI(q).h)
def lo(q):return float(ar.arbI(q).l)


def exact_cap(s):
    S,h,H,v,w=(arb(float(q)) for q in (s.S,s.h,s.H,s.v,s.width));O=H-S*h
    g=h*v.sin();c=(1-g*g).sqrt();a=S*h*v.cos();A=h*h-1
    den=(A+c*c).sqrt();R=S*c/den;Rp=S*A/den**3;Rpp=-3*S*A*c/den**5
    b=(a-w*(R/2-w*Rp/7+5*w*w*Rpp/168))/(c-w/2)
    data=rx.Points(s);count=1536
    raw=arb(0)
    for j in range(count):
        v0=v*j/count;v1=v*(j+1)/count
        raw=raw.max(((S*data.elliptic(v1))**2+(O+S*h*v0.cos())**2).sqrt())
    e=a-b*c
    if not (e>0 and b<R and O>0 and g>0):raise ArithmeticError('Wrong analytic receiver branch')
    dx=S*data.elliptic(v)-b*g+e*c/g
    tail=b+(dx**2+(O+e)**2).sqrt()
    return dict(meridian_floor=lo(b),hard_radius=hi(raw),added_radius=hi(tail),origin_radius=hi(raw.max(tail)))


def main(args,cfg):
    ctx.prec=256;start=time.perf_counter();op=cfg['exact_junctions']
    data=json.loads((args.input/'analytic_return'/'summary.json').read_bytes())
    if not data['passes']:raise ArithmeticError('The smooth-cap Schur transfer was incomplete')
    old=yaw.outer.before.Archive(args.input/'enlarged_return')
    family=old.summary['families'][2];row=next(q for q in family['frames'] if q['time']==0.)
    curve=old.member(row['mirror_curve']);z=curve['z'];rates=[];changes=[]
    table=[]
    for ax in range(2):
        net,jumps,errors=choose_widths(z,curve['c'][:,:,ax]);rates.append([max(v[j] for v in errors) for j in range(3)])
        changes.append([max(abs(v[j]) for v in jumps) for j in range(3)])
        for j,row1 in enumerate(net):
            table.extend((ax,j,k,str(x.numerator),str(x.denominator)) for k,x in enumerate(row1))
    # The artifact records the exact rational geometric definition, not floating
    # re-roundings of unequal derivative rows.
    dest=args.out/'exact-shared-initial-widths.json'
    dest.write_text(json.dumps(table,separators=(',',':'))+'\n')
    r0=arb(float(family['parameters']['r']));s=yaw.receiver.Uniform(1.10,.69,family['parameters']['H0'],.83,rolling=float(r0))
    hard=exact_cap(s)
    free=arb('1.47335735050')-r0+arb(float(data['maximum_absolute_support_change']))
    free*=arb(float(data['analytic_endpoint_log_jets'][0])).exp()
    a,b,c=[enclose(max(v[j] for v in rates)) for j in range(3)]
    eta=a+free*b;L=2*b+free*c;B=arb(-float(data['analytic_center_lower']))
    new=((1+eta)*B+L)/(1-eta)**2
    outer=(1+a)*free+r0;radius=1/new-r0;asked=arb('0.2979')
    D=2*outer.max(arb(float(hard['origin_radius']))).max(arb('1.395656565'))
    ok=bool(eta<1 and radius>asked and asked<arb('.29794') and D/10<asked and arb(hard['meridian_floor'])>r0)
    report=dict(status='complete',passes=ok,new_initial_metric_required=any(any(v!=0 for v in row) for row in changes),
        original_jump_bounds=[[hi(enclose(x)) for x in row] for row in changes],
        ratio_jet_bounds=[[hi(enclose(x)) for x in row] for row in rates],
        analytic_cap=hard,eta=hi(eta),second_spatial_derivative=hi(L),
        cleaned_free_center_lower=lo(-new),cleaned_free_focal_radius=lo(radius),cleaned_outer_radius=hi(outer),
        diameter_upper=hi(D),claimed_tube=lo(asked),required_radius_upper=hi(D/10),
        radial_pieces=len(z)-1,fraction_count=len(table),widths_file=lower.digest(dest),seconds=time.perf_counter()-start)
    (args.out/'summary.json').write_text(json.dumps(report,allow_nan=False)+'\n')

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for key in ('config','input','out'):cli.add_argument('--'+key,type=Path,required=True)
    args=cli.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))
