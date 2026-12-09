"""Enclose the early finite ridge attached to the unchanged ninth twofold tail section."""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path
from flint import arb, ctx


def a(x):
    if isinstance(x, arb):
        return x
    f = Fraction(str(x))
    return arb(f.numerator) / f.denominator


def absolute(x):
    return arb(x.abs_upper())


def sym(x):
    return (-x).union(x)


def cut(t):
    if t == 0 or t == 1:
        return a(t)
    x = a(t)
    return 1 / (1 + (1 / x - 1 / (1 - x)).exp())


def main():
    conf, out = map(Path, sys.argv[1:])
    cfg = json.loads(conf.read_text())
    out.mkdir(exist_ok=True)
    ctx.prec = cfg['bits']
    N = cfg['panels_per_nonconstant_leg']
    values = [a(0)]
    old = a(0)
    for i in range(N):
        new = cut(Fraction(i+1, N))
        values.append(values[-1] + old.union(new) / N)
        old = new
    # Use the exact symmetry integral on the side where subtractive cancellation is small.
    def primitive(i):
        if 2*i > N:
            return a(Fraction(i,N))-a('.5') + values[N-i]
        return values[i]
    def w(v):
        return v / ((1-v)*(1+v)).sqrt()
    r9 = a(Fraction(1386,1000) + Fraction(6,100)*sum(Fraction(1,n*n) for n in range(1,9)))
    low9 = a('.00002') * arb(-2).exp() * (a('.02') / (81*r9))**2
    nu9 = low9/(1+low9**2).sqrt()
    K = a('2.45')
    t0 = a('.008')
    smooth = a('.003')
    peak = a('.09')
    low = a('1e-10')
    v0 = a('.714')
    v1 = v0-(K+a('2.4'))*t0/2
    legs=[]
    r = arb(1)
    def append(width, fun, label, constant=False):
        nonlocal r
        assert width > 0
        legs.append((r,width,fun,label,constant))
        r = r+width
    def affine(left,right):
        return lambda i: left + (right-left)*i/N if 2*i<=N else right+(left-right)*(N-i)/N
    append(t0,lambda i:v0-a('2.4')*t0*i/N-(K-a('2.4'))*t0*primitive(i),'smooth-change-of-old-slope')
    append((v1-low)/K-smooth/2,affine(v1,low+K*smooth/2),'early-descent')
    append(smooth,lambda i:low+K*smooth*primitive(N-i),'flatten-at-the-new-throat')
    append(a('.022'),lambda i:low,'new-low-plateau',True)
    def ramp(left,right,sg,label):
        append(smooth,lambda i:left+sg*K*smooth*primitive(i),label+'-departure')
        append(sg*(right-left)/K-smooth,affine(left+sg*K*smooth/2,right-sg*K*smooth/2),label+'-affine')
        append(smooth,lambda i:right-sg*K*smooth*primitive(N-i),label+'-arrival')
    ramp(low,peak,1,'rise')
    plateau=r9-r-(peak-nu9)/K-smooth
    append(plateau,lambda i:peak,'high-positive-shelf',True)
    ramp(peak,nu9,-1,'return')
    assert (r-r9).contains(0) and plateau>a('.08')
    # The product through a constant-w slab is exact. Nonconstant-w differences
    # are bounded by one Duhamel insertion with whole-cell absolute propagators.
    def back(left,right,w0,w1,f,g,constant):
        dr=right-left
        wb=w0.union(w1)
        wm=wb.mid()
        if constant:
            return (1-4*dr/right)*f-dr*g/w0,12*dr*w0*f/(left*right)+(1+4*dr/left)*g
        Q=wm
        U=dr*Q/wb.lower()
        V=dr*12*wb.upper()/(Q*left**2)
        d0=4*dr/left
        assert d0<1 and U*V < (1-d0)**2
        e=1/((1-d0)**2-U*V)
        ju=dr*absolute(Q/wb-Q/wm)
        jv=dr*absolute(12*(wb-wm)/(Q*left**2))
        B00=1-4*dr/right+sym(absolute(e**2*(U*jv+V*ju)))
        B11=1+4*dr/left+sym(absolute(e**2*(U*jv+V*ju)))
        B01=-dr*Q/wm+sym(absolute(e**2*(ju+U**2*jv)))
        B10=12*dr*wm/(Q*left*right)+sym(absolute(e**2*(jv+V**2*ju)))
        return B00*f+B01*g/Q,Q*B10*f+B11*g
    f=arb(1)
    g=a(cfg['ninth_flux_over_height'][0]).union(a(cfg['ninth_flux_over_height'][1]))
    samples=[(r9,f,g,'ninth-entry')]
    bins=[]
    height=arb(0); extra=arb(0)
    for start,width,func,label,constant in reversed(legs):
        count=1 if constant else N
        prev=w(func(N))
        for i in range(count-1,-1,-1):
            curr=w(func(i*N//count))
            left=start+width*i/count;right=start+width*(i+1)/count
            f,g=back(left,right,curr,prev,f,g,constant)
            wb=curr.union(prev)
            height+=width/count*wb
            extra+=width/count*wb**2/(1+(1+wb**2).sqrt())
            bins.append((left,right,wb**2,width/count))
            if i==0 or (not constant and i%(N//4)==0):
                samples.append((left,f,g,label))
            prev=curr
    assert not f.contains(0)
    fc=f;gc=g
    def bounds(x):
        return [str(x.lower()),str(x.upper())]
    result=dict(relative_ridge_height=bounds(height), meridian_excess=bounds(extra),
                initial_impedance=bounds(4+gc/w(v0)/fc),first_to_ninth_height=bounds(fc),
                largest_curvature='2.45',positive_shelf_width=bounds(plateau),samples=[])
    assert height<a('.135') and height>a('.132')
    # 504 old cells are unchanged; their high physical slopes bound the true
    # weighted mass, and their high central plateaus give actual lower mass.
    oldcells=[]
    rr=r9
    for n in range(9,513):
        h=a('.02')/n**2; H=a('.00002')*(1-arb(n).sqrt()).exp()
        oldcells.append((rr,rr+3*h,H,h))
        rr+=3*h
    R=a('1.49')
    for q,fq,gq,label in samples:
        mass=arb(0)
        for left,right,wsq,dh in bins:
            if right.upper()<=q.lower():continue
            tp=max(arb(0),arb((right-q).upper()))
            leftfactor=arb(0)
            if left.lower()>q.upper():
                leftfactor=((left-q)*(left+q)).sqrt()/left
            rf=(tp*(right+q)).sqrt()/right
            size=min(dh.upper(),tp.upper())
            lower=leftfactor*wsq.lower()*dh if left.lower()>q.upper() else arb(0)
            mass+=arb(lower.lower()).union(arb((size*rf*wsq.upper()).upper()))
        for rr0,rr1,hs,h in oldcells:
            lo=rr0+a('1.5')*h
            mz=hs**2*h*((lo-q)*(lo+q)).sqrt()/lo
            mt=hs**2*3*h*((rr1-q)*(rr1+q)).sqrt()/rr1
            mass+=arb(mz.lower()).union(arb(mt.upper()))
        mass+=arb(0).union(a('1e-51'))
        d=((R-q)*(R+q)).sqrt()
        for lab,C in [('exact',arb(1)),('pair-ppm',(1+a('1e-6'))/(1-a('1e-6')))]:
            b2=(C-1)*d*d+C*d*mass
            bv=b2.sqrt();bt=b2/(2*d)
            fs=fq/fc;A=-q*gq/(3*fc)
            row=dict(radius=bounds(q),leg=label,metric=lab,vertical_over_cut=bounds(fs),
                     radial_over_cut=bounds(A),B=bounds(bv),Bt=bounds(bt))
            if not fs.contains(0):row['necessary_q_upper_from_height']=str((bv/abs(fs)).upper())
            if not A.contains(0):row['necessary_q_upper_from_azimuth']=str((2*bt/abs(A)).upper())
            result['samples'].append(row)
    for key,v in result.items():
        if key!='samples':print('NEW_RIDGE',key,json.dumps(v),flush=True)
    for row in result['samples']:
        if row['metric']=='exact' and row['leg'] in ('new-low-plateau','ninth-entry','high-positive-shelf'):
            print('TRUE_PHYSICAL_SECTION',json.dumps(row),flush=True)
    target=out/'changed-positive-first-ridge.json'
    target.write_text(json.dumps(result)+'\n')
    print('SUMMARY_SHA256',hashlib.sha256(target.read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':
    main()
