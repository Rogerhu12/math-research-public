"""Directed continuation of a single angular Jacobi field and whole closed tube."""
import json,sys
from math import comb
from pathlib import Path
from flint import arb,ctx

args=json.loads(Path(sys.argv[1]).read_text())
ctx.prec=160
a,R,V,Y=[arb(args[k]) for k in ['a','R','V','Y']]
B=2*a*(1-a*a)/R
p0=-((1-3*a*a)/(1-a*a)).asin()
k0=B*B*R/((1-a*a)**4*p0.cos())
A0=-8*a**3/(3*B)
U0=-2*a/(1-2*a*a).sqrt()
H0=-2/(3*B)*((1-2*a*a)*(1-2*a*a).sqrt()-1)
r=arb('.85')
def iv(x,y):return (x+y)/2+arb(0,1)*(y-x)/2
def fullabs(x):return float(abs(x).upper())
def bern(c,t):
    n=len(c)-1
    return sum(comb(n,i)*t**i*(1-t)**(n-i)*e for i,e in enumerate(c))
def rhs_polys(z):
    c=[p0,p0+V*k0/4,Y,z,arb(0)]
    d=[4*(c[i+1]-c[i])/V for i in range(4)]
    dd=[3*(d[i+1]-d[i])/V for i in range(3)]
    return c,d,dd
def integrate(z,N,with_mode):
    C,D,DD=rhs_polys(z)
    f,h,A,U=R,arb(0),A0,U0
    step=V/N
    piece=[]
    peak=0
    for i in range(N):
        t=arb(i)/N;x=iv(t,arb(i+1)/N)
        theta=bern(C,x);rate=bern(D,x);acc=bern(DD,x)
        sin,cos=theta.sin(),theta.cos()
        fb=f+iv(arb(0),step)*(-sin)
        hb=h+iv(arb(0),step)*cos
        assert fb>2 and cos>0
        assert r*abs(rate)<1 and r*cos/fb<1
        peak=max(peak,fullabs(rate),fullabs(cos/fb))
        piece.append((fb,hb,sin,cos))
        if with_mode:
            beta=3*rate/(fb*cos*cos)
            beta_v=3*(acc/(fb*cos*cos)+rate*sin/(fb**2*cos**2)+2*rate*rate*sin/(fb*cos**3))
            Ab=A+arb(0,40)*step;Ub=U+arb(0,100)*step
            assert abs(cos*Ub)<40 and abs(beta*Ab)<100
            ddA=-sin*rate*Ub+cos*beta*Ab
            ddU=beta_v*Ab+beta*cos*Ub
            th0=bern(C,t)
            firstA=th0.cos()*U;firstU=3*bern(D,t)*A/(f*th0.cos()**2)
            A=A+step*firstA+step**2*ddA/2
            U=U+step*firstU+step**2*ddU/2
        tm=(arb(i)+arb('.5'))/N
        th=bern(C,tm)
        # Midpoint integration with a bound on the second derivative of the velocity.
        err=(abs(rate)**2+abs(acc))*step**3/24
        f=f-step*th.sin()+arb(0,1)*err
        h=h+step*th.cos()+arb(0,1)*err
    max_norm=0;min_support=100
    for fb,hb,s,c in piece:
        height=h-hb
        d2=fb*fb+height*height
        support=fb*c-height*s-r
        assert d2<arb('3.55')**2 and support>0
        max_norm=max(max_norm,float(d2.upper())**.5);min_support=min(min_support,float(support.lower()))
    for i in range(1024):
        w=iv(a*i/1024,a*(i+1)/1024);one=1-w*w;sq=(1-2*w*w).sqrt()
        f2=2*w*one/B
        yz=2/(3*B)*(sq**3-1)+h+H0
        nh=2*w*sq/one;ny=(1-3*w*w)/one
        d2=f2*f2+yz*yz
        support=f2*nh+yz*ny-r
        assert d2<arb('3.55')**2 and support>0
        peak=max(peak,fullabs(B/(one**2*sq)),fullabs(B*sq/one**2))
        assert r*B/(one**2*sq)<1 and r*B*sq/one**2<1
        max_norm=max(max_norm,float(d2.upper())**.5);min_support=min(min_support,float(support.lower()))
    return dict(U=U.str(15),A=A.str(15),peak_curvature=peak,norm_bound=max_norm,
                offset_support=min_support),U
out={}
for z,sign in [(arb('.30'),-1),(arb('.40'),1)]:
    report,U=integrate(z,args['mode_steps'],True)
    print('ENDPOINT',sign,report,flush=True)
    assert sign*U>arb('.04')
    out[str(sign)]=report
Z=[]
for i in range(16):
    z=iv(arb('.30')+arb('.10')*i/16,arb('.30')+arb('.10')*(i+1)/16)
    record,_=integrate(z,args['geometry_steps'],False)
    Z.append(record)
out['whole_parameter_geometry']=dict(parameter_intervals=16,curvature=max(q['peak_curvature'] for q in Z),
                         norm=max(q['norm_bound'] for q in Z),support=min(q['offset_support'] for q in Z))
print('WHOLE_CLOSED_TUBE_AND_SECOND_MODE',json.dumps(out),flush=True)
Path(sys.argv[2]).write_text(json.dumps(out,indent=2))
