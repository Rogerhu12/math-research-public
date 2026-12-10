"""Enclose both radius endpoints of the actual equal-speed turning homotopy, retaining its two waist witnesses."""
from fractions import Fraction
from math import comb
import hashlib,json
import numpy as np
from flint import arb,ctx
from r940_enclose_the_winning_off_axis_waist_pair_and_each_short_initial_world_chord_in_the_actual_fifth_cap import ar,hull,out
from r940_release_the_entire_positive_terminal_waist_curvature_radius_at_fixed_width_perimeter_and_two_true_macro_marks import moment,degree
def min_pair(a,b):return a if a.lower()<b.lower() else b
def max_pair(a,b):return a if a.upper()>b.upper() else b
def bounds(x,y):return hull(x,y)
def two_versions(x,y):return hull(ar(x),y)
def true_ellipse_integral(delta):
    # Monotonicity bounds the complete positive elliptic integral with both endpoint sums.
    N=4096;h=arb.pi()/(2*N)
    def f(k):return ((k*h).cos()**2+delta**2*(k*h).sin()**2).sqrt()
    center=sum((f(k) for k in range(1,N)),arb(0))
    return hull(h*(center+delta),h*(center+1))
def ellipse_box(leaf,params,P,scale):
    rr,delta=(ar(params['radius']),ar(params['delta'])) if isinstance(params,dict) else tuple(ar(z) for z in params[:2])
    if not(0<delta and delta<1):raise ArithmeticError('elliptic support eccentricity')
    total=(P-2*arb.pi()*rr)/(4*true_ellipse_integral(delta))
    if isinstance(params,dict):
        axes=list(map(ar,params['axes']));frac=list(map(ar,params['fractions']));norm=sum(frac)
        amps=[z*total/(2*norm) for z in frac];a=axes+[-z for z in axes];w=amps+amps
        # An original active-set filter removes only exactly zero weights.
        good=[i for i,c in enumerate(w) if not(c==0)]
        a=[a[i] for i in good];w=[w[i] for i in good]
    else:
        tilt,short=map(ar,params[2:]);v=(tilt.cos()**2+delta**2*tilt.sin()**2).sqrt()
        narrow=(short/scale-rr-total*delta)/(v-delta)
        a=[arb(0),arb.pi()/2+tilt,arb.pi()/2-tilt];w=[total-narrow,narrow/2,narrow/2]
    if len(w)!=len(leaf.weights) or len(w)!=len(leaf.angles):raise ValueError('different active ellipse dictionary')
    a=[two_versions(x,y) for x,y in zip(leaf.angles,a)];w=[two_versions(x,y) for x,y in zip(leaf.weights,w)]
    if any(not z>0 for z in w):raise ArithmeticError('uncertified primitive weight')
    def bound(th):
        val=rr
        for phi,v in zip(a,w):
            u=th-phi;q=u.cos()**2+delta**2*u.sin()**2
            # The denominator is itself bounded below by delta² at every angle.
            low=delta**2
            if q.lower()<low.lower():q=bounds(low.lower(),q.upper())
            val+=v*delta**2/(q*q.sqrt())
        return val
    return bound,rr
def bern(th,c):
    x=th.sin()**2;z=1-x;d=len(c)-1
    def b(a,deg):
        return sum((v*comb(deg,i)*x**i*z**(deg-i) for i,v in enumerate(a)),arb(0))
    v=b(c,d);p=d*b([c[j+1]-c[j] for j in range(d)],d-1)
    return 2*(1-2*x)*v+4*x*z*p
