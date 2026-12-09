"""Apply the established tangent-material-chord lemma to the actual continuous 512-layer slope."""
import json
import sys
from fractions import Fraction
from pathlib import Path
from flint import arb,ctx

def a(q):
    z=Fraction(str(q))
    return arb(z.numerator)/z.denominator

def step(i,n):
    if not i:return arb(0)
    if i==n:return arb(1)
    x=arb(i)/n
    return 1/(1+(1/x-1/(1-x)).exp())

def span(x):
    return [str(x.lower()),str(x.upper())]

def main():
    cp,out=map(Path,sys.argv[1:]);cfg=json.loads(cp.read_text());out.mkdir(exist_ok=True)
    ctx.prec=cfg['bits'];c=a(cfg.get('cut_radius','.985'));R=a(cfg.get('mount_radius','1.52'))
    totals={};integral=arb(0)
    def weight(t):
        if t==0:return arb(0)
        return (t*(2*c+t)).sqrt()/(c+t)
    def add(label,offset,length,values):
        nonlocal integral
        n=len(values)-1
        partial=arb(0)
        for i in range(n):
            box=values[i].union(values[i+1]);t=offset+length*i/n
            b=weight(t).union(weight(t+length/n))
            partial+=length/n*box**2*b
        totals[label]=totals.get(label,arb(0))+partial
        integral+=partial
    n=cfg['entry_panels'];S=[step(i,n) for i in range(n+1)]
    nu=a('.03');w0=nu/(1-nu**2).sqrt();flat=[w0];d=a('.001')
    for i in range(n):
        x=nu-a('2.4')*d*(arb(i)/n).union(arb(i+1)/n)
        t=1-x*x;sl=S[i].union(S[i+1])
        flat.append(flat[-1]-d/n*a('2.4')*(1-sl)/(t*t.sqrt()))
    add('original slope cutoff',arb(0),d,flat)
    t=d;entry=a(cfg.get('entry_width','.08'));r0=c+d+entry;h0=a(cfg.get('first_h','.09'));H0=a(cfg.get('high_scale','.0001'));L0=H0*(h0/r0)**2
    def blend(x,y,steps):
        gap=(y/x).log()
        return [x*(gap*z).exp() for z in steps]
    add('initial logarithmic fall',t,entry,blend(flat[-1],L0,S))
    t+=entry;k=cfg['per_blend_panels'];S=[step(i,k) for i in range(k+1)]
    for j in range(1,513):
        r=c+t;h=h0/j**2;H=H0*(1-arb(j).sqrt()).exp();L=H*(h/r)**2
        if j==512:
            # From the actual s7 in (1,2), .37A<V_i<.38A, lambda7=1e-7.
            nextL=a('1e-29').union(a('1e-28'))
        else:
            nextL=H0*(1-arb(j+1).sqrt()).exp()*(h0/((j+1)**2*(r+3*h)))**2
        rule=(lambda x,y,z: [1/((1-v)/x+v/y) for v in z]) if j<=cfg.get('reciprocal_layers',0) else blend
        add('finite cell plateaus',t,h,[L,L]);t+=h
        add('finite cell blends',t,h/2,rule(L,H,S));t+=h/2
        add('finite cell plateaus',t,h,[H,H]);t+=h
        add('finite cell blends',t,h/2,rule(H,nextL,S));t+=h/2
    # The constant plateau, the sub-ulp join and entire remaining literal tail
    # obey w<1e-26 by s7<2, lambda7=1e-7, V_n<1.001 A_n, and endpoint hulls.
    remaining=arb(0).union((R-c-t)*a('1e-52'))
    integral+=remaining
    d=(R*R-c*c).sqrt()
    eps=a('1e-6')
    report=dict(weighted_square_slope_integral=span(integral),contributions={s:span(x) for s,x in totals.items()})
    for key,factor in [('exact',arb(1)),('fixed_reference_one_ppm',1+eps),('both_one_ppm',(1+eps)/(1-eps))]:
        dist=((factor-1)*d*d+factor*d*integral).sqrt()
        report[key]=dict(full_displacement_upper=str(dist.upper()),
            tangential_displacement_upper=str((((factor-1)*d*d+factor*d*integral)/(2*d)).upper()),
            two_mode_cut_coefficient_norm_upper=str((arb(2).sqrt()*dist).upper()),
            necessary_combined_normalized_cap_field_gain_for_a_pure_two_mode_seed=str((a('.15')*a('2.5')*R/(arb(2).sqrt()*dist)).lower()))
    assert integral>0 and integral<a('.0001')
    print("ACTUAL_TANGENT_CONFINEMENT",json.dumps(report),flush=True)
    (out/'actual-weighted-slope-cost-and-whole-cut-confinement.json').write_text(json.dumps(report,indent=2)+'\n')

if __name__=='__main__':main()
