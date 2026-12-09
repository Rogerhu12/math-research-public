"""Price a physical terminal oval and all its waist-arc tests on the actual radial metric."""
import json
import sys
from pathlib import Path
import r940_enclose_a_free_cylindrical_waist_and_its_inverse_designed_polar_height_mode as original
from flint import arb

Q = original.Q
PI = arb.pi()
hull = original.hull
K_HIGH, K_LOW = Q(14,5), Q(1,4)
TRANSITION = Q(1,25)
W_CAP = Q(7,25)


def stable_sinc(x):
    if abs(x) > Q(1,2):
        return x.sin()/x
    value = Q(1)
    for k in range(15,0,-1):
        value = 1 - x*x*value/((2*k)*(2*k+1))
    return value + arb(0, Q(1,10**40))


original.sinc = stable_sinc


def waist(n):
    middle=(1-K_LOW)*PI/(2*(K_HIGH-K_LOW))
    lengths=[middle-TRANSITION/2, TRANSITION, PI/2-middle-TRANSITION/2]
    a,b=Q(0),Q(0)
    for i,w in enumerate(lengths):
        for j in range(n):
            x=hull(Q(j,n),Q(j+1,n))
            if i==0:
                angle=K_HIGH*lengths[0]*x
            elif i==1:
                primitive=x**4*(Q(5,2)-3*x+x*x)
                angle=K_HIGH*(lengths[0]+TRANSITION*x)-(K_HIGH-K_LOW)*TRANSITION*primitive
            else:
                angle=PI/2-K_LOW*w*(1-x)
            a+=w*angle.sin()/n
            b+=w*angle.cos()/n
    return a,b,2*lengths[2],2*(lengths[2]+TRANSITION)


def whole_profile(n,wide):
    rows=[]
    j=Q(0)
    for i in reversed(range(n)):
        y0,y1=Q(i,n),Q(i+1,n)
        y=hull(y0,y1)
        sl,su=1-y1**4,1-y0**4
        s=hull(sl,su)
        g,gs,_,js,c=original.functions(s,"pole" if sl < Q(1,2) else "waist")
        z=j+hull(Q(0),su-sl)*js
        m=original.MU*(g+z).exp()/c**8
        den=(y**6+m*m*s).sqrt()
        K=m*m*(y**6*(1+2*s*(gs+js-6/c))+Q(3,2)*s*y*y)/den**4
        if y1 < Q(3,4):
            dl=2*(m*m+y**6/s).sqrt()/n
        else:
            dl=(su.sqrt()-sl.sqrt())*(1+m*m*s/y**6).sqrt()
        rows.append((sl,su,K,dl))
        j+=(su-sl)*js
    ell,spare=Q(0),Q(0)
    parity=0
    bad=0
    max_arc_debt=Q(-10)
    max_T=Q(-10)
    for sl,su,K,dl in reversed(rows):
        c=hull(sl.sqrt(),su.sqrt())
        T=W_CAP**2*c*K+c-1
        if not (1-W_CAP**2*K)>0:
            raise ValueError("nonpositive available meridian integrand")
        if T.upper()>max_T:
            max_T=T.upper()
        if not T < W_CAP:
            raise ValueError("an entire period might increase the charge")
        if not T<=W_CAP*K_LOW:
            current=(wide*(T-W_CAP*K_LOW)-spare).upper()
            max_arc_debt=max(max_arc_debt,current)
            parity+=1
            if not current<0:
                bad+=1
        ell+=dl
        spare+=(1-W_CAP**2*K)*dl
    return ell,max_T,max_arc_debt,parity,bad


def test(cfg):
    a,b,weak,wide=waist(cfg["quarter_blocks"])
    ell,T,debt,n,bad=whole_profile(cfg["dyadic_leaves"],wide)
    rho=Q(269,1000)
    if not a/5>rho:
        raise ValueError("diameter forcing")
    long=ell-PI*rho/2
    h=rho+(long**2-(a-rho)**2).sqrt()
    sine=(b/rho-1)/2
    short=b+h+2*(b-rho)*sine/(1-sine*sine).sqrt()
    if bad or not short<ell or not weak>PI/2 or not (a-b)>Q(84,100):
        raise ValueError(str((a,b,ell,T,debt,bad,h,short)))
    return {"a":str(a),"b":str(b),"weak_circular_seat":str(weak),"quarter_phase":str(PI/2),
            "all_arc_ceiling_radius":str(W_CAP),"whole_radial_ell":str(ell),
            "max_arc_T":str(T),"tested_positive_blocks":n,"max_conditional_arc_debt":str(debt),
            "uncovered":bad,"mirror_graph_rho":str(rho),"mirror_graph_required_height_upper":str(h.upper()),
            "short_axis_graph_length_upper":str(short.upper()),"required_meridian_length_lower":str(ell.lower())}


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text())
    answer=test(cfg)
    dest=Path(sys.argv[2]); dest.mkdir(parents=True,exist_ok=True)
    (dest/"terminal-oval-and-graph-check.json").write_text(json.dumps(answer,indent=2)+"\n")
    print(json.dumps(answer))