def terminal_box(rim,aux,P,scale):
    old=json.loads(next(aux.rglob('changed-true-terminal-waist-on-the-same-114-initial-sphere.json')).read_text())['selected']
    rec=json.loads(next(aux.rglob('actual-positive-fejer-terminal-support-and-the-whole-registered-cap.json')).read_text())
    term=rim.terminal;leaf=getattr(term,'old',term)
    oldf,rr=ellipse_box(leaf,old['params'],P,scale)
    if leaf is term:return lambda t:scale*oldf(t),scale*rr
    if hasattr(leaf,'old'):raise ValueError('unexpected further original generators')
    d=rec['selected']
    if d is None or d['alpha']!=term.alpha:raise ValueError('unidentified true parent mixture')
    al=ar(term.alpha);floor=ar(d['floor']);mu=two_versions(term.mu,P/(2*arb.pi()))
    if 'smoothing' in d:
        a=ar(d['low_width']);z=ar(d['high_width']);b=two_versions(term.b,arb.pi()/2-z);eta=ar(d['smoothing'])
        M=two_versions(term.M,(arb.pi()/2)*(1-floor)/(a+z))
        nn=sum(Fraction((-1)**j*comb(4,j)*2,2*j+1) for j in range(5))
        def F1(v):
            if v<=-1:return arb(0)
            if v>=1:return arb(1)
            return arb(1)/2+sum(ar(Fraction((-1)**j*comb(4,j),2*j+1)/nn)*v**(2*j+1) for j in range(5))
        def F(v):return bounds(F1(v.lower()),F1(v.upper()))
        def local(t):return mu*(floor+M*(1-F((t-a)/eta)+F((t-b)/eta)))
    else:
        w=list(map(ar,d['weights']));m=sum(w);angles=list(map(ar,d['angles']));orders=d['orders']
        k=[int(n)//2 for n in term.k]
        vals=[two_versions(term.a[j],(1-floor)*sum(2*z*ar(moment(n,i))*(2*i*angle).cos() for z,n,angle in zip(w,orders,angles) if i<=degree(n))/m) for j,i in enumerate(k)]
        def local(t):return mu*(1+sum(v*(2*i*t).cos() for i,v in zip(k,vals)))
    return lambda t:scale*(al*local(t)+(1-al)*oldf(t)),scale*(al*mu*floor+(1-al)*rr)
def initial_lower(root,scale,wanted):
    p=next(root.rglob('frozen-closed-polynomial-cap-and-mass.npz'))
    if hashlib.sha256(p.read_bytes()).hexdigest()!='6294025bcd79e5f60379490a225512f5602a152249345c412e8a860c510470ae':raise ValueError('wrong initial closed waist')
    z=np.load(p);k=np.asarray(z['horizontal_modes']);a=np.asarray(z['H'][0,0])
    if np.any(a.imag) or np.any(k%2!=1):raise ValueError('different reflection class')
    sr=sum(ar(abs(float(x.real)))*abs(int(n)) for n,x in zip(k,a));ss=sum(ar(abs(float(x.real)))*int(n)**2 for n,x in zip(k,a))
    cheap=scale*(1-sr)**2/(1+ss)
    if sr<1 and cheap>wanted:return cheap
    lo=None
    edges=np.r_[1,k];values=[arb(1)]+list(map(ar,a.real))
    for j in range(4096):
        th=arb.pi()*bounds(ar(j),ar(j+1))/(2*4096)
        ca=[(int(n)*th).cos() for n in edges];si=[(int(n)*th).sin() for n in edges]
        vx=-sum(int(n)*x*s for n,x,s in zip(edges,values,si));vy=sum(int(n)*x*c for n,x,c in zip(edges,values,ca))
        ax=-sum(int(n)**2*x*c for n,x,c in zip(edges,values,ca));ay=-sum(int(n)**2*x*s for n,x,s in zip(edges,values,si))
        det=vx*ay-vy*ax
        if not det>0:raise ArithmeticError('initial curvature denominator unproved')
        speed=(vx*vx+vy*vy).sqrt();v=scale*speed**3/det;lo=v if lo is None else min_pair(lo,v)
    return lo
def certify_turn(root,aux,rim,coeff,r0):
    ctx.prec=136
    af=next(root.rglob('true-015-material-waist-angular-brackets.npz'))
    if hashlib.sha256(af.read_bytes()).hexdigest()!='2ab9b038108b63ffb259eea1aa3f46ecbedb2b04f8fbb6333d1bbc35c05dcf29':raise ValueError('wrong length enclosure')
    a=np.load(af);P=bounds(*map(ar,a['P']));scale=two_versions(rim.p.scale[0],2*arb.pi()/P)
    wanted=ar(r0);c=list(map(ar,coeff));d=len(c)-1
    orientation=1-2*max((z.upper() for z in c))-d*max(abs(c[i+1]-c[i]).upper() for i in range(d))
    initial=initial_lower(root,scale,wanted)
    rf,floor=terminal_box(rim,aux,P,scale);stack=[(i,128) for i in range(128)]
    factors=[Fraction(1),Fraction(255,256),Fraction(63,64),Fraction(15,16),Fraction(3,4),Fraction(1,2),Fraction(1,4),Fraction(0)]
    roundoff=[]
    for f in factors:
        delta=[ar(float(f)*float(v))-ar(f)*z for v,z in zip(coeff,c)]
        roundoff.append(2*max(abs(v).upper() for v in delta)+d*max(abs(delta[i+1]-delta[i]).upper() for i in range(d)))
    proven=[True]*len(factors);worst=[None]*len(factors);count=0
    while stack:
        j,n=stack.pop();th=arb.pi()*bounds(ar(j),ar(j+1))/(2*n);r=rf(th);s=bern(th,c)
        values=[r-wanted*(1+ar(f)*s+e) for f,e in zip(factors,roundoff)]
        if n<32768 and any(not v>0 and not v<0 and b for v,b in zip(values,proven)):
            stack.extend(((2*j,2*n),(2*j+1,2*n)));continue
        count+=1
        for i,v in enumerate(values):
            proven[i]&=bool(v>0);worst[i]=v if worst[i] is None else min_pair(worst[i],v)
    outp=dict(initial_radius_lower=out(initial),terminal_unperturbed_floor=out(floor),orientation_factor_lower=out(orientation),
             angle_leaves=count,requested_radius=out(wanted),
             factors=[dict(multiplier=str(f),terminal_margin_lower=out(v),all_angles_passed=b) for f,v,b in zip(factors,worst,proven)])
    if initial>wanted and orientation>max(roundoff):
        outp['largest_verified_multiplier']=next((str(f) for f,b in zip(factors,proven) if b),None)
    return outp