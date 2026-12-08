"""Certify the true area integral and the correlated endpoint controls before testing a positive entrance."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,sys
import numpy as np
from flint import arb,ctx
from positive_seat_mass import ar,spline,bernstein,split,check_file

ctx.prec=224


def divide(c,t):
    lo=[];hi=[]
    while c:
        lo.append(c[0]);hi.append(c[-1]);c=[u+t*(v-u) for u,v in zip(c,c[1:])]
    return lo,hi[::-1]


def cubic(c,k,i):
    a,b=k[i:i+2];z=[spline(c,k,3,(a*(3-j)+b*j)/3,i) for j in range(4)]
    A=z[1]*27-8*z[0]-z[3];B=z[2]*27-z[0]-8*z[3]
    return [z[0],(2*A-B)/18,(2*B-A)/18,z[3]]


def hull(c):
    return ar(min(c)).union(ar(max(c)))


def clip(x):
    return min(arb(1),max(arb(0),x.lower())).union(min(arb(1),max(arb(0),x.upper())))


def alpha(s,P,P1,P2,R,e,tr,full):
    if full:return P,P1,P2
    u=clip((-R*s.log()/2-e)/tr)
    h=u**3*(10-15*u+6*u**2);pp=-R/(2*tr*s);pp2=-pp/s
    h1=30*u**2*(1-u)**2*pp;h2=60*u*(1-u)*(1-2*u)*pp**2+30*u**2*(1-u)**2*pp2
    L=(R**2/s).log();L1=-1/s;L2=1/s**2;d=P-L
    return L+h*d,L1+h*(P1-L1)+h1*d,L2+h*(P2-L2)+2*h1*(P1-L1)+h2*d


def area(z,R,depth):
    c=[F(float(a)) for a in z['density_coefficients']];k=[F(float(a)) for a in z['density_knots']]
    e=ar(F(float(z['extension'])));tr=ar(F(float(z['transition'])))
    sf=(-2*e/R).exp();s0=(-2*(e+tr)/R).exp();sm=F(float(sf.mid()))
    total=arb(0);num=0
    def visit(a,b,bb,d):
        nonlocal total,num
        if a>=sm:return
        if b>sm:
            bb=divide(bb,(sm-a)/(b-a))[0];b=sm
        if d:
            u,v=split(bb);mid=(a+b)/2
            visit(a,mid,u,d-1);visit(mid,b,v,d-1);return
        length=b-a
        d1=[3*(y-x)/length for x,y in zip(bb,bb[1:])]
        d2=[2*(y-x)/length for x,y in zip(d1,d1[1:])]
        mid=(a+b)/2;pm=(bb[0]+3*bb[1]+3*bb[2]+bb[3])/8
        pure=ar(b)<s0.lower()
        x=ar(a).union(ar(b))
        ua,ub,uc=alpha(x,hull(bb),hull(d1),hull(d2),R,e,tr,pure)
        center=alpha(ar(mid),ar(pm),arb(0),arb(0),R,e,tr,pure)[0].exp()
        M=(ua.exp()*(ub**2+uc)).abs_upper();h=ar(length)
        total+=center*h+arb(0,M*h**3/24);num+=1
    for i in range(3,len(c)):
        a,b=k[i:i+2]
        if a<sm:visit(a,b,cubic(c,k,i),depth)
    # The integral endpoint is known to sub-picometer accuracy. Bound its
    # displacement by the global positive integrand near the trial endpoint.
    assert sf.lower()>ar(F(9,10)) and sf.upper()<1
    wide=(hull(c).exp().max(R**2/ar(F(9,10)))).upper()
    ans=arb.pi()*(total+arb(0,wide*abs(sf-ar(sm)).upper()))
    return ans,num


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    f=check_file(root,cfg['parent_member']);assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['member_sha256']
    with np.load(f) as z:
        c=[F(float(v)) for v in z['W_coefficients']];k=[F(float(v)) for v in z['W_knots']]
        rb=[F(float(v)) for v in np.array(z['R_bounds']).ravel()]
        # Larger than the recorded original interval on both sides; no dependency on rounded R^2.
        rl=min(rb)-F(1,10**12);rh=max(rb)+F(1,10**12);R=hull([rl,rh])
        af,n=area(z,R,cfg['area_depth'])
    i=len(c)-1;lo,hi=k[i:i+2]
    assert hi==1 and i-5>1
    models=[]
    for radius in (rl,rh):
        cc=c.copy();cc[-4:]=[radius**2]*4
        wc=bernstein(cc,k,i)
        kc=[-20*(wc[j+2]-2*wc[j+1]+wc[j])/(hi-lo)**2 for j in range(4)]
        models.append((wc,kc))
    notes={}
    for r in (F(619,1000),F(1,8)):
        found=False
        for cell in range(1,512):
            x=1-(1-lo)*F(cell,512);wt=[];kt=[]
            for wm,km in models:
                wt.extend(divide(wm,(x-lo)/(hi-lo))[1]);kt.append(divide(km,(x-lo)/(hi-lo))[1])
            if min(min(g) for g in kt)<0:break
            if not all(q[0]>0 for q in kt):continue
            sqw=ar(min(wt)).sqrt();jl=sqw/ar(rh)
            dl=(af*ar(1-x)/(2*arb.pi()*sqw)).upper()
            K=(2*arb.pi()**2*ar(min(q[0] for q in kt))/af**2).lower()
            rr=ar(r);req=(jl*rr*K).lower()
            ub=((ar(F(1,300)).sqrt()+arb.pi()/(2*ar(F(31,10))*rr.sqrt())*dl/jl.sqrt())**2).upper()
            if req>ub:
                notes[str(r)]=dict(x=float(x),whole_positive_prefix=True,radial_distance_upper=float(dl),J_lower=float(jl),
                                   K_lower=float(K),required_mean_lower=float(req),allowed_mean_upper=float(ub),
                                   contradiction_margin_lower=float((req-ub).lower()))
                found=True;break
        assert found,('No contradiction for the independently locked target',r)
    result=dict(area_interval=[float(af.lower()),float(af.upper())],area_half_width=float(af.rad()),area_cells=n,
                primitive_R=[float(rl),float(rh)],last_knot=[float(lo),float(hi)],witnesses=notes)
    print('FORMAL_AREA_INTEGRAL_AND_CORRELATED_TRUE_ENDPOINT_WEAK_CURVATURE_BOUND',json.dumps(result),flush=True)
    (out/'true-integral-and-correlated-endpoint-witnesses.json').write_text(json.dumps(result))


if __name__=='__main__':main()
